"""Enthalpy accounting only. Capacities are illustrative, fixed high-temperature averages."""
from math import isclose, isfinite

BASE=55+2*45+7.52*34
EXTRA=35+3.76*34
START=298


def final(drop=802,extra=0):
    if min(drop,extra)<0 or not all(map(isfinite,[drop,extra])):
        raise ValueError("请用焓降的大小和非负的附加热容")
    c=BASE+extra
    d=drop*1000/c
    return c,d,START+d


def example_28():
    """Book p. 124. The linear fit is extended past its listed 2000 K bound."""
    a,b,t0=332.86,.06035,298.15
    return ((a*a+2*b*(802550+a*t0+b*t0*t0/2))**.5-a)/b


def verify():
    assert round(example_28())==2256 and example_28()>2000
    a,b=final(),final(extra=EXTRA)
    assert isclose(a[0],400.68) and isclose(b[0],563.52)
    assert round(a[2])==2300 and round(b[2])==1721
    assert round(a[2]-b[2],1)==578.4
    for k in range(300):
        c,d,t=final(802,k)
        assert isclose(c*d,802000) and final(802,k+1)[2]<t


def invalid():
    return final(-802)
