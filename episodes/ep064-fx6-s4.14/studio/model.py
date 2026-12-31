"""Nearest-neighbour lattice model. Energies per mol of contacts in kJ.
For finite six-site boards we count equally likely colour arrangements.
The macroscopic random model neglects boundaries and finite-size terms.
"""
from itertools import combinations
from math import log, isclose, isfinite

R=8.314


def patterns():
    return [tuple(int(i in c) for i in range(6)) for c in combinations(range(6),3)]


def allowed(p):
    return all(a!=b for a,b in zip(p,p[1:]))


def contact(x=.5,ab=-6,n=1):
    if not all(map(isfinite,(x,ab,n))) or not 0<=x<=1 or n<=0:
        raise ValueError('核对组成、接触能与物质的量')
    z=6
    w=ab-(-4-8)/2
    count=z*n*(1-x)*x
    return w,count,w*count


def heat(k,t):
    w,pairs,_=contact(.5,-6-2*k)
    return pairs*t,w*pairs*t


def entropy(x=.5,n=1):
    return -n*R*sum(u*log(u) for u in (x,1-x) if u>0)


def dilute(x=.01):
    # Amount of AB pairs and energy increments per mol solute.
    return 6*(1-x),-12*(1-x),-12


def verify():
    rows=patterns()
    assert len(set(rows))==20 and sum(map(allowed,rows))==2
    assert all(sum(v)==3 for v in rows)
    assert contact()==(0,1.5,0)
    assert contact(.5,-8)==(-2,1.5,-3)
    assert isclose(entropy(),R*log(2))
    assert round(-.298*entropy(),3)==-1.717
    for k in [0,1]:
        for i in range(101):
            x=i*.01
            w,c,u=contact(x,-6-2*k)
            aa=3*(1-x)**2
            bb=3*x**2
            assert isclose(aa+bb+c,3)
            assert isclose(u,-4*aa-8*bb+(-6-2*k)*c+12*(1-x)+24*x,abs_tol=1e-10)
            assert entropy(x)>=0
            if x>0 and k:
                assert isclose(dilute(x)[1],u/x)
    assert dilute(0)==(6,-12,-12)


def invalid():
    return contact(-.01)
