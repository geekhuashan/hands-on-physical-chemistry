"""Independent spin, electronic, translational, rotational and oscillator terms.

Temperatures are in kelvins. Spin and oscillator outputs are molar.
"""
from math import exp,expm1,isfinite,isclose,pi,log,sqrt

K=1.380649e-23
NA=6.02214076e23
R=K*NA
H=6.62607015e-34
C=299792458
THETA=3070.0


def check(t,x):
    if not (isfinite(t) and t>0 and isfinite(x) and x>=0):
        raise ValueError("positive temperature and nonnegative characteristic temperature")


def two(t,theta):
    check(t,theta)
    a=theta/t
    f=exp(-a)
    p=f/(1+f)
    return 1+f,p,R*theta*p,R*a*a*p*(1-p),R*(log(1+f)+a*p)


def heat(t,theta,dt=1):
    check(t,dt)
    return (two(t+dt,theta)[2]-two(t,theta)[2])*1e6


def fluorine(t):
    check(t,0)
    w=[g*exp(-H*C*100*nu/(K*t)) for g,nu in [(4,0),(2,404),(6,102406.5)]]
    return sum(w),tuple(z/sum(w) for z in w)


def translation(molar,t=298.15,p=101325):
    check(t,0)
    if not (isfinite(molar) and molar>0 and isfinite(p) and p>0):raise ValueError("SI units")
    length=H/sqrt(2*pi*molar*K*t/NA)
    qt=R*t/p/length**3
    return qt,R*(log(qt/NA)+2.5)


def rotor(t,inertia=1.45e-46,sigma=1):
    check(t,0)
    if not isfinite(inertia) or inertia<=0 or sigma not in (1,2):raise ValueError("linear rotor")
    return t*8*pi**2*inertia*K/(sigma*H**2)


def vib(t,theta=THETA):
    check(t,theta)
    if not theta:raise ValueError("bound harmonic mode")
    a=theta/t
    b=exp(-a)
    return b,1/(-expm1(-a)),a*a*b/(-expm1(-a))**2


def verify():
    assert two(300,0)==(2,.5,0,0,R*log(2))
    assert heat(300,0)==0 and round(heat(300,.3),3)==2.072
    assert round(100*two(300,.3)[1],6)==49.975 and round(100*two(301,.3)[1],6)==49.975083
    assert round(two(300,0)[4],3)==5.763
    assert round(fluorine(1000)[0],3)==5.118 and round(fluorine(1000)[1][1]*100,2)==21.85
    assert isclose(sum(fluorine(1000)[1]),1)
    assert round(translation(.028014)[0]/1e30,2)==3.51
    assert round(translation(.03995)[1],2)==154.74
    assert round(rotor(298.15),1)==107.3
    assert round(vib(300)[2],4)==.0038 and round(vib(1000)[2],3)==.481
    assert isclose(vib(3e7)[2],1,rel_tol=1e-7)
    for a in (0,.3,30,300,710,3000):
        for t in (100,300,600,1000):
            z,p,u,c,s=two(t,a)
            lo=two(t-.01,a)[2]
            hi=two(t+.01,a)[2]
            assert isclose((hi-lo)/.02,c,rel_tol=.00001,abs_tol=1e-11)
            assert 1<=z<=2 and 0<=p<=.5
    assert two(300,720)[3]>max(two(300,x)[3] for x in (600,750,900,3000))


def invalid():
    return two(0,0)
