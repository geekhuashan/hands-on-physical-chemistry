"""Local finite additions and a separate binary molar-volume illustration."""
from math import isfinite, isclose, sqrt


def needle(dn):
    if not 0<=dn<=.01:
        raise ValueError("加量只限 0 到 0.010 mol")
    return 54*dn+10*dn**2,54+10*dn


def intercept(x, n=1):
    if not (0<=x<=1 and isfinite(n) and n>0):
        raise ValueError("摩尔分数在 0 到 1 之间，总量为正")
    v=18+30*x-10*x*x
    slope=30-20*x
    return v,slope,v-x*slope,v+(1-x)*slope,n*v


def bromide(b):
    # The basis is exactly 1 kg of water. Concentration is in mol/kg.
    v=1002.93+23.189*b+2.197*b**1.5-.178*b*b
    salt=23.189+1.5*2.197*sqrt(b)-.356*b
    return salt,(v-b*salt)*.018015


def verify():
    assert isclose(63.35+50.2-109.43,4.12)
    assert isclose(needle(.01)[0],.541)
    assert isclose(needle(.005)[0],.27025)
    assert needle(0)[1]==54
    assert needle(.005)[0] < needle(.01)[0]/2
    for i in range(101):
        x=i/100
        v,s,a,b,total=intercept(x,4)
        assert isclose((1-x)*a+x*b,v)
        assert isclose(a,18+10*x*x)
        assert isclose(b,38+10*(1-x)**2)
        assert isclose(total,4*v)
        assert isclose((1-x)*20*x,x*20*(1-x))
        h=1e-5
        plus=intercept((x+h)/(1+h),1+h)[-1]
        assert abs((plus-v)/h-b)<.00011
    assert all(isclose(k,z) for k,z in zip(intercept(.4),(28.4,22,19.6,41.6,28.4)))
    for n,ans in [(.25,[24.748,18.066]),(.5,[25.341,18.062])]:
        assert [round(t,3) for t in bromide(n)]==ans


def invalid():
    return intercept(1.1)
