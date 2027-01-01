"""Simple collision theory for EP119 (§12.1, 6th ed. vol. 2, pp. 245-255)."""
from math import exp, pi, sqrt

R, L, K_B = 8.314462618, 6.02214076e23, 1.380649e-23


def share(kelvin, threshold):
    """Fraction of collisions that are hard enough; threshold in kJ/mol."""
    if kelvin <= 0 or threshold < 0:
        raise ValueError("Need a positive temperature and a non-negative threshold")
    return exp(-threshold * 1000 / (R * kelvin))


def rate_constant(kelvin, threshold, diameter, molar_mass):
    """Eq. 12.28 for like molecules, in dm3/(mol s); diameter in m, mass in kg/mol."""
    return 2 * pi * diameter ** 2 * L * sqrt(R * kelvin / (pi * molar_mass)) * share(kelvin, threshold) * 1000


def hits_per_second(kelvin, pressure, diameter, molar_mass):
    """Collisions of one molecule per second in a pure gas."""
    return sqrt(2) * pi * diameter ** 2 * sqrt(8 * R * kelvin / (pi * molar_mass)) * pressure / (K_B * kelvin)


def practice_calc(kelvin, threshold):
    """E/RT, fraction hard enough, collisions needed for one success."""
    f = share(kelvin, threshold)
    return round(threshold * 1000 / (R * kelvin), 3), float(f"{f:.4g}"), float(f"{1 / f:.4g}")


def verify():
    assert .9e9 < 1 / share(600, 103) < 1.1e9
    assert abs(rate_constant(600, 103, 2.83e-10, 65.5e-3) - 50.9) < .5
    assert 5e9 < hits_per_second(298, 101325, 3.7e-10, 29e-3) < 9e9
    assert 1.9 < share(620, 103) / share(600, 103) < 2


def invalid():
    return share(0, 100)
