"""Diffuse double layer for EP142 (§14.6, 6th ed. vol. 2, pp. 459-463)."""
from math import exp, sqrt

E0, EPS = 8.8541878e-12, 78.5
KT = 1.380649e-23 * 298.15
CHARGE, NA = 1.602176634e-19, 6.02214076e23
WATER = 0.89e-3  # Pa s, 25 C
SURFACE, SLIP = 50.0, 1.0  # mV and nm, example values


def debye_nm(c_mmol):
    """Thickness of the ion cloud for a 1:1 salt at 25 C."""
    if c_mmol <= 0:
        raise ValueError("Concentration must be positive")
    return 1e9 * sqrt(E0 * EPS * KT / (2 * NA * c_mmol * CHARGE ** 2))  # mmol/L = mol/m3


def left(x_nm, c_mmol):
    """Share of the surface potential left at x (linear Debye-Hueckel form)."""
    if x_nm < 0:
        raise ValueError("Distance cannot be negative")
    return exp(-x_nm / debye_nm(c_mmol))


def travel_mm(zeta_mv, field=100.0, hours=1.0):
    """Helmholtz-Smoluchowski distance; field in V/m."""
    return 1000 * E0 * EPS * zeta_mv / 1000 * field / WATER * 3600 * hours


def practice_calc(c_mmol, slip_nm, surface_mv):
    """Cloud thickness in nm, potential left at the slip plane in mV, share left in percent."""
    f = left(slip_nm, c_mmol)
    return round(debye_nm(c_mmol), 2), round(surface_mv * f, 1), round(100 * f)


def verify():
    assert practice_calc(1, 1, 50) == (9.62, 45.1, 90)
    assert practice_calc(100, 1, 50) == (.96, 17.7, 35)
    assert abs(debye_nm(1) / debye_nm(100) - 10) < 1e-9
    assert round(travel_mm(SURFACE * left(SLIP, 1)), 1) == 12.7
    assert round(travel_mm(SURFACE * left(SLIP, 100)), 1) == 5.0


def invalid():
    return debye_nm(0)
