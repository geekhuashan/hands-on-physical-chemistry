"""Independent, distinguishable two-state choices. Count before normalising."""
from math import comb, log, isclose, log1p, expm1


def mass(n,k):
    if type(n)!=int or type(k)!=int or not (1<=n<=800 and 0<=k<=n):
        raise ValueError("请指定总数和左侧颗数")
    return comb(n,k)/2**n


def range_p(n,lo,hi):
    if not (0<=lo<=hi<=n):
        raise ValueError("区间应在盒内")
    return sum(comb(n,k) for k in range(lo,hi+1))/2**n


def groups():
    return [[code for code in range(16) if code.bit_count()==j] for j in range(4,-1,-1)]


def lab(half,width,flips):
    n=2*half
    p=mass(n,n)
    near=range_p(n,max(0,half-width),min(n,half+width))
    return 100*mass(n,half),100*near,-100*expm1(flips*log1p(-p)),log(comb(n,half))


def verify():
    g=groups()
    assert [len(x) for x in g]==[1,4,6,4,1]
    assert sorted(sum(g,[]))==list(range(16))
    for n in (4,8,40,400):
        assert isclose(sum(mass(n,k) for k in range(n+1)),1)
        assert mass(n,0)==mass(n,n)
    assert mass(4,2)==.375 and mass(8,4)==70/256
    assert round(mass(400,200)*100,2)==3.99
    assert round(range_p(400,180,220)*100,2)==95.98
    assert 3.87e-121<mass(400,400)<3.88e-121
    assert mass(400,400)*1e8*4.4e17<2e-95
    assert round(lab(2,0,16)[2],2)==64.39
    assert round(lab(4,1,1)[1],2)==71.09
    assert isclose(log(2*3),log(2)+log(3))


def invalid():
    return mass(4,5)
