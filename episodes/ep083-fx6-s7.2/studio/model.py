"""Addressed three-level sites with independent patterns at energy one."""
from itertools import product
from math import comb, factorial, exp, isclose, isfinite, log
from functools import lru_cache


def count(n=6,h=2,g=1):
    """U = N in units of one gap. Degeneracies (1,g,1)."""
    if any(type(i)!=int for i in [n,h,g]) or not 1<=n<=30 or not 0<=2*h<=n or not 1<=g<=4:
        raise ValueError('site count, bright count or multiplicity')
    return comb(n,h)*comb(n-h,h)*g**(n-2*h)


def weights(n=6,g=1):
    count(n,0,g)
    return tuple(count(n,h,g) for h in range(n//2+1))


def photos(g=1):
    """One symbol per single-site state, even when energies coincide."""
    energies=(0,)+(1,)*g+(2,)
    bins=[0]*4
    for tup in product(energies,repeat=6):
        if sum(tup)==6:
            bins[tup.count(2)]+=1
    return tuple(bins)


def ratio(x,g):
    if type(g)!=int or not 1<=g<=10 or not isfinite(x) or x<0:
        raise ValueError('level data')
    r=g*exp(-x)
    return r,r/(1+r)


@lru_cache(None)
def half(n):
    if type(n)!=int or not 10<=n<=500 or n%10:raise ValueError('site count')
    den=2**n
    near=sum(comb(n,i) for i in range(4*n//10,6*n//10+1))
    return comb(n,n//2)/den,near/den


def verify():
    assert weights()==(1,30,90,20)
    assert weights(6,2)==(64,480,360,20)
    for g in (1,2,3,4):
        assert photos(g)==weights(6,g)
        assert count(6,3,g)==20
    for n in range(1,31):
        for h in range(n//2+1):
            assert count(n,h)==factorial(n)//(factorial(h)**2*factorial(n-2*h))
    assert sum(weights())==141 and sum(weights(6,2))==924
    assert isclose(90/141,30/47)
    assert ratio(log(2),3)==(1.5,.6)
    assert ratio(log(2),1)==(.5,1/3)
    assert isclose(half(100)[1],.9647997997822951)
    assert isclose(half(400)[1],.999951593869136)
    assert half(400)[0]<half(100)[0]


def invalid():
    return count(6,4)
