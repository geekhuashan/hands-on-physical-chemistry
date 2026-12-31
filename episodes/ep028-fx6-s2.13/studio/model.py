"""Constant-pressure insulated salt solutions. Total capacity in kJ/K."""
from math import isfinite, isclose


# Table 2.3, 298.15 K, 100 kPa. Horizontal axis n(water)/n(acid).
# The ordinate is minus the enthalpy of solution per mole of solute, kJ/mol.
HEAT=[(0,0),(.5,15.73),(1,28.07),(1.5,36.90),(2,41.92),(5,58.03),
      (10,67.03),(20,71.50),(50,73.35),(60,73.35+(73.97-73.35)/5)]


def dissolve(amount,hm,capacity=2.1):
    if not all(isfinite(v) for v in (amount,hm,capacity)) or amount<0 or capacity<=0:
        raise ValueError("物质的量非负，总热容为正")
    change=hm*amount
    dt=-change/capacity
    return change,dt,25+dt


def verify():
    assert isclose(HEAT[6][1]-HEAT[5][1],9.)
    assert isclose(HEAT[7][1]-HEAT[6][1],4.47)
    a,b=dissolve(.05,3.9),dissolve(.05,-17)
    assert round(a[2],2)==24.91 and round(b[2],2)==25.40
    assert isclose(2*dissolve(.05,3.9,4.2)[1],a[1])
    for i in range(-20,11):
        q,t,_=dissolve(.05,i)
        assert q*t<=0 and isclose(-q,t*2.1)


def invalid():
    return dissolve(.05,3.9,0)
