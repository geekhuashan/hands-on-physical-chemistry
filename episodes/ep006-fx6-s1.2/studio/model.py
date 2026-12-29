"""Extrapolation from invented p,V observations. Pressure in kPa, volume in L."""
from math import isclose,isfinite

R=8.314462618
N,T=.0100,300.
POINTS=((20.,1.2465),(40.,.6225),(80.,.3075))

def y(p,v,n=N,t=T):
    if not all(isfinite(k) and k>0 for k in (p,v,n,t)):
        raise ValueError("只对正压、正体积的点进行外推")
    return p*v/(n*t)

def intercept(a,b):
    p1,v1=a
    p2,v2=b
    if not p2>p1:
        raise ValueError("第二点压强要更高")
    slope=(y(p2,v2)-y(p1,v1))/(p2-p1)
    return y(p1,v1)-slope*p1

def demo(p):
    """Interpolant connecting the three exercises and the known intercept, not an EOS."""
    if not 0<=p<=80:
        raise ValueError("示意曲线只画到八十千帕")
    base=8.293333333333334
    return base+.0015*p-p*p/30000+(R-base)*(1-p/20)*(1-p/40)*(1-p/80)

def verify():
    a,b,c=POINTS
    assert isclose(y(*a),8.31) and isclose(y(*b),8.30) and isclose(y(*c),8.20)
    assert isclose(intercept(a,b),8.32)
    assert isclose(intercept(a,c),8.31+.11/3)
    assert all(isclose(demo(p),y(p,v)) for p,v in POINTS)
    assert isclose(demo(0),R)
    assert isclose(intercept((10,N*R*T/10),(35,N*R*T/35)),R)

def invalid():
    return intercept(POINTS[0],POINTS[0])
