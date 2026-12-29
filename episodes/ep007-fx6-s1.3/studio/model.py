"""Sealed syringe. mL, kPa, Newton. Quasistatic net load, no friction."""
from math import isclose,isfinite

AREA=2e-4
P0=100.
def pressure(seal,volume,ratio=1.):
    if not all(isfinite(x) and x>0 for x in (seal,volume,ratio)):
        raise ValueError("气量、绝对温度和体积必须为正")
    return P0*seal*ratio/volume

def load(seal,v):
    return (pressure(seal,v)-P0)*1e3*AREA

def slope(seal,v):
    return -pressure(seal,v)/v

def verify():
    assert isclose(load(20,10),20) and isclose(load(15,10),10)
    assert isclose(load(20,20),0) and isclose(load(15,15),0)
    assert round(load(20,15),2)==6.67
    assert isclose(slope(20,10)/slope(20,20),4)
    assert isclose((load(20,10)-load(20,15))/load(20,15),2)
    assert [round(load(s,9)-load(s,10),2) for s in (20,15)]==[4.44,3.33]
    assert pressure(20,10,1.1) > pressure(20,10)
    for v in (9,10,15,20):
        assert isclose(pressure(20,v)*v,2000)
        h=.001
        assert isclose((pressure(20,v+h)-pressure(20,v-h))/(2*h),slope(20,v),rel_tol=1e-7)

def invalid():
    return pressure(20,0)
