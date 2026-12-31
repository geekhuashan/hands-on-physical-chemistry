"""Constant reaction heat capacity extrapolation. All energies use joules.
Sugar is a hypothetical crystalline solute. Beyond 338 K plots are
mathematical extrapolations, not predictions of real solution behaviour.
"""
from math import isfinite, isclose, log, exp

R = 8.314
T0 = 298.


def factor(T, ref=298.15):
    if not all(isfinite(v) and v>0 for v in (T,ref)):raise ValueError("absolute temperatures")
    return log(T/ref)-1+ref/T


def solute(T,cp=100.,s0=30.):
    if not (isfinite(T) and T>0 and isfinite(cp) and isfinite(s0)):raise ValueError("invalid setting")
    h=12000+cp*(T-T0)
    s=s0+cp*log(T/T0)
    g=h-T*s
    return h,s,g,exp(-g/(R*T))


def cross(cp):
    lo,hi=298.,400.
    if solute(lo,cp)[2]<0 or solute(hi,cp)[2]>0:raise ValueError("root not bracketed")
    for i in range(60):
        t=(lo+hi)/2
        if solute(t,cp)[2]>0:lo=t
        else:hi=t
    return (lo+hi)/2


def solid(p):
    # Pure solid, no other gases initially. Three ideal gases in equal amounts.
    # p is their combined pressure in kPa. Standard pressure 100 kPa.
    if not isfinite(p) or p<=0:raise ValueError("pressure")
    K=(p/300)**3
    den=474.5-R*log(K)
    if den<=0:raise ValueError("no finite positive T")
    return K,168200/den


def verify():
    for cp in (-100,0,100,150):
        for t in [298,300,318,338,370,400]:
            h,s,g,k=solute(t,cp)
            assert isclose(g,12000-30*t-cp*t*factor(t,298),abs_tol=1e-9)
            assert isclose(g,-R*t*log(k),abs_tol=1e-9)
        assert solute(298,cp)==solute(298,0)
    assert solute(338,0)[2]==1860
    assert round(solute(338,100)[2])==1603
    assert [round(solute(338,c)[3],3) for c in (0,100)]==[.516,.565]
    assert isclose(cross(0),400) and round(cross(100),1)==371.8
    for cp in (0,100):assert isclose(solute(cross(cp),cp)[3],1.)
    assert round(factor(400),4)==.0392
    assert isclose(solid(100)[0],1/27) and round(solid(100)[1],1)==335.1
    assert solid(300)[0]==1 and round(solid(300)[1],1)==354.5
    for p in (100,150,200,300):
        k,t=solid(p)
        assert isclose(168200-474.5*t,-R*t*log(k),abs_tol=1e-8)


def invalid():
    return factor(0)
