"""Ions and their clouds, EP094 (§8.5, 6th ed. vol. 2, pp. 37-44)."""
from math import pi, sqrt
E, EPS0, KB, NA = 1.602176634e-19, 8.8541878128e-12, 1.380649e-23, 6.02214076e23
WATER, T, A = 78.4, 298.15, .509


def grip(permittivity=WATER):
    """Distance in nm at which attraction of two unit charges equals kT."""
    return E * E / (4 * pi * EPS0 * permittivity * KB * T) * 1e9


def cloud(strength):
    """Thickness of the ionic atmosphere in nm; strength in mol/L."""
    if strength <= 0:
        raise ValueError("Ionic strength must be positive")
    return 1e9 * sqrt(EPS0 * WATER * KB * T / (2 * NA * E * E * 1000 * strength))


def discount(strength, charges=1):
    """Mean activity coefficient, eq. 8.48."""
    if strength < 0 or charges < 1:
        raise ValueError("Ionic strength or charge product outside the range")
    return 10 ** (-A * charges * sqrt(strength) / (1 + sqrt(strength)))


def practice_calc(strength, charges):
    return round(discount(strength, charges), 4)


def verify():
    assert [practice_calc(*x) for x in ((.1, 1), (.001, 1), (.01, 4))] == [.7546, .9647, .653]
    assert .7 < grip() < .72 and round(grip(1) / grip()) == 78
    assert .9 < cloud(.1) < 1.0 and 9 < cloud(.001) < 10
    assert abs(cloud(.4) - cloud(.1) / 2) < 1e-9
    assert discount(0) == 1


def invalid():
    return cloud(0)
