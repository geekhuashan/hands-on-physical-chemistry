"""Mass crossing the outlet, relative to the bottle, in g, cm and s."""
from math import isfinite, isclose


def remainder(v=25,t=.6,area=.2,rho=1,start=300):
    if min(v,t,area,rho,start)<0 or rho==0 or not all(map(isfinite,(v,t,area,rho,start))):
        raise ValueError("检查时间、速度和密度")
    mass=start-rho*area*v*t
    if mass<0:
        raise ValueError("水量不足以维持给定流量")
    return mass


def verify():
    assert remainder()==297
    assert remainder(12.5)==remainder(25,.3)==298.5
    assert remainder(0)==remainder(t=0)==300
    assert isclose(remainder(t=4,area=1,v=60),60)
    for v in (0,12.5,25):
        for i in range(7):
            t=i/10
            assert isclose(300-remainder(v,t),i*(300-remainder(v,.1)))
    assert remainder(t=60)==0


def invalid():
    return remainder(t=61)
