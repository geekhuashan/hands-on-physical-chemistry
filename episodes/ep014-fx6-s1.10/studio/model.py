"""Hypothetical compressibility factors. Use absolute bar, L, K and mol."""
from math import isfinite,isclose
R,T,V=8.314,300.,10.
Z1,Z2=.98,1.04
def amount(p,z,v=V,t=T):
    if not all(isfinite(x) and x>0 for x in (p,z,v,t)):
        raise ValueError("绝对压强、压缩因子、温度和体积需要是正数")
    return p*100*v/(z*R*t)

def state(u,finish=Z2):
    if not 0<=u<=1: raise ValueError("插值只在 100 至 200 bar 之间")
    p=100*(1+u)
    z=Z1+(finish-Z1)*u
    return p,z,amount(p,z)

def verify():
    n1,n2=amount(100,Z1),amount(200,Z2)
    assert (round(n1,1),round(n2,1))==(40.9,77.1)
    assert round(2*n1-n2,1)==4.7
    assert round(n2/n1,2)==1.88 and isclose(n2/n1,2*Z1/Z2)
    assert isclose(state(1,Z1)[2],2*n1)
    assert all(isclose(amount(100,x)*x,amount(100,1)) for x in (.6,.98,1,1.2))
    assert state(.5)[2]<1.5*n1
    assert isclose(amount(100,1,t=150),amount(200,1))

def invalid():
    return amount(100,0)
