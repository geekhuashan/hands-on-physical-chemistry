"""Emulsion geometry for EP144 (§14.8, 6th ed. vol. 2, pp. 472-476)."""
from math import pi, sqrt

PACKING = pi / sqrt(18)  # closest packing of equal hard spheres, 0.7405
OIL_DENSITY = 900.0  # kg/m3, example value for a cooking oil
COVER = 1.0  # mg of emulsifier per m2, example value
PARTITION = [(100, "O/W"), (65, "O/W"), (35, "O/W"), (4, "W/O")]  # Table 14.8, octane and water


def area_m2(mass_g, radius_um):
    """Total surface of equal spheres, A = 3V/r."""
    if mass_g <= 0 or radius_um <= 0:
        raise ValueError("Mass and radius must be positive")
    return 3 * (mass_g / 1000 / OIL_DENSITY) / (radius_um * 1e-6)


def merge_ratio(n=2):
    """Area left after n equal drops join at constant volume."""
    if n < 1:
        raise ValueError("Need at least one drop")
    return n ** (-1 / 3)


def conductivity_ratio(oil):
    """Dilute Maxwell model for insulating drops in a conducting outer phase."""
    if not 0 <= oil < 1:
        raise ValueError("Volume fraction must be in [0, 1)")
    return 2 * (1 - oil) / (2 + oil)


def practice_calc(mass_g, radius_um, emulsifier_mg):
    """Area in m2, emulsifier needed in mg, and the most oil in g that can be covered."""
    area = area_m2(mass_g, radius_um)
    return round(area, 1), round(area * COVER, 1), round(mass_g * emulsifier_mg / (area * COVER), 1)


def verify():
    assert practice_calc(100, 5, 100) == (66.7, 66.7, 150.0)
    assert practice_calc(100, 2.5, 100) == (133.3, 133.3, 75.0)
    assert round(merge_ratio(), 3) == .794
    assert merge_ratio(8) == .5
    assert round(PACKING, 4) == .7405
    assert round(conductivity_ratio(.1), 3) == .857


def invalid():
    return area_m2(100, 0)
