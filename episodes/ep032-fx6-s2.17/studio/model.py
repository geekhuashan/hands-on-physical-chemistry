"""An empirical temperature scale on a monotonically increasing calibration branch."""
from math import isfinite, isclose


def heights(left=35,right=37,slope=.8):
    if not (20<=left<=40 and 20<=right<=40 and slope>0 and isfinite(slope)):
        raise ValueError("请使用已校准的温区和正斜率")
    a=10+slope*(left-20)
    b=10+slope*(right-20)
    return a,b,b-a


def verify():
    assert heights(35,35)==(22,22,0)
    assert isclose(heights()[2],1.6)
    assert isclose(heights(slope=1.2)[2],2.4)
    for i in range(20,41):
        a,b,d=heights(35,i)
        assert isclose(20+(b-10)/.8,i)
        assert (d>0)==(i>35) and (d<0)==(i<35)


def invalid():
    return heights(slope=0)
