"""Ideal, closed liquid teaching model. Amounts in mmol, whole-system
energy differences in J, slopes in kJ/mol. No experimental ester yield.
The independent gas diagram uses 1 mol D + 1 mol E going to 2 mol F.
"""
from math import exp, log, isfinite, isclose

RT=8.314*298.15/1000
K=10.0


def amounts(xi, alcohol=60):
    if not all(map(isfinite,(alcohol,xi))) or not 0<alcohol<=100 or not -10<=xi<=alcohol:
        raise ValueError('进度超出配料所允许的范围')
    return 100-xi, alcohol-xi, 10+xi, 500+xi


def ratio(xi, alcohol=60):
    a,b,e,w=amounts(xi,alcohol)
    if min(a,b,e,w)<=0:
        raise ValueError('只在内部计算有限斜率')
    return e*w/(a*b)


def slope(xi, alcohol=60, k=K):
    if k<=0 or not isfinite(k):
        raise ValueError('平衡常数必须为正')
    return RT*log(ratio(xi,alcohol)/k)


def xlog(x,total=1):
    return x*log(x/total) if x else 0


def curve_j(xi,alcohol=60):
    def energy(t):
        z=amounts(t,alcohol)
        return RT*(sum(xlog(x,sum(z)) for x in z)-t*log(K))
    return energy(xi)-energy(0)


def eq(alcohol=60,k=K):
    amounts(0,alcohol)
    if not isfinite(k) or k<=0:
        raise ValueError('要求有限正数')
    lo,hi=-10.,alcohol
    for _ in range(48):
        mid=(lo+hi)/2
        if ratio(mid,alcohol)<k:
            lo=mid
        else:
            hi=mid
    return (lo+hi)/2


def gas(u):
    if not 0<=u<=1:
        raise ValueError('混合路径以 0、1 mol 为界')
    linear=-2.4*u
    mixed=linear+2*(xlog(1-u,2)+xlog(u))
    return linear,mixed


def gas_eq():
    return exp(1.2)/(2+exp(1.2))


def verify():
    assert amounts(25)==(75,35,35,525)
    assert amounts(25,30)==(75,5,35,525)
    assert ratio(25)==7 and ratio(25,30)==49
    assert round(slope(25),3)==-.884 and round(slope(25,30),3)==3.939
    for b in (60,30):
        x=eq(b)
        assert round(10+x,1)==(39.9 if b==60 else 24.9)
        assert abs(slope(x,b))<1.e-10
        for i in range(101):
            t=-10+(10+b)*i/100
            assert sum(amounts(t,b))==610+b
            assert curve_j(t,b)>=curve_j(x,b)-1.e-9
            if 0<i<100:
                rate=(curve_j(t+.0001,b)-curve_j(t-.0001,b))/.0002
                assert isclose(rate,slope(t,b),abs_tol=1.e-7)
    assert isclose(gas(0)[1],-2*log(2))
    assert gas(1)[1]==-2.4
    u=gas_eq()
    assert abs(-2.4+2*log(2*u/(1-u)))<1.e-10
    for i in range(101):
        a,b=gas(i/100)
        assert a>=b>=gas(u)[1]-1.e-10


def invalid():
    return slope(30,30)
