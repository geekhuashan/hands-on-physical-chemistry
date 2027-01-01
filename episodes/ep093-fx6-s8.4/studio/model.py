"""Counting ions and how crowded the charge is, EP093 (§8.4, 6th ed. vol. 2, pp. 31-36)."""
SALT, CALCIUM, MAGNESIUM = ((1, 1), (1, 1)), ((1, 2), (2, 1)), ((1, 2), (1, 2))
TABLE = {'HCl': {.1: .797, .5: .759, 1.: .811, 2.: 1.009}, 'NaCl': {.1: .779}, 'BaCl2': {.1: .492}}


def particles(salt):
    """Ions released by one formula unit."""
    return sum(count for count, _ in salt)


def neutral(salt):
    (plus, z1), (minus, z2) = salt
    return plus * z1 == minus * z2


def strength(*parts):
    """Ionic strength; each part is (salt, mol/kg)."""
    if any(m < 0 for _, m in parts):
        raise ValueError("Amounts must not be negative")
    return .5 * sum(m * count * z * z for salt, m in parts for count, z in salt)


def mean(plus, minus, salt=CALCIUM):
    """Geometric mean weighted by the number of each ion."""
    (a, _), (b, _) = salt
    return (plus ** a * minus ** b) ** (1 / (a + b))


def practice_calc(salt, calcium):
    return round(strength((SALT, salt), (CALCIUM, calcium)), 4)


def verify():
    assert (particles(SALT), particles(CALCIUM)) == (2, 3)
    assert all(map(neutral, (SALT, CALCIUM, MAGNESIUM)))
    assert [round(strength((s, 1)), 6) for s in (SALT, CALCIUM, MAGNESIUM)] == [1, 3, 4]
    assert practice_calc(.1, 0) == .1 and practice_calc(0, .1) == .3 and practice_calc(.1, .2) == .7
    assert abs(mean(1, 8) - 4) < 1e-9
    assert TABLE['HCl'][2.] > 1 > TABLE['HCl'][.5]


def invalid():
    return strength((SALT, -1))
