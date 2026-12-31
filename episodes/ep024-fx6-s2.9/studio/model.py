"""Two fixed reservoirs. Reversible work in J and dimensionless p–V coordinates."""
from math import isclose, isfinite

COLD,HOT,GAMMA=277.,298.,1.4


def fridge_cost(cold=COLD,hot=HOT,load=2770):
    if not 0<cold<hot or not load>0 or not all(map(isfinite,(cold,hot,load))):
        raise ValueError("绝对温度为正且热端更热，冷负荷须为正")
    w=load*(hot-cold)/cold
    return w,load+w,load/w


def coordinate(leg,t):
    """Engine direction. Start at V/V1=1, p/p1=1. V2/V1=2."""
    if leg not in (0,1,2,3) or not 0<=t<=1:
        raise ValueError("只取完整一圈内的点")
    factor=(HOT/COLD)**(1/(GAMMA-1))
    v=(2**t,2*factor**t,factor*2**(1-t),factor**(1-t))[leg]
    p=(1/v,.5*(2/v)**GAMMA,(COLD/HOT)/v,v**(-GAMMA))[leg]
    return v,p


def verify():
    w,qh,eff=fridge_cost()
    assert w==210 and qh==2980 and round(eff,1)==13.2
    second=fridge_cost(274)
    assert round(second[0])==243 and round(second[2],1)==11.4
    for i in range(4):
        assert all(isclose(x,y) for x,y in zip(coordinate(i,1),coordinate((i+1)%4,0)))
        a,b=coordinate(i,0)
        for j in range(51):
            v,p=coordinate(i,j/50)
            k=GAMMA if i%2 else 1
            assert isclose(p*v**k,b*a**k)
    for cold in range(250,286):
        w,qh,e=fridge_cost(cold)
        assert isclose(qh/HOT,2770/cold) and isclose(1/e+1,HOT/cold)


def invalid():
    return fridge_cost(298,298)
