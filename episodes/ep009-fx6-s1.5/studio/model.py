"""Nitrogen. v in m/s, E in zeptojoules. Both densities integrate to one."""
from math import pi,sqrt,exp,erfc,isclose,isfinite
K=1.38e-23
M=4.65e-26
ZJ=1e-21

def theta(t):
    if not isfinite(t) or t<=0: raise ValueError("温度须是正的开尔文温度")
    return K*t/ZJ

def energy(v):
    if v<0 or not isfinite(v):raise ValueError("需要非负且有限的速率")
    return .5*M*v**2/ZJ

def speed(e):
    if e<0 or not isfinite(e):raise ValueError("需要非负且有限的动能")
    return sqrt(2*e*ZJ/M)

def fv(v,t=300):
    peak=speed(theta(t))
    return 4/sqrt(pi)*v**2/peak**3*exp(-energy(v)/theta(t))

def fe(e,t=300):
    k=theta(t)
    if e<0 or e==float("inf"):return 0.
    if not isfinite(e):raise ValueError("动能无效")
    return 2/sqrt(pi)*sqrt(e/k)*exp(-e/k)/k

def tail(e,t=300,dimensions=3):
    """P(E >= e), including the part outside the graph. Energy in zJ."""
    z=e/theta(t)
    if z<0 or not isfinite(z):
        raise ValueError("能量门槛应非负且有限")
    if dimensions==2:
        return exp(-z)
    if dimensions==3:
        return erfc(sqrt(z))+2*sqrt(z/pi)*exp(-z)
    raise ValueError("这里只比较二、三维")

def verify():
    assert round(100*tail(8.28),2)==26.15
    assert round(100*tail(8.28,600),2)==57.24
    assert isclose(tail(8.28,300,2),exp(-2))
    assert isclose(theta(300),4.14) and isclose(theta(600),8.28)
    assert round(speed(theta(300)))==422 and round(speed(theta(600)))==597
    assert round(speed(theta(300)/2))==298
    assert isclose(energy(605)-energy(595),2*(energy(305)-energy(295)))
    for t in (300,600):
        e=theta(t)/2
        assert fe(e,t)>max(fe(e-.1,t),fe(e+.1,t))
        for v in (10,298,422,597,800):
            assert isclose(fv(v,t),fe(energy(v),t)*M*v/ZJ)
        de=0.02
        assert isclose(sum(fe((i+.5)*de,t)*de for i in range(10000)),1,abs_tol=5e-5)

def invalid():
    return theta(0)
