"""Oxygen-driven rusting for EP106 (§10.4, 6th ed. vol. 2, pp. 144-150)."""
O2, FE, DENSITY = 31.998, 55.845, 7.87
POTENTIAL = {"zinc": -.7618, "iron": -.447, "tin": -.1375, "copper": .3419}


def iron_lost(oxygen_mg):
    """Milligrams of iron leaving as Fe(II): 2 Fe per O2."""
    if oxygen_mg < 0:
        raise ValueError("Oxygen must be non-negative")
    return oxygen_mg / O2 * 2 * FE


def depth(oxygen_mg, area):
    """Pit depth in micrometres when the loss is spread over an area in cm2."""
    if area <= 0:
        raise ValueError("Area must be positive")
    return iron_lost(oxygen_mg) / 1000 / DENSITY / area * 1e4


def victim(a, b):
    """The more negative of two touching metals corrodes."""
    return min((a, b), key=POTENTIAL.get)


def film(nm, hair_um=70):
    """Film thickness as a share of a hair."""
    return nm / 1000 / hair_um


def practice_calc(oxygen_mg, area):
    """Micrometres."""
    return round(depth(oxygen_mg, area), 3)


def verify():
    assert 2 * 2 == 4 and 3.48 < iron_lost(1) < 3.50
    assert 4.4 < practice_calc(1, 1) < 4.5 and 44 < practice_calc(1, .1) < 45
    assert 8.8 < practice_calc(1, .5) < 8.9
    assert .1e-5 < film(.1) < film(1) < 1.5e-5


def invalid():
    return depth(1, 0)
