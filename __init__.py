"""The house's assistant: when this device gives up, ask the house's model.

A fallback, low priority: it is reached only when nothing on this device
matched what was said. The device's own pipeline decides; the house only
answers a question. The house lends its ovos-persona through
ovos-PHAL-plugin-peers (the `ovos.persona` offer, docs/LENDING.md part 4 in
that repo), and this skill asks it:

    ovos.persona.list                    -> which personas the house has
    ovos.persona.query {persona_id, utterance} -> ovos.persona.answer {response}

The text of what was asked goes to the house, so it is a choice, off by
default: the switch is peers' borrowing of `ovos.persona`
(`ovos.peers.borrow.update`), shown in Emkay under "Where should Emkay
think?". While it is off, or the house is away, this skill doesn't answer
and the device's own "I don't know" follows. Local only turns it off.

A device may have ovos-persona itself (Emkay does), which answers
`ovos.persona.*` too: only an answer with `context.peers.from` is the house's.

Settings (settings.json):

    persona     the house's persona to ask; empty: the first the house lists
"""
import threading
import uuid

from ovos_bus_client.message import Message
from ovos_utils import classproperty
from ovos_utils.log import LOG
from ovos_utils.process_utils import RuntimeRequirements
from ovos_workshop.decorators import fallback_handler
from ovos_workshop.skills.fallback import FallbackSkill

NS = "ovos.persona"
#: the house's model may think a while (the offer's own timeout is 30 s)
ASK_TIMEOUT = 32
LIST_TIMEOUT = 6
#: low: after everything on this device (90-100), before "I don't understand"
PRIORITY = 95


class HousePersonaSkill(FallbackSkill):

    @classproperty
    def runtime_requirements(self):
        # the house is on the LAN: no internet needed
        return RuntimeRequirements(internet_before_load=False, network_before_load=False,
                                   requires_internet=False, requires_network=False,
                                   no_internet_fallback=True, no_network_fallback=True)

    def initialize(self):
        self.lender = None          # the device that lends ovos.persona, while borrowed
        self.online = False
        self.personas = {}          # lender -> [persona ids]
        self.add_event("ovos.peers.changed", self.handle_peers)
        self.add_event("ovos.peers.get.response", self.handle_peers)
        self.add_event("ovos.local_only", self.handle_local_only)
        self.bus.emit(Message("ovos.peers.get"))

    # -- what peers says ------------------------------------------------------

    def handle_peers(self, message):
        """Who lends ovos.persona now, and whether it is online (peers'
        status, in ovos.peers.changed and ovos.peers.get.response)."""
        data = message.data or {}
        if "borrowing" not in data:
            return
        lender = (data.get("borrowing") or {}).get(NS)
        online = any(d.get("id") == lender and d.get("online") for d in data.get("devices") or [])
        if lender != self.lender:
            self.personas.pop(self.lender, None)
        self.lender, self.online = lender, bool(lender and online)

    def handle_local_only(self, message):
        """Local only: nothing leaves this device - the house is on the LAN,
        but it is another device. The switch is turned off, not paused."""
        if (message.data or {}).get("enabled") and self.lender:
            LOG.info("local only: no longer asking the house's assistant")
            self.bus.emit(Message("ovos.peers.borrow.update", {"ns": NS, "borrow": False}))

    # -- asking the house -----------------------------------------------------

    def _ask_house(self, msg_type, answer_type, data, timeout, context=None):
        """Ask, and wait for the house's answer only - not one made on this
        device by its own ovos-persona. None when none came."""
        tag = uuid.uuid4().hex
        got = {}
        done = threading.Event()

        def on_answer(m):
            ctx = m.context or {}
            if ctx.get("house_persona") == tag and (ctx.get("peers") or {}).get("from"):
                got["m"] = m
                done.set()

        self.bus.on(answer_type, on_answer)
        try:
            ctx = dict(context or {})
            ctx["house_persona"] = tag
            self.bus.emit(Message(msg_type, data, ctx))
            done.wait(timeout)
        finally:
            self.bus.remove(answer_type, on_answer)
        return got.get("m")

    def _persona(self, message):
        wanted = (self.settings.get("persona") or "").strip()
        if wanted:
            return wanted
        if not self.personas.get(self.lender):
            answer = self._ask_house("ovos.persona.list", "ovos.persona.list.response", {},
                                     LIST_TIMEOUT, message.context)
            data = answer.data if answer else {}
            self.personas[self.lender] = [p.get("persona_id") for p in data.get("personas") or []
                                          if p.get("persona_id")]
        return (self.personas.get(self.lender) or [None])[0]

    def can_answer(self, message) -> bool:
        # asked in the pipeline's half second: only what is known already
        return bool(self.lender and self.online)

    @fallback_handler(priority=PRIORITY)
    def handle_fallback(self, message):
        utterance = (message.data.get("utterances") or [message.data.get("utterance", "")])[0]
        if not utterance or not self.can_answer(message):
            return False
        persona = self._persona(message)
        if not persona:
            self.speak_dialog("house_has_none")
            return True
        answer = self._ask_house("ovos.persona.query", "ovos.persona.answer",
                                 {"persona_id": persona, "utterance": utterance},
                                 ASK_TIMEOUT, message.context)
        data = answer.data if answer else {}
        if answer is None or (data.get("error") or {}).get("code") == "peer_timeout":
            self.speak_dialog("house_slow")
        elif data.get("ok") is False:
            self.speak_dialog("house_away")
        elif data.get("response"):
            self.speak(data["response"])
        else:
            self.speak_dialog("house_unsure")
        return True
