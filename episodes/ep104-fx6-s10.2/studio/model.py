"""Overpotential bookkeeping for EP104 (§10.2, 6th ed. vol. 2, pp. 128-139)."""
from math import exp, log10
FRT = 96485.332 / 8.314462618 / 298.15


def push(times, per_decade=.116):
    """Extra volts for a current this many times larger (Tafel)."""
    if times < 1 or per_decade < 0:
        raise ValueError("The current must not shrink and the slope must be non-negative")
    return per_decade * log10(times)


def net(shift, alpha=.5, z=2):
    """Net deposition over the exchange rate; shift is E - E_eq in volts."""
    return exp(-alpha * z * FRT * shift) - exp((1 - alpha) * z * FRT * shift)


def practice_calc(times, per_decade):
    """Volts."""
    return round(push(times, per_decade), 4)


def verify():
    assert net(0) == 0 and net(-.05) > 0 > net(.05)
    assert practice_calc(10, .116) == .116 and practice_calc(100, .116) == .232
    assert abs(practice_calc(50, .116) - .197) < .001
    assert round(1.67 - 1.23, 2) == .44


def invalid():
    return push(.5)
