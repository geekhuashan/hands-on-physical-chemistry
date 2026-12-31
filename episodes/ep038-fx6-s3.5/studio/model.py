"""A cyclic refrigerator with heat exchangers and ideal work source."""
from math import isfinite, isclose


def fridge(q,w):
    if not (isfinite(q) and isfinite(w) and q>0 and w>=q/9):
        raise ValueError("制冷量须为正，功不得低于可逆下限")
    return q+w,-q/270,(q+w)/300,(w-q/9)/300


def verify():
    assert fridge(300,100)[0]==400 and fridge(300,60)[0]==360
    assert isclose(fridge(300,100)[3]-fridge(300,60)[3],40/300)
    for q in range(100,541,5):
        for w in [q/9,60,100,180]:
            a,b,c,d=fridge(q,w)
            assert isclose(d,b+c,abs_tol=1e-14)
            assert d>=0 and isclose(a-q,w)
    assert fridge(540,60)[3]==0


def invalid():
    return fridge(300,33)
