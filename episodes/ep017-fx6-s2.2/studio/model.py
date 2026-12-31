"""Probe equilibration. Mass in g and heat capacity in J/K. No clock implied."""
from math import isclose, isfinite


def equilibrium(grams, capacity, start=20):
    if min(grams,capacity)<=0 or not all(map(isfinite,(grams,capacity,start))):
        raise ValueError("汤和探针的热容须为正")
    liquid=4.2*grams
    end=60+capacity*(start-60)/(liquid+capacity)
    return end,(60-end)*liquid


def verify():
    left,q=equilibrium(10,2)
    right,r=equilibrium(10,.5)
    assert isclose(left,640/11) and round(q,1)==76.4
    assert isclose(right,60-40/85) and round(right-left,2)==1.35
    assert round(equilibrium(100,2)[0],2)==59.81
    assert isclose(equilibrium(10,2,60)[1],0)
    for k in (.2,.5,2,8,10):
        for temp in (20,60,72):
            end,heat=equilibrium(10,k,temp)
            assert isclose(heat,k*(end-temp),abs_tol=1e-9)
            assert min(temp,60)<=end<=max(temp,60)


def invalid():
    return equilibrium(10,0)
