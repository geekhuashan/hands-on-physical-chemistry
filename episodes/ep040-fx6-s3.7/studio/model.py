"""Entropy between equilibrium states. The gas receives positive heat."""
from math import log, isclose, isfinite

R=8.314


def between(n,ratio,temp):
    if not (n>0 and ratio>=1 and temp>0 and all(map(isfinite,(n,ratio,temp)))):
        raise ValueError("检查体积比、温度和气量")
    ds=n*R*log(ratio)
    return ds,temp*ds,-ds,ds


def bends(n,v,t,cv):
    # First expand at T1, then heat at constant V or constant p.
    if not all(isfinite(x) and x>0 for x in (n,v,t,cv)):
        raise ValueError("检查初末状态")
    return ((n*R*log(v),n*cv*log(t)),
            (n*R*log(v/t),n*(cv+R)*log(t)))


def freezing(cp):
    return (cp-131.7)*log(278.7/268.2)-9870/278.7


def verify():
    a,b,c,d=between(1,10,300)
    assert a==-c==d and round(a,2)==19.14 and round(b)==5743
    assert between(1,1,300)==(0,0,0,0)
    assert round(between(1,2,600)[1])==3458
    assert round(between(1,1.5,300)[0],2)==3.37
    for j in range(101):
        r=1+j/10
        assert isclose(between(1,r*r,300)[0],2*between(1,r,300)[0])
        x,y=bends(2,r,2,19.5)
        assert isclose(sum(x),sum(y))
    assert round(sum(bends(2,4,2,19.5)[0]),1)==50.1
    assert round(44020/373.15,1)==118.0
    assert round(-R*log(.5),2)==5.76
    assert [round(k*log(303/273),2) for k in (24.48,25.35)]==[2.55,2.64]
    assert round(freezing(130.6),2)==-35.46
    assert round(freezing(130.6)+9874/268.2,2)==1.36
    assert round(freezing(136.0),1)==-35.2


def invalid():
    return between(1,.2,300)
