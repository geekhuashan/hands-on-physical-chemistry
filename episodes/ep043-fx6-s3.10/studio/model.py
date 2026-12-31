"""Quasistatic expansion against a continuously adjusted load. kPa, L, J."""
from math import isclose, log, isfinite

C=.1*8.314*300


def split(v,back,friction):
    if not (1<=v<=2 and min(back,friction)>=0 and
            back+friction<=C/v and all(map(isfinite,(v,back,friction)))):
        raise ValueError("载荷不能为负，体积为 1 到 2 L")
    maxwork=C*log(v)
    diss=friction*(v-1)
    air=back*(v-1)
    return maxwork,maxwork-diss,air,maxwork-diss-air


def verify():
    for j in range(101):
        v=1+j*.01
        for p,r in [(0,0),(0,30),(100,0),(100,20)]:
            a,b,c,d=split(v,p,r)
            assert 0<=d<=b<=a
            assert isclose(b,c+d)
            assert isclose((a-b)/300,r*(v-1)/300,abs_tol=1e-14)
    assert round(C/2,1)==124.7
    assert round(C*log(2)/300,3)==.576
    assert round(split(2,0,30)[3],1)==142.9
    assert round(split(2,100,0)[3],1)==72.9
    assert round(split(2,100,20)[3],1)==52.9
    assert round(2*96485*1.1/1000,1)==212.3


def invalid():
    return split(2,100,30)
