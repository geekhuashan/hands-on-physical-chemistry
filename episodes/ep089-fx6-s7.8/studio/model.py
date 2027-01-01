"""Water-gas shift in the ideal gas approximation, 800 K, 1 bar standard.
Reaction as written: CO + H2O -> CO2 + H2. Reaction energies kJ/mol.
Fu and Hou, 6th ed. vol. 1, examples 7.4 through 7.7.
"""
from math import isfinite,exp,log,isclose,sqrt,expm1


R=8.31446261815324
T=800.0
RT=R*T/1000
H=6.62607015e-34
KB=1.380649e-23
# CO, H2O, CO2, H2
FORM=(-113.8,-239.0,-393.2,0.0)
FREE=(-197.6,-188.8,-213.7,-130.5)
HEAT=(29.74,34.79,40.13,28.88)


def reaction(vec):
    a,b,c,d=vec
    return c+d-a-b


def shift(base=-40.4,heat=4.48,quotient=1.0):
    if not all(map(isfinite,(base,heat,quotient))) or quotient<=0:
        raise ValueError("positive reaction quotient and finite data")
    h=base+heat*T/1000
    g=base+reaction(FREE)*T/1000
    return h,g,exp(-g/RT),g+RT*log(quotient)


def reverse_extent():
    # Hold T,V fixed, start with 1:1:2:2 on a common pressure scale.
    r=sqrt(shift()[2])
    return (2-r)/(1+r)


def hi():
    t=717
    vib=lambda nu:-expm1(-H*nu*1e12/(KB*t))
    factor=(4*127/128**2)**1.5 * .25*.46*750/4.31**2
    return factor*vib(69.24)**2/(vib(131.8)*vib(6.4235))*exp(-12300/R/t)


def hd(t):
    # Printed approximation. The independently tabulated results differ.
    return 4.24*exp(-656.9/R/t)


def verify():
    assert all(isclose(reaction(v),z) for v,z in zip((FORM,FREE,HEAT),(-40.4,42.2,4.48)))
    h,g,k,d=shift()
    assert round(h,3)==-36.816 and round(g,2)==-6.64 and isclose(g,d)
    assert round(k,5)==2.71356
    assert round(shift(0)[2],6)==.006248 and round(k/shift(0)[2],1)==434.3
    assert round(shift(quotient=4)[3],3)==2.581
    assert abs(shift(quotient=k)[3])<1e-11
    x=reverse_extent()
    assert 0<x<2 and isclose(((2-x)/(1+x))**2,k)
    for offset in (-79,0,50):
        # CO and CO2 each contain one C atom.
        shifted=[a+offset*b for a,b in zip(FORM,[1,0,1,0])]
        assert isclose(reaction(shifted),-40.4)
    assert round(hi()*1000,2)==9.04
    assert [round(hd(t),2) for t in (195,298,670)]==[2.83,3.25,3.77]


def invalid():
    return shift(quotient=0)
