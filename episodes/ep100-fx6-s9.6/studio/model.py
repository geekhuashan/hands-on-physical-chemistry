"""Electrode potentials and a shared zero for EP100 (§9.6, 6th ed. vol. 2, pp. 81-88)."""
from math import log
F, R, T = 96485.332, 8.314462618, 298.15
TABLE = {'锌': -.7618, '铁': -.447, '氢': 0., '铜': .342, '银': .7996, '金': 1.498}
CALOMEL = .2412


def cell(upper, lower):
    """Volts of a cell from two electrode potentials on the same zero."""
    if max(abs(upper), abs(lower)) > 5:
        raise ValueError("Electrode potentials in water stay within five volts")
    return upper - lower


def against(potential, zero):
    """The same electrode read from another zero."""
    return potential - zero


def diluted(potential, times, electrons):
    """Metal electrode after its ion is made this many times thinner."""
    return potential - R * T / (electrons * F) * log(times)


def practice_calc(upper, lower):
    """Volts."""
    return round(cell(upper, lower), 4)


def verify():
    assert round(practice_calc(.342, -.7618), 2) == 1.10
    assert practice_calc(.7996, .342) == .4576
    assert round(against(TABLE['锌'], CALOMEL), 1) == -1.0
    assert round(TABLE['铜'] - diluted(TABLE['铜'], 10, 2), 2) == .03
    assert round(cell(.536, .771), 3) == -.235


def invalid():
    return cell(9, 0)
