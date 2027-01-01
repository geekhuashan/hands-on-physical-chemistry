"""Two isobaric, one-mole teaching models, no field or other work.
Local, piecewise constant Cp.  All temperatures in K, energy in J.
The two states at Tc in a first-order transition refer to opposite limits.
"""
from math import log, isclose, isfinite

TC=300.
S0=10.
H0=3000.


def heat(h=1,cold=8,latent=30):
    if not all(isfinite(x) for x in (h,cold,latent)) or h<0 or cold<=0 or latent<0:
        raise ValueError('width, Cp or latent heat')
    return h*(cold+5)+latent,h*(cold+5)


def state(T,first=True,upper=None):
    """H, S, mu, Cp on either side. V is drawn only schematically."""
    if not 295<=T<=305:raise ValueError('local temperature range')
    if upper is None:
        if T==TC:raise ValueError('specify the limiting side at Tc')
        upper=T>TC
    if T!=TC and bool(upper)!=(T>TC):raise ValueError('wrong branch')
    cp=5 if upper else 8
    latent=30 if first and upper else 0
    h=H0+latent+cp*(T-TC)
    s=S0+latent/TC+cp*log(T/TC)
    return h,s,h-T*s,cp


def residual(T,first=True,upper=None):
    """Subtract tangent of low-temperature branch at Tc."""
    return state(T,first,upper)[2]+S0*(T-TC)


def ordered(T):
    if not 295<=T<=305:raise ValueError('temperature')
    return max(0,(TC-T)/5)**.5


def verify():
    assert heat()==(43,13) and heat(.5)==(36.5,6.5)
    assert heat(0)==(30,0) and heat(.25,11)==(34,4)
    for first in (True,False):
        a,b=(state(TC,first,hot) for hot in (False,True))
        assert isclose(a[2],b[2],abs_tol=1.e-9)
        assert isclose(b[0]-a[0],TC*(b[1]-a[1]))
        assert (a[3],b[3])==(8,5)
        for j in range(51):
            h=j/10
            left=state(TC-h,first,False)
            right=state(TC+h,first,True)
            assert isclose(right[0]-left[0],heat(h)[0 if first else 1],abs_tol=1.e-8)
        for T in (296,299,299.99,300.01,301,304):
            u=.001
            a=state(T-u,first)
            b=state(T+u,first)
            h,s,g,c=state(T,first)
            assert isclose(-(b[2]-a[2])/(2*u),s,rel_tol=1.e-8)
            assert isclose(T*(b[1]-a[1])/(2*u),c,rel_tol=1.e-8)
    assert ordered(295)==1 and ordered(300)==ordered(305)==0


def invalid():
    return heat(-1)
