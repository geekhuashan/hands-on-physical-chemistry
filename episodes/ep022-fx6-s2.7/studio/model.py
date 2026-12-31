"""Room-temperature diatomic gas. Amount in mol and temperature rise in K."""
from math import isclose, isfinite

R=8.31
CV=5*R/2
CP=CV+R

def energy(n,d):
    if not .1<=n<=3 or not 0<=d<=30:
        raise ValueError("超出室温附近的练习范围")
    fixed=CV*n*d
    work=n*R*d
    return fixed,fixed+work,work,fixed/(CP*n)


def verify():
    locked,free,warm,rise=energy(1,20)
    assert isclose(locked,415.5) and isclose(free,581.7)
    assert isclose(warm,166.2) and round(rise,1)==14.3
    assert isclose(free/locked,1.4)
    for n in (.1,.5,1,2,3):
        for dt in (1,5,10,20,30):
            a,b,w,d=energy(n,dt)
            assert isclose(b-a,R*n*dt) and isclose(b,n*CP*dt)
            assert isclose(d,dt*5/7)


def invalid():
    return energy(0,20)
