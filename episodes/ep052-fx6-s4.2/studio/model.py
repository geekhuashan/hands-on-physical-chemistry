"""Composition on a mass or amount basis. Volume is never inferred from mass."""
from math import isclose, isfinite


def sample(w=90, s=10, molar=342):
    if not (w>0 and s>=0 and molar>0 and all(map(isfinite,(w,s,molar)))):
        raise ValueError("水量和摩尔质量为正，糖量非负")
    a,b=w/18,s/molar
    return 100*s/(w+s),100*b/(a+b),b/(w/1000),b/a


def examples():
    # Component quantities in the textbook are analytical quantities.
    x=(30/92.14)/(70/78.12+30/92.14)
    n=.12/.16987
    water=.88/.018015
    volume=.12/1108
    return x,n/(n+water),n/.88,n/volume


def verify():
    a,b=sample(),sample(90,10,180)
    assert round(sample(100)[0],2)==9.09
    assert a[0]==b[0]==10
    assert round(a[1],2)==.58 and round(b[1],2)==1.10
    assert isclose(b[3]/a[3],1.9)
    assert round(a[2],3)==.325
    for m in (180,230,342):
        for w in (45,90,100,150):
            for s in (0,5,10,15):
                p=sample(w,s,m)
                assert p==sample(w/2,s/2,m)
                assert isclose(p[1]/100,p[3]/(1+p[3]))
                assert isclose(p[2],1000*p[3]/18)
    x,y,z,c=examples()
    assert round(x,3)==.267
    assert isclose(y,.01425544,abs_tol=.00000001)
    assert isclose(z,.802753,abs_tol=.000001)
    assert isclose(c,1108/.16987)
    assert round(c,2)==6522.63


def invalid():
    return sample(0)
