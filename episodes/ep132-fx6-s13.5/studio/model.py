"""Mean thickness of a transferred film for EP132 (§13.5, 6th ed. vol. 2, pp. 360-363)."""


def ratio(lost, plate):
    """Transfer ratio: water area lost per pass over plate area coated."""
    if plate <= 0 or lost < 0:
        raise ValueError("Plate area must be positive and lost area non-negative")
    return lost / plate


def thickness(layers, lost, plate, mono=2.0):
    """Mean film thickness in nm."""
    return layers * ratio(lost, plate) * mono


def practice_calc(layers, lost, plate, mono):
    """Transfer ratio, mean thickness in nm, how many times thinner than an 80 um hair."""
    d = thickness(layers, lost, plate, mono)
    return round(ratio(lost, plate), 2), round(d, 1), round(80000 / d) if d else 0


def verify():
    assert practice_calc(10, 10, 10, 2) == (1.0, 20.0, 4000)
    assert practice_calc(10, 8, 10, 2) == (.8, 16.0, 5000)


def invalid():
    return ratio(8, 0)
