"""Brownian motion and sedimentation for EP139 (§14.3, 6th ed. vol. 2, pp. 441-450)."""
from math import log, pi, sqrt

KT = 1.380649e-23 * 298.15
G = 9.81


def diffusion(radius_nm, viscosity_mpas=.89):
    """Eq. 14.8, m2/s."""
    if radius_nm <= 0 or viscosity_mpas <= 0:
        raise ValueError("Radius and viscosity must be positive")
    return KT / (6 * pi * viscosity_mpas * 1e-3 * radius_nm * 1e-9)


def rms_um(radius_nm, seconds, viscosity_mpas=.89):
    """Root-mean-square displacement along one axis (eq. 14.7)."""
    return 1e6 * sqrt(2 * diffusion(radius_nm, viscosity_mpas) * seconds)


def half_height(diameter_nm, density, medium=997.0):
    """Height over which the number density halves, in metres (eq. 14.10)."""
    volume = pi * (diameter_nm * 1e-9) ** 3 / 6
    return KT * log(2) / (volume * (density - medium) * G)


def osmotic_pa(mass_fraction, radius_nm, density, kelvin):
    """Text example 14.1: one kilogram of sol in 1 dm3."""
    grain = 4 / 3 * pi * (radius_nm * 1e-9) ** 3 * density
    return mass_fraction / grain * 1.380649e-23 * kelvin / 1e-3


def practice_calc(radius_nm, seconds, viscosity_mpas):
    """Displacement in um, D in 1e-12 m2/s, and the time in s needed to reach 10 um."""
    d = diffusion(radius_nm, viscosity_mpas)
    return round(rms_um(radius_nm, seconds, viscosity_mpas), 1), round(d * 1e12, 2), round(1e-10 / (2 * d))


def verify():
    assert practice_calc(250, 10, .89) == (4.4, .98, 51)
    assert practice_calc(250, 1000, .89) == (44.3, .98, 51)
    assert round(osmotic_pa(7.46e-3, 10, 2800, 273), 1) == 2.4
    assert .04 < half_height(8.35, 19300) < .06
    assert 4e-5 < half_height(83.5, 19300) < 6e-5


def invalid():
    return rms_um(0, 10)
