"""Henry's law in a dilute water model and the solvent Raoult limit."""
from math import isclose, isfinite

# mmol/L/kPa, illustrative rounded dilute-water value at about 25 C
KH=.33


def gas(p,y):
    if not (p>0 and isfinite(p) and 0<=y<=1):
        raise ValueError("总绝压为正，摩尔分数在零到一之间")
    return p*y,p*y*KH


def supply(t,extra):
    y=.5-.25*t
    p=100/y if extra else 200
    return y,p,*gas(p,y)


def liquid(x):
    if not 0<=x<=.02:raise ValueError("本例只取溶质摩尔分数不超过 2% 的稀溶液")
    return 1-x,x


def relax(u):
    # Ratio to the old concentration and a schematic net outward flux.
    # u parametrizes progress of relaxation, not elapsed clock time.
    c=33-16.5*u
    return c,c/33-.5


def verify():
    assert gas(200,.5)==(100,33)
    assert gas(200,.25)==(50,16.5)
    assert gas(400,.25)==(100,33)
    assert liquid(.01)==(.99,.01)
    for i in range(101):
        t=i/100
        y,p,q,c=supply(t,False)
        assert isclose(c,33-16.5*t)
        assert isclose(c/.33,q)
        assert isclose(q/100,c/33)
        assert isclose(q,200*y)
        assert isclose(supply(t,True)[-1],33)
        assert isclose(supply(t,True)[-2],100)
        assert isclose(relax(t)[0],c)
        assert relax(t)[1]>=0
        assert isclose(sum(liquid(.02*t)),1.)
    assert relax(0)[1]>.49 and relax(1)[1]==0


def invalid():
    return gas(200,-.05)
