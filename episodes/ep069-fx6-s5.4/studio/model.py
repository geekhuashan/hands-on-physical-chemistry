"""Isothermal ideal A <-> 2 B and a nonreacting diluent. One mole initial A.
Before the perturbation alpha=0.5 at 100 kPa. Split the imposed change
from the relaxation. Numerically exact within the declared idealization.
"""
from math import isfinite, isclose, sqrt, exp, log

P0=100
K=4/3
R=8.314


def parts(a=0.5,d=0,p=100):
    if not all(map(isfinite,(a,d,p))) or not 0<a<1 or d<0 or p<=0:
        raise ValueError("positive gas amounts required")
    total=1+d+a
    return tuple(v*p/total for v in (1-a,2*a,d))


def quotient(a,d,p):
    x,y,_=parts(a,d,p)
    return y*y/(P0*x)


def equilibrium(d=0,p=100,k=K):
    if not all(map(isfinite,(d,p,k))) or d<0 or min(p,k)<=0:
        raise ValueError("invalid pressure or amount")
    A=4*p/P0+k
    B=k*d
    C=-k*(1+d)
    return -2*C/(B+sqrt(B*B-4*A*C))


def state(u,locked=True,react=False):
    if not 0<=u<=1:raise ValueError("progress outside interval")
    d=1.5*u
    p=P0*(1+u if locked else 1)
    q=.5 if locked or not react else equilibrium(d)
    return q,p,(1+d+q)/1.5*P0/p,parts(q,d,p)


def ratio(t,base=278,h=-19000):
    if min(t,base)<=0:raise ValueError("positive kelvin")
    return exp(h/R*(1/base-1/t))


def steam(b,k=.178):
    a=1+k
    return 2*k*(1+b)/(k*b+sqrt((k*b)**2+4*a*k*(1+b)))


def verify():
    for i in range(101):
        u=i/100
        for locked in (False,True):
            a,p,vol,vals=state(u,locked)
            assert isclose(sum(vals),p) and isclose(quotient(a,1.5*u,p),K/vol)
            assert isclose(vol,1 if locked else 1+u)
            a,p,vol,vals=state(u,locked,True)
            assert isclose(quotient(a,1.5*u,p),K)
    assert equilibrium(1.5)==.625
    assert parts(.625,1.5)==(12,40,48)
    assert round(equilibrium(0,1000),4)==.1796
    assert round(100*ratio(288),1)==75.2 and round(100*ratio(298),1)==57.6
    assert round(steam(0),3)==.389 and round(steam(9),3)==.725
    assert round(2900/(12.011/2.26-12.011/3.513)/1e3,2)==1.53


def invalid():
    return equilibrium(-1)
