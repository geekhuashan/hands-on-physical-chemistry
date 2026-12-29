"""A dilute equilibrium gas of identical hard spheres. All inputs in SI."""
from math import pi,sqrt,isfinite,isclose

D,N,V=3.7e-10,2.5e25,450.

def sigma(d=D):
    if not (isfinite(d) and d>0):raise ValueError("硬球直径须为正")
    return pi*d*d

def frequency(n=N,d=D,v=V,moving=True):
    if not isfinite(n*v) or min(n,v)<=0:raise ValueError("请输入正的数密度和速率")
    return (sqrt(2) if moving else 1)*n*sigma(d)*v

def path_length(n=N,d=D,v=V):
    return v/frequency(n,d,v)

def verify():
    assert round(path_length()*1e9)==66 and round(path_length(N/2)*1e9)==132
    assert round(frequency()/1e9,1)==6.8
    assert isclose(frequency()/frequency(moving=False),sqrt(2))
    assert isclose(path_length(d=D*2)*4,path_length())
    assert isclose(path_length(N/2),2*path_length())
    assert isclose(path_length(v=V/2),path_length())
    assert isclose(path_length()*frequency(),V)

def invalid():
    return path_length(0)
