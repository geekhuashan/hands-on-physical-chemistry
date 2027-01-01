"""Activation energy for EP116 (§11.8, 6th ed. vol. 2, pp. 213-217)."""
R = 8.314462618
HARD = (35, 45, 52, 58, 62, 66, 70, 82, 88, 92)
EASY = (55, 62, 66, 70, 74, 76, 78, 84, 90, 95)


def measured(constant, m, kelvin):
    """Ea = E0 + mRT (eq. 11.70), in kJ/mol."""
    if kelvin <= 0:
        raise ValueError("Temperature must be above absolute zero")
    return constant + m * R * kelvin / 1000


def exam_gap(scores, line=80):
    """Mean of those who passed, mean of everyone, difference."""
    passed = [s for s in scores if s >= line]
    return sum(passed) / len(passed), sum(scores) / len(scores), sum(passed) / len(passed) - sum(scores) / len(scores)


def thirty_percent(bond_1, bond_2):
    """Two whole molecules swapping partners."""
    return .3 * (bond_1 + bond_2)


def radical_rule(bond):
    """A free atom pulling a partner away, exothermic direction."""
    return .055 * bond


def practice_calc(constant, m, kelvin):
    """Measured value, part that moves with temperature."""
    return round(measured(constant, m, kelvin), 3), round(m * R * kelvin / 1000, 3)


def verify():
    assert practice_calc(103, .5, 300)[0] == 104.247
    assert practice_calc(103, .5, 600)[0] == 105.494
    assert [round(v) for v in exam_gap(HARD)] == [87, 65, 22]
    assert exam_gap(EASY)[2] < exam_gap(HARD)[2]
    assert round(radical_rule(242)) == 13


def invalid():
    return measured(100, .5, 0)
