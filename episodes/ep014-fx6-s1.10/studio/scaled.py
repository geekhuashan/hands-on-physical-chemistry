"""Chart model independent of the hypothetical bottle data."""

from functools import lru_cache


@lru_cache(maxsize=1600)
def reduced_z(p,t):
    """Reduced van der Waals isotherm. r=1/Vr, p=8Tr r/(3−r)−3r²."""
    if not (0<=p<=10 and t>1):
        raise ValueError("本图只绘制超临界等温线")
    if p==0:return 1.
    lo,hi=0.,3.
    for _ in range(48):
        r=(lo+hi)/2
        if 8*t*r/(3-r)-3*r*r>p:hi=r
        else:lo=r
    return 3*p/(8*t*r)
