"""Carnot comparison at equal heat or equal work. Kelvin, joule, newton, metre."""
from math import isclose, isfinite

TH = 320
QH = 320
WEIGHT = 10


def engine(hot,cold,q):
    if not (hot >= cold > 0 and q>0 and all(map(isfinite,[hot,cold,q]))):
        raise ValueError("需要有序的正绝对温度与正吸热")
    f=(hot-cold)/hot
    return 100*f,q*(1-f),q*f,q*f/WEIGHT


def verify():
    a=engine(320,300,320)
    b=engine(320,310,320)
    assert a==(6.25,300,20,2) and b==(3.125,310,10,1)
    # Two intentionally contradictory machines. The first pair cancels heat
    # and the other pair cancels shaft work. Positive values are magnitudes.
    assert 320-24==296 and 24-20==300-296==4
    assert 310-20==290 and 300-290==320-310==10
    for cold in range(260,321):
        eta,reject,work,lift=engine(320,cold,320)
        assert isclose(work,lift*WEIGHT)
        assert isclose(work+reject,320) and isclose(reject/cold,1.)
    assert isclose(engine(330,300,420)[2],420/11)


def invalid():
    return engine(300,301,300)
