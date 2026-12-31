"""Ideal gas, one rigid cell and one isobaric cell. kPa, L, J."""
from math import isfinite, isclose, log


def dissociate(p,v,a):
    if not (all(map(isfinite,(p,v,a))) and p>0 and v>0 and 0<=a<=1):
        raise ValueError("压强、体积为正，解离比例为零到一")
    return p*(1+a),v*(1+a),p*v*a


def mixing(x):
    if not 0<x<1:
        raise ValueError("需要两种气体")
    return -(x*log(x)+(1-x)*log(1-x))/3


def verify():
    for j in range(101):
        a=.01*j
        p,v,w=dissociate(100,1,a)
        assert isclose(p,100*v)
        assert isclose(p-100,w,abs_tol=1e-12)
        if j>0 and j<100:
            assert 0<mixing(a)<=mixing(.5)
            assert isclose(mixing(a),mixing(1-a))
    assert round(300*mixing(.5),1)==69.3
    assert round(300*mixing(.25),1)==56.2
    assert dissociate(100,1,.25)==(125,1.25,25)
    assert dissociate(100,.5,.5)==(150,.75,25)


def invalid():
    return dissociate(100,1,1.1)
