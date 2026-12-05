# <img src='icon.png' width='50' height='50' style='vertical-align:bottom'/> The house's assistant

> **Retired.** Replaced by [ovos-peer-persona-plugin](https://github.com/emkay-voice/ovos-peer-persona-plugin),
> which makes the house's assistant a persona on the device itself, the OpenVoiceOS way.
> This repo is archived and kept for reference.

When the assistant doesn't know, it asks the house's assistant – a larger
model the house runs (ovos-persona with Ollama on a GPU, say), which a
tablet or a phone can't.

The device keeps thinking for itself. This is a **fallback, low priority**:
it is only reached when nothing on the device matched what was said. The
device's own skills and pipeline decide; the house only answers a question.

Made for [Emkay](https://github.com/emkay-voice/emkay) and
[Emkay Home](https://github.com/emkay-voice/emkay-home), and works on any
OpenVoiceOS with [ovos-PHAL-plugin-peers](https://github.com/emkay-voice/ovos-PHAL-plugin-peers),
next to a device in the house that lends its ovos-persona.

## Examples

- *"Write a short poem about autumn"*
- *"What should I cook with leeks and potatoes?"*
- *"Explain black holes like I'm ten"*

If the house is away it says so; if the house didn't know either, it says
that too.

## Off until you turn it on

The text of what you asked goes to the house – on your own network, but to
another device. So nothing is asked until you turn it on:

- **In Emkay:** *Where should Emkay think?* → *Here on this device* →
  *Ask the house's assistant when I don't know*.
- **On any OVOS:** borrow the `ovos.persona` offer in peers' control-panel
  page (*The house*), or send
  `ovos.peers.borrow.update {"ns": "ovos.persona", "borrow": true}`.

**Local only** (`ovos.local_only`, [Guardian](https://github.com/emkay-voice/ovos-skill-guardian))
turns it off again. Every question sent to the house is in the network log,
so Guardian can say it was asked.

## How

Only bus messages; peers carries them to the house and back:

| Asks | Answer |
|---|---|
| `ovos.persona.list` | `ovos.persona.list.response` – the house's personas |
| `ovos.persona.query {persona_id, utterance}` | `ovos.persona.answer {response}` ([OVOS-PERSONA-1](https://github.com/OpenVoiceOS/ovos-persona) §8.5: stateless, outside the house's pipeline) |

A device may have ovos-persona itself (Emkay does), which answers the same
messages: the skill only takes an answer marked as the house's
(`context.peers.from`). The house's side is in peers'
[docs/LENDING.md](https://github.com/emkay-voice/ovos-PHAL-plugin-peers/blob/dev/docs/LENDING.md),
part 4.

**Setting:** `persona` – the house's persona to ask. Empty: the first the
house has.

## Languages

All Emkay languages: Catalan, Danish, Dutch, English, Basque, French,
Galician, German, Italian, Portuguese (Portugal and Brazil) and Spanish.
The sentences are in `tools/languages.py`, one place to review and correct;
`python tools/languages.py` writes `locale/`.

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained
by Andreas Lorensen.
