from datetime import date

from appels_offres.dates import date_plausible
from appels_offres.modeles import Annonce


def lots_a_verifier(annonce: Annonce, date_publication: date) -> list[str]:
    titres: list[str] = []
    for lot in annonce.lots:
        if lot.date_limite and not date_plausible(lot.date_limite, date_publication):
            titres.append(lot.titre)
    return titres
