"""Isothermal endpoints. All pressures absolute, in kPa. kPa L = J."""
from math import log, isclose, sqrt, isfinite


def work(pressures=(),initial=1):
    if not initial>0 or not isfinite(initial) or any(not 100<=v<=200 for v in pressures):
        raise ValueError("初始体积为正，外压不超出端点")
    before=initial
    total=0.
    for p in sorted({*pressures,100},reverse=True):
        after=200*initial/p
        total+=p*(after-before)
        before=after
    return total


def limit(vol):
    if not 1<=vol<=2:
        raise ValueError("只比较 1 到 2 L")
    return 200*log(vol)


def compression(v=4/3):
    """Work received on the return stroke; one intermediate volume in L."""
    if not 1<=v<=2:
        raise ValueError("中间体积须在 1 至 2 L")
    return 200/v*(2-v)+200*(v-1)


def verify():
    assert isclose(compression(),500/3)
    assert compression(1)==compression(2)==200
    assert work([150])<limit(2)<compression()
    assert work()==100 and isclose(work([150]),350/3)
    assert isclose(work([120,150]),370/3)
    assert isclose(work([150,100])-work(),50/3)
    assert isclose(limit(sqrt(2)),limit(2)/2)
    assert round(limit(2),1)==138.6
    outputs=[work([200/(1+i/k) for i in range(1,k)]) for k in (1,2,4,10,20,100)]
    assert outputs==sorted(outputs) and outputs[-1]<limit(2)
    assert work([170,110],2)==2*work([170,110])


def invalid():
    return work([205])
