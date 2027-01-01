"""Small stage directions shared by the last chapter.

Text stays at 30 or larger on the 1600 × 900 grid, so it is readable on a phone.
Everything here is drawn from shot-local time.
"""
from thermal import *


def head(s,q=None,z=46,y=160,a=1):
    """One condition line under the page rule."""
    tag(800,y,s,q or g.ink,1440,a,z)


def base(s,q=None,z=48,y=706,a=1):
    """One takeaway line above the caption band."""
    tag(800,y,s,q or g.accent,1440,a,z)


def signpost(section,title,pages,question,draw=None):
    """Book page used as a road sign. It carries no body text, only grey rules."""
    a=cue(1,.5,.5)
    with layer(0,14*(1-a),opacity=.4+.6*a):
        box(118,176,600,540,'d9cba9',10)
        box(106,164,600,540,'fffdf6',10)
        line(146,164,146,704,'d9cba9',3)
        txt(426,262,section,54,BRICK,b=1)
        txt(426,350,title,56,g.ink,b=1,maxw=500,serif=True)
        for j in range(5):
            line(206,436+40*j,646 if j%2==0 else 590,436+40*j,'cdbfa2',6,.8)
        txt(426,660,pages,34,g.sub)
    if draw:draw()
    if question:tag(1130,706,question,BRICK,760,cue(-1),48)


def coil(x,y,r,q,w=5,phase=0.,turns=5,a=1,move=.05):
    """A random coil. One unbroken chain that wriggles a little."""
    pts=[]
    for k in range(91):
        s=k/90
        t=2*pi*turns*s+phase
        R=r*(.30+.66*abs(sin(1.7*pi*s+phase*1.3)))
        wob=1+move*sin(g.T*1.6+6*s+phase)
        pts.append((x+R*wob*cos(t*.73+.7*sin(t*.31)),y+.86*R*wob*sin(t+phase)))
    path(pts,q,w,a)
    return pts


def strand(x,y,length,q,w=6,turn=0,amp=9,a=1,waves=2.2,phase=0.):
    """A short chain segment centred on (x, y)."""
    with layer(x,y,1,turn):
        path([(length*(k/30-.5),amp*sin(2*pi*waves*k/30+phase+g.T*.8)) for k in range(31)],q,w,a)


def water(x,y,w,h,q='2f88b4',top=None,a=.55):
    with layer(opacity=a):  # A gradient ignores the alpha passed to box.
        box(x,y,w,h,grad(0,y,0,y+h,q,COOL),10)
    line(x+5,y,x+w-5,y,top or GLASS,4,.9)


def axes(x,y,w,h,xticks,yticks,xname,yname,xi=0,xf=1,yi=0,yf=1):
    """`graph` with axis names large enough for a phone."""
    xy=graph(x,y,w,h,xticks,yticks,'','',xi,xf,yi,yf,fs=36)
    txt(x+w,y+(84 if xticks else 42),xname,38,g.sub,1,1,maxw=w)
    txt(x-10,y-h-36,yname,38,g.sub,-1,1,maxw=w)
    return xy


def scatter(k,x,y,w,h):
    """Evenly spread points without visible rows (R2 sequence)."""
    return x+w*((.5+.7548777*k)%1),y+h*((.5+.5698403*k)%1)


def qmark(x,y,s=92,a=1):
    txt(x,y,'？',s,gold,b=1,a=a)
