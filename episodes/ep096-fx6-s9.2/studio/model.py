"""Measuring a cell without drawing current, EP096 (§9.2, 6th ed. vol. 2, pp. 68-71)."""
EMF, WESTON = 1.4, 1.01832


def terminal(emf, outside, inside):
    """Voltage left for the outside part of the loop."""
    if outside <= 0 or inside < 0:
        raise ValueError("Resistance outside the allowed range")
    return emf * outside / (outside + inside)


def current(emf, outside, inside):
    return terminal(emf, outside, inside) / outside


def compare(length, standard_length, standard=WESTON):
    """Unknown voltage from two balance points on one uniform wire."""
    if length < 0 or standard_length <= 0:
        raise ValueError("Lengths must be positive")
    return standard * length / standard_length


def unbalance(wire, unknown):
    """Sign of the galvanometer swing: negative left, positive right."""
    return (wire > unknown) - (wire < unknown)


def practice_calc(outside, inside):
    return round(terminal(EMF, outside, inside), 4)


def verify():
    assert practice_calc(2, 1.5) == .8 and practice_calc(1000, 100) == 1.2727 and practice_calc(1e7, 100) == 1.4
    assert .08 < 1 - terminal(1, 1000, 100) < .1
    assert (EMF - terminal(EMF, 1e7, 100)) < 2e-5
    assert round(compare(70, 51), 1) == 1.4
    assert unbalance(1., 1.4) == -1 and unbalance(1.6, 1.4) == 1 and unbalance(1.4, 1.4) == 0


def invalid():
    return terminal(1.4, 0, 1)
