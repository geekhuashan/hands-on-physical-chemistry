"""An ordered four-coin sample space and a fixed-energy counterexample."""
from itertools import product, permutations
from math import comb, isclose, isfinite, sqrt

ALBUM=tuple(product((1,0),repeat=4))
COLUMNS=tuple(tuple(r for r in ALBUM if sum(r)==k) for k in range(5))
SITES=tuple(r for r in product((1,0),repeat=3) if sum(r)==2)


def probability(n=4,k=2,p=.5):
    """Multiplicity, a specified pattern, whole class, all copying one coin."""
    if type(n)!=int or type(k)!=int or not 1<=n<=30 or not 0<=k<=n or not isfinite(p) or not 0<=p<=1:
        raise ValueError('coin counts or probability')
    ways=comb(n,k)
    photo=p**k*(1-p)**(n-k)
    return ways,photo,ways*photo,(p if k==n else 1-p if k==0 else 0.)


def spread(n,p=.5):
    if type(n)!=int or n<1 or not 0<=p<=1:raise ValueError('parameters')
    s=sqrt(n*p*(1-p))
    return n*p,s,100*s/n


def potential(r):
    """External repositioning. Energies in a common arbitrary unit."""
    if not 1<=r<=2:raise ValueError('range')
    return -1/r


def verify():
    assert len(set(ALBUM))==16
    assert [len(v) for v in COLUMNS]==[1,4,6,4,1]
    assert len(set(permutations((0,1,2))))==6
    assert len(set(permutations((1,1,1))))==1
    assert len(SITES)==3 and sum(s[0] for s in SITES)==2
    assert probability()==(6,1/16,3/8,0)
    assert probability(4,4)==(1,1/16,1/16,.5)
    assert spread(25)==(12.5,2.5,10)
    assert spread(100)==(50,5,5)
    assert isclose(probability(4,2,.6)[2],.3456)
    for n in range(1,31):
        for p in [0,.25,.5,.6,.95,1]:
            a=[probability(n,k,p) for k in range(n+1)]
            assert sum(x[0] for x in a)==2**n
            for i in (2,3):
                assert isclose(sum(x[i] for x in a),1.)
                assert isclose(sum(k*x[i] for k,x in enumerate(a)),n*p,abs_tol=1.e-10)
    assert potential(1)==-1 and potential(2)==-.5


def invalid():
    return probability(4,5)
