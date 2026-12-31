"""One-to-one acid and bicarbonate. Amounts in mmol, not gas volumes."""
from math import isfinite, isclose


def react(vinegar=30,percent=5,soda=1.26,fraction=1):
    if (not all(isfinite(t) for t in (vinegar,percent,soda,fraction)) or
        vinegar<0 or soda<0 or not 0<=percent<=100 or not 0<=fraction<=1):
        raise ValueError("请检查质量、百分数与完成比例")
    acid=10*vinegar*percent/60
    base=1000*soda/84
    gas=min(acid,base)*fraction
    return gas,acid-gas,base-gas


def verify():
    assert react()==(15,10,0)
    assert react(soda=2.52)==(25,0,5)
    assert react(soda=2.52,fraction=.4)==(10,15,20)
    assert 15*10==7.5*20==150
    for i in range(100):
        gas,a,b=react(soda=i/25)
        assert min(a,b)==0 and isclose(gas+a,25) and isclose(gas+b,1000*i/25/84)


def invalid():
    return react(soda=-1)
