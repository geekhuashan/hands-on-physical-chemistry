"""Shared intermediate B. Gibbs energies are instantaneous, not standard.
d is the imposed fall of mu_B in the right chamber. With a freely
exchanging connection the left chamber follows quasi-statically.
All chemical potentials other than B (and the separate setting for C)
are held by reservoirs. The slider is not a time axis.
"""
from math import isfinite, isclose, exp


def forces(d=0,c=0,open_gate=True):
    if not all(map(isfinite,(d,c))) or min(d,c)<0:raise ValueError('nonnegative reductions')
    return 5-(d if open_gate else 0),-9+c+d


def net(d=0,c=0):
    return sum(forces(d,c))


def band(c=0):
    if not isfinite(c) or c<0:raise ValueError("invalid setting")
    return (5,9-c) if c<4 else None


def production(a,b,x,y,T):
    # Affinities in kJ/mol, rates in mmol/s, entropy rate in W/K.
    if not all(map(isfinite,(a,b,x,y,T))) or T<=0:raise ValueError('invalid entropy input')
    return (a*x+b*y)/T


def verify():
    for c in (0,1,4,5):
        for j in range(121):
            d=j/10
            a,b=forces(d,c)
            assert isclose(a+b,c-4,abs_tol=1e-12)
            assert forces(d,c,False)==(5,b)
            assert (max(a,b)<0)==(5<d<9-c)
            assert (band(c) is None)==(c>=4)
    assert forces(6)==(-1,-3) and forces(6,5)==(-1,2)
    assert forces(5)[0]==0 and forces(9)[1]==0
    assert round(151.64-394.36,2)==-242.72
    assert round(13.8-30.5,1)==-16.7 and round(29.3-53.5,1)==-24.2
    assert isclose(production(-5,9,1,1,300),4/300)
    assert production(-5,9,2,1,300)<0
    assert isclose(exp(-5000/(8.314*298))*exp(9000/(8.314*298)),exp(4000/(8.314*298)))


def invalid():
    return forces(-.2)
