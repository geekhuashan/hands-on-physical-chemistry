"""Curved liquid surfaces for EP129 (§13.2, 6th ed. vol. 2, pp. 340-346)."""
from math import exp


def bubble(radius_cm, gamma_mn=25.0):
    """Extra pressure (Pa) inside a soap bubble; the film has two faces."""
    if radius_cm <= 0:
        raise ValueError("Radius must be positive")
    return 4 * gamma_mn * 1e-3 / (radius_cm * 1e-2)


def climb(radius_mm, gamma_mn=72.0, rho=1000.0):
    """Capillary rise (cm) in a perfectly wetted tube of this inner radius."""
    return 2 * gamma_mn * 1e-3 / (radius_mm * 1e-3 * rho * 9.81) * 100


def kelvin(radius_nm, gamma_mn=72.0, kelvin_t=298.0):
    """Vapour pressure of a small water drop over that of flat water."""
    return exp(2 * gamma_mn * 1e-3 * .018 / (8.314 * kelvin_t * 1000 * radius_nm * 1e-9))


def practice_calc(big_cm, small_cm, gamma_mn):
    """Pressures in the two bubbles and their difference, Pa."""
    a, b = bubble(big_cm, gamma_mn), bubble(small_cm, gamma_mn)
    return round(a, 1), round(b, 1), round(b - a, 1)


def verify():
    assert practice_calc(2, 1, 25) == (5, 10, 5)
    assert practice_calc(2, .5, 25) == (5, 20, 15)
    assert round(climb(1), 1) == 1.5 and round(climb(.1), 1) == 14.7
    assert round(kelvin(10), 2) == 1.11


def invalid():
    return bubble(0)
