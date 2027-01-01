"""Reading ions with a voltage for EP101 (§9.7, 6th ed. vol. 2, pp. 89-107)."""
from math import log, sqrt
F, R, T = 96485.332, 8.314462618, 298.15
STEP = R * T * log(10) / F


def reading(buffer, volts):
    """pH of the unknown when the voltage moved this far toward acid from the buffer."""
    if not 0 <= buffer <= 14 or volts < 0:
        raise ValueError("The buffer must lie in 0-14 and the shift must not be negative")
    return buffer - volts / STEP


def gamma(volts, molality, standard=.2223):
    """Mean activity coefficient of HCl from the H2 | HCl | AgCl | Ag cell."""
    return 10 ** ((standard - volts) / (2 * STEP)) / molality


def practice_calc(buffer, volts):
    """pH."""
    return round(reading(buffer, volts), 2)


def verify():
    assert round(STEP, 4) == .0592
    assert practice_calc(7, .2366) == 3 and practice_calc(7, .0592) == 6 and practice_calc(4, .1183) == 2
    assert round(gamma(.352, .1), 1) == .8
    assert 1.8 < sqrt(1.72e-10) * 143.3 * 1e3 < 2
    assert .09 < STEP * log(35) / log(10) < .1


def invalid():
    return reading(15, 0)
