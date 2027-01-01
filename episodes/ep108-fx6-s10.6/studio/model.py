"""Charge bookkeeping for EP108 (*§10.6, 6th ed. vol. 2, pp. 157-160)."""
F = 96485.332
ANILINE = 93.129


def grams(amps, hours, efficiency, electrons, molar=ANILINE):
    """Product mass made by a steady current."""
    if min(amps, hours, efficiency) < 0 or efficiency > 1 or electrons <= 0:
        raise ValueError("Unphysical current, time, efficiency or electron count")
    return amps * hours * 3600 * efficiency / (electrons * F) * molar


def balance(left, right):
    """True when two lists of (count, atoms, charge) agree atom by atom and in charge."""
    def total(side):
        out = {"charge": 0}
        for n, atoms, z in side:
            out["charge"] += n * z
            for k, v in atoms.items():
                out[k] = out.get(k, 0) + n * v
        return out
    return total(left) == total(right)


NITRO = {"C": 6, "H": 5, "N": 1, "O": 2}
AMINE = {"C": 6, "H": 7, "N": 1}
WATER = {"H": 2, "O": 1}


def practice_calc(amps, hours, efficiency, electrons):
    """Grams of aniline."""
    return round(grams(amps, hours, efficiency, electrons), 3)


def verify():
    assert balance([(1, NITRO, 0), (6, {"H": 1}, 1), (6, {}, -1)], [(1, AMINE, 0), (2, WATER, 0)])
    assert practice_calc(2, 3, 1, 6) == 3.475
    assert practice_calc(2, 3, .9, 6) == 3.127
    assert practice_calc(2, 3, .6, 6) == 2.085


def invalid():
    return grams(1, 1, 1.2, 6)
