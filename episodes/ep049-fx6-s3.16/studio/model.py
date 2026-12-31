"""One-dimensional stationary conduction with fixed face temperatures."""
from math import isclose, isfinite


def window(delta=4, thickness=4, area=1):
    if not (0<=delta<600 and thickness>0 and area>0 and all(map(isfinite,(delta,thickness,area)))):
        raise ValueError("厚度和面积均正，温差非负，两侧温度均正")
    flux=delta/(thickness*.001)
    slope=flux/300**2
    production=area*flux*delta/(300**2-(delta/2)**2)
    return flux,slope,flux*slope,production


def verify():
    assert window(0)==(0,0,0,0)
    assert round((1/298-1/302)*1000,4)==.0444
    assert window()[0]==1000
    assert round(window()[2],1)==11.1
    assert round(window(2)[2],2)==2.78
    for d in range(1,13):
        for h in [1,2,4,10,20]:
            a,b,c,s=window(d,h)
            assert window(d/2,h)[2]==.25*c
            assert window(d/2,h/2)[:3]==(a,b,c)
            assert window(d,h,2)[3]==2*s
            hot,cold=300+d/2,300-d/2
            assert isclose(s,a/cold-a/hot,abs_tol=1e-11)
            assert s>c*h*.001
    assert round(window()[3],4)==.0444


def invalid():
    return window(4,0)
