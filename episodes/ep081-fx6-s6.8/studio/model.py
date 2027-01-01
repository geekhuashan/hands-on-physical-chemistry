"""Approximate mass percentages on Fig. 6.60. Only a binary model.
No graphite in the metastable diagram. Negligible C in room-temperature
ferrite for the independent inventory model. Masses in grams.
"""
from math import isclose, isfinite

CM=6.67
E,C,S=1.7,4.3,.8
H,J,B=.1,.2,.71
TE,TP,TS=1145.,1494.,700.


def inventory(total=100,w=3,graphite=0):
    if not all(map(isfinite,(total,w,graphite))) or total<=0 or not 0<=w<=CM or not 0<=graphite<=100:
        raise ValueError('total mass or composition')
    carbon=total*w/100
    graphite_mass=carbon*graphite/100
    cementite=(carbon-graphite_mass)*100/CM
    return graphite_mass,cementite,max(0.,total-graphite_mass-cementite)


def lever(w,left,right,mass=100):
    if not (mass>=0 and isfinite(mass) and 0<=left<=w<=right<=CM and left<right):
        raise ValueError('outside tie line')
    return mass*(right-w)/(right-left), mass*(w-left)/(right-left)


def freeze(w=3,mass=100):
    primary,melt=lever(w,E,C,mass)
    gamma,cm=lever(C,E,CM,melt)
    return primary,melt,gamma,cm


def tie(u):
    """Linear JE and BC shown for a 3% C alloy. First solid to eutectic."""
    if not 0<=u<=1:raise ValueError('progress')
    d=(3-B)/(C-B)
    s=d+(1-d)*u
    return J+(E-J)*s,B+(C-B)*s,TP+(TE-TP)*s


def verify():
    for j in range(101):
        for mass,w in [(100,3),(200,1.2),(8,0),(50,CM)]:
            g,c,a=inventory(mass,w,j)
            assert isclose(sum((g,c,a)),mass)
            assert isclose(g+c*CM/100,w*mass/100)
            assert min(g,c,a)>=0
        x,y,t=tie(j/100)
        z,p=lever(3,x,max(3,y))
        assert isclose(z*x+y*p,300) and isclose(z+p,100)
        assert TE<=t<=TP
        g,liq,b,c=freeze(E+j*(C-E)/100)
        assert isclose(g+liq,100) and isclose(liq,b+c)
        assert isclose((g+b)*E+c*CM,100*E+j*(C-E))
    assert inventory(100,3,100)==(3,0,97)
    assert round(inventory()[1],2)==44.98
    assert round(inventory(100,3,50)[2],2)==76.01
    assert round(freeze()[0],4)==50 and round(freeze()[3],2)==26.16
    assert round(lever(3,S,CM)[0],2)==62.52
    assert isclose(lever(J,H,B)[1],100/6.1)


def invalid():
    return inventory(100,3,101)
