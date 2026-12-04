"""The skill's sentences in every language Emkay ships, in one place to
review and correct. Writes locale/<lang>/ (dialogs, skill.json).
Run from the repository root:

    python tools/languages.py
"""
import json
from pathlib import Path

L = {}
L["en-US"] = {
 "name": "The house's assistant",
 "description": "When the assistant doesn't know, it asks the house's assistant – a larger model the house runs. Off until you turn it on; the text of what you asked goes to the house.",
 "house_away.dialog": ["The house isn't answering right now, so I can't ask it.", "I can't reach the house at the moment."],
 "house_slow.dialog": ["The house didn't answer in time.", "I asked the house, but no answer came."],
 "house_unsure.dialog": ["I asked the house, but it didn't know either.", "The house didn't know that either."],
 "house_has_none.dialog": ["The house has no assistant to ask right now."],
 "examples": ["Write a short poem about autumn", "What should I cook with leeks and potatoes?", "Explain black holes like I'm ten"],
}
L["da-DK"] = {
 "name": "Husets assistent",
 "description": "Når assistenten ikke ved det, spørger den husets assistent – en større model, huset kører. Slået fra, til du slår den til; teksten af det, du spurgte om, sendes til huset.",
 "house_away.dialog": ["Huset svarer ikke lige nu, så jeg kan ikke spørge det.", "Jeg kan ikke nå huset lige nu."],
 "house_slow.dialog": ["Huset nåede ikke at svare.", "Jeg spurgte huset, men der kom ikke noget svar."],
 "house_unsure.dialog": ["Jeg spurgte huset, men det vidste det heller ikke.", "Det vidste huset heller ikke."],
 "house_has_none.dialog": ["Huset har ingen assistent at spørge lige nu."],
 "examples": ["Skriv et kort digt om efteråret", "Hvad kan jeg lave med porrer og kartofler?", "Forklar sorte huller, som om jeg er ti"],
}
L["de-DE"] = {
 "name": "Der Assistent des Hauses",
 "description": "Wenn der Assistent etwas nicht weiß, fragt er den Assistenten des Hauses – ein größeres Modell, das das Haus ausführt. Aus, bis du es einschaltest; der Text deiner Frage geht an das Haus.",
 "house_away.dialog": ["Das Haus antwortet gerade nicht, also kann ich es nicht fragen.", "Ich erreiche das Haus gerade nicht."],
 "house_slow.dialog": ["Das Haus hat nicht rechtzeitig geantwortet.", "Ich habe das Haus gefragt, aber es kam keine Antwort."],
 "house_unsure.dialog": ["Ich habe das Haus gefragt, aber es wusste es auch nicht.", "Das wusste das Haus auch nicht."],
 "house_has_none.dialog": ["Das Haus hat gerade keinen Assistenten, den ich fragen kann."],
 "examples": ["Schreib ein kurzes Gedicht über den Herbst", "Was kann ich mit Lauch und Kartoffeln kochen?", "Erklär mir schwarze Löcher, als wäre ich zehn"],
}
L["fr-FR"] = {
 "name": "L'assistant de la maison",
 "description": "Quand l'assistant ne sait pas, il demande à l'assistant de la maison – un modèle plus grand que la maison fait tourner. Désactivé tant que tu ne l'actives pas ; le texte de ta question est envoyé à la maison.",
 "house_away.dialog": ["La maison ne répond pas pour l'instant, je ne peux donc pas lui demander.", "Je n'arrive pas à joindre la maison pour le moment."],
 "house_slow.dialog": ["La maison n'a pas répondu à temps.", "J'ai demandé à la maison, mais aucune réponse n'est venue."],
 "house_unsure.dialog": ["J'ai demandé à la maison, mais elle ne savait pas non plus.", "La maison ne le savait pas non plus."],
 "house_has_none.dialog": ["La maison n'a pas d'assistant à interroger pour l'instant."],
 "examples": ["Écris un petit poème sur l'automne", "Que cuisiner avec des poireaux et des pommes de terre ?", "Explique les trous noirs comme si j'avais dix ans"],
}
L["es-ES"] = {
 "name": "El asistente de la casa",
 "description": "Cuando el asistente no lo sabe, pregunta al asistente de la casa: un modelo más grande que ejecuta la casa. Desactivado hasta que lo actives; el texto de lo que preguntaste se envía a la casa.",
 "house_away.dialog": ["La casa no responde ahora mismo, así que no puedo preguntarle.", "No consigo contactar con la casa en este momento."],
 "house_slow.dialog": ["La casa no respondió a tiempo.", "Le pregunté a la casa, pero no llegó ninguna respuesta."],
 "house_unsure.dialog": ["Le pregunté a la casa, pero tampoco lo sabía.", "La casa tampoco lo sabía."],
 "house_has_none.dialog": ["La casa no tiene ningún asistente al que preguntar ahora mismo."],
 "examples": ["Escribe un poema corto sobre el otoño", "¿Qué puedo cocinar con puerros y patatas?", "Explícame los agujeros negros como si tuviera diez años"],
}
L["it-IT"] = {
 "name": "L'assistente della casa",
 "description": "Quando l'assistente non lo sa, chiede all'assistente della casa: un modello più grande eseguito dalla casa. Spento finché non lo accendi; il testo della tua domanda viene inviato alla casa.",
 "house_away.dialog": ["La casa non risponde in questo momento, quindi non posso chiederglielo.", "Non riesco a raggiungere la casa al momento."],
 "house_slow.dialog": ["La casa non ha risposto in tempo.", "Ho chiesto alla casa, ma non è arrivata nessuna risposta."],
 "house_unsure.dialog": ["Ho chiesto alla casa, ma non lo sapeva neanche lei.", "Neanche la casa lo sapeva."],
 "house_has_none.dialog": ["La casa non ha nessun assistente da interpellare in questo momento."],
 "examples": ["Scrivi una breve poesia sull'autunno", "Cosa posso cucinare con porri e patate?", "Spiegami i buchi neri come se avessi dieci anni"],
}
L["nl-NL"] = {
 "name": "De assistent van het huis",
 "description": "Als de assistent het niet weet, vraagt hij het aan de assistent van het huis – een groter model dat het huis draait. Uit totdat je het aanzet; de tekst van je vraag gaat naar het huis.",
 "house_away.dialog": ["Het huis antwoordt nu niet, dus ik kan het niet vragen.", "Ik kan het huis op dit moment niet bereiken."],
 "house_slow.dialog": ["Het huis antwoordde niet op tijd.", "Ik heb het huis gevraagd, maar er kwam geen antwoord."],
 "house_unsure.dialog": ["Ik heb het huis gevraagd, maar het wist het ook niet.", "Dat wist het huis ook niet."],
 "house_has_none.dialog": ["Het huis heeft nu geen assistent om te vragen."],
 "examples": ["Schrijf een kort gedicht over de herfst", "Wat kan ik koken met prei en aardappelen?", "Leg zwarte gaten uit alsof ik tien ben"],
}
L["pt-PT"] = {
 "name": "O assistente da casa",
 "description": "Quando o assistente não sabe, pergunta ao assistente da casa – um modelo maior que a casa executa. Desligado até o ligares; o texto do que perguntaste é enviado para a casa.",
 "house_away.dialog": ["A casa não está a responder agora, por isso não lhe posso perguntar.", "Não consigo chegar à casa neste momento."],
 "house_slow.dialog": ["A casa não respondeu a tempo.", "Perguntei à casa, mas não veio resposta."],
 "house_unsure.dialog": ["Perguntei à casa, mas também não sabia.", "A casa também não sabia isso."],
 "house_has_none.dialog": ["A casa não tem nenhum assistente a quem perguntar neste momento."],
 "examples": ["Escreve um pequeno poema sobre o outono", "O que posso cozinhar com alho-francês e batatas?", "Explica-me os buracos negros como se eu tivesse dez anos"],
}
L["pt-BR"] = {
 "name": "O assistente da casa",
 "description": "Quando o assistente não sabe, ele pergunta ao assistente da casa – um modelo maior que a casa executa. Desligado até você ligar; o texto do que você perguntou é enviado para a casa.",
 "house_away.dialog": ["A casa não está respondendo agora, então não consigo perguntar.", "Não consigo falar com a casa no momento."],
 "house_slow.dialog": ["A casa não respondeu a tempo.", "Perguntei à casa, mas não veio resposta."],
 "house_unsure.dialog": ["Perguntei à casa, mas ela também não sabia.", "A casa também não sabia isso."],
 "house_has_none.dialog": ["A casa não tem nenhum assistente para perguntar agora."],
 "examples": ["Escreva um poema curto sobre o outono", "O que posso cozinhar com alho-poró e batatas?", "Me explique buracos negros como se eu tivesse dez anos"],
}
L["ca-ES"] = {
 "name": "L'assistent de la casa",
 "description": "Quan l'assistent no ho sap, pregunta a l'assistent de la casa: un model més gran que executa la casa. Desactivat fins que l'activis; el text del que has preguntat s'envia a la casa.",
 "house_away.dialog": ["La casa no respon ara mateix, així que no li puc preguntar.", "Ara mateix no puc arribar a la casa."],
 "house_slow.dialog": ["La casa no ha respost a temps.", "He preguntat a la casa, però no ha arribat cap resposta."],
 "house_unsure.dialog": ["He preguntat a la casa, però tampoc no ho sabia.", "La casa tampoc no ho sabia."],
 "house_has_none.dialog": ["Ara mateix la casa no té cap assistent a qui preguntar."],
 "examples": ["Escriu un poema curt sobre la tardor", "Què puc cuinar amb porros i patates?", "Explica'm els forats negres com si tingués deu anys"],
}
L["gl-ES"] = {
 "name": "O asistente da casa",
 "description": "Cando o asistente non o sabe, pregúntalle ao asistente da casa: un modelo máis grande que executa a casa. Desactivado ata que o actives; o texto do que preguntaches envíase á casa.",
 "house_away.dialog": ["A casa non responde agora mesmo, así que non lle podo preguntar.", "Agora mesmo non dou chegado á casa."],
 "house_slow.dialog": ["A casa non respondeu a tempo.", "Pregunteille á casa, pero non chegou resposta ningunha."],
 "house_unsure.dialog": ["Pregunteille á casa, pero tampouco o sabía.", "A casa tampouco o sabía."],
 "house_has_none.dialog": ["Agora mesmo a casa non ten ningún asistente ao que preguntar."],
 "examples": ["Escribe un poema curto sobre o outono", "Que podo cociñar con porros e patacas?", "Explícame os buratos negros coma se tivese dez anos"],
}
L["eu-ES"] = {
 "name": "Etxeko laguntzailea",
 "description": "Laguntzaileak ez dakienean, etxeko laguntzaileari galdetzen dio: etxeak exekutatzen duen eredu handiago bati. Itzalita dago piztu arte; galdetu duzunaren testua etxera bidaltzen da.",
 "house_away.dialog": ["Etxeak ez du orain erantzuten, beraz ezin diot galdetu.", "Une honetan ezin dut etxearekin konektatu."],
 "house_slow.dialog": ["Etxeak ez du garaiz erantzun.", "Etxeari galdetu diot, baina ez da erantzunik iritsi."],
 "house_unsure.dialog": ["Etxeari galdetu diot, baina hark ere ez zekien.", "Etxeak ere ez zekien hori."],
 "house_has_none.dialog": ["Etxeak ez du orain galdetzeko laguntzailerik."],
 "examples": ["Idatzi udazkenari buruzko poema labur bat", "Zer prestatu dezaket porru eta patatekin?", "Azaldu zulo beltzak hamar urte izango banitu bezala"],
}

