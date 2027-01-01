"""Counting electrons against what they make, EP090 (§8.1, 6th ed. vol. 2, pp. 3-8)."""
FARADAY = 96500
GOLD, NEED = 197.0, {'Ag': 1, 'Cu': 2, 'Au': 3}


def gold(milliamps, hours, efficiency=1.):
    """Grams of gold plated, three electrons each."""
    if milliamps < 0 or hours < 0 or not 0 < efficiency <= 1:
        raise ValueError("Current, time or efficiency outside the range")
    return milliamps / 1000 * hours * 3600 * efficiency / (3 * FARADAY) * GOLD


def atoms(electrons, metal):
    return electrons // NEED[metal]


def nickel_hours(area=200., thick=.005, density=8.90, amps=2., efficiency=.96):
    """Example 8.2, both sides of a 10 cm square."""
    return area * thick * density / 58.69 * 2 * FARADAY / efficiency / amps / 3600


def extra(charge=1.5, discharge=1.2):
    """Share of extra energy when the same charge is pushed back."""
    return charge / discharge - 1


def practice_calc(milliamps, hours):
    return round(gold(milliamps, hours), 4)


def verify():
    assert abs(practice_calc(25, 19.6) - 1.2) < .002
    assert practice_calc(50, 9.8) == practice_calc(25, 19.6)
    assert [atoms(6, m) for m in ('Ag', 'Cu', 'Au')] == [6, 3, 2]
    assert 19.5 < 7.06e4 / 3600 < 19.7 and round(nickel_hours(), 1) == 4.2
    assert abs(extra() - .25) < 1e-9 and 2000 * 3.6 == 7200


def invalid():
    return gold(-1, 1)
