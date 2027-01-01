"""Crystal lattice models. Temperatures in K, Q_out in J, molar C in J/(mol K)."""
from math import isfinite,isclose,pi,exp,expm1,sin

R=8.31446261815324
CU=63.5
AL=27.0
D=12*pi**4*R/5


def ok(*xs):
    if not all(isfinite(a) and a>0 for a in xs):
        raise ValueError("expected positive finite quantities")


def released(mass,molar,cooling):
    ok(mass,molar)
    if not isfinite(cooling) or cooling<0:
        raise ValueError("the drop is a nonnegative magnitude")
    return 3*R*cooling*mass/molar


def einstein(t,theta=300.0):
    ok(t,theta)
    a=theta/t
    if a>760:
        return 0.0
    return 3*R*exp(-a)*(a/-expm1(-a))**2


def energy(t,theta=300.0):
    ok(t,theta)
    a=theta/t
    return 3*R*theta*(.5+exp(-a)/-expm1(-a))


def low(t,theta=300.0):
    ok(t,theta)
    return D*(t/theta)**3


def debye(t,theta=300.0,steps=240):
    """Normalize the positive spectrum to three modes per atom. Simpson rule."""
    ok(t,theta)
    if not isinstance(steps,int) or steps<2 or steps%2:
        raise ValueError("even steps")
    def f(x):
        return 3*x*x*einstein(t,theta*x) if x else 0
    y=f(1)
    for i in range(1,steps):
        y+=(2 if i%2==0 else 4)*f(i/steps)
    return y/(3*steps)


def normal(lam):
    """Nearest-neighbor monatomic chain, wavelength in lattice spacings."""
    if lam<2:raise ValueError("outside first Brillouin zone")
    return sin(pi/lam)


def verify():
    assert isclose(released(CU,CU,10),released(AL,AL,10))
    assert round(released(CU,CU,10),2)==249.43
    assert round(released(CU,AL,10),2)==586.63
    assert round(released(AL,CU,5),2)==53.03
    assert round(CU/AL,2)==2.35
    assert round(100*einstein(300)/(3*R),2)==92.07
    assert round(100*einstein(30)/(3*R),3)==.454
    assert round(low(6)*1000,1)==15.6 and round(low(3)*1000,2)==1.94
    assert isclose(low(3)/low(6),1/8)
    assert normal(2)==1>normal(4)>normal(12)>0
    for t in (10,30,60,150,300,600,1200):
        dc=(energy(t+.01)-energy(t-.01))/.02
        assert isclose(einstein(t),dc,rel_tol=.0002,abs_tol=1e-9)
        assert 0<einstein(t)<debye(t)<3*R
    assert isclose(debye(3,300,600),low(3),rel_tol=.00001)
    assert isclose(debye(6,300,600),low(6),rel_tol=.00001)
    assert isclose(einstein(1e7),3*R,rel_tol=1e-8)
    assert isclose(debye(1e7),3*R,rel_tol=1e-8)


def invalid():
    return released(63.5,0,10)