SKILL_ID = "ovos-skill-house-persona.emkay-voice"
REPO = "https://github.com/emkay-voice/ovos-skill-house-persona"
NOT_FILES = ("name", "description", "examples")


def main():
    root = Path(__file__).resolve().parents[1] / "locale"
    files = [k for k in L["en-US"] if k not in NOT_FILES]
    for lang, table in L.items():
        if set(table) != set(L["en-US"]):
            raise SystemExit(f"{lang}: {sorted(set(table) ^ set(L['en-US']))}")
        folder = root / lang
        folder.mkdir(parents=True, exist_ok=True)
        for name in files:
            (folder / name).write_text("\n".join(table[name]) + "\n", encoding="utf-8")
        (folder / "skill.json").write_text(json.dumps({
            "skill_id": SKILL_ID, "source": REPO,
            "package_name": "ovos-skill-house-persona", "pip_spec": "ovos-skill-house-persona",
            "license": "Apache-2.0", "author": "emkay-voice", "name": table["name"],
            "description": table["description"], "examples": table["examples"],
            "tags": ["persona", "llm", "fallback", "house", "emkay"],
            "icon": "https://raw.githubusercontent.com/emkay-voice/ovos-skill-house-persona/main/icon.png",
        }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(L)} languages")


if __name__ == "__main__":
    main()
