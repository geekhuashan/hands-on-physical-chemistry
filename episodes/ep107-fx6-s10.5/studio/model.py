"""Which electrode runs out first for EP107 (§10.5, 6th ed. vol. 2, pp. 150-157)."""
AH_PER_MOL = 96485.332 / 3600
ZINC, MANGANESE_DIOXIDE = 65.38, 86.94


def electrons(zinc, dioxide):
    """Moles of electrons the zinc can give and the dioxide can take."""
    if min(zinc, dioxide) < 0:
        raise ValueError("Masses must be non-negative")
    return 2 * zinc / ZINC, dioxide / MANGANESE_DIOXIDE


def hours(zinc, dioxide):
    """Theoretical capacity in ampere hours."""
    return AH_PER_MOL * min(electrons(zinc, dioxide))


def practice_calc(zinc, dioxide):
    """Ampere hours."""
    return round(hours(zinc, dioxide), 3)


def verify():
    give, take = electrons(3, 8)
    assert abs(give / take - 1) < .01
    assert practice_calc(3, 8) == 2.46
    assert practice_calc(6, 8) == 2.466
    assert practice_calc(3, 4) == 1.233


def invalid():
    return hours(-1, 1)
