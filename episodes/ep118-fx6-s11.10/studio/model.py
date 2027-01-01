"""Steady-state bookkeeping for EP118 (§11.10, 6th ed. vol. 2, pp. 223-228)."""
from math import exp


def level(inflow, k, minutes):
    """Water in a sink fed at a constant rate whose drain takes k of it per minute."""
    if inflow < 0 or k <= 0 or minutes < 0:
        raise ValueError("Need a non-negative inflow and time and a positive drain constant")
    return inflow / k * (1 - exp(-k * minutes))


def overall_barrier(start, pass_on, h_step, end):
    """Apparent activation energy of ethane pyrolysis, half of E1 + E3 + E4 - E5."""
    return (start + pass_on + h_step - end) / 2


def practice_calc(inflow, k, minutes):
    """Level now, final level, fraction reached."""
    final = inflow / k if k > 0 else 0
    now = level(inflow, k, minutes)
    return round(now, 3), round(final, 3), round(now / final, 4) if final else 0


def verify():
    assert practice_calc(6, 3, 3)[1:] == (2, .9999)
    assert practice_calc(6, .3, 3)[1:] == (20, .5934)
    assert round(overall_barrier(351.5, 167, 29.3, 0)) == 274


def invalid():
    return level(6, 0, 3)
