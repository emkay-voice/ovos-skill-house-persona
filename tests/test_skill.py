"""The skill on a tablet that borrows the house's ovos-persona through the
real peers exchange, on two fake buses. The tablet has an ovos-persona of its
own too (as Emkay does), which answers without knowing the house's persona."""
import time

import pytest
from ovos_bus_client.message import Message
from ovos_utils.fakebus import FakeBus

from ovos_phal_plugin_peers import offers as O
from ovos_phal_plugin_peers.exchange import Exchange
from ovos_phal_plugin_peers.link import loopback
from ovos_skill_house_persona import HousePersonaSkill


class Bus(FakeBus):
    def __init__(self):
        super().__init__()
        self.sent = []

    def emit(self, message):
        self.sent.append(message)
        super().emit(message)

    def all(self, msg_type):
        return [m for m in self.sent if m.msg_type == msg_type]


class Persona:
    """Answers as ovos-persona does (OVOS-PERSONA-1 §8.5/§8.7)."""

    def __init__(self, bus, personas, answer="Around 300 million meters per second"):
        self.bus, self.personas, self.answer = bus, personas, answer
        self.asked = []
        bus.on("ovos.persona.query", self.query)
        bus.on("ovos.persona.list", self.list)

    def query(self, m):
        self.asked.append(m)
        known = m.data.get("persona_id") in self.personas
        self.bus.emit(m.reply("ovos.persona.answer", {"persona_id": m.data.get("persona_id"),
                                                      "utterance": m.data.get("utterance"),
                                                      "response": self.answer if known else None}))

    def list(self, m):
        self.bus.emit(m.reply("ovos.persona.list.response",
                              {"personas": [{"persona_id": p, "name": p} for p in self.personas]}))


class Setup:
    def __init__(self, borrow=True):
        self.house_bus, self.tab_bus = Bus(), Bus()
        self.house_persona = Persona(self.house_bus, ["llama"])
        self.own_persona = Persona(self.tab_bus, ["Emkay"])      # the tablet's own
        self.borrow = {"enabled": borrow}
        self.house = Exchange(self.house_bus, "house", "Emkay Home",
                              offers={"ovos.persona": O.clean("ovos.persona")})
        self.tab = Exchange(self.tab_bus, "tab", "Bedroom tablet", kind="browser",
                            borrow=lambda ns: self.borrow, changed=self.changed)
        self.tab_bus.on("ovos.peers.get", lambda m: self.tab_bus.emit(m.response(self.tab.status())))
        self.tab_bus.on("ovos.peers.borrow.update", self.borrow_update)
        self.skill = HousePersonaSkill(bus=self.tab_bus, skill_id="ovos-skill-house-persona.emkay-voice")
        self.said = []
        self.skill.speak_dialog = lambda name, data=None, **kw: self.said.append(name)
        self.skill.speak = lambda text, **kw: self.said.append(text)

    def changed(self):
        self.tab_bus.emit(Message("ovos.peers.changed", self.tab.status()))

    def borrow_update(self, m):
        self.borrow = {"enabled": bool(m.data.get("borrow"))}
        self.tab.recompute()

    def connect(self):
        to_house, to_tab = loopback("tab", "house")
        self.house.add_link(to_tab)
        self.tab.add_link(to_house)
        return to_house

    def ask(self, utterance):
        m = Message("ovos.skills.fallback.x.request", {"utterances": [utterance], "lang": "en-US"},
                    {"session": {"session_id": "s1"}})
        return self.skill.handle_fallback(m)


@pytest.fixture
def s():
    s = Setup()
    yield s
    s.house.close()
    s.tab.close()


def test_asks_the_house_and_says_its_answer(s):
    s.connect()
    assert s.skill.can_answer(Message("x"))
    assert s.ask("how fast is light") is True
    assert s.said == ["Around 300 million meters per second"]
    # it asked the house's persona, not the tablet's own
    assert s.house_persona.asked[-1].data == {"persona_id": "llama", "utterance": "how fast is light"}


def test_the_text_crossed_and_guardian_heard_it(s):
    s.connect()
    s.ask("how fast is light")
    sent = [m.data for m in s.tab_bus.all("ovos.network.request")]
    assert any(d["message"] == "ovos.persona.query" and d["direction"] == "out" for d in sent)


def test_off_by_default_answers_nothing():
    s = Setup(borrow=None)
    s.borrow = {}                                   # nothing set: the offer is opt-in
    s.connect()
    assert not s.skill.can_answer(Message("x"))
    assert s.ask("how fast is light") is False
    assert s.house_persona.asked == []
    s.house.close(), s.tab.close()


def test_house_away_is_not_asked(s):
    s.tab.learn("house", "Emkay Home", "ovos", [O.public(O.clean("ovos.persona"))])
    assert s.tab.borrowed == {"ovos.persona": "house"}
    assert not s.skill.can_answer(Message("x"))     # borrowed, but not online


def test_house_lost_while_asking(s):
    link = s.connect()
    s.house_bus.remove_all_listeners("ovos.persona.query")
    s.house_bus.on("ovos.persona.query", lambda m: link.close())
    s.skill.personas["house"] = ["llama"]
    s.ask("how fast is light")
    assert s.said == ["house_away"]


def test_house_did_not_know(s):
    s.connect()
    s.house_persona.answer = None
    s.ask("what is the meaning of life")
    assert s.said == ["house_unsure"]


def test_the_chosen_persona(s):
    s.connect()
    s.skill.settings["persona"] = "llama"
    s.ask("hi")
    assert s.house_bus.all("ovos.persona.list") == []
    assert s.house_persona.asked[-1].data["persona_id"] == "llama"


def test_local_only_turns_it_off(s):
    s.connect()
    s.tab_bus.emit(Message("ovos.local_only", {"enabled": True}))
    assert s.borrow == {"enabled": False}
    assert s.tab.borrowed == {}
    assert not s.skill.can_answer(Message("x"))


def test_every_language_has_every_dialog():
    from pathlib import Path
    root = Path(__file__).resolve().parents[1] / "locale"
    want = {p.name for p in (root / "en-US").iterdir()}
    for lang in root.iterdir():
        assert {p.name for p in lang.iterdir()} == want, lang.name
