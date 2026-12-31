"""Illustrative condensed sugar system. Masses in gram.
The saturation limit is a declared classroom assumption, not sucrose data.
Bulk phases, one polymorph, no surface or gravity term, at fixed T and p.
"""
from math import isclose, isfinite


def split(s,water=100,limit=200):
    if not all(isfinite(x) for x in (s,water,limit)) or min(water,limit)<=0 or s<0:
        raise ValueError("check mass and solubility")
    cap=water*limit/100
    d=min(cap,s)
    c=max(0.,s-cap)
    return d,c,water+d,d/(water+d),1+int(c>0)


def cross(u,n=1):
    if not 0<=u<=1 or n not in (1,3):raise ValueError("scan")
    if n==1:return 1 if u>=.6 else 2/3
    return 1 if any(a<=u<a+.12 for a in (.14,.44,.74)) else 2/3


def verify():
    for water in (25,100,250,1000):
        for s in (0,180,200,220,260,2*water,2*water+.1):
            d,c,l,w,f=split(s,water)
            assert d+c==s and isclose(l+c,s+water)
            assert w<=2/3+1e-11 and isclose(w*l+c,s)
            assert (f==2)==(s>2*water)
            if s>=2*water:assert isclose(w,2/3)
    assert split(180)[-1]==split(200)[-1]==1
    assert split(220)==(200,20,300,2/3,2)
    assert split(260)[1]==60 and isclose(split(180)[3],9/14)
    assert cross(.3)==2/3 and cross(.8)==1
    seq=[cross(i/1000,3) for i in range(1001)]
    assert sum(a!=b for a,b in zip(seq,seq[1:]))==6


def invalid():
    return split(-1)
