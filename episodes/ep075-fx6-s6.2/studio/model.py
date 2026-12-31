"""Infinitesimal tests of three independent exchanges.
T in K, activity dimensionless, pressure difference in MPa,
partial molar volume in cm3/mol. Positive transfer is dilute right to left.
"""
from math import log, isclose, isfinite


def jump(a=.98,b=.99,dp=0.,T=300,vol=18.):
    if not all(isfinite(z) for z in (a,b,dp,T,vol)):raise ValueError("finite")
    if min(a,b,T,vol)<=0 or max(a,b)>1:raise ValueError("activity, temperature or volume")
    return 8.314*T*log(a/b)+dp*vol


def stop(a=.98,b=.99,T=300):
    return -jump(a,b,T=T)/18


def heat(q=10,cold=283.,hot=293.):
    if min(cold,hot)<=0:raise ValueError("temperature")
    return q*(1/cold-1/hot)


def work(v=1,alpha=120,beta=100):
    # dA in mJ for mL and kPa
    return (beta-alpha)*v


def verify():
    assert round(1000*heat(),3)==1.206
    assert heat(10,293)==0 and heat(10,303)<0
    assert work(1)==-20 and work(1,100)==0 and work(-1)==20
    assert round(jump(),2)==-25.32 and round(jump(dp=1),2)==-7.32
    assert round(jump(dp=2),2)==10.68 and isclose(jump(dp=stop()),0,abs_tol=1e-11)
    for a,b in ((.98,.99),(.99,.99),(.99,.98),(.85,1)):
        assert isclose(jump(a,b,stop(a,b)),0,abs_tol=1e-9)
        assert isclose(jump(a,b,1),-jump(b,a,-1))
        assert jump(a,b,stop(a,b)+.01)>0


def invalid():
    return jump(0)
