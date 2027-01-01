"""Heat lost inside a cell at different speeds, EP095 (§9.1, 6th ed. vol. 2, pp. 64-68)."""
CHARGE = 4 * 3600.


def heat(amps, ohms, coulombs=CHARGE):
    """Joules lost in the internal resistance while a fixed charge passes."""
    if amps < 0 or ohms < 0 or coulombs < 0:
        raise ValueError("Current, resistance and charge must not be negative")
    return amps * ohms * coulombs


def delivered(emf, amps, ohms, coulombs=CHARGE):
    """Electrical work a discharging cell hands over."""
    return emf * coulombs - heat(amps, ohms, coulombs)


def round_trip_loss(amps, ohms, coulombs=CHARGE):
    """Discharge and recharge at the same current."""
    return 2 * heat(amps, ohms, coulombs)


def practice_calc(amps, ohms):
    """Kilojoules."""
    return round(heat(amps, ohms) / 1000, 4)


def verify():
    assert practice_calc(4, .05) == 2.88 and practice_calc(.4, .05) == .288 and practice_calc(2, .05) == 1.44
    assert abs(heat(.4, .05) / heat(4, .05) - .1) < 1e-12
    assert round_trip_loss(0, .05) == 0
    assert delivered(3.7, .4, .05) > delivered(3.7, 4, .05)


def invalid():
    return heat(-1, .05)
