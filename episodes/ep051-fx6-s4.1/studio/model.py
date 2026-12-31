"""Finite additions to a uniform two-component model, in mmol."""
from math import isclose, isfinite


def mix(water=500, sugar=1, t=1):
    if not (all(map(isfinite,(water,sugar,t))) and water>=0 and sugar>=0 and 0<=t<=1):
        raise ValueError("加入量非负，进度在零和一之间")
    a,b=5000+water*t,10+sugar*t
    return a+b,1000*b/(a+b)


def verify():
    assert mix(t=0)[0]==5010
    assert mix()[0]==5511
    assert mix(500,5)[0]==5515
    assert round(mix()[1],3)==1.996
    assert round(mix(500,5)[1],3)==2.720
    assert round(mix(500,5,.5)[1],3)==2.375
    for i in range(101):
        t=i/100
        assert isclose(mix(t=t)[1],mix()[1])
        assert mix(500,0,t)[1] <= mix()[1] <= mix(500,5,t)[1]
        for s in (0,1,5,20):
            n,x=mix(500,s,t)
            assert isclose(n*x/1000,10+s*t)
            assert isclose(n*(1-x/1000),5000+500*t)


def invalid():
    return mix(500,1,1.1)
