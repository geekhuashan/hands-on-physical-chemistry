"""Partition of a single dilute species, no reaction, no third phase.
Volumes in mL, amounts in micromoles and concentrations in micromol/L.
D is c_oil/c_water, the reciprocal of the water/extractant convention.
"""
from math import isclose, isfinite, log, exp


def left(oil=20, stages=1, D=4, water=100, amount=14):
    if not all(map(isfinite,(oil,D,water,amount))) or min(water,D)<=0 or min(oil,amount)<0:
        raise ValueError("正的水量和分配系数，非负油量及溶质总量")
    if type(stages)!=int or stages<1:
        raise ValueError("分批数只能是正整数")
    return amount*(water/(water+D*oil/stages))**stages


def equilibrium(oil=10, amount=14):
    q=left(oil,amount=amount)
    return q*10,q*40,q,amount-q


def path_to_equilibrium(oil, u):
    c=equilibrium(oil)[0]
    w=140+(c-140)*u
    return w,(140-w)*100/oil


def compare():
    return (1-left(20,2)/left(20))*100


def verify():
    assert [round(t,2) for t in equilibrium(10)]==[100,400,10,4]
    assert [round(t,2) for t in equilibrium(20)]==[77.78,311.11,7.78,6.22]
    assert [round(t,2) for t in equilibrium(10,10)]==[71.43,285.71,7.14,2.86]
    assert round(compare(),2)==8.16
    for i in range(101):
        u=i*.01
        for oil in [10,20]:
            w,o=path_to_equilibrium(oil,u)
            assert isclose(.1*w+.001*oil*o,14)
            assert o-4*w<=1e-8
        v=1+3*u
        gap=log(4*(14-v)*.01/(v*.1))
        assert gap>-1e-10
    for n in range(1,100):
        assert left(20,n)>left(20,n+1)>14*exp(-.8)
        assert isclose(left(20,n),14*(.25*100/(.25*100+20/n))**n)
    assert isclose(left(20,2),left(10,amount=left(10)))
    assert isclose(left(0),14)


def invalid():
    return left(10,0)
