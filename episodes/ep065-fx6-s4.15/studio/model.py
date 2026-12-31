"""Two rigid isothermal containers. Ideal gas, negligible curvature,
no adsorption, no condensation on the walls, enough pure liquid remains.
Use the same energy zero in both phases.
"""
from math import log, exp, isclose, isfinite

R=8.314
T=298.15
PS=3.17
PSTD=100.0


def saturation():
    # IAPWS supplementary release (1992), equation (1), result in kPa.
    theta=1-T/647.096
    terms=[(-7.85951783,1),(1.84408259,1.5),(-11.7866497,3),
           (22.6807411,3.5),(-15.9618719,4),(1.80122502,7.5)]
    return 22064*exp(647.096/T*sum(a*theta**b for a,b in terms))


def transfer(initial=0, V=10, fraction=1):
    if not all(map(isfinite,[initial,V,fraction])) or V<=0 or not 0<=initial<=1 or not 0<=fraction<=1:
        raise ValueError('只考察气相不超过饱和，非零体积')
    dp=(1-initial)*PS*fraction
    n=dp*V/(R*T)
    return PS*initial+dp,n,18*n


def potentials(p, scale=1):
    if p<=0 or scale<=0:
        raise ValueError('只对正分压、正标度取对数')
    gas=scale*p/PSTD
    liquid=scale*PS/PSTD
    return R*T*log(gas),R*T*log(liquid),gas,liquid


def verify():
    assert round(saturation(),2)==PS
    dry=transfer()
    wet=transfer(.5)
    assert dry[0]==wet[0]==PS
    assert round(dry[1],4)==.0128
    assert round(dry[2],3)==.230 and round(wet[2],3)==.115
    assert isclose(dry[2],2*wet[2])
    assert transfer(1)[2]==0
    for i in range(1,101):
        p=PS*i/100
        a,b,x,y=potentials(p)
        c,d,u,v=potentials(p,2)
        assert isclose(a-b,c-d,abs_tol=1e-9)
        assert isclose(u,2*x) and isclose(v,2*y)
        assert isclose(exp((a-b)/(R*T)),x/y)
    assert isclose(potentials(PS)[0],potentials(PS)[1])
    assert isclose(potentials(PS,2)[2],.0634)
    assert round(R*T*log(2)/1000,3)==1.718


def invalid():
    return potentials(0)
