"""Maxwell speed density and exact bin masses. Rounded constants match the article."""
from math import sqrt,exp,pi,erf,isclose,isfinite

K=1.38e-23
T=300.
N2,HE=4.65e-26,6.64e-27

def mode(m=N2,t=T):
    if not (isfinite(m*t) and min(m,t)>0):
        raise ValueError("质量和热力学温度须为正")
    return sqrt(2*K*t/m)

def density(v,m=N2,t=T):
    u=mode(m,t)
    if v<0 or v==float("inf"): return 0.
    if not isfinite(v): raise ValueError("速率无效")
    x=v/u
    return 4/sqrt(pi)*x*x*exp(-x*x)/u

def cdf(v,m=N2,t=T):
    scale=mode(m,t)
    if v<=0:return 0.
    if v==float("inf"):return 1.
    if not isfinite(v):raise ValueError("速率无效")
    x=v/scale
    return erf(x)-2*x*exp(-x*x)/sqrt(pi)

def fraction(start,stop,m=N2):
    if not 0<=start<stop:
        raise ValueError("速率档的范围无效")
    return cdf(stop,m)-cdf(start,m)

def verify():
    a,b=mode(),mode(HE)
    assert (round(a),round(b),round(b/a,2))==(422,1117,2.65)
    assert round(fraction(400,450)*100,1)==9.8
    assert fraction(0,float("inf"))==1 and density(float("inf"))==0
    bins=[fraction(v,v+50) for v in range(0,4000,50)]
    assert bins.index(max(bins))==8 and isclose(sum(bins),1)
    assert isclose(fraction(400,500),sum(bins[8:10]))
    assert density(0)==0 and density(a)>max(density(a-2),density(a+2))
    assert density(b,HE)<density(a)
    assert isclose(sum(density(v+.5,HE) for v in range(9000)),1,abs_tol=1e-8)
    assert isclose(mode(N2,600),a*sqrt(2))

def invalid():
    return mode(-1)
