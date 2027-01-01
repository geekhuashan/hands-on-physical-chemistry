"""Who takes the electron first, for EP105 (§10.3, 6th ed. vol. 2, pp. 139-144)."""
from math import log
NERNST = 8.314462618 * 298.15 / 96485.332
SCORE = {"silver": .7996, "copper": .3419, "zinc": -.7618}


def hydrogen(ph, overpotential=0.):
    """Potential at which hydrogen starts to leave."""
    return -NERNST * log(10) * ph - overpotential


def order(ph, overpotential):
    """Deposition order, most willing first."""
    table = dict(SCORE, hydrogen=hydrogen(ph, overpotential))
    return sorted(table, key=table.get, reverse=True)


def drop(charge, times):
    """Volts lost when an ion becomes this many times scarcer."""
    if charge < 1 or times < 1:
        raise ValueError("Charge and dilution must be at least one")
    return NERNST / charge * log(times)


def practice_calc(charge, times):
    """Volts."""
    return round(drop(charge, times), 4)


def verify():
    assert abs(hydrogen(7) + .414) < .001 and -1.12 < hydrogen(7, .7) < -1.10
    assert order(7, 0) == ["silver", "copper", "hydrogen", "zinc"]
    assert order(7, .7) == ["silver", "copper", "zinc", "hydrogen"]
    assert abs(drop(2, 10) - .03) < .001 and abs(practice_calc(2, 1e7) - .207) < .001
    assert abs(practice_calc(1, 1e7) - .414) < .001 and abs(practice_calc(3, 1e7) - .138) < .001


def invalid():
    return drop(0, 10)
