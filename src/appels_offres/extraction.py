from datetime import date

from ollama import chat  # pyright: ignore[reportUnknownVariableType]

from appels_offres.boamp import recuperer, texte_utile
from appels_offres.controles import lots_a_verifier
from appels_offres.modeles import Annonce

CONSIGNE = """Tu extrais les informations d'un appel d'offres.
Utilise uniquement le texte fourni.
Si une information est absente, réponds null. N'invente rien.
Pour la nature du montant :
- "maximum" : si le montant est indiqué comme étant le maximum, ce n'est pas une estimation, la nature est maximum, idem pour les termes "plafond" ou "sans dépasser"
- "estimation" : une tranche est mentionnée dans l'annonce ou le mot estimation ou tout autre variante du mot
- "fixe" : prix mentionné dans l'annonce comme définitif, ou variante du mot"""


def extraire(texte: str) -> Annonce:
    reponse = chat(
        model="qwen2:7b",
        messages=[
            {"role": "system", "content": CONSIGNE},
            {"role": "user", "content": texte},
        ],
        format=Annonce.model_json_schema(),
        options={"temperature": 0},
    )
    return Annonce.model_validate_json(reponse.message.content or "")


if __name__ == "__main__":
    annonce = recuperer("26-125087")
    resultat = extraire(texte_utile(annonce))
    print(resultat.model_dump_json(indent=2))

    publication = date.fromisoformat(annonce["dateparution"])
    print("À vérifier :", lots_a_verifier(resultat, publication))
