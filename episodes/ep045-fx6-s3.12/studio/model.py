"""Pure-water linearisation, ideal gas and reaction quotient. SI except kPa, L."""
from math import log, isfinite, isclose

TM=273.15
H=6010
R=8.314


def fusion(delta):
    if not isfinite(delta) or abs(delta)>2:
        raise ValueError("只比较熔点附近两度")
    return -H*delta/TM


def change(kpa):
    if not isfinite(kpa) or kpa<=0:
        raise ValueError("气体压强须为正")
    return 300*R*log(kpa/1000)


def reaction(ratio):
    if not isfinite(ratio) or ratio<=0:
        raise ValueError("取正活度")
    return 300*R*log(ratio)


def verify():
    for j in range(-200,201):
        d=j/100
        assert isclose(fusion(d),H-(TM+d)*(H/TM),abs_tol=2e-12)
        assert isclose(fusion(d),-fusion(-d))
    assert round(fusion(-1),1)==22
    assert round(fusion(.5)*2,1)==-22
    assert round(change(100)/1000,2)==-5.74
    assert round(change(100)/-300,2)==19.14
    assert round(reaction(2)/1000,2)==1.73
    assert reaction(1)==0 and reaction(.5)==-reaction(2)
    assert round((1.1359*96500-127000)/298,1)==-58.3
    assert round((109610-127000)/298,1)==-58.4


def invalid():
    return fusion(7)
