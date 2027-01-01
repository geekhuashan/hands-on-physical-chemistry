"""Potential jump across a thin dipole layer for EP102 (§9.8, 6th ed. vol. 2, pp. 107-112)."""
EPS0 = 8.8541878e-12


def jump(charge, gap_nm):
    """Volts gained on crossing two flat sheets of +/- charge (C per square metre)."""
    if charge < 0 or gap_nm < 0:
        raise ValueError("Charge density and gap must not be negative")
    return charge * gap_nm * 1e-9 / EPS0


def reading(rod, probe):
    """What the meter shows: two metal-water steps subtracted."""
    return probe - rod


def practice_calc(charge, gap_nm):
    """Volts."""
    return round(jump(charge, gap_nm), 4)


def verify():
    assert round(jump(.01, .1), 3) == .113
    assert round(practice_calc(.01, .2), 2) == .23 and round(practice_calc(.05, .1), 2) == .56
    assert reading(-.76, -.76) == 0 and round(reading(-.76, .34), 2) == 1.10


def invalid():
    return jump(-1, 1)
