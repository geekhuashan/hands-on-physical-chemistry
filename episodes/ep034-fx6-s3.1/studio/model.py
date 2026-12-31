"""A constant-capacity soup, environment and idealized heater.

Energies in kJ. Positive input adds energy to the named body. The optional
pump is one specified macroscopic run, not a fit to a particular appliance.
"""
from math import isclose, isfinite, log

C = .836
ROOM = 20
HOT = 80
LIFT = C * (HOT - ROOM)
PUMP_HEAT = 40.
PUMP_WORK = LIFT - PUMP_HEAT


def cycle(capacity, drop, percent):
    if not (0 < percent <= 100 and capacity > 0 and drop > 0
            and all(map(isfinite, (capacity, drop, percent)))):
        raise ValueError("热容、正温降和电能利用率需要有效值")
    q = capacity * drop / 1000
    supply = q * 100 / percent
    return q, supply, supply - q, supply


def verify():
    assert isclose(LIFT, 50.16) and isclose(PUMP_WORK, 10.16)
    # Finite body restores its original temperature. The pump must deliver at
    # least the reversible work, even if it tracks the changing sink temperature.
    assert PUMP_WORK > LIFT - C*(ROOM+273.15)*log((HOT+273.15)/(ROOM+273.15))
    assert isclose(cycle(836, 60, 80)[1], 62.7)
    for i in range(10,101):
        q,w,leak,room = cycle(836, 60, i)
        assert isclose(q+leak,room) and isclose(room,w)


def invalid():
    return cycle(836,60,0)
