"""The electric double layer as a capacitor for EP099 (§9.5, 6th ed. vol. 2, pp. 77-81)."""
from math import sqrt


def stored(volts, gap_nm, per_cm2=20.):
    """Microcoulombs per square centimetre; 20 uF/cm2 at a 1 nm gap is an estimate."""
    if volts < 0 or gap_nm <= 0:
        raise ValueError("Voltage must not be negative and the gap must be positive")
    return per_cm2 * volts / gap_nm


def spread(times_thinner):
    """How much wider the diffuse layer becomes when the salt is this many times thinner."""
    return sqrt(times_thinner)


def practice_calc(volts, gap_nm):
    """Microcoulombs per square centimetre."""
    return round(stored(volts, gap_nm), 4)


def verify():
    assert practice_calc(.1, 1) == 2 and practice_calc(.1, .5) == 4 and practice_calc(.2, .5) == 8
    assert spread(100) == 10
    assert round(.1e-3 / .1e-9) == 10**6 and 3 < 1500 / 420 < 3000 / 420 < 8


def invalid():
    return stored(.1, 0)
