"""Work of adhesion from the contact angle for EP133 (§13.6, 6th ed. vol. 2, pp. 363-367)."""
from math import cos, radians


def peel(gamma_mn, angle, area_cm2=1.0):
    """Microjoules to part a liquid from a solid, W = gamma (1 + cos theta) A."""
    if not 0 <= angle <= 180 or gamma_mn <= 0:
        raise ValueError("Angle must lie in 0-180 degrees and tension be positive")
    return gamma_mn * (1 + cos(radians(angle))) * area_cm2 * .1


def lift(microjoule, milligram=2.0):
    """Height in m to which this energy raises a small mass."""
    return microjoule * 1e-6 / (milligram * 1e-6 * 9.81)


def practice_calc(gamma_mn, angle, area_cm2):
    """Work in microjoules, share of the full-wetting value, mosquito height in m."""
    w = peel(gamma_mn, angle, area_cm2)
    return round(w, 1), round(w / peel(gamma_mn, 0, area_cm2), 2), round(lift(w), 2)


def verify():
    assert practice_calc(72, 60, 1) == (10.8, .75, .55)
    assert practice_calc(72, 110, 1) == (4.7, .33, .24)
    assert round(peel(72, 90), 1) == 7.2


def invalid():
    return peel(72, 200)
