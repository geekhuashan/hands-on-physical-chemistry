"""Electrokinetics for EP141 (§14.5, 6th ed. vol. 2, pp. 454-459)."""
E0, EPS = 8.8541878e-12, 78.5
WATER = 0.89e-3  # Pa s, 25 C
ZETA = 25.0  # mV, size only; the pigment is negative
ISOELECTRIC = 4.7  # blood plasma protein, text p. 454


def speed_um(zeta_mv, field_v_cm):
    """Helmholtz-Smoluchowski drift in micrometres per second."""
    return 1e6 * E0 * EPS * zeta_mv / 1000 * field_v_cm * 100 / WATER


def travel_mm(zeta_mv, field_v_cm, minutes):
    if minutes < 0:
        raise ValueError("Time cannot be negative")
    return speed_um(zeta_mv, field_v_cm) * minutes * 60 / 1000


def net_charge(ph, pi=ISOELECTRIC):
    """Sign of a protein at a given pH: +1, 0 or -1, with the text's narrow window."""
    if abs(ph - pi) < .021:
        return 0
    return 1 if ph < pi else -1


def practice_calc(zeta_mv, field_v_cm, minutes):
    """Speed in um/s, distance in mm, and minutes needed for 1 cm."""
    v = speed_um(zeta_mv, field_v_cm)
    return round(v, 1), round(travel_mm(zeta_mv, field_v_cm, minutes), 1), round(1e4 / v / 60, 1)


def verify():
    assert practice_calc(25, 5, 10) == (9.8, 5.9, 17.1)
    assert practice_calc(50, 5, 10) == (19.5, 11.7, 8.5)
    assert (net_charge(4.72), net_charge(4.68), net_charge(3), net_charge(7)) == (0, 0, 1, -1)


def invalid():
    return travel_mm(25, 5, -1)
