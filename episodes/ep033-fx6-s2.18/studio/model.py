"""Thermochemical calorie, energy at the plug versus energy transferred to water."""
from math import isclose, isfinite

KCAL=4184
WATER=2092


def timing(power,kcal=1,percent=100):
    if not (0<power and kcal>0 and 0<percent<=100 and all(map(isfinite,[power,kcal]))):
        raise ValueError("请输入正功率、目标能量和有效效率")
    energy=KCAL*kcal
    eta=percent/100
    return energy,energy/power,energy*eta/WATER,energy/(eta*power)


def verify():
    assert timing(1000)==(4184,4.184,2,4.184)
    assert timing(2000)[1]==2.092
    assert isclose(timing(1000,1,80)[3],5.23)
    for p in range(100,3001,100):
        q,a,t,b=timing(p,1,80)
        assert isclose(a*p,q) and isclose(b*p*.8,q) and isclose(t,1.6)


def invalid():
    return timing(1000,1,0)
