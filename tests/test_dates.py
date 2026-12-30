from datetime import date

from appels_offres.dates import date_plausible, jours_restants


def test_date_future() -> None:
    assert jours_restants(date(2027, 1, 20), date(2027, 1, 10)) == 10


def test_today() -> None:
    assert jours_restants(date(2027, 1, 20), date(2027, 1, 20)) == 0


def test_delay_passed() -> None:
    assert jours_restants(date(2027, 1, 20), date(2027, 1, 23)) == -3


def test_date_plausible() -> None:
    assert date_plausible(date(2027, 1, 4), date(2026, 12, 29)) is True


def test_annee_mal_recopiee() -> None:
    assert date_plausible(date(2926, 12, 29), date(2026, 12, 29)) is False


def test_date_avant_publication() -> None:
    assert date_plausible(date(2026, 12, 20), date(2026, 12, 29)) is False
