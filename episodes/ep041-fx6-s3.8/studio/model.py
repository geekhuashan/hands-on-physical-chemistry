"""Finite water bath and constant temperature reservoirs. K, kJ, J/K."""
from math import isclose, isfinite, log

C=4.2


def limits(t,room=293):
    if not (isfinite(t) and t>=room>0):
        raise ValueError("水温不得低于正的冷端温度")
    return C*(t-room),C*(t-room-room*log(t/room))


def idle(room,delta,fraction):
    if not (0<=fraction<=1 and delta>=0):
        raise ValueError("自然降温比例不合要求")
    t0=room+delta
    t=room+delta*(1-fraction)
    q,w=limits(t,room)
    entropy=1000*C*((t0-t)/room-log(t0/t))
    return q,w,entropy,room*entropy/1000


def relay(a=313,b=303,c=293,q=42):
    if not (a>b>c>0 and q>0 and all(map(isfinite,(a,b,c,q)))):
        raise ValueError("依次输入高、中、低温和正的取热量")
    return q*(1-c/a),q*(1-c/b),1000*q*(1/b-1/a)


def verify():
    assert limits(293)==(0,0)
    assert [round(limits(t)[1],2) for t in (313,303)]==[2.74,.70]
    assert [round(v,2) for v in idle(293,20,.5)]==[42,.70,6.97,2.04]
    assert round(idle(293,20,1)[2],2)==9.36
    w1,w2,s=relay()
    assert [round(x,2) for x in (w1,w2,s,w1-w2)]==[2.68,1.39,4.43,1.30]
    assert isclose(w1-w2,293*s/1000)
    for j in range(101):
        q,w,s,a=idle(293,20,j/100)
        assert 0<=w<=q and s>=0
        assert isclose(w+a,limits(313)[1])


def invalid():
    return relay(303,313,293)
