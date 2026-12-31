"""Ideal reference paths for a *closed* amount of gas, in mL, K and absolute kPa."""
from math import isclose, isfinite

GAMMA=1.40

def state(volume,start=293):
    if not 40<=volume<=120 or not start>0 or not isfinite(start):
        raise ValueError("请核对温度和体积")
    compression=120/volume
    return start*compression**(GAMMA-1),100*compression**GAMMA,100*compression


def verify():
    assert state(120)==(293,100,100)
    a,b=state(80),state(60)
    assert tuple(map(round,a))==(345,176,150)
    assert tuple(map(round,b))==(387,264,200)
    assert round(b[0]-a[0])==42
    for v in range(60,120):
        T,p,iso=state(v)
        assert isclose(T/293,p/iso)
        assert isclose(p*v/T,100*120/293)
        assert p>iso and state(v+1)[0]<T


def invalid():
    return state(0)
