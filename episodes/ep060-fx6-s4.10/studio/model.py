"""Local binary vapour-pressure model. x is always WATER mole fraction.
a is the positive magnitude of d(-ln p_alcohol)/dx. Dimensionless ratios.
"""
from math import exp, log, isclose, expm1, log1p, isfinite


def change(x,a,d):
    if not all(map(isfinite,(x,a,d))) or not (.70<=x<=.85 and 1<=a<=4 and 0<=d<=.02):
        raise ValueError('限用邻瓶教学模型')
    s=a*(1-x)/x
    return s,100*expm1(-a*d),100*expm1(a*(log1p(d/x)-d)),100*s*d


def slopes(x,a):
    return -a,a*(1-x)/x


def peak(x):
    """Separate symmetric one-parameter Margules model, two volatile liquids."""
    if not 0<=x<=1:raise ValueError(x)
    return 10*(1-x)*exp(1.2*x*x),10*x*exp(1.2*(1-x)**2)


def verify():
    for m,want in [(2,(.5,-1.98,.49,.5)),(3,(.75,-2.96,.73,.75))]:
        v=change(.80,m,.01)
        assert tuple(map(lambda t:round(t,2),v))==want
        for j in range(101):
            d=.01*j/100
            x=.80+d
            s,t=slopes(x,m)
            assert abs(s*(1-x)+t*x)<1.e-13
            assert isclose(change(.8,m,d)[2],100*(exp(m*(log(x/.8)-d))-1),abs_tol=1e-10)
    for i in range(1,100):
        x=i/100
        h=1.e-6
        A,B=peak(x)
        C,D=peak(x+h)
        E,F=peak(x-h)
        assert abs(((1-x)*(C-E)/A + x*(D-F)/B)/(2*h))<1e-8
        assert sum(peak(x))<=sum(peak(.5))
        assert (B/(A+B)-x)*(.5-x)>=-1e-10
    assert round(sum(peak(.5)),2)==13.50
    assert isclose(peak(.5)[0],peak(.5)[1])


def invalid():
    return change(0,2,.01)
