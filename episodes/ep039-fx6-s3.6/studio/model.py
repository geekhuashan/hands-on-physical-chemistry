"""Reversible heat on a T–S diagram. J, K, kPa and mL unless marked."""
from math import log, isclose, isfinite


def syringe(v):
    if not isfinite(v) or not 50<=v<=60:
        raise ValueError("示例只画 50 到 60 mL")
    return 6000/v,6*log(60/v),.120*(60-v)


def rectangle(h,c,span):
    if not (h>=c>0 and span>0 and all(map(isfinite,(h,c,span)))):
        raise ValueError("按上、下温度和正熵跨度输入")
    return h*span,-c*span,(h-c)*span,100*(h-c)/h


def verify():
    p,a,b=syringe(50)
    assert syringe(60)==(100,0,0)
    assert p==120 and round(a,2)==1.09 and isclose(b,1.20)
    assert round(a/300*1000,2)==3.65 and (b-a)/300>0
    assert rectangle(400,300,1)==(400,-300,100,25)
    for i in range(101):
        v=60-i/10
        p,x,y=syringe(v)
        assert 100<=p<=120 and 0<=x<=y+1.e-12
    assert rectangle(600,300,2)==(1200,-600,600,50)


def invalid():
    return rectangle(300,400,1)
