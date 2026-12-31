"""Model transfer of one oxygen atom per formula unit, not a specific ore.
Inputs in degrees Celsius and kPa. Pure solid activities are one, ideal CO.
The outline for fig. 5.3 preserves trends only and is not the calculator.
"""
from math import exp, log, isclose, isfinite

R = 8.314e-3


def readings(t):
    if not isfinite(t) or not 600<=t<=1400:
        raise ValueError("model range 600 to 1400 degC")
    return -188+.06*(t-800),-234+.08*(t-800),-200-.09*(t-800)


def delta(t=800,p=100,multiple=1):
    if not all(map(isfinite,(p,multiple))) or min(p,multiple)<=0:
        raise ValueError("positive pressures and coefficients required")
    a,b,c=readings(t)
    adjust=R*(t+273.15)*log(p/100)
    return tuple(multiple*x for x in (c-a,c-b,c-a+adjust,c-b+adjust))


def limit(t):
    return 100*exp(-delta(t)[1]/(R*(t+273.15)))


def water(liquid=True):
    return -394.4+2*(-237.1 if liquid else -228.6)+50.8


def verify():
    assert readings(800)==(-188,-234,-200)
    assert delta()==(-12,34,-12,34)
    assert delta(1000)[1]==0 and delta(1200)[1]==-34
    assert round(delta(800,1)[-1],3)==-7.088
    for t in range(600,1401,10):
        assert isclose(delta(t,limit(t))[-1],0,abs_tol=1e-12)
        assert (delta(t)[1]>0)==(t<1000)
        for p in (1,5,100):
            assert tuple(2*v for v in delta(t,p))==delta(t,p,2)
    assert isclose(water(),-817.8) and isclose(water(False),-800.8)
    assert round(exp((water(False)-water())/(R*298.15)))==952
    assert isclose(213.9-130.7,83.2)
    assert round(213.9-228.57-130.7,1)==-145.4


def invalid():
    return delta(800,0)
