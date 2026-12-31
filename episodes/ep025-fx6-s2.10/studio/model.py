"""Adiabatic throttle, two independent isenthalps and an illustrative two-phase scale."""
from math import isclose, isfinite

# CoolProp 7.2.0, HEOS, normal hydrogen and nitrogen. p in MPa, T in K.
# At p=i*1e5 Pa for i=1..50, one row per gas, fixed inlet enthalpy.
# hin = PropsSI('H','P',5e6,'T',298.15,gas)
# T = PropsSI('T','P',i*1e5,'H',hin,gas)
ISENTHALP = {
  "Nitrogen": [
    288.1709634,
    288.4016128,
    288.6310856,
    288.8593848,
    289.0865139,
    289.3124759,
    289.5372742,
    289.7609119,
    289.9833923,
    290.2047187,
    290.4248943,
    290.6439225,
    290.8618064,
    291.0785494,
    291.2941549,
    291.508626,
    291.7219661,
    291.9341786,
    292.1452668,
    292.355234,
    292.5640836,
    292.771819,
    292.9784436,
    293.1839607,
    293.3883737,
    293.591686,
    293.7939011,
    293.9950224,
    294.1950533,
    294.3939972,
    294.5918577,
    294.7886381,
    294.984342,
    295.1789728,
    295.372534,
    295.5650291,
    295.7564617,
    295.9468352,
    296.1361531,
    296.3244191,
    296.5116365,
    296.6978091,
    296.8829402,
    297.0670336,
    297.2500927,
    297.4321212,
    297.6131225,
    297.7931004,
    297.9720583,
    298.15
  ],
  "Hydrogen": [
    299.6837867,
    299.6535423,
    299.6232597,
    299.5929385,
    299.5625782,
    299.5321783,
    299.5017384,
    299.4712579,
    299.4407366,
    299.4101739,
    299.3795694,
    299.3489228,
    299.3182336,
    299.2875014,
    299.256726,
    299.2259068,
    299.1950436,
    299.1641359,
    299.1331836,
    299.1021861,
    299.0711433,
    299.0400548,
    299.0089203,
    298.9777394,
    298.946512,
    298.9152377,
    298.8839163,
    298.8525475,
    298.821131,
    298.7896666,
    298.7581541,
    298.7265932,
    298.6949837,
    298.6633253,
    298.6316179,
    298.5998613,
    298.5680553,
    298.5361996,
    298.5042942,
    298.4723387,
    298.4403331,
    298.4082771,
    298.3761707,
    298.3440136,
    298.3118058,
    298.279547,
    298.2472371,
    298.2148761,
    298.1824638,
    298.15
  ]
}


def temperature(gas,p):
    if not .1 <= p <= 5:
        raise ValueError('压力限于 0.1 到 5 MPa')
    table=ISENTHALP[gas]
    i=min(48,int(p*10)-1)
    return table[i]+(p*10-1-i)*(table[i+1]-table[i])


def outlet(pressure,h=240,grams=1000):
    if not 200<=pressure<=290 or not grams>0 or not isfinite(grams):
        raise ValueError("压力或总质量超出范围")
    a=(290-pressure)/90
    liquid=200-13*a
    vapour=399-6*a
    if not liquid<=h<=vapour:
        raise ValueError("汽份关系只适用于两相区和饱和端点")
    fraction=(h-liquid)/(vapour-liquid)
    return -10*a,liquid,vapour,fraction,grams*fraction


def verify():
    for gas,target,sign in [('Nitrogen',288.17,1),('Hydrogen',299.68,-1)]:
        assert isclose(temperature(gas,5),298.15,abs_tol=1e-6)
        assert round(temperature(gas,.1),2)==target
        assert all(sign*(temperature(gas,p/100)-temperature(gas,(p-1)/100))>0 for p in range(11,501))
    assert isclose(outlet(290)[3],40/199)
    assert isclose(outlet(200)[3],53/206)
    assert round(outlet(290)[4])==201 and round(outlet(200)[4])==257
    assert outlet(290,200)[4]==0 and outlet(200,393)[3]==1
    for p in range(200,291):
        for h in (205,240,320,390):
            _,l,v,f,m=outlet(p,h)
            assert 0<=f<=1 and isclose(l*(1-f)+v*f,h)


def invalid():
    return outlet(200,414)
