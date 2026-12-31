"""Two hypothetical syrups. Use solvent-reference activity and fixed volume.
Numbers in Pa are scaled to MPa, so 18 cm^3/mol times 1 MPa gives 18 J/mol.
"""
from math import isclose, log, exp, isfinite

R=8.314


def solvent(x,a,T=298):
    if not all(map(isfinite,(x,a,T))) or not 0<x<1 or not 0<a<1 or T<=0:
        raise ValueError('本例只看低于一的正活度与正摩尔分数')
    v=R*T*log(a)
    w=R*T*log(x)
    return a/x, v/w, v, w, -v/18, -w/18


def cell(k,progress):
    x,a=[(.98,.975),(.95,.93)][k]
    _,_,v,_,end,_=solvent(x,a)
    return end*progress,v*(1-progress)


def mix(x=.2):
    # Third model, 1 mol at 298 K. Symmetric dimensionless coefficient 1.2.
    T=298
    id=R*T*(x*log(x)+(1-x)*log(1-x))
    excess=1.2*R*T*x*(1-x)
    return id,id+excess,excess


def verify():
    q=solvent(.98,.975)
    r=solvent(.95,.93)
    assert [round(x,3) for x in q[:2]]==[.995,1.253]
    assert [round(x,3) for x in r[:2]]==[.979,1.415]
    assert [round(x,2) for x in q[4:]+r[4:]]==[3.48,2.78,9.99,7.06]
    assert [round(x) for x in mix()]==[-1240,-764,476]
    for j,y in enumerate((q,r)):
        assert isclose(y[4]/y[5],y[1])
        assert cell(j,1)[1]==0
        for i in range(101):
            p,d=cell(j,i*.01)
            assert isclose(d,y[2]+18*p,abs_tol=1e-11)
    for i in range(1,100):
        x=i/100
        assert isclose(mix(x)[2],R*298*((1-x)*1.2*x**2+x*1.2*(1-x)**2))
    # KCl illustration in the printed chapter. Slight rounding difference in phi.
    k=solvent(.9328,.9364,298.15)
    assert round(k[0],3)==1.004 and abs(k[1]-.944)<.001


def invalid():
    return solvent(1,1)
