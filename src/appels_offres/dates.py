from datetime import date


def jours_restants(date_limite: date, aujourdhui: date) -> int:
    return (date_limite - aujourdhui).days  # à toi
