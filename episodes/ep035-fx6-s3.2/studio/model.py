"""Cyclic heat and work in joules, and a separate finite-water example."""
from math import isclose, isfinite, log


def bound(hot, cold, heat):
    if not (hot>=cold>0 and heat>=0 and all(map(isfinite,[hot,cold,heat]))):
        raise ValueError("确认绝对温度和热源顺序")
    sink = heat*cold/hot
    return heat,sink,heat-sink


def verify():
    assert bound(300,300,3)==(3,3,0)
    assert isclose(bound(330,300,420)[2],38.18181818181818)
    # The moving source has a strictly smaller reversible output.
    exact = 420*(1-300*log(330/329))
    assert 37 < exact < bound(330,300,420)[2]
    # The two ordinary devices have non-negative entropy production.
    assert 600==400+200 and 400/300-600/600>=0
    assert 100+200==300 and 300/600-100/300>=0
    for high in range(300,501):
        q,c,w=bound(high,300,420)
        assert isclose(q,c+w) and isclose(q/high,c/300)


def invalid():
    return bound(300,330,420)
