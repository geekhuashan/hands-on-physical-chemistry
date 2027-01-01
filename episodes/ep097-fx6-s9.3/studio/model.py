"""Cell notation and the sign of the voltage for EP097 (§9.3, 6th ed. vol. 2, pp. 71-73)."""
F = 96485.332
COPPER, ZINC, SILVER, CHLORIDE = .34, -.76, .7996, .2223


def cell(right, left):
    """Voltage of a cell as written: right electrode minus left electrode."""
    for value in (right, left):
        if not -4 <= value <= 4:
            raise ValueError("Electrode potential outside the plausible range")
    return right - left


def runs_as_written(right, left):
    return cell(right, left) > 0


def gibbs(volts, electrons):
    """kJ/mol for the reaction as written."""
    return -electrons * F * volts / 1000


def reading(red, black):
    """What a voltmeter shows."""
    return red - black


def practice_calc(right, left):
    return round(cell(right, left), 4)


def verify():
    assert practice_calc(.34, -.76) == 1.1 and practice_calc(-.76, .34) == -1.1 and practice_calc(.8, .34) == .46
    assert round(cell(SILVER, CHLORIDE), 2) == .58
    assert round(cell(CHLORIDE, 0), 4) == .2223 and round(cell(0, CHLORIDE), 4) == -.2223
    assert runs_as_written(COPPER, ZINC) and not runs_as_written(ZINC, COPPER)
    assert gibbs(1.1, 2) < 0 < gibbs(-1.1, 2)
    assert reading(1.5, 0) == -reading(0, 1.5)


def invalid():
    return cell(9, 0)
