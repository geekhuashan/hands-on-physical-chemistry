"""One central 12–6 pair. Centre distance in nm, U in zJ, radial F in pN."""
from math import isfinite,isclose

SIGMA,EPS=.30,1.
EQ=2**(1/6)*SIGMA
def pair(r,s=SIGMA,e=EPS):
    if not all(isfinite(k) and k>0 for k in (r,s,e)):
        raise ValueError("中心距和两个势参数须为正")
    q=(s/r)**6
    return 4*e*(q*q-q),24*e*(2*q*q-q)/r

def verify():
    assert pair(SIGMA)==(0,80)
    u,f=pair(EQ)
    assert isclose(u,-EPS) and abs(f)<1e-11 and round(EQ,3)==.337
    assert pair(.31)[1]>0 and pair(.36)[1]<0
    assert round(pair(.6)[1],2)==-.61 and round(pair(1.2)[1],4)==-.0049
    assert round(pair(1.2)[1]/pair(.6)[1]*100,2)==.81
    for r in (.29,.3,.34,.5,.6,1.2):
        h=1e-6
        slope=(pair(r+h)[0]-pair(r-h)[0])/(2*h)
        assert isclose(-slope,pair(r)[1],rel_tol=1e-6)
    assert abs(pair(100)[0])<1e-12

def invalid():
    return pair(0)
