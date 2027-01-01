"""Spacing and surface of evenly dispersed spheres for EP137 (§14.1, 6th ed. vol. 2, pp. 430-433)."""
from math import pi


def spacing(radius_nm, percent):
    """Centre distance in nm when every sphere owns one cube."""
    if radius_nm <= 0 or percent <= 0:
        raise ValueError("Radius and volume fraction must be positive")
    return radius_nm * (4 * pi / (3 * percent / 100)) ** (1 / 3)


def gap(radius_nm, percent):
    """Free distance in nm between neighbouring surfaces."""
    return spacing(radius_nm, percent) - 2 * radius_nm


def area_per_cm3(radius_nm):
    """Surface in m2 of 1 cm3 of solid divided into spheres."""
    return 3 / (radius_nm * 1e-9) * 1e-6


def practice_calc(radius_nm, percent):
    """Gap in nm, gap in particle diameters, surface per cm3 of solid in m2."""
    d = gap(radius_nm, percent)
    return round(d, 1), round(d / (2 * radius_nm), 2), round(area_per_cm3(radius_nm), 1)


def verify():
    assert practice_calc(40, 6.545) == (80.0, 1.0, 75.0)
    assert practice_calc(20, 6.545) == (40.0, 1.0, 150.0)
    assert round(area_per_cm3(10)) == 300


def invalid():
    return gap(0, 5)
