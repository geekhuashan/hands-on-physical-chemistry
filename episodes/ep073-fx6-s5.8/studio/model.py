"""One explicitly specified proton and an independently held activity ratio.
The cup is a sign demonstration for a formal reaction, not a titration curve.
No binding equilibria of groups of species are implied. All G in kJ/mol.
"""
from math import exp, log, isfinite, isclose

R=.008314


def per_ph(t):
    if not isfinite(t) or t<=0:raise ValueError("temperature")
    return R*t*log(10)


def cup(p=7.4,ref=7.,ratio=2.):
    if not all(map(isfinite,(p,ref,ratio))) or ratio<=0:raise ValueError("invalid activity")
    rt=310*R
    g=-4+(7-ref)*per_ph(310)
    adjust=rt*(log(ratio)+(ref-p)*log(10))
    return g,adjust,g+adjust


def textbook(ref=0):
    # The reaction consumes a proton. Use p(H2)/p_standard = 1/100.
    t=298.15
    g=-21.83+ref*per_ph(t)
    q=.0046*.01/(.015*(3e-5/10**(-ref)))
    return g,q,g+R*t*log(q),exp(-g/(R*t))


def verify():
    for p in (6.,7,7.2,7.4,8.):
        for ratio in (.1,1,2,10):
            for r in [0,6,6.25,7,8]:
                g,cor,v=cup(p,r,ratio)
                assert isclose(v,cup(p,7,ratio)[2],abs_tol=1e-11)
                assert isclose(g+cor,v)
                assert isclose(v,-4+R*310*log(ratio*10**(7-p)),abs_tol=1e-11)
    assert [round(x,2) for x in cup(7.4,6)]==[1.93,-6.52,-4.59]
    assert round(cup(7,7)[-1],2)==-2.21
    assert isclose(cup(7,7,exp(4/(310*R)))[-1],0,abs_tol=1e-12)
    a,b=textbook(),textbook(7)
    assert round(b[0],2)==18.12 and round(a[2],2)==-10.36
    assert isclose(a[2],b[2]) and isclose(a[3]/b[3],1e7)
    assert round(7*per_ph(298.15),2)==39.95
    assert 2+2-2==2 and round(100*36*30.5/2879)==38


def invalid():
    return cup(ratio=0)
