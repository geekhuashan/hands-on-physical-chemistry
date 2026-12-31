"""Dimensionless activities. Same pure-liquid reference for the two bases.
The constant gamma values are local approximations, not global fits.
"""
from math import isfinite, isclose, exp, log

RT=8.314*298/1000


def bottle(x,g,pstar=100):
    if not all(map(isfinite,(x,g,pstar))) or not (0<x<=.01 and 1<=g<=2 and pstar>0):
        raise ValueError('限于本例小范围内的正组成、活度因子和蒸气压')
    a=g*x
    return pstar*a,a,RT*log(a),RT*log(g)


def state(x):
    # A separate consistent binary model for illustrating a reference change.
    if not 0<x<=1:raise ValueError('只在正组成处取对数')
    g=exp(log(2)*(1-x)**2)
    a=x*g
    return g,g/2,a,a/2


def verify():
    a,b=bottle(.01,1),bottle(.01,2)
    assert [a[0],b[0],a[1],b[1]]==[1,2,.01,.02]
    assert [round(v,2) for v in (a[2],b[2],b[2]-a[2])]==[-11.41,-9.69,1.72]
    for i in range(101):
        x=.002+.008*i/100
        for g in (1,2):
            p,act,d,r=bottle(x,g)
            assert isclose(p/100,act)
            assert isclose(d-RT*log(x),r,abs_tol=1e-12)
        u=i/100 or 1e-9
        gr,gh,ar,ah=state(u)
        assert isclose(RT*log(ar),RT*log(2)+RT*log(ah),abs_tol=1.e-11)
        assert abs((1-u)*2*u-u*2*(1-u))<1e-9
    assert state(1)[0]==1
    assert isclose(state(1.e-12)[1],1)
    assert round(RT*log(1.5),2)==1.00


def invalid():
    return bottle(0,2)
