from datetime import date

from appels_offres.dates import jours_restants


def test_date_future() -> None:
    assert jours_restants(date(2027, 1, 20), date(2027, 1, 10)) == 10


def test_today() -> None:
    assert jours_restants(date(2027, 1, 20), date(2027, 1, 20)) == 0


def test_delay_passed() -> None:
    assert jours_restants(date(2027, 1, 20), date(2027, 1, 23)) == -3
