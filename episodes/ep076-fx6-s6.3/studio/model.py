"""Gibbs' phase rule, water at the triple point; absolute pressures in Pa.
IAPWS SR1-86 (1992 revision), saturation pressure correlation (1).
Temperatures are supplied in degrees Celsius; use Kelvin in the exponent.
"""
from math import exp, isfinite, isclose

T0 = .01


def psat(t):
    if not isfinite(t) or not .01 <= t <= 10.00000001:
        raise ValueError("water example is limited to the illustrated interval")
    temp=t+273.15
    q=1-temp/647.096
    s=(-7.85951783*q+1.84408259*q**1.5-11.7866497*q**3+
       22.6807411*q**3.5-15.9618719*q**4+1.80122502*q**7.5)
    return 22064000*exp(647.096/temp*s)


def left(progress):
    if not 0<=progress<=1: raise ValueError("melt interval")
    return 30-20*progress,70+20*progress,T0,psat(T0)


def right(progress):
    if not 0<=progress<=1: raise ValueError("heating interval")
    t=T0+9.99*progress
    return t,psat(t)


def freedoms(s,phases,r=0,extra=0,fixed=0):
    if any(type(i) is not int or i<0 for i in (s,phases,r,extra,fixed)):
        raise ValueError("integer count required")
    if phases<1 or s<=r+extra: raise ValueError("species and phases")
    f=s-r-extra+2-phases-fixed
    if f<0:raise ValueError("incompatible independent conditions")
    return f


def verify():
    assert isclose(psat(.01),611.657,abs_tol=.001)
    assert isclose(psat(10),1228.112,abs_tol=.001)
    assert isclose(psat(5.005),872.835,abs_tol=.001)
    assert round(psat(10)/psat(.01),2)==2.01
    assert all(right((i+1)/80)[1]>right(i/80)[1] for i in range(80))
    for i in range(101):
        ice,water,t,p=left(i/100)
        assert ice>0 and water>0 and isclose(ice+water,100)
        assert t==T0 and p==psat(T0)
    assert [freedoms(1,k) for k in (1,2,3)]==[2,1,0]
    assert freedoms(2,2)==2 and freedoms(2,2,fixed=1)==1
    assert freedoms(3,1,1,1)==2 and freedoms(3,3,1)==1
    assert (3-1)*2==4


def invalid():
    return freedoms(1,4)
