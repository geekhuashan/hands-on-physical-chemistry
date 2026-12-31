"""Cross derivatives of G and small-step estimates. mL times MPa equals J."""
from math import isclose, log, isfinite

R = 8.314


def pressure_entropy(dv,dt,dp):
    if not all(map(isfinite,(dv,dt,dp))) or dt<=0:
        raise ValueError("升温差须为正")
    return -dv/dt*dp


def ammonia(t):
    a,b,c=-32.8865,.0384,-.000010999
    h=-45900-a*298-b*298**2/2-c*298**3/3
    def part(y):
        return h-a*y*log(y)-b*y**2/2-c*y**3/6
    i=(-16400-part(298))/298
    return part(t)+i*t


def verify():
    assert pressure_entropy(.2,1,1)==-.2
    assert pressure_entropy(-.1,1,1)==.1
    assert pressure_entropy(.10,2,.5)==-.025
    assert isclose(ammonia(298),-16400)
    assert round(ammonia(1000)/1000,1)==61.8
    assert round(.2006/13500*1e7)==149
    for i in range(-12,13):
        b=i/20
        # G = G0 - S0*dT + V0*dp + b*dT*dp plus single-variable terms.
        def g(t,p):
            return 402-90*t+1000*p+b*t*p-.02*p**2-.15*t**2
        for dt,dp in ((1,1),(.5,1.75),(.1,.2)):
            mixed=g(dt,dp)-g(dt,0)-g(0,dp)+g(0,0)
            assert isclose(mixed/dt/dp,b,abs_tol=1e-10)
            assert isclose(-mixed/dt,pressure_entropy(b*dt,dt,dp),abs_tol=1e-10)
    assert round(.001*R*300*log(1.25),3)==.557
    assert round(.001*R*310*log(1.25),3)==.575


def invalid():
    return pressure_entropy(.2,0,1)
