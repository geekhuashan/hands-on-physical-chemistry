"""Isothermal hydrostatic column. kPa, metres, absolute kelvin."""
from math import log,exp,isclose,isfinite
R,T,M,G=8.314,293.,.029,9.81
P0,P1=101.30,100.95

def scale(t=T):
    if not isfinite(t) or t<=0: raise ValueError("热力学温度必须是正数")
    return R*t/(M*G)

def height(start=P0,end=P1,t=T):
    if not all(isfinite(v) and v>0 for v in (start,end)):
        raise ValueError("请填写两次正的绝对气压")
    return scale(t)*log(start/end)

def pressure(h,p=P0,t=T):
    if not isfinite(h) or not isfinite(p) or p<=0:
        raise ValueError("请输入有限高度和正的绝对气压")
    return p*exp(-h/scale(t))

def density(p=P0,t=T):
    if not isfinite(p) or p<=0:
        raise ValueError("请输入正的绝对气压")
    return p*1000/(G*scale(t))

def verify():
    assert round(scale())==8563 and round(height(),1)==29.6
    assert round(density(),2)==1.21 and round(G*density(),1)==11.8
    assert isclose(height(P1,P0),-height())
    assert isclose(height(P0,P0),0)
    assert round(height(P1,P1-.05),1)==4.2
    for h in (0,10,1000,2000,-250):
        assert isclose(height(P0,pressure(h)),h,abs_tol=1e-8)
        assert isclose(pressure(h+30)/pressure(h),pressure(30)/P0,rel_tol=1e-12)
    assert height(P0,P1,310)>height()

def invalid():
    return height(0,90)
