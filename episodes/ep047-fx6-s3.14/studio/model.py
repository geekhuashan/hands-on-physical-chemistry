"""Molar quantities in J/(mol K). The orientations and gap are pedagogical models."""
from math import log, exp, isclose, isfinite

R = 8.314


def excess(g):
    if not isfinite(g) or g<1 or g!=int(g):
        raise ValueError("排法数为正整数")
    return R*log(g)


def state(temp,g=1):
    if not 0<temp<=10:
        raise ValueError("只比较低温模型")
    x=10/temp
    w=exp(-x)
    return log(g+w)+x*w/(g+w)


def reaction(t):
    if not 298.15<=t<=398.15:
        raise ValueError("超出定热容算例")
    return (229.2-200.9-2*130.684)+(52.5-44-2*28.824)*log(t/298.15)


def verify():
    assert excess(1)==0 and round(excess(2),2)==5.76
    for n in range(1,111):
        assert isclose(log(2**n)/n,log(2))
    for g in (1,2):
        assert all(state(t,g)>state(t-.1,g) for t in range(1,11))
        assert isclose(state(.1,g),log(g),abs_tol=1e-12)
    assert round(state(2),4)==.0402
    assert round(reaction(298.15),1)==-233.1
    assert round(reaction(398.15),1)==-247.3
    assert round(1943/3*(20/200)**3,3)==.648


def invalid():
    return excess(0)
