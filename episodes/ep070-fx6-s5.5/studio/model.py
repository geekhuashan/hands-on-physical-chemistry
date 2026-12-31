"""Simultaneous equilibrium with one shared feed, plus two textbook checks.

Amounts use mmol in the teaching example. The diagram knots below are
visual estimates of cumulative mole fractions from figure 5.4, not data
for process design. Linear interpolation stays within the drawn bands.
"""
from math import exp, isfinite, isclose, sqrt


def single(n,k):
    if not all(map(isfinite,(n,k))) or min(n,k)<=0:raise ValueError('positive input')
    return n/(1+k),n*k/(1+k)


def shared(n=12,k=3,l=2):
    if not all(map(isfinite,(n,k,l))) or min(n,k,l)<=0:raise ValueError('positive input')
    a=n/(1+k+l)
    return a,k*a,l*a


def extents(x,y,n=12):
    if not all(map(isfinite,(n,x,y))) or n<=0 or min(x,y)<0 or x+y>n:raise ValueError('outside material balance')
    return n-x-y,x,y


def chain(k1=.00154,k2=10.6):
    if not all(map(isfinite,(k1,k2))) or min(k1,k2)<=0:raise ValueError("positive constants")
    a,b=0.,1.
    for _ in range(65):
        x=(a+b)/2
        # 0 <= y <= x/2 selects the smaller root in the book example.
        u=1-x
        c=u+4*k2*x
        y=2*k2*x*x/(c+sqrt(u*u+8*u*k2*x+4*k2*x*x))
        if (x-2*y)*x<k1*u*(u+y):a=x
        else:b=x
    return x,y,x-2*y


KNOTS=[(200,0,.11,.78),(300,.01,.18,.77),(400,.03,.24,.76),
       (500,.05,.30,.76),(600,.07,.35,.77),(700,.10,.39,.78),
       (800,.13,.42,.80),(900,.16,.44,.81),(1000,.19,.46,.83),
       (1100,.21,.475,.84),(1200,.23,.48,.85),(1300,.24,.50,.85),
       (1400,.25,.52,.85),(1500,.255,.54,.86),(1600,.26,.56,.86),
       (1700,.26,.575,.86)]


def bounds(t):
    if not 200<=t<=1700:raise ValueError('outside figure')
    for a,b in zip(KNOTS,KNOTS[1:]):
        if a[0]<=t<=b[0]:
            r=(t-a[0])/(b[0]-a[0])
            return [0]+[x+r*(y-x) for x,y in zip(a[1:],b[1:])]+[1]


def bands(t):
    k=bounds(t)
    return tuple(b-a for a,b in zip(k,k[1:]))


def verify():
    assert shared()==(2,6,4)
    assert single(12,3)==(3,9) and single(12,2)==(4,8)
    for n in [1,12,24,48]:
        for k,l in [(3,2),(.1,12),(12,.1),(12,12)]:
            a,b,c=shared(n,k,l)
            assert isclose(a+b+c,n) and isclose(b/a,k) and isclose(c/a,l)
            assert isclose(extents(b,c,n)[0],a)
    x,y,w=chain()
    assert 0<w<x<1 and 0<y<x/2
    assert isclose(w*x/((1-x)*(1-x+y)),.00154)
    assert isclose(y*(1-x+y)/w**2,10.6)
    assert round(x,3)==.048 and round(y,4)==.0094
    for t in range(200,1701):
        v=bands(t)
        assert min(v)>=0 and isclose(sum(v),1)
    for t,r in [(600,[7,28,42,23]),(1200,[23,25,37,15])]:
        assert [round(i*100) for i in bands(t)]==r
    assert round(exp(2000/(8.314*298)),2)==2.24
    assert round(exp(4000/(8.314*298)),2)==5.03


def invalid():
    return extents(9,8)
