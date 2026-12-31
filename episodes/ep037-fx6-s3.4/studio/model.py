"""Reversible heat integrals. Signed quantities for the box, in J and J/K."""
from math import log, isfinite, isclose


def paths(start,end,via,c=100):
    if any(not isfinite(v) or v<=0 for v in (start,end,via,c)):
        raise ValueError('热容及热力学温度应为正')
    up=c*log(via/start)
    back=c*log(end/via)
    direct=c*log(end/start)
    bath=-c*(end-start)/end
    return up,back,direct,direct+bath


def verify():
    assert 600-300==300 and 600/600-300/300==0
    assert [round(k,2) for k in paths(300,330,360)]==[18.23,-8.7,9.53,.44]
    for via in range(310,381):
        for start,end in [(300,330),(310,310),(350,285),(330,350)]:
            a,b,d,s=paths(start,end,via)
            assert isclose(a+b,d,abs_tol=1e-12)
            assert s>=0
    assert round(3000/330,2)==9.09


def invalid():
    return paths(273,0,273)
