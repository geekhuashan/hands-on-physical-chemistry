"""Colloid stability for EP143 (§14.7, 6th ed. vol. 2, pp. 463-472)."""
from math import exp, pi

KT = 1.380649e-23 * 298.15
WATER = 0.89e-3  # Pa s, 25 C
B = 20 * exp(.5)  # repulsion prefactor in kT, example value
PULL = 50.0  # A a / 12 in kT nm, for A = 6 kT and a = 100 nm
PLAIN, SALTED = .10, .19  # inverse Debye length, 1/nm
TABLE_14_3 = [("NaCl", 1, 51.0), ("MgCl2", 2, .72), ("AlCl3", 3, .093)]  # As2S3 sol, mmol/L
# Table 14.6: mg Fe(OH)3 added, turbidity left (0 clear, 1 untouched), net charge
TABLE_14_6 = [(.8, 1.0, "-"), (3.2, .8, "-"), (4.8, .5, "-"), (6.1, 0.0, "0"),
              (8.0, .4, "+"), (12.8, .8, "+"), (20.8, 1.0, "+")]


def energy(h, kappa=PLAIN):
    """Interaction energy in kT at surface gap h in nm (text eqs 14.19 and 14.21)."""
    if h <= 0 or kappa <= 0:
        raise ValueError("Gap and kappa must be positive")
    return B * exp(-kappa * h) - PULL / h


def barrier(kappa=PLAIN):
    """Gap and height of the barrier, by a fine scan below 20 nm."""
    return max(((energy(k / 500, kappa), k / 500) for k in range(500, 10001)))[::-1]


def tries(height):
    """Order-of-magnitude number of encounters per sticking event."""
    return exp(max(0, height))


def half_time(fraction, radius_nm):
    """Smoluchowski half time in s if every contact sticks."""
    n = fraction / (4 / 3 * pi * (radius_nm * 1e-9) ** 3)
    return 3 * WATER / (4 * KT * n)


def coagulation_value(monovalent, valence):
    """Schulze-Hardy estimate, same unit as the monovalent value."""
    if monovalent <= 0 or valence <= 0:
        raise ValueError("Inputs must be positive")
    return monovalent / valence ** 6


def practice_calc(monovalent, valence, volume_ml):
    """Estimated value in mmol/L, amount in mmol, and the saving factor."""
    c = coagulation_value(monovalent, valence)
    return round(c, 3), round(c * volume_ml / 1000, 4), round(valence ** 6)


def verify():
    assert practice_calc(51, 2, 100) == (.797, .0797, 64)
    assert practice_calc(51, 3, 100) == (.07, .007, 729)
    gap, high = barrier()
    assert abs(gap - 5) < .01 and abs(high - 10) < .001
    assert round(barrier(SALTED)[1], 1) == 2.9
    assert 22000 < tries(high) < 22100 and round(tries(barrier(SALTED)[1])) == 19
    assert .06 < half_time(.01, 100) < .08


def invalid():
    return coagulation_value(51, 0)
