"""Pressure is absolute unless explicitly subtracted. kPa, L, K and SI impulse."""
from math import isclose, isfinite

T, V, OUTSIDE, R = 300., 7., 100., 8.314

def amount(p, v=V, t=T):
    if not all(isfinite(x) and x > 0 for x in (p, v, t)):
        raise ValueError("需要正的绝对压强、体积和温度")
    return p*v/(R*t)

def fill(p0, ratio, t=T, v=V, outside=OUTSIDE):
    if not all(map(isfinite, (ratio,t,v,outside))) or min(ratio,t,v) <= 0 or outside < 0:
        raise ValueError("检查补气比例、温度、体积与外压")
    pressure = amount(p0)*ratio*R*t/v
    return pressure, pressure - outside

def bounce(m, x_speed, length):
    """Ideal box. Force contributed to the RIGHT face only."""
    if not all(map(isfinite, (m,length,x_speed))) or min(m, length) <= 0 or not x_speed:
        raise ValueError("没有到达右壁的有限周期")
    impulse, interval = 2*m*abs(x_speed), 2*length/abs(x_speed)
    return impulse, interval, impulse/interval

def verify():
    assert isclose(fill(200,1.1)[1],120)
    assert isclose(fill(180,1.1)[1],98)
    assert isclose(fill(200,1.1,t=330)[0],242)
    assert isclose(fill(200,1.1,v=7.7)[0],200)
    assert isclose(fill(100,1)[1],0,abs_tol=1e-8)
    assert round(amount(200),3)==.561
    a,b,c=bounce(1,3,2)
    d,e,f=bounce(1,-6,2)
    assert (2*a, b/2, c*4) == (d,e,f)
    assert isclose(fill(200,1.1,outside=0)[1],220)
    for invalid_input in (0, float('nan'), float('inf')):
        try:
            bounce(1, invalid_input, 2)
        except ValueError:
            continue
        raise AssertionError('无效速率未被拦下')

def invalid():
    return amount(100,0)
