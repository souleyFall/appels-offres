from ollama import chat  # pyright: ignore[reportUnknownVariableType]

from appels_offres.modeles import Annonce

CONSIGNE = """Tu extrais les informations d'un appel d'offres.
Utilise uniquement le texte fourni.
Si une information est absente, réponds null. N'invente rien.
Pour la nature du montant :
- "maximum" : si le montant est indiqué comme étant le maximum, ce n'est pas une estimation, la nature est maximum, idem pour les termes "plafond" ou "sans dépasser"
- "estimation" : une tranche est mentionnée dans l'annonce ou le mot estimation ou tout autre variante du mot
- "fixe" : prix mentionné dans l'annonce comme définitif, ou variante du mot"""

TEXTE = """Acheteur : Communauté de Communes du Piémont Cévenol
Objet : transport des déchets verts et des ordures ménagères
Lot 1. Date limite : 29/12/2026.
Sans minimum et avec un maximum annuel de 100 000 euros HT.
Lot 2. Date limite : 04/01/2027.
Sans minimum et avec un maximum annuel de 15 000 euros HT."""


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
    print(extraire(TEXTE).model_dump_json(indent=2))
