"""Water at near-constant pressure. The mass unit is kg, c is in kJ/(kg K)."""

from math import isfinite

HOT, COLD = 45.0, 20.0
CP = 4.18  # rounded teaching value for both portions of liquid water
TOTAL = 3.0
BOWL = 0.836  # kJ/K, stipulated in the exercise


def final(hot, cold, *, basin=0.0, initial=COLD):
    """Energy balance with separate basin heat capacity, no other exchanges."""
    if not all(map(isfinite, (hot, cold, basin, initial))):
        raise ValueError("输入须是有限实数")
    if min(hot, cold, basin) < 0 or hot + cold <= 0 or not 0 <= initial < 100:
        raise ValueError("检查质量、热容与盆的初温")
    # Divide by common specific heat before adding the terms. Do not round here.
    eq = basin / CP
    return (HOT * hot + COLD * cold + initial * eq) / (hot + cold + eq)


def required_cold(target, hot=2):
    if not (COLD < target < HOT and isfinite(hot) and hot > 0):
        raise ValueError("用两份有限、非零的水只能兑到两个初温之间")
    return hot * (HOT - target) / (target - COLD)


def fixed_total(hot):
    return final(hot, TOTAL - hot)


def levels(hot, share):
    """Three equal masses. share is the fraction of the transfer, not elapsed time."""
    if hot not in (1, 2) or not 0 <= share <= 1:
        raise ValueError("选一份或两份热水，进度在 0 到 1 之间")
    target = fixed_total(hot)
    return tuple(v + (target - v) * share for v in [HOT] * hot + [COLD] * (3 - hot))


A, B = fixed_total(2), fixed_total(1)
HEAVY = final(2, 1, basin=BOWL)
