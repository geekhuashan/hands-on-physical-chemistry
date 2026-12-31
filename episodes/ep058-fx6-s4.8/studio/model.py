"""Chemical-potential differences in a dilute liquid. R in J/(mol K)."""
from math import log, isclose, isfinite

R=8.314
T=298.15


def delta(a,b,t=T):
    if min(a,b,t)<=0 or not all(map(isfinite,(a,b,t))):
        raise ValueError("同一浓度标度取正值，采用绝对温度")
    return R*t*log(b/a)


def round58(c,f,d,r):
    """1 L initially. f retained after drain. d, r are drain and refill progress."""
    if not (isfinite(c) and c>0 and 0<f<=1 and 0<=d<=1 and 0<=r<=1 and (r==0 or d==1)):
        raise ValueError("先抽后补，不能全部抽空")
    n=c*(1-(1-f)*d)
    v=1-(1-f)*d+(1-f)*r
    return n,v,n/v


def pressure(c):
    # Illustrative volatile solute, c in mmol/L, p in Pa
    if not 0<c<=10:raise ValueError("本例只演算稀端")
    return 1000*c/1000


def actual(x):
    # Schematic p vs x in arbitrary pressure units: slope 2 at infinite dilution,
    # value 1 and slope 1 at the pure-liquid end.
    return x+x*(1-x)**2


def verify():
    assert round(delta(1,.5),2)==-1718.19
    assert round(delta(1,.1),2)==-5707.69
    assert round(delta(.1,.05),2)==-1718.19
    assert round(delta(1,.01),2)==-11415.38
    assert round(delta(1,.05),2)==-7425.88
    assert actual(0)==0 and actual(1)==1
    assert isclose(actual(1e-7)/1e-7,2,rel_tol=1e-6)
    assert pressure(2)==2 and pressure(1)==1
    for f in [.5,.1]:
        n,v,c=round58(1,f,1,1)
        assert isclose(c,f)
        assert isclose(delta(1,c),delta(c,c*c))
        for i in range(101):
            u=i/100
            assert isclose(round58(c,f,u,0)[2],c)
            assert isclose(round58(c,f,1,u)[0],c*f)
        assert isclose(delta(1,c*c),2*delta(1,c))
    for c in (1.,2.,5.,10.):
        assert isclose(delta(100000,pressure(c)),delta(100000,1000)+delta(1000,c))


def invalid():
    return delta(1.,0.)
