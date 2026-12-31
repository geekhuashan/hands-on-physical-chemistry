"""Isothermal, isobaric mixing. Amounts in mol, temperature in K, energy in J."""
from math import log, isclose, isfinite

R=8.314
T=298.


def potential(x,t=T):
    if not (0<x<=1 and isfinite(t) and t>0):
        raise ValueError('组成须大于零、不超过一，温度须为正')
    return R*t*log(x)


def part(x):
    return x*log(x) if x else 0.


def mixing(x,n=1.,t=T):
    if not (0<=x<=1 and isfinite(n) and n>0 and isfinite(t) and t>0):
        raise ValueError('检查摩尔分数、用量和绝对温度')
    s=-n*R*(part(x)+part(1-x))
    return s,-t*s


def vessel(p,u):
    # Left and right chambers have respectively 1-p and p mol at all stages.
    if not (0<p<1 and 0<=u<=1):raise ValueError('检查初始比例和交换程度')
    l=p*u
    r=1-(1-p)*u
    return l,r,mixing(l,1-p)[1]+mixing(r,p)[1]


def verify():
    assert round(mixing(.5)[1])==-1717
    assert round(mixing(.5)[0],2)==5.76
    assert round(mixing(.1)[1])==-805
    assert round(mixing(.01)[1])==-139
    assert round(potential(.01)*.01)==-114
    assert round(potential(.99)*.99,1)==-24.7
    assert mixing(0)==mixing(1)==(0,0)
    assert isclose(mixing(.5)[0],R*log(2))
    for i in range(1,100):
        x=i/100
        s,dg=mixing(x)
        assert abs(s-mixing(1-x)[0])<1e-10
        assert isclose(dg,x*potential(x)+(1-x)*potential(1-x))
        assert -dg<=T*mixing(.5)[0]+1e-8 and dg<0
        assert isclose(mixing(x,3)[1],3*dg)
        a=0
        for j in range(101):
            l,r,v=vessel(x,j/100)
            assert isclose(l*(1-x)+r*x,x)
            assert a+1e-8>=v>=dg-1e-8
            a=v
        assert isclose(a,dg)


def invalid():
    return potential(0)
