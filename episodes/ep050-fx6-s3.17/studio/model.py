"""Independent binary symbols. Logs in base two unless explicitly stated."""
from math import log, log2, isclose, isfinite


def share(p):
    if not 0<=p<=1 or not isfinite(p):
        raise ValueError("概率只能在零与一之间")
    return -p*log2(p) if p else 0.


def entropy(p):
    return share(p)+share(1-p)


def erase(temp):
    if temp<=0:
        raise ValueError("复位温度取正")
    return 1.380649e-23*temp*log(2)


def verify():
    assert entropy(0)==entropy(1)==0
    assert entropy(.5)==1
    assert round(entropy(.9),3)==.469
    assert round(share(.9),3)==.137
    assert round(share(.1),3)==.332
    assert round(-log2(.1),3)==3.322
    assert round(-log2(.9),3)==.152
    assert round(10000*entropy(.9),1)==4690.0
    assert round(erase(300)*1e21,2)==2.87
    assert isclose(log2(52/4)+log2(4),log2(52))
    for j in range(501):
        p=j/1000
        assert isclose(entropy(p),entropy(1-p),abs_tol=1.e-14)
        assert 0<=entropy(p)<=1
        if j<500:
            assert entropy(p)<entropy(p+.001)


def invalid():
    return entropy(1.01)
