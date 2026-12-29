"""Pure nitrogen illustration. Numerical coexistence by Maxwell equal areas.
Volumes in units b, pressure in MPa, temperature in kelvin. Not property data.
"""
from math import log,isfinite,isclose
from functools import lru_cache
A,B,R=.137,.0000387,8.314
TC=8*A/(27*R*B)
PC=A/(27*B**2)*1e-6
VC=3*B
COLD,HOT=110.,298.

def raw(v,t):
    if v<=1 or t<=0 or not isfinite(v*t):
        raise ValueError("需要 Vₘ/b > 1 和 T > 0")
    return PC*(8*t/TC/(v-1)-27/v**2)

@lru_cache(None)
def coexistence(t=COLD):
    """Solve the saturation pressure using the area in LINEAR p vs V, not log p."""
    if not 92<=t<TC: raise ValueError("本演示在 92 K 至临界温度以下计算两相")
    def bisect(f,lo,hi):
        sign=f(lo)<0
        for _ in range(63):
            mid=(lo+hi)/2
            if (f(mid)<0)==sign:lo=mid
            else:hi=mid
        return (lo+hi)/2
    def slope(v):return -8*(t/TC)/(v-1)**2+54/v**3
    low=bisect(slope,1.00001,3)
    high=bisect(slope,3,40)
    def limits(p):
        a=bisect(lambda v:raw(v,t)-p,1.00001,low)
        b=bisect(lambda v:raw(v,t)-p,high,1+8*PC*t/(TC*p))
        return a,b
    def area(p):
        a,b=limits(p)
        return PC*(8*t/TC*log((b-1)/(a-1))+27*(1/b-1/a))-p*(b-a)
    p=bisect(area,max(.0001,raw(low,t)),raw(high,t))
    a,b=limits(p)
    return a,b,p

LIQ,GAS,PSAT=coexistence()
def state(v,t=COLD):
    if not (92<=t and isfinite(t)): raise ValueError("不在计算温区")
    pressure=raw(v,t)
    if t>=TC:return pressure,0.,0.
    a,b,p=coexistence(t)
    if v>=b:return pressure,0.,0.
    if v<=a:return pressure,1.,1.
    x=(b-v)/(b-a)
    return p,x,x*a/v

def verify():
    assert round(TC,1)==126.2 and round(PC,2)==3.39
    assert isclose(raw(3,TC),PC)
    assert isclose(LIQ,1.7189518,abs_tol=1e-6) and isclose(GAS,8.28246336,abs_tol=1e-7)
    assert round(PSAT,2)==1.91
    p,x,f=state((LIQ+GAS)/2)
    assert isclose(x,.5) and round(f,2)==.17
    assert (state(1.61)[1],state(11)[1],state(1.61,HOT)[1])==(1,0,0)
    width=[]
    for t in (105,110,115,120,124,126):
        a,b,p=coexistence(t)
        width.append(b-a)
        assert isclose(raw(a,t),p) and isclose(raw(b,t),p)
        assert a<3<b and p<PC
        dx=(b-a)/5000
        assert abs(sum((raw(a+(i+.5)*dx,t)-p)*dx for i in range(5000)))<.00005
    assert width==sorted(width,reverse=True)

def invalid():
    return coexistence(HOT)
