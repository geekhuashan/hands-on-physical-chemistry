"""Illustrative saturation values at one atmosphere, no superheat."""
from math import isclose, isfinite


def vapor(fraction,grams=1):
    if not 0<=fraction<=1 or grams<=0 or not isfinite(grams):
        raise ValueError("汽化质量须在这份水的范围内")
    mass=grams*fraction
    increase=(1.67-.001)*mass
    work=101.3*increase
    heat=2257*mass
    return increase,work,heat-work,heat


def verify():
    d,w,u,q=vapor(1)
    assert isclose(d,1.669) and round(w)==169 and round(u)==2088
    assert q==2257 and round(100*w/q,1)==7.5
    assert round(vapor(.5)[1],1)==84.5
    assert vapor(0)==(0,0,0,0)
    for n in range(11):
        f=n/10
        delta,work,internal,heat=vapor(f)
        assert isclose(.001+delta,.001*(1-f)+1.67*f)
        assert isclose(internal+work,heat)
        assert isclose(heat,q*f)


def invalid():
    return vapor(1.1)
