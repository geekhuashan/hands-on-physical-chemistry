"""Two ideal dilute solutions on a common concentration scale. Amounts in mmol."""
from math import isclose, log, log1p, sqrt

RT = .008314462618*298.15


def slope(a,b):
    if not a>0 or not b>0:
        raise ValueError("化学势比较需要两份正浓度")
    return RT*log(b/a)


def relative(n,d=0):
    return slope(sqrt(10*100),n+d)


def increment(n,d):
    if not (d>=0 and n>0):
        raise ValueError("糖量须为正，新增量须非负")
    return relative(n,d)*d+RT*(n*log1p(d/n)-d)


def compare(a,b,d):
    diff=slope(a,b)
    return diff,diff*d,increment(b,d)-increment(a,d)


def phase(fraction):
    return slope(1,fraction)


def verify():
    k,e,s=compare(10,100,.100)
    assert round(k,3)==5.708 and round(e,3)==.571 and round(s,4)==.5697
    assert isclose(relative(100),-relative(10))
    assert phase(.6)<0 and phase(1)==0 and phase(1.04)>0
    for n in [5,10,20,45,100]:
        for d in [0,.01,.1,.5,1]:
            val,rect,net=compare(n,100,d)
            assert 0<=net<=rect+1e-12
            assert isclose(net,-compare(100,n,d)[-1])
            assert compare(n,n,d)==(0,0,0)
            assert isclose((increment(n,d+.00001)-increment(n,d))/.00001,relative(n,d),abs_tol=.000003)
            assert isclose(net,sum(slope(n+d*(i+.5)/400,100+d*(i+.5)/400) for i in range(400))*d/400,abs_tol=.0000001)


def invalid():
    return slope(0,100)
