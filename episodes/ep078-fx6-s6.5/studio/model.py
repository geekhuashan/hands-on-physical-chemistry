"""Binary ideal example, not experimental vapor-pressure data.
A and B are the more and less volatile species. Pressures in kPa.
Volumes, relative glyph size and motion do not measure phase amounts.
"""
import math
PA,PB=80.,20.


def check(z):
    if not 0<=z<=1:raise ValueError("mole fraction")
    return z


def bubble(x):
    return PB+(PA-PB)*check(x)


def dew(y):
    return 1./(check(y)/PA+(1-y)/PB)


def first_vapor(x):
    return PA*x/bubble(x)


def first_liquid(y):
    return dew(y)*y/PA


def tie(p):
    if not PB<p<PA:raise ValueError("open two-phase pressure range")
    x=(p-PB)/(PA-PB)
    return x,PA*x/p


def split(z=.5,p=40.,total=12.):
    """Liquid, vapor compositions then their amounts.
    At coexistence edges supply the limiting incipient composition;
    in a single phase use None for the missing composition.
    """
    if not math.isfinite(total) or total<=0:raise ValueError("moles")
    x,y=tie(p)
    check(z)
    if z<x-1.e-12:return z,None,total,0.
    if z>y+1.e-12:return None,z,0.,total
    gas=total*min(1.,max(0.,(z-x)/(y-x)))
    return x,y,total-gas,gas


def estimate(vapor_fraction=.75):
    lo,hi=dew(.5),bubble(.5)
    for _ in range(56):
        mid=(lo+hi)/2
        if split(.5,mid,1)[3]>vapor_fraction:lo=mid
        else:hi=mid
    return (lo+hi)/2


def verify():
    assert bubble(.5)==50 and dew(.5)==32 and round(dew(.8),6)==50
    assert first_vapor(.5)==.8 and first_liquid(.5)==.2
    assert math.isclose(split(5/12)[3],3)
    assert math.isclose(split(.4,40,15)[3],3)
    assert math.isclose(split(.5,estimate())[3],9)
    for j in range(101):
        z=j/100.
        assert math.isclose(dew(first_vapor(z)),bubble(z))
        assert math.isclose(first_liquid(first_vapor(z)),z)
        for p in (21,32,35,40,46,50,67,79):
            x,y,l,v=split(z,p,12)
            assert min(v,l)>=0 and math.isclose(l+v,12)
            assert math.isclose(l*(x or 0.)+v*(y or 0.),z*12,abs_tol=1.e-10)
            if v*l:assert math.isclose(dew(y),bubble(x))


def invalid():
    return split(1.1)
