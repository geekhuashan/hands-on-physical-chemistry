"""A nondegenerate two-state system. Energies and heat refer to one unit, in zJ."""
from math import exp, isclose, isfinite

K=.0138


def high(t,gap=4.14):
    if not 0<t or not 0<gap or not all(map(isfinite,[t,gap])):
        raise ValueError("绝对温度和能隙须为正")
    weight=exp(-gap/K/t)
    return weight/(1+weight)


def change(start=300,end=315,gap=4.14):
    a,b=high(start,gap),high(end,gap)
    return a,b,100*(b-a),gap*(b-a)


def verify():
    assert isclose(high(300),1/(1+exp(1)))
    assert round(change()[3],3)==.039
    assert round(change(end=330)[3],3)==.076
    for t in range(280,341):
        a,b,_,q=change(end=t)
        assert 0<a<.5 and 0<b<.5
        assert isclose(q,-change(t,300)[3])
        assert high(t+1)>high(t)


def invalid():
    return high(0)
