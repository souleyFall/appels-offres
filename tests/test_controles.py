from datetime import date

from appels_offres.controles import lots_a_verifier
from appels_offres.modeles import Annonce, Lot


def test_signale_les_dates_suspectes() -> None:
    annonce = Annonce(
        acheteur="Mairie",
        objet="Travaux",
        lots=[
            Lot(titre="Lot 1", date_limite=date(2926, 12, 29), montant=None),
            Lot(titre="Lot 2", date_limite=date(2027, 1, 4), montant=None),
            Lot(titre="Lot 3", date_limite=None, montant=None),
        ],
    )

    assert lots_a_verifier(annonce, date(2026, 12, 29)) == ["Lot 1"]
