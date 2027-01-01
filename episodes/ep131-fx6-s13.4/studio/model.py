"""Spreading balance and film area for EP131 (§13.4, 6th ed. vol. 2, pp. 352-359)."""


def spread(water_air, oil_air, oil_water):
    """Initial spreading coefficient in mN/m; positive means the oil spreads."""
    if min(water_air, oil_air) <= 0 or oil_water < 0:
        raise ValueError("Tensions must be positive")
    return water_air - oil_air - oil_water


def cover(millilitre, nanometre=2.5):
    """Area in m2 covered by a film of this thickness."""
    return millilitre * 1e-6 / (nanometre * 1e-9)


def practice_calc(water_air, oil_air, oil_water):
    """Spreading coefficient (mN/m) and energy change per extra cm2 (microjoule)."""
    s = spread(water_air, oil_air, oil_water)
    return round(s, 1), round(-s * .1, 2)


def verify():
    assert practice_calc(70, 32, 25) == (13, -1.3)
    assert practice_calc(70, 32, 42) == (-4, .4)
    assert round(cover(5)) == 2000 and round(cover(.05)) == 20


def invalid():
    return spread(0, 32, 25)
