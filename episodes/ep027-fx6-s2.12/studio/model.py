"""Hess cycle using the rounded illustrative values in the text (kJ)."""
from math import isclose, isfinite


def route(sugar=1,vapour_percent=0,latent=44):
    if (not all(isfinite(z) for z in [sugar,vapour_percent,latent]) or
        sugar<0 or not 0<=vapour_percent<=100 or latent<0):
        raise ValueError("请检查葡萄糖的量和气态水占比")
    ab=-69.1*sugar
    bc=2*sugar*(-1366.8)
    lift=6*sugar*vapour_percent/100*latent
    return ab+bc+lift,-ab-bc-lift,lift


def verify():
    assert route()==(-2802.7,2802.7,0)
    assert route(1,100)==(-2538.7,2538.7,264)
    for f in range(101):
        h,q,lift=route(2,f)
        assert isclose(h,-5605.4+.06*2*f*44)
        assert isclose(q+lift,5605.4)


def invalid():
    return route(1,101)
