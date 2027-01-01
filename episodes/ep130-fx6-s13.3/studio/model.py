"""Surface excess from the Gibbs equation for EP130 (§13.3, 6th ed. vol. 2, pp. 347-352)."""
from math import log

R, NA = 8.314, 6.022e23


def excess(drop_mn, kelvin=298.0, nu=1):
    """Surface excess (mol/m2) when doubling the activity lowers the tension by drop_mn."""
    if kelvin <= 0 or nu <= 0:
        raise ValueError("Temperature and nu must be positive")
    return drop_mn * 1e-3 / (nu * R * kelvin * log(2))


def crowding(gamma, bulk_mmol_l, layer_nm=2.0):
    """How many times denser the surface layer is than the bulk."""
    return gamma / (layer_nm * 1e-9) / bulk_mmol_l


def practice_calc(drop_mn, kelvin, nu):
    """Micromoles per m2 and nm2 per molecule."""
    g = excess(drop_mn, kelvin, nu)
    return round(g * 1e6, 2), round(1e18 / (g * NA), 2) if g else 0


def verify():
    assert practice_calc(4, 298, 1) == (2.33, .71)
    assert practice_calc(2, 298, 1) == (1.16, 1.43)
    assert 1.39e18 < excess(4) * NA < 1.41e18
    assert 1.1e5 < crowding(excess(4), .01) < 1.2e5


def invalid():
    return excess(4, 0)
