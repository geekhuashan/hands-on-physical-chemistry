"""Transition-state estimates for EP120 (§12.2, 6th ed. vol. 2, pp. 255-267)."""
from math import exp

K_B, H, R = 1.380649e-23, 6.62607015e-34, 8.314462618


def attempts(kelvin):
    """Crossings per second of each activated complex, k_B T / h."""
    if kelvin <= 0:
        raise ValueError("Temperature must be above absolute zero")
    return K_B * kelvin / H


def linger(kelvin):
    """Rough time spent at the saddle point, in seconds."""
    return 1 / attempts(kelvin)


def share(kelvin, barrier):
    """Boltzmann factor of a barrier in kJ/mol."""
    if kelvin <= 0 or barrier < 0:
        raise ValueError("Need a positive temperature and a non-negative barrier")
    return exp(-barrier * 1000 / (R * kelvin))


def practice_calc(kelvin, barrier):
    """Crossings per second in units of 1e12, fraction that gets up, reactions per second."""
    return round(attempts(kelvin) / 1e12, 3), float(f"{share(kelvin, barrier):.4g}"), float(f"{attempts(kelvin) * share(kelvin, barrier):.4g}")


def verify():
    assert round(attempts(298.15) / 1e12, 1) == 6.2
    assert linger(298.15) < 1e-12
    assert abs(share(298.15, 5.71) - .1) < .001


def invalid():
    return attempts(0)
