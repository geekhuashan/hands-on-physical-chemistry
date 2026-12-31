"""Single gas branch of the van der Waals model. L/mol, K, MPa."""
from functools import lru_cache
from math import isclose,isfinite
R,A,B,T=8.314,.137,.0387,300.

def terms(v,t=T,a=A,b=B):
    if not all(isfinite(u) for u in (v,t,a,b)) or not (v>b>=0 and a>=0 and t>0):
        raise ValueError("仅适用于正温度且摩尔体积大于 b 的状态")
    return R*t*.001/(v-b), a/v**2

def pressure(v,t=T,a=A,b=B):
    up,down=terms(v,t,a,b)
    return up-down

def ideal(v,t=T):return pressure(v,t,0,0)

def verify():
    assert [round(pressure(v),2) for v in (1,.5,.1)]==[2.46,4.86,26.99]
    assert [round(terms(v)[0],3)for v in (1,.5)]==[2.595,5.407]
    assert [round(terms(v)[1],3)for v in (1,.5)]==[.137,.548]
    assert round(pressure(.5)/pressure(1),2)==1.98
    assert pressure(.5)<ideal(.5) and pressure(.1)>ideal(.1)
    assert isclose(ideal(.5),2*ideal(1))
    assert isclose(pressure(1e5)/ideal(1e5),1,abs_tol=.000001)
    assert pressure(B+1e-5)>pressure(B+1e-4)

    assert round(2*pressure(1),2)==4.92 and round(pressure(.5),3)==4.859
    assert round(2*pressure(1)-pressure(.5),6)==.056329
    assert z_factor(0,300)==1 and z_factor(10,300)<1<z_factor(27,300)
    for v in (1,.5,.10):
        assert isclose(z_factor(pressure(v),T),pressure(v)/ideal(v),abs_tol=1e-10)


def invalid():
    return pressure(B)
@lru_cache(maxsize=512)
def z_factor(p,t):
    """Invert the strictly monotone supercritical isotherm in mol/L."""
    if not isfinite(p) or not isfinite(t) or p<0 or t<=8*A/(27*R*.001*B):
        raise ValueError("本图只反解超临界等温线，压强不能为负")
    if p==0:return 1.
    low,high=0.,1./B
    for _ in range(54):
        density=.5*(low+high)
        if pressure(1./density,t)<p:low=density
        else:high=density
    return p/(density*R*.001*t)
