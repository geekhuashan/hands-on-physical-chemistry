"""A near-saturation mass-transfer example. Minutes, litres, grams, grams/litre."""
from math import exp, isfinite
from typing import NamedTuple

VOLUME = 0.100
C0, CS = 860, 880
GAP = CS - C0
ADDED = 3.0
CAPACITY = VOLUME * GAP
SLOW, FAST = 0.20, 0.40
STOP = 5.0


class Reading(NamedTuple):
    gap: float
    dissolved: float
    room: float
    solid: float


def state(k, minutes, added=ADDED):
    """Use None only for equilibrium. Don't extrapolate the excess-solid curve."""
    if not all(isfinite(v) for v in (k, added)) or k <= 0 or added < 0:
        raise ValueError("传质系数须为正数，加糖量不能为负")
    if minutes is None:
        room = max(0.0, CAPACITY - added)
    else:
        if not isfinite(minutes) or minutes < 0 or added <= CAPACITY:
            raise ValueError("时间须为非负有限值，指数模型要求固糖始终有余")
        room = CAPACITY * exp(-k * minutes)
    dissolved = CAPACITY - room
    return Reading(room / VOLUME, dissolved, room, added - dissolved)


SLOW_FIVE = state(SLOW, STOP)
FAST_FIVE = state(FAST, STOP)
ADVANTAGE = FAST_FIVE.dissolved - SLOW_FIVE.dissolved
