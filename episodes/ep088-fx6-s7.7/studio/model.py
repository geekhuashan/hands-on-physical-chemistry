"""Two independent perpendicular harmonic bending modes.

Ground-state-referenced factors, dimensionless. The frequency is the same,
the quantum numbers are independent. Temperatures in K.
"""
from math import exp,expm1,isfinite,isclose,factorial,pi,sqrt


THETA=960.0
K=1.380649e-23
H=6.62607015e-34


def bend(t,theta=THETA):
    if not all(isfinite(x) and x>0 for x in (t,theta)):
        raise ValueError("positive temperatures required")
    x=theta/t
    q=1/-expm1(-x)
    r=exp(-x)
    return r,q,q*q,2*r/(q*q),2*x*x*r*q*q


def sites(j):
    if not isinstance(j,int) or j<0:
        raise ValueError("nonnegative integer")
    return [(j-i,i) for i in range(j+1)]


def partial(t,theta,j):
    r=bend(t,theta)[0]
    sites(j)
    return sum((a+1)*r**a for a in range(j+1))


def counts(s,linear):
    if type(s)!=int or s<=0 or (not linear and s==2):
        raise ValueError("atomicity and geometry")
    nr=(0 if s==1 else 2 if linear else 3)
    return 3,nr,3*s-3-nr


def translation(V,mass,t):
    if not all(isfinite(x) and x>0 for x in (V,mass,t)):
        raise ValueError("positive V, mass, temperature")
    return V*(2*pi*mass*K*t/H**2)**1.5


def verify():
    assert sites(1)==[(1,0),(0,1)]
    assert sites(2)==[(2,0),(1,1),(0,2)]
    assert counts(3,True)==(3,2,4) and counts(3,False)==(3,3,3)
    assert counts(2,True)==(3,2,1) and counts(1,True)==(3,0,0)
    for t,answer in [(300,(1.0425,1.0868,7.501)),(600,(1.253,1.5699,25.720))]:
        r,q,Q,p,c=bend(t)
        assert (round(q,4),round(Q,4),round(100*p,3))==answer
        assert isclose(sum(r**i for i in range(80)),q)
        assert isclose(Q,partial(t,THETA,80))
        for n in range(7):
            assert isclose(partial(t,THETA,n),sum(r**(a+b) for a in range(n+1) for b in range(n-a+1)))
        assert isclose(1-q/Q,r)
        assert isclose(translation(.001,7.3e-26,2*t)/translation(.001,7.3e-26,t),sqrt(8))
    assert round(partial(300,THETA,1),5)==1.08152
    assert isclose(1+.5+.25+.125,1.5*1.25)
    assert 2**2/factorial(2)==2


def invalid():
    return sites(-1)
