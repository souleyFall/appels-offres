from datetime import date


def jours_restants(date_limite: date, aujourdhui: date) -> int:
    return (date_limite - aujourdhui).days


def date_plausible(date_limite: date, date_publication: date) -> bool:
    return 0 <= jours_restants(date_limite, date_publication) <= 730
