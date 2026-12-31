"""Ideal-gas partial pressure, ideal chemical potential and a separate chart exercise."""
from math import log, isclose, isfinite

RT=8.314*298
# Example 4.4, nitrogen at 273 K. Readings from the chart are approximate.
N2=((5,.97),(10,.96),(20,.97),(40,1.06))


def partial(p,x):
    if not (isfinite(p) and p>0 and 0<=x<=1):
        raise ValueError("绝压为正，摩尔分数从零到一")
    return p*x


def shift(pi):
    if not (isfinite(pi) and pi>0):
        raise ValueError("分压为正才可取对数")
    return RT*log(pi/100)/1000


def compare(p,a,b):
    x,y=partial(p,a),partial(p,b)
    return x,y,shift(x),shift(y),shift(y)-shift(x)


def vm(p):
    # litres per mole when pressure is in kPa
    return RT/p


def pure_nitrogen(p):
    return p/3.396,273/126.2,dict(N2)[p]*p


def verify():
    assert compare(300,.2,.4)[:2]==(60,120)
    x,y,a,b,d=compare(300,.21,.1)
    assert x==63 and y==30 and (round(a,3),round(b,3),round(d,3))==(-1.145,-2.983,-1.838)
    for v in (100,200,300):
        for f in (.1,.21,.2,.4):
            q=partial(v,f)
            assert isclose(q+partial(v,1-f),v)
            assert isclose(shift(q)-shift(100*f),RT*log(v/100)/1000,abs_tol=1e-12)
            assert abs((shift(q+.00001)-shift(q))*1.e8-vm(q))<.0002
        assert isclose(compare(v,.21,.1)[-1],d)
    for k in [21,62]:
        exact=1000*(shift(k+1)-shift(k))
        assert vm(k+1)<exact<vm(k)
    assert all(isclose(pure_nitrogen(p)[2],f) for (p,_),f in zip(N2,[4.85,9.6,19.4,42.4]))
    assert [round(pure_nitrogen(p)[0],2) for p,_ in N2]==[1.47,2.94,5.89,11.78]
    assert round(pure_nitrogen(5)[1],2)==2.16


def invalid():
    return shift(0)
