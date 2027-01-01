"""Fu et al. 6th ed. Example 6.1; mass-specific properties, SI.
Local linearization near normal pressure. Saturation-pressure estimates
elsewhere use ideal vapor and constant molar enthalpy, not ice data.
"""
from math import exp, log, isclose, isfinite

T0=273.2
H=333400.
ICE=916.7
WATER=999.8
DV=1/WATER-1/ICE
DS=H/T0
SLOPE=DV/DS


def load(force=4,area=1.):
    """Extra pressure in Pa for force in N and area in cm2."""
    if not all(isfinite(v) for v in (area,force)) or force<0 or area<=0:
        raise ValueError("load and contact area")
    return force*1e4/area


def shift(force=4,area=1.,control=False):
    """K, control swaps only the sign, with no claim of real properties."""
    return SLOPE*load(force,area)*(-1 if control else 1)


def diff(cooling=0.):
    """liquid less ice, J/kg using local slopes. Cooling in K."""
    return DV*load()+DS*cooling


def steam(c):
    if not 80<=c<=100:raise ValueError("illustrated range")
    return 101.325*exp(40650/8.314*(1/373.15-1/(c+273.15)))


def boil(p):
    if p<=0:raise ValueError("positive pressure")
    return 1/(1/373.15-8.314/40650*log(p/101.325))-273.15


def verify():
    assert round(DV*1.e6,2)==-90.67 and round(DS,2)==1220.35
    assert round(SLOPE*1.e6,4)==-.0743
    assert load(2)==20000 and load(4)==40000
    assert round(1000*shift(2),3)==-1.486 and round(1000*shift(),3)==-2.972
    assert round(diff(),3)==-3.627 and isclose(diff(-shift()),0,abs_tol=1e-10)
    assert round(steam(90),3)==70.635 and round(boil(80),2)==93.39
    for j in range(51):
        f=.08*j
        assert shift(f)==-shift(f,control=True)
        assert isclose(boil(steam(80+j*.4)),80+j*.4,abs_tol=1.e-8)


def invalid():
    return load(1,0)
