"""Single-site canonical distribution. Energies divided by k_B are in K."""
from itertools import product
from math import exp, isclose, isfinite, log

GAP=600*log(2)


def site(T,g=1,theta=GAP,shift=0):
    if not all(map(isfinite,(T,theta,shift))) or T<=0 or theta<0 or shift<0:
        raise ValueError("positive absolute temperature, nonnegative gap and offset")
    if type(g)!=int or g<1:
        raise ValueError("positive integer multiplicity")
    r=exp(-theta/T)
    q=(1+g*r)*exp(-shift/T)
    p=g*r/(1+g*r)
    return r,q,p,shift+theta*p,(theta/T)**2*p*(1-p)


def products(xs,ys):
    return tuple(a*b for a,b in product(xs,ys))


def verify():
    for T,g,w,z,prob in ((300,1,.25,1.25,.2),(600,1,.5,1.5,1/3),
                          (600,3,.5,2.5,.6),(300,3,.25,1.75,3/7)):
        r,q,p,u,c=site(T,g)
        assert all(isclose(a,b) for a,b in zip((r,q,p),(w,z,prob)))
        assert isclose(p+1/q,1)
        assert isclose(u/GAP,p)
        assert c>0
    for t in (100,150,300,405,600,900):
        for g in (1,2,3,6):
            a=site(t,g)
            b=site(t,g,shift=GAP)
            assert a[2]==b[2] and a[4]==b[4]
            assert isclose(a[1]*a[0],b[1]) and isclose(a[3]+GAP,b[3])
            h=.001
            lo,hi=site(t-h,g),site(t+h,g)
            assert isclose((hi[3]-lo[3])/(2*h),a[4],rel_tol=1e-7)
            assert isclose(t*t*(log(hi[1])-log(lo[1]))/(2*h),a[3],rel_tol=1e-7)
    assert products([1,.5],[1,.5])==(1,.5,.5,.25)
    assert sum(products([1,.5],[1,.5]))==1.5**2
    assert sum(products([1,.5],[1,.5,.25]))==1.5*1.75
    assert sum(products([1,.5],[1,.5,.25])[:-1])==2.5
    assert site(300)[4]>site(600)[4]


def invalid():
    return site(0)
