"""Enumerate a degenerate shell and evaluate mean single-state occupancies."""
from itertools import product,combinations,combinations_with_replacement
from math import comb,isfinite,isclose


def counts(g,n):
    if type(g)!=int or type(n)!=int or not (1<=g<=12 and 1<=n<=10):
        raise ValueError("positive integers")
    return g**n,comb(n+g-1,n),comb(g,n)


def occupancy(z):
    if not isfinite(z) or not z>1:raise ValueError("common domain z>1")
    return 1/(z-1),1/z,1/(z+1)


def balls(a):
    parts=[0,0,0]
    for j in a:parts[j]+=1
    return tuple(parts)


def split(row):
    a=[0]
    for v in row:
        if v:a[-1]+=1
        else:a.append(0)
    return tuple(a)


DIAG=((2,0,0),(0,2,0),(0,0,2))
SEP=((1,1,0),(1,0,1),(0,1,1))
SIX=DIAG+SEP
STRINGS=tuple(sorted(set(product((1,0),repeat=4))))
BARS=tuple(next(row for row in STRINGS if sum(row)==2 and split(row)==t) for t in SIX)


def verify():
    assert counts(3,2)==(9,6,3)
    assert counts(4,2)==(16,10,6)
    assert counts(2,3)==(8,4,0)
    assert set(balls(p) for p in product(range(3),repeat=2))==set(SIX)
    assert len(set(BARS))==6 and tuple(map(split,BARS))==SIX
    assert BARS[2]==(0,0,1,1) and BARS[1]==(0,1,1,0)
    for g in range(1,9):
        for n in range(1,7):
            d,b,f=counts(g,n)
            assert b==len(list(combinations_with_replacement(range(g),n)))
            assert f==len(list(combinations(range(g),n)))
            if n==2:assert b-f==g and b+f==d
    assert occupancy(2)==(1,.5,1/3)
    assert occupancy(100)==(1/99,.01,1/101)
    for z in [1.01,1.8,2,5,50,100,200]:
        b,c,f=occupancy(z)
        assert b>c>f>0 and f<1
        assert isclose(1/f-1/b,2)


def invalid():
    return occupancy(1)
