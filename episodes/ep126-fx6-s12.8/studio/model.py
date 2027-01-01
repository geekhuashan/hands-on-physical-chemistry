"""Gain or loss of a light beam for EP126 (§12.8, 6th ed. vol. 2, pp. 300-304)."""
from math import exp


def beam(photons, high, total=10, chance=.1):
    """Photons leaving after one short pass; each molecule adds or removes with equal chance."""
    if photons < 0 or not 0 <= high <= total:
        raise ValueError("Need photons >= 0 and 0 <= high <= total")
    return photons * (1 + chance * (high - (total - high)))


def share(gap_over_kt):
    """Share of molecules on the upper of two levels in thermal equilibrium."""
    return 1 / (1 + exp(gap_over_kt))


def upstairs(moles, gap_ev=1.25, kt_ev=.025):
    """Number of molecules on the upper level (book values by default)."""
    return moles * 6.022e23 * share(gap_ev / kt_ev)


def practice_calc(photons, high):
    """Photons added, photons eaten, photons leaving."""
    return round(photons * .1 * high, 1), round(photons * .1 * (10 - high), 1), round(beam(photons, high), 1)


def verify():
    assert practice_calc(10, 6) == (6, 4, 12)
    assert practice_calc(10, 4) == (4, 6, 8)
    assert practice_calc(20, 6)[2] == 24
    assert 1000 < upstairs(10) < 1300


def invalid():
    return beam(10, 11)
