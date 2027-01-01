"""Light scattering for EP140 (§14.4, 6th ed. vol. 2, pp. 450-454)."""
from math import exp, pi


def single(radius_ratio):
    """Light scattered by one small sphere, relative: volume squared (eq. 14.14)."""
    if radius_ratio <= 0:
        raise ValueError("Radius must be positive")
    return radius_ratio ** 6


def total(radius_ratio):
    """Same mass of material in spheres of another size (eq. 14.16a)."""
    return single(radius_ratio) / radius_ratio ** 3


def colour_ratio(short_nm, long_nm):
    """Scattering at the short wavelength over that at the long one."""
    return (long_nm / short_nm) ** 4


def transmitted(turbidity, length):
    """Eq. 14.17."""
    return exp(-turbidity * length)


def radius_nm(c_mg_l, per_ml_1e10, density):
    """Eq. 14.18. Concentration in mg/L, count in 1e10 per mL, density in g/cm3."""
    if min(c_mg_l, per_ml_1e10, density) <= 0:
        raise ValueError("Inputs must be positive")
    grams = c_mg_l * 1e-6 / (per_ml_1e10 * 1e10)
    return (3 * grams / density / (4 * pi)) ** (1 / 3) * 1e7


def milk_grains(drop_ml=.05, casein_g_l=27, ml_per_g=4, radius=50):
    """Casein micelles in a drop of milk, order of magnitude."""
    volume_cm3 = drop_ml * casein_g_l / 1000 * ml_per_g
    return volume_cm3 / (4 / 3 * pi * (radius * 1e-7) ** 3)


def practice_calc(c_mg_l, per_ml_1e10, density):
    """Radius in nm, mass of one particle in 1e-16 g, and scattering relative to 10 nm spheres."""
    r = radius_nm(c_mg_l, per_ml_1e10, density)
    return round(r, 1), round(c_mg_l * 1e-6 / (per_ml_1e10 * 1e10) * 1e16, 2), round(total(r / 10), 2)


def verify():
    assert practice_calc(50, 10, 19.3) == (18.4, 5.0, 6.18)
    assert practice_calc(50, 80, 19.3) == (9.2, .62, .77)
    assert single(2) == 64 and total(2) == 8
    assert abs(total(100) - 1e6) < 1
    assert round(colour_ratio(450, 650), 1) == 4.4
    assert 1e12 < milk_grains() < 1e14


def invalid():
    return radius_nm(50, 0, 19.3)
