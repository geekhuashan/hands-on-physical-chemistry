"""How fast ions drift and how they share the current, EP091 (§8.2, 6th ed. vol. 2, pp. 8-16)."""
MOBILITY = {'H': 36.24, 'K': 7.62, 'Na': 5.19, 'Li': 4.01, 'Cl': 7.91}  # 1e-8 m2 s-1 V-1
FARADAY = 96500


def speed(volts_per_cm, thickness=1., ion='Na'):
    """Micrometres per second; drag proportional to viscosity (Stokes)."""
    if volts_per_cm < 0 or thickness <= 0:
        raise ValueError("Field or viscosity outside the range")
    return MOBILITY[ion] * volts_per_cm / thickness


def share(plus, minus):
    """Transference number of the positive ion."""
    return plus / (plus + minus)


def regions(ratio, start=5., charge=4.):
    """Salt left near the anode, in the middle and near the cathode (Fig. 8.3)."""
    carried = charge * ratio / (1 + ratio)
    return start - carried, start, start - (charge - carried)


def hittorf():
    """Example 8.3, copper sulfate between copper electrodes."""
    half = 79.75
    deposited = .0405 / 107.88
    moved = (1.1090 - 1.1276) / half + deposited
    return moved / deposited


def boundary():
    """Example 8.4, hydrogen ion by the moving boundary."""
    return 10.0 * .17 * 1.0e-5 * FARADAY / (.01 * 200)


def practice_calc(volts_per_cm, thickness):
    return round(speed(volts_per_cm, thickness), 4)


def verify():
    assert practice_calc(1, 1) == 5.19 and practice_calc(1, 2) == 2.595 and practice_calc(2, 2) == 5.19
    assert 10 < 70 / speed(1) < 20
    assert regions(3) == (2, 5, 4) and regions(1) == (3, 5, 3)
    assert .38 < share(MOBILITY['Na'], MOBILITY['Cl']) < .41
    assert round(hittorf(), 2) == .38 and round(boundary(), 2) == .82


def invalid():
    return speed(1, 0)
