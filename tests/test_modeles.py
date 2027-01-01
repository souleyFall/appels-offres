from datetime import date

import pytest
from pydantic import ValidationError

from appels_offres.modeles import Annonce, Lot, Montant


def test_annonce_piemont() -> None:
    annonce = Annonce(
        acheteur="Communauté de Communes du Piémont Cévenol",
        objet="Transport des déchets verts et des ordures ménagères",
        lots=[
            Lot(
                titre="Lot 1",
                date_limite=date(2026, 12, 29),
                montant=Montant(valeur=100_000, nature="maximum", periode="an"),
            ),
            Lot(
                titre="Lot 2",
                date_limite=date(2027, 1, 4),
                montant=Montant(valeur=15_000, nature="maximum", periode="an"),
            ),
        ],
    )

    assert len(annonce.lots) == 2
    assert annonce.lots[1].date_limite == date(2027, 1, 4)


def test_periode_inconnue_refusee() -> None:
    with pytest.raises(ValidationError):
        Montant.model_validate(
            {"valeur": 100_000, "nature": "maximum", "periode": "semaine"}
        )
