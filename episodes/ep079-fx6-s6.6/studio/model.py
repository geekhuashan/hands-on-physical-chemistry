"""Mass fractions in one ternary diagram. No volumetric additivity.
The curved boundary is an illustrative interpolation, not property data.
"""
from math import isfinite, isclose, sqrt

def norm(values):
    a=tuple(values)
    if len(a)!=3 or not all(isfinite(x) and x>=0 for x in a) or sum(a)<=0:
        raise ValueError('three nonnegative masses with positive total')
    return tuple(x/sum(a) for x in a)


def mix3(a,b,u):
    if not 0<=u<=1:raise ValueError("mixing fraction")
    return tuple((1-u)*x+u*y for x,y in zip(norm(a),norm(b)))


def recipe(orig=100,water=0,glycerol=0):
    if orig<=0 or water<0 or glycerol<0:
        raise ValueError("positive feed and nonnegative additions")
    return norm((.6*orig+water,.3*orig+glycerol,.1*orig))


def coord(z):
    a,b,c=norm(z)
    return a*.5+c, a*sqrt(3)/2


def boundary(s):
    """Coordinate s runs across the base. Opposite signs form tie pairs."""
    if not -1<=s<=1:raise ValueError("binodal parameter")
    a=25/64*(1-s*s)*(1+s)
    b=.5*(1-a)-.015-49*s/120
    return a,b,1-a-b


def tie(t=.6):
    if not 0<=t<=1:raise ValueError("tie parameter")
    return boundary(-t),boundary(t)


def split(total=150,extract=1/3):
    a,b=tie()
    z=mix3(a,b,extract)
    if total<=0 or not isfinite(total):raise ValueError('total')
    return z,tuple(x*total*(1-extract) for x in a),tuple(x*total*extract for x in b)


def same(a,b):
    return all(isclose(x,y,abs_tol=1e-10) for x,y in zip(a,b))


def verify():
    assert same(recipe(),(.6,.3,.1))
    assert same(recipe(100,20),(2/3,.25,1/12))
    assert same(recipe(100,0,20),(.5,5/12,1/12))
    assert same(recipe(100,60,40),(.6,.35,.05))
    assert same(recipe(100,10,10),mix3(recipe(100,0,20),recipe(100,20),.5))
    assert same(tie()[0],(.1,.68,.22)) and same(tie()[1],(.4,.04,.56))
    z,r,e=split()
    assert same(z,norm((30,70,50))) and same(r,(10,68,22)) and same(e,(20,2,28))
    assert same(tie(0)[0],tie(0)[1])
    for i in range(101):
        t=i/100
        p,q=tie(t)
        assert min(p+q)>=0 and same(p,norm(p)) and same(q,norm(q))
        x,y=coord(p)
        X,Y=coord(q)
        assert isclose(X-x,49*t/60,abs_tol=1e-10)
        for j in range(21):
            f=j/20
            z=mix3(p,q,f)
            assert same(coord(z),((1-f)*x+f*X,(1-f)*y+f*Y))
            assert boundary(t*(2*f-1))[0]>=z[0]-1e-10
        for k in (0,1):
            w=recipe(100,(1-k)*20*t,k*20*t)
            assert same(w,mix3(recipe(),(1-k,k,0),t/(5+t)))


def invalid():
    return norm((0,0,0))
