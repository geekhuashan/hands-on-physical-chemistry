"""Closed cooker at 600 W over the modelled first minute. Time in s, energy in kJ."""
from math import isclose


def account(t=60,loss60=8):
    if not 0<=t<=60 or not 0<=loss60<=16:
        raise ValueError("只描述最初一分钟的设定范围")
    work=.6*t
    heat=-loss60*(t/60)**2
    increase=work+heat
    return work,heat,increase,increase/4


def verify():
    assert account(0)==(0,0,0,0)
    assert account()==(36,-8,28,7)
    assert account(60,4)==(36,-4,32,8)
    assert account(30)==(18,-2,16,4)
    assert account(30,4)==(18,-1,17,4.25)
    for loss in (0,4,8,12,16):
        for t in range(61):
            work,heat,energy,rise=account(t,loss)
            assert isclose(heat,-.5*t*(2*loss*t/3600))
            assert isclose(work-4*rise,-heat,abs_tol=1e-12)


def invalid():
    return account(61)
