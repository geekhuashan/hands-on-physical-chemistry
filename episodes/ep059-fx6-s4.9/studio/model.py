"""Colligative effects. Rounded teaching inputs. Pressures Pa, mass g, amount mol."""
from math import isclose, log, isfinite, exp

R=8.314
T=298.15
P=3170.


def effect(sugar,M,water=180.):
    if not all(map(isfinite,(sugar,M,water))) or not (water>0 and M>0 and sugar>=0):
        raise ValueError('溶剂用量和摩尔质量须为正')
    n=sugar/M
    b=n*1000/water
    if b>.11:raise ValueError('只演示本集的稀端范围')
    x=n/(n+water/18.)
    return n,x,x*P,.51*b,1.86*b


def osmotic(n,V):
    # SI volume m^3. Actual solution volume, not volume of solvent.
    if not (V>0 and n>=0):raise ValueError("检查溶液体积")
    return n*R*T/V


def examples():
    # 4.5–4.8, using the original concentrations, calibration and constants.
    return (.02597*.01802/.5*2334.5/(2334.5-2322.4),
            .0006216*.402*.12816/(.0005126*.647),
            exp(19010/R*(1/353.4-1/333.2)),
            1539*25*.0001/(R*298.2))


def verify():
    a=effect(3.42,342.)
    b=effect(3.42,180.)
    assert a==effect(1.80,180.)
    assert abs(1000*a[0]-10)<1e-10 and abs(1000*b[0]-19)<1e-10
    assert round(a[2],2)==3.17 and round(b[2],2)==6.01
    assert round(b[2]-a[2],2)==2.84
    assert round(b[3],3)==.054 and round(b[4],3)==.196
    assert isclose(osmotic(.01,.001),24788.191)
    assert [round(a*1000,2) for a in examples()]==[180.58,96.56,675.54,1.55]
    for i in range(101):
        q=3.42*i/100
        for M in (180.,342.):
            n,x,dp,rise,drop=effect(q,M)
            assert isclose(n,10*x/(1-x),abs_tol=1e-9)
            assert isclose(log(1-x),log((P-dp)/P),abs_tol=1e-10)
            assert drop>=rise>=0 and dp>=0


def invalid():
    return effect(-1,180)
