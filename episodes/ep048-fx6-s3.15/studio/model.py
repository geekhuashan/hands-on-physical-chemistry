"""Discrete threshold and regular low-temperature comparison, in kelvin."""
from math import isfinite, isclose


def stop(initial,limit):
    if not 0<limit<=initial or not all(map(isfinite,(initial,limit))):
        raise ValueError("本计算器只取正温度")
    n=0
    while initial>limit:
        initial/=2
        n+=1
    return n,initial


def area(t,c=1):
    return c*t**3/3


def verify():
    for n in range(1,65):
        for start in (8,280,293.15):
            goal=start/2**n
            assert stop(start,goal)==(n,goal)
            assert stop(start,.999*goal)==(n+1,goal/2)
        assert area(n)==area(n/2,8)
    assert stop(280,34)==(4,17.5)
    assert stop(280,1)==(9,.546875)
    assert stop(80,80)==(0,80)
    assert round(100*10/293.15,1)==3.4
    assert isclose(area(8),area(4,8))
    assert area(0,8)==0


def invalid():
    return stop(280,0)
