"""Thermodynamics read from a voltmeter for EP098 (§9.4, 6th ed. vol. 2, pp. 73-77)."""
from math import log, log10
F, R, T = 96485.332, 8.314462618, 298.15


def work(volts, amp_hours):
    """Most electrical work in kilojoules."""
    if volts < 0 or amp_hours < 0:
        raise ValueError("Voltage and charge must not be negative")
    return volts * amp_hours * 3.6


def nernst(standard, quotient, electrons=2):
    return standard - R * T / (electrons * F) * log(quotient)


def constant(standard, electrons=2):
    """log10 of the equilibrium constant."""
    return electrons * F * standard / (R * T) / log(10)


def heats(volts, slope, electrons=2):
    """Gibbs energy, reversible heat and enthalpy in kJ/mol."""
    gibbs = -electrons * F * volts / 1000
    heat = electrons * F * T * slope / 1000
    return gibbs, heat, gibbs + heat


def practice_calc(volts, amp_hours):
    """Kilojoules."""
    return round(work(volts, amp_hours), 4)


def verify():
    assert practice_calc(1.5, 2.5) == 13.5 and practice_calc(1.5, 12) == 64.8 and practice_calc(3.7, 4) == 53.28
    g, q, h = heats(1.1030, -4.6e-4)
    assert (round(-g), round(-q), round(-h)) == (213, 26, 239)
    assert 37 < constant(1.103) < 38
    assert round(nernst(1.1, 1) - nernst(1.1, 10), 2) == .03
    assert 35 < 13500 / (4.18 * 80) < 45


def invalid():
    return work(-1, 1)
