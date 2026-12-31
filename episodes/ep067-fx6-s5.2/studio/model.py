"""Two closed rigid cells. Pure solids A(s) -> B(s) + C(g).
An isolated pocket releases known amounts of solid without admitting gas.
All pressures in kPa, volumes in L, amounts in mmol. Teaching parameters.
"""
from math import log, exp, isfinite, isclose

T=500
R=8.314
V=8.314
P0=100
K=.50
STAR=K*P0
ALPHA=R*T/V/1000


def state(a,extra=0,k=K):
    if not all(map(isfinite,[a,extra,k])) or min(a,extra)<0 or k<=0:
        raise ValueError('参数范围无效')
    initial=a+extra
    limit=k*P0/ALPHA
    gas=min(initial,limit)
    return initial-gas,gas,gas*ALPHA


def reach(a,extra=40,u=1):
    if not 0<=u<=1:raise ValueError('进度超界')
    r,g,p=state(a)
    target=state(a,extra)[1]
    v=g+u*(target-g)
    return r+extra-(v-g),v,ALPHA*v


def step(p,k=K):
    if p<=0 or k<=0:
        raise ValueError('初始零压按极限解释')
    return R*T*log(p/P0/k)/1000


def ratio_energy(w):
    return exp(-w)/(1+exp(-w))


def verify():
    assert isclose(ALPHA,.5)
    assert state(200)==(100,100,50)
    assert state(20)==(0,20,10)
    assert state(200,40)==(140,100,50)
    assert state(20,40)==(0,60,30)
    assert state(20,80)==(0,100,50)
    assert state(20,100)==(20,100,50)
    for a in (20,60,100,200):
        for i in range(101):
            x,y,p=reach(a,40,i/100)
            assert isclose(x+y,a+40)
            assert isclose(y/1000*R*T,p*V)
            assert min(x,y,p)>=0 and p<=STAR
        assert reach(a)==state(a,40)
    assert step(10)<step(30)<step(50)==0<step(80)
    assert round(-R*T*log(K)/1000,3)==2.881
    assert round(ratio_energy(-1)*100,1)==73.1
    assert isclose(exp(-2*(-log(K))),K*K)


def invalid():
    return state(-1)
