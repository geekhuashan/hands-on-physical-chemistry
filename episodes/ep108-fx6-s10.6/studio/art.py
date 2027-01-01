"""第 108 集（§10.6 电有机合成简介）原创动画。请从本集目录运行，每镜只用镜内时间。"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from lesson import *
import model as m

PAPER_SHOTS = {3}
from math import atan,log
from random import Random

NEG, NEGD, POS, POSD, NON, TAIL, OIL, OILD, SMOKE, SMOKED, CARB, CARBD = '58b7ec', '1b5b80', 'ff8f6b', '8c351d', '7fe0c6', 'f3dfae', 'f0b84a', '8a5a14', 'c3a9e8', '6a4f96', '30383e', '59656d'
coral = 'ff7f63'
SPOTS = {}
WAT, WAT2 = '7cc4ea', '58b7ec'



def arr(x,y,X,Y,q,w=6,a=1):
    """Arrow whose head grows with its weight."""
    L=hypot(X-x,Y-y)
    if a<.02 or L<2:return
    H=min(L,10+2.2*w);u,v=(X-x)/L,(Y-y)/L;B=H*.62
    with layer(opacity=a):
        line(x,y,X-u*H*.8,Y-v*H*.8,q,w)
        poly([(X,Y),(X-u*H-v*B,Y-v*H+u*B),(X-u*H+v*B,Y-v*H-u*B)],q)


def mix(a,b,k):return a+(b-a)*k


def wob(k,amp=5):return amp*sin(2.3*g.T+k*1.9),amp*cos(1.9*g.T+k*2.7)


def spots(seed,n,x,y,w,h,gap):
    """Random points that keep a minimum distance (repeatable)."""
    key=(seed,n,x,y,w,h,gap)
    if key not in SPOTS:
        R=Random(seed);p=[]
        while len(p)<n:
            for _ in range(4000):
                if len(p)==n:break
                X,Y=x+w*R.random(),y+h*R.random()
                if all(hypot(X-a,Y-b)>gap for a,b in p):p.append((X,Y))
            gap*=.93
        SPOTS[key]=p
    return SPOTS[key]


CHL, CHLD, HYD, HYDD, OXY, OXYD = '7fd36a', '2f6b22', 'f1f5f7', '8b979f', 'f0625a', '7a231e'
E = lambda x:2.718281828**x


def ball(x,y,r,q,e,a=1):
    if a>.02:dot(x,y,r,q,a=a);dot(x,y,r,e,4,a=a)


def hand(x,y,r,t,a=1,s=1.):
    """An unpaired electron drawn as an arm with an open hand."""
    if a<.02:return
    t+=.18*sin(6*g.T+x*.01);L=r+34*s;X,Y=x+L*cos(t),y+L*sin(t);line(x+r*.8*cos(t),y+r*.8*sin(t),X,Y,gold,9*s,a)
    for d in(-.7,0,.7):line(X,Y,X+17*s*cos(t+d),Y+17*s*sin(t+d),gold,6*s,a)


def clat(x,y,s=1.,t=None,a=1):
    if t is not None:hand(x,y,34*s,t,a,s)
    ball(x,y,34*s,CHL,CHLD,a)
def hat(x,y,s=1.,t=None,a=1):
    if t is not None:hand(x,y,21*s,t,a,s)
    ball(x,y,21*s,HYD,HYDD,a)
def cl2(x,y,s=1.,t=0.,a=1):
    for k in(-1,1):ball(x+29*k*s*cos(t),y+29*k*s*sin(t),34*s,CHL,CHLD,a)
def h2(x,y,s=1.,t=0.,a=1):
    for k in(-1,1):ball(x+17*k*s*cos(t),y+17*k*s*sin(t),21*s,HYD,HYDD,a)
def hcl(x,y,s=1.,t=0.,a=1):ball(x+38*s*cos(t),y+38*s*sin(t),21*s,HYD,HYDD,a);ball(x,y,34*s,CHL,CHLD,a)


def ray(x,y,X,Y,u,a=1):
    """A light packet travelling from one point to another."""
    if a<.02:return
    t=(X-x,Y-y);L=hypot(*t);c,s=t[0]/L,t[1]/L;p=[(mix(x,X,u)+c*(2*i-60)-s*17*sin(pi*i/60)*sin(i*.7),mix(y,Y,u)+s*(2*i-60)+c*17*sin(pi*i/60)*sin(i*.7)) for i in range(61)];path(p,gold,8,a)


def flash(x,y,r,a,q='fff0a8',n=10):
    if a<.02:return
    for k in range(n):t=2*pi*k/n+.2;line(x+.45*r*cos(t),y+.45*r*sin(t),x+r*cos(t),y+r*sin(t),q,7,a)


def flask(x,y,w,h,a=1,q=GLASS):
    """A stoppered bottle."""
    if a<.02:return
    P=[(x+w/2-50,y),(x+w/2-50,y+46),(x,y+110),(x,y+h),(x+w,y+h),(x+w,y+110),(x+w/2+50,y+46),(x+w/2+50,y)]
    poly(P,'123a4d',a=.8*a);path(P+[P[0]],q,7,a);box(x+w/2-44,y-36,88,52,'b9855a',8,a=a)


SITES=spots(18,26,205,300,630,340,88)


def jar(v,a=1,lit=True):
    """Hydrogen and chlorine; v is how far the change has spread from the spot hit by light."""
    flask(150,150,740,560,a);R=sorted(range(26),key=lambda k:hypot(SITES[k][0]-330,SITES[k][1]-400))
    for n,k in enumerate(R):
        x,y=SITES[k];dx,dy=wob(k,6);c=clamp(v*27-n);t=.5*g.T*(1 if k%2 else -1)+k
        if c<.5:(cl2 if k%2 else h2)(x+dx,y+dy,.78,t,a)
        else:hcl(x+dx,y+dy,.78,t,a)
        if 0<c<1:flash(x+dx,y+dy,62,a*(1-abs(2*c-1)))


def person(x,y,q,a=1,walk=0.,s=.8):
    if a<.02:return
    with layer(x,y,s,opacity=a):
        k=sin(9*g.T+x*.05)*walk
        for d in(-1,1):line(0,-62,d*(12+14*k),0,'31556a',15)
        line(0,-66,0,-124,q,34);dot(0,-164,24,'f0c6a4');path([(24*cos(t),-168+24*sin(t)) for t in [pi+pi*i/10 for i in range(11)]],'3a2a24',9)


def bump(u,h=300.,d=0.):
    """Side view of the barrier: u 0..1, height in pixels; the far side ends d lower."""
    return h*E(-((u-.5)/.15)**2)-d*(1/(1+E(-22*(u-.55))))


def barrier(X,Y,W,h,q=gold,a=1,d=0.,w=11,upto=1.):path([(X+W*k/80,Y-bump(k/80,h,d)) for k in range(int(80*upto)+1)],q,w,a)


def bead(X,Y,W,h,u,q=mint,a=1,d=0.,r=22):
    e=.004;dx=2*e*W;dy=-(bump(u+e,h,d)-bump(u-e,h,d));L=hypot(dx,dy);ball(X+W*u+r*1.2*dy/L,Y-bump(u,h,d)-r*1.2*dx/L,r,q,'0c3a34',a)


def wall(x,y,w,h,a=1):
    if a<.02:return
    with layer(opacity=a):
        box(x,y-h,w,h,'a9694a',4)
        for r in range(int(h/38)+1):
            Y=y-r*38;line(x,Y,x+w,Y,'6d3f2a',4)
            if r<int(h/38):
                X=x+(w*.33 if r%2 else w*.66);line(X,Y,X,Y-38,'6d3f2a',4)


def climb(t,hot,a=1):
    """A wall, and somebody getting over it."""
    X,Y=120,640;box(60,120,500,560,'6b3b1f' if hot else '17405f',18,a=.45*a);wall(X+165,Y,90,330,a);line(70,Y,550,Y,'8ea2ac',7,a)
    u=(t/3.2)%1
    if u<.3:x,y=mix(100,X+130,u/.3),Y
    elif u<.5:x,y=X+130,mix(Y,Y-330,(u-.3)/.2)
    elif u<.66:x,y=mix(X+130,X+300,(u-.5)/.16),Y-330-30*sin(pi*(u-.5)/.16)
    elif u<.8:x,y=X+300,mix(Y-330,Y,(u-.66)/.14)
    else:x,y=mix(X+300,530,(u-.8)/.2),Y
    person(x,y,coral if hot else ice,a*min(1,10*u,10*(1-u)),1,.72)
    if hot:
        for k in range(8):z=2*pi*k/8+.3*g.T;line(480+50*cos(z),185+50*sin(z),480+68*cos(z),185+68*sin(z),gold,7,a)
        dot(480,185,38,gold,a=a)
    else:
        for k in range(9):x=80+53*k+12*sin(g.T+k);y=140+(k*71+70*g.T)%480;dot(x,y,7,'eaf6ff',a=a*.9)


JUICE,PALE='b5215f','f3c9d3'


def blend(p,q,k):return ''.join(f'{int(mix(int(p[i:i+2],16),int(q[i:i+2],16),clamp(k))):02x}' for i in(0,2,4))
def left(day,c):return E(-log(1/.8)/5*day*{8:1.,6:5/6.389,4:5/8.194}[c])


def bottle(x,y,w,h,share,a=1):
    """A juice bottle whose colour follows the share of pigment left."""
    if a<.02:return
    q=blend(PALE,JUICE,(share-.55)/.45)
    with layer(opacity=a):
        box(x+w*.3,y-46,w*.4,44,'d8dee2',8);n=x+w*.34;m=x+w*.66
        P=[(n,y),(n,y+50),(x+10,y+110),(x,y+150),(x,y+h-14),(x+16,y+h),(x+w-16,y+h),(x+w,y+h-14),(x+w,y+150),(x+w-10,y+110),(m,y+50),(m,y)]
        poly(P,'14384a');S=[(x+6+(w-12)*i/20,y+125+4*sin(2.4*g.T+i*.6)) for i in range(21)];poly(S+[(x+w-6,y+h-16),(x+w-18,y+h-5),(x+18,y+h-5),(x+6,y+h-16)],q);path(P+[P[0]],GLASS,7);line(x+24,y+170,x+24,y+h-50,'ffffff',7,.35)


def gauge(x,y,h,share,a=1,mark=True):
    """Pigment left; full scale is the starting amount."""
    box(x,y,58,h,'0c2533',6,a=a);box(x,y+h*(1-share),58,h*share,JUICE,4,a=a);box(x,y,58,h,GLASS,6,5,a=a)
    if mark:dash(x-16,y+h*.2,x+74,y+h*.2,gold,6,a)


def two(day,ends=False):
    d8=min(day,5) if ends else day
    for x,c,d,q in((110,8,d8,coral),(590,4,day,ice)):
        s=left(d,c);bottle(x,190,210,440,s);gauge(x+255,220,410,s);txt(x+130,690,f'{c} ℃',56,q,b=1)
    txt(365+36,180,'八成',40,gold,-1,b=1)


def frame_(x,y,w,h,a,b,A=1):line(x,y,x+w,y,GLASS,7,A);line(x,y,x,y-h,GLASS,7,A);txt(x+w,y+44,a,42,g.sub,1,b=1,a=A);txt(x+18,y-h-10,b,42,g.sub,-1,b=1,a=A)
ROOM=[(560,235),(230,570),(890,570)]
RQ=['f0b84a','58b7ec','7fd36a']
SEAT=[(-66,18),(-22,40),(22,18),(66,40)]


def tiny(x,y,q,a=1,walk=0.,s=.42):person(x,y,q,a,walk,s)


def door(i,frac,lane=0.):
    """Point on the corridor from room i to the next one; frac 0..1; lane is a sideways shift."""
    (x,y),(X,Y)=ROOM[i],ROOM[(i+1)%3];L=hypot(X-x,Y-y);u,v=(X-x)/L,(Y-y)/L;s,e=.24,.76
    f=s+(e-s)*frac;return x+(X-x)*f-v*lane,y+(Y-y)*f+u*lane


def rooms(ring,T,a=1,glow_=(1,1,1),tick=0.,x0=0,y0=0,s=1.,n=True):
    """Three rooms; ring 1: everybody walks round, 0: every door has one out and one in."""
    with layer(x0,y0,s,opacity=a):
        for i in range(3):
            A,B=door(i,-.15),door(i,1.15);line(*A,*B,'365868' if ring is None else '1d5063' if glow_[i]>.5 else '17394a',92)
        for i,(x,y) in enumerate(ROOM):
            box(x-125,y-85,250,170,'123a4d',14);box(x-125,y-85,250,170,RQ[i],14,7)
            for k,(dx,dy) in enumerate(SEAT):w=wob(k+5*i,5);tiny(x+dx+w[0],y+dy+w[1]*.4+22,RQ[(k+i)%3],1,.3)
            if n:txt(x+(165 if i==0 else 0),y+(-50 if i==0 else 118),'4',60,gold,b=1)
        for i in range(3):
            if ring is None:continue
            q=RQ[i]
            for k in range(2):
                u=(T*.42+k/2)%1
                if ring>.02:
                    for d in(0,):p=door(i,u,0);tiny(p[0],p[1]+38,RQ[(k+i)%3],ring*min(1,8*u,8*(1-u)),1.,.45)
            if ring<.98:
                u=(T*.42)%1;A=(1-ring)*min(1,8*u,8*(1-u));p=door(i,u,-24);r=door(i,1-u,24);tiny(p[0],p[1]+34,RQ[i],A*max(.25,glow_[i]),1.,.42);tiny(r[0],r[1]+34,RQ[(i+1)%3],A*max(.25,glow_[i]),1.,.42)
            if tick>.02:
                c=clamp(tick*3-i);x,y=door(i,.5,[-82,0,-82][i]);y+=72 if i==1 else 0
                if c>.02:dot(x,y,34,'0c2533',a=c);dot(x,y,34,mint,6,a=c);path([(x-15,y),(x-4,y+13),(x+17,y-13)],mint,9,c)


def hidden(T,n):
    """Corridors covered by a cloth, so the way people walk is not visible yet."""
    rooms(None,T,1,n=n)
    for i in range(3):
        for k in range(3):x,y=door(i,(.5+(k-1)*.34+.05*sin(1.5*T+k)));txt(x,y,'?',52,gold,b=1,a=.45+.4*sin(3*T+i+1.3*k))


def thermo(x,y,h,v,a=1):
    box(x-22,y,44,h,'0c2533',22,a=a);box(x-22,y,44,h,GLASS,22,6,a=a);H=(h-30)*mix(.25,.9,v);box(x-10,y+h-H,20,H,coral,8,a=a);dot(x,y+h+22,40,coral,a=a);dot(x,y+h+22,40,GLASS,5,a=a)


def wheel(x,y,r,t,q=gold,a=1,ink='0c2533'):
    if a<.02:return
    P=[]
    for k in range(40):
        for f,R in((0,r),(.25,r*1.16),(.5,r*1.16),(.75,r)):
            if k<10:z=t+2*pi*(k+f)/10;P.append((x+R*cos(z),y+R*sin(z)))
    poly(P,q,a=a);dot(x,y,r*.5,ink,a=.5*a);line(x,y,x+r*.9*cos(t),y+r*.9*sin(t),ink,7,a)


DK,LT='6b3fc0','ddd0f7'
ORD=list(range(48));Random(11).shuffle(ORD)


def tint(s):return blend(LT,DK,(s-.2)/.8)
def dark(k,share,T):
    """1 if molecule k is dark now; the dark ones always make up `share` of the crowd."""
    u=(ORD[k]/48+T*.06)%1;e=.012;return clamp((share-u)/e+.5)*clamp(.5+u/e) if u<.5*(1+share) else clamp(.5-(1-u)/e)


def field(x,y,w,h,share,T,mark=(),n=48,cols=8,r=21,a=1):
    box(x,y,w,h,'123a4d',16,a=.8*a);box(x,y,w,h,GLASS,16,6,a=a);rows=n//cols;down=up=0
    for k in range(n):
        X=x+w*(k%cols+.5)/cols;Y=y+h*(k//cols+.5)/rows;d=dark(k,share,T);b=wob(k,4);p=4*d*(1-d);ball(X+b[0],Y+b[1],r*(1+.25*p),blend(LT,DK,d),'2a1a55',a)
        if p>.3:glow(X,Y,40,gold,.5*p*a)
        if k in mark:dot(X+b[0],Y+b[1],r+9,gold,6,a=a*mark[k] if isinstance(mark,dict) else a)


def sticker(x,y,share,s=1.,a=1):
    w=250*s;h=250*s;box(x-w/2+7,y-h/2+9,w,h,'06121a',26,a=.35*a);box(x-w/2,y-h/2,w,h,tint(share),26,a=a);box(x-w/2,y-h/2,w,h,'ffffff',26,6,a=.8*a);poly([(x+w/2-50*s,y-h/2),(x+w/2,y-h/2+50*s),(x+w/2-50*s,y-h/2+50*s)],'f4f1fb',a=.85*a)


def tiles(x,y,w,h,a=1):
    box(x,y,w,h,'9fb4bd',8,a=a)
    for i in range(4):
        for j in range(2):box(x+8+i*(w-8)/4,y+8+j*(h-8)/2,(w-8)/4-8,(h-8)/2-8,'c7d6dc',6,a=a)


def clock(x,y,r,t,a=1):
    dot(x,y,r,'f4efe0',a=a);dot(x,y,r,'6d5630',7,a=a)
    for k in range(12):z=pi*k/6;line(x+.82*r*cos(z),y+.82*r*sin(z),x+.92*r*cos(z),y+.92*r*sin(z),'6d5630',4,a)
    z=2*pi*t-pi/2;line(x,y,x+.72*r*cos(z),y+.72*r*sin(z),'b5402a',7,a);z=2*pi*t/12-pi/2;line(x,y,x+.45*r*cos(z),y+.45*r*sin(z),'3a2a24',9,a)


DRK,DRK2='e08a2e','f3d08a'


def glassful(x,y,w,h,c,seed=3,N=40,a=1,full=100.):
    """A drink; c is the strength, one grain stands for full/N."""
    if a<.02:return
    with layer(opacity=a):
        poly([(x+6,y+70),(x+w-6,y+70),(x+w-26,y+h-6),(x+26,y+h-6)],blend(DRK2,DRK,clamp(c/full)**.7),a=.92);S=[(x+5+(w-10)*i/20,y+70+4*sin(2.5*g.T+i*.7)) for i in range(21)];path(S,'fff4dc',6);path([(x,y),(x+24,y+h),(x+w-24,y+h),(x+w,y)],GLASS,9)
        for k,(X,Y) in enumerate(spots(seed,N,x+42,y+100,w-84,h-130,34)):
            z=clamp(c/full*N-k)
            if z>.02:b=wob(k,5);ball(X+b[0],Y+b[1],12*z,'8a3a12','3a1606')


def helper(x,y,s,a):path([(x+r*cos(z),y+r*sin(z)) for z,r in [(2*pi*k/10-pi/2,(44 if k%2==0 else 20)*s) for k in range(11)]],gold,7,a);dot(x,y,14*s,gold,a=a)


HAL={'I':('8e5bd0','3a1c66',34),'C':(CHL,CHLD,31),'B':('a84a2c','4a1c10',33),'H':(HYD,HYDD,20),'O':(OXY,OXYD,24),'X':('30383e','aab4ba',26)}


def one(k,x,y,s=1.,a=1,free=False):
    q,e,r=HAL[k]
    if free:dot(x,y,(r+15+3*sin(6*g.T))*s,gold,a=.35*a)
    ball(x,y,r*s,q,e,a)
def pairm(k,l,x,y,s=1.,t=0.,a=1):
    r,o=HAL[k][2]*s,HAL[l][2]*s;d=.72*(r+o)/2;one(k,x-d*cos(t),y-d*sin(t),s,a);one(l,x+d*cos(t),y+d*sin(t),s,a)


def bag(x,y,a=1):
    P=[(x,y+40),(x+30,y),(x+60,y+36),(x+110,y+4),(x+170,y+36),(x+230,y+4),(x+290,y+36),(x+330,y+2),(x+370,y+40),(x+390,y+500),(x-20,y+500)];poly(P,'c98f4e',a=a);path(P+[P[0]],'7a4f22',7,a);box(x+15,y+64,340,26,'8a3a2a',8,a=a);poly([(x+35,y+110),(x+345,y+110),(x+355,y+470),(x+20,y+470)],'f6ecd6',a=a)


def watch_(x,y,r,v,a=1,q=mint):
    if a<.02:return
    box(x-13,y-r-28,26,26,'aab7bf',5,a=a);dot(x,y,r,'f4efe0',a=a);dot(x,y,r,q,9,a=a)
    for k in range(12):t=2*pi*k/12;line(x+.8*r*cos(t),y+.8*r*sin(t),x+.9*r*cos(t),y+.9*r*sin(t),'6d5630',4,a)
    t=2*pi*v-pi/2;line(x,y,x+.68*r*cos(t),y+.68*r*sin(t),'b5402a',8,a);dot(x,y,9,'3a2a24',a=a)


OIL,OILB='f2c94c','a8641e'


def o2(x,y,s=1.,t=0.,a=1):
    for k in(-1,1):ball(x+21*k*s*cos(t),y+21*k*s*sin(t),27*s,OXY,OXYD,a)


def h2o(x,y,s=1.,t=0.,a=1):
    for k in(-.9,.9):ball(x+30*s*cos(t+pi/2+k),y+30*s*sin(t+pi/2+k),19*s,HYD,HYDD,a)
    ball(x,y,28*s,OXY,OXYD,a)


def oil(x,y,s=1.,v=0.,cap=0.,lev=.72,a=1):
    """A kitchen oil bottle, bottom centre at x,y; v 0 fresh, 1 gone off; cap 0 open, 1 on."""
    if a<.02:return
    with layer(x,y,s,opacity=a):
        P=[(-38,-430),(-38,-350),(-105,-270),(-105,-14),(-90,0),(90,0),(105,-14),(105,-270),(38,-350),(38,-430)];poly(P,'123a4d',a=.7);top=-10-330*lev
        poly([(-97,max(top,-268)+3*sin(2*g.T))]+([(-97,top)] if top>-268 else [])+[(97,max(top,-268)-3*sin(2*g.T)),(97,-16),(86,-7),(-86,-7),(-97,-16)],blend(OIL,OILB,v),a=.92);path(P,GLASS,8);line(-76,-240,-76,-60,'ffffff',9,.45)
        box(-62,-190,124,92,'f4efe0',8);txt(0,-144,'油',60,'7a4a12',b=1);yy=-462-120*(1-cap);z=clamp(cap*3)
        if z>.02:box(-50,yy,100,58,'c8453a',9,a=z);[line(-34+17*k,yy+8,-34+17*k,yy+50,'8a2a22',4,z) for k in range(5)]


def cal(x,y,n,unit='天',a=1,s=1.):
    """A tear-off calendar showing n."""
    if a<.02:return
    f=n%1;n=int(n)
    with layer(x,y,s,opacity=a):
        box(-95,-95,190,200,'f4efe0',12);box(-95,-95,190,46,'c8453a',12);txt(0,8,str(n),92 if n<100 else 74,'2a2420',b=1);txt(0,76,unit,40,'7a6a58',b=1)
        if 0<f<.45:
            with layer(60*f/.45,140*f/.45,1,.5*f/.45,1-f/.45):box(-95,-48,190,150,'fffaf0',8);txt(0,8,str(max(0,n-1)),92,'2a2420',b=1)


NIT,NITD='5b7fd6','1c2f66'


def mol(x,y,s=1.,k=0,a=1,core='e7edf0'):
    """Benzene ring with its nitrogen tail on the right; k 0 nitro, 1 nitroso, 2 hydroxylamine, 3 amine, -1 bare N."""
    if a<.02:return
    with layer(x,y,s,opacity=a):
        V=[(70*cos(pi/3*i),70*sin(pi/3*i)) for i in range(6)];path(V+[V[0]],core,11)
        for i in(0,2,4):
            p,q=V[i],V[(i+1)%6];line(p[0]*.76,p[1]*.76,q[0]*.76,q[1]*.76,core,8)
        line(70,0,135,0,core,11)
        def O(t,d=58,r=30):line(150,0,150+d*cos(t),d*sin(t),core,10);ball(150+d*1.05*cos(t),d*1.05*sin(t),r,OXY,OXYD)
        def H(t,d=50,r=21):line(150,0,150+d*cos(t),d*sin(t),core,8);ball(150+d*1.05*cos(t),d*1.05*sin(t),r,HYD,HYDD)
        if k==0:O(-.9);O(.9)
        if k==1:O(0,62)
        if k==2:O(-.7);H(.9);ball(150+92*cos(-.7)+14,92*sin(-.7)-22,19,HYD,HYDD)
        if k==3:H(-.9);H(.9)
        ball(150,0,31,NIT,NITD)


def jeans(x,y,s=1.,v=0.,a=1):
    """A pair of jeans, waist centre at x,y; v 0 undyed, 1 blue."""
    if a<.02:return
    q=blend('d8d2c4','2f5fb0',v);e=blend('8a8478','1b3766',v)
    with layer(x,y,s,opacity=a):
        P=[(-105,0),(105,0),(118,120),(140,430),(38,430),(6,170),(-6,170),(-38,430),(-140,430),(-118,120)];poly(P,q);path(P+[P[0]],e,7);box(-107,-8,214,34,blend('c8c2b4','274f94',v),4);path([(-107,26),(107,26)],e,5);line(0,26,0,150,e,5);dot(0,9,9,'d9a441')
        for d in(-1,1):path([(d*(45+50*i/8),26+46*sin(pi/2*i/8)) for i in range(9)],'e0b060',5);line(d*109,120,d*128,402,'e0b060',3,.8)
        box(-140,404,102,8,'e0b060',0,a=.8);box(38,404,102,8,'e0b060',0,a=.8)


def cellw(x,y,w,h,a=1,on=1.,q='2b6f8c',plates=True):
    """A beaker with two electrodes; left is the cathode."""
    if a<.02:return
    with layer(opacity=a):
        poly([(x+5,y+70),(x+w-5,y+70),(x+w-5,y+h-22),(x+w-22,y+h-5),(x+22,y+h-5),(x+5,y+h-22)],q,a=.5);path([(x+5+(w-10)*i/24,y+70+3*sin(3*g.T+i*.9)) for i in range(25)],'bfe6f5',6);path([(x,y),(x,y+h-20),(x+20,y+h),(x+w-20,y+h),(x+w,y+h-20),(x+w,y)],GLASS,9)
        if plates:
            for X,c in((x+.16*w,'7cc4ea'),(x+.84*w,coral)):box(X-15,y-30,30,h-40,'aab4bb',5);box(X-15,y-30,30,h-40,c,5,5);line(X,y-30,X,y-70,c,9)


def el(x,y,r=13,a=1):
    if a>.02:glow(x,y,r*2.4,gold,.5*a);dot(x,y,r,gold,a=a);line(x-r*.5,y,x+r*.5,y,'5a3a10',4,a)


def bolt(x,y,s=1.,q=gold,a=1):poly([(x+d*s,y+e*s) for d,e in((10,-60),(-34,8),(-4,8),(-14,60),(34,-12),(4,-12),(24,-60))],q,a=a)


def s01():
    jeans(200,190,1.08,.95);a=max(.25,cue(3));b=max(.3,cue(4));x=400
    box(x+10,290,250,290,'2a4552',60,a=b);box(x+10,290,250,290,'b9c4ca',60,10,a=b);box(x+105,250,60,42,'b9c4ca',6,a=b)
    for k in range(3):path([(x+105+30*k+9*sin(i*.9+3*g.T+k),240-14*i) for i in range(6)],'dfe8ec',7,.7*cue(6))
    for i,(t,q) in enumerate((('氢气','ffffff'),('加热',coral),('催化剂',gold))):txt(x+135,365+75*i,t,50,q,b=1,a=cue(5+i))
    for k in range(4):poly([(x+50+50*k-15,655),(x+50+50*k+15,655),(x+50+50*k,655-58*(1+.2*sin(9*g.T+k)))],'ff8f3a',a=cue(6))
    c=max(.3,cue(8));cellw(730,330,270,250,c);bolt(865,250,.75,gold,cue(8)*(.7+.3*sin(7*g.T)))
    txt(200,695,'苯胺做的蓝',46,'8fb4f0',b=1,a=cue(3));tag(1310,290,'只插两根线',gold,390,cue(8),60);tag(1310,450,'行不行','ffffff',340,cue(9),66);qmark(1310,620,140,cue(9,.4,.2))


def s02():
    d=ease(cue(4,1.));mol(250,340,1.9,0 if d<.5 else 3,1)
    for s in(-1,1):dashed_box(540,340+s*92-66,132,132,gold if d<.5 else mint,6,cue(2)*(.6+.4*sin(5*g.T)),16)
    c=max(.25,cue(5));el(400,650-10*abs(sin(3*g.T)),34,c);txt(530,650,'× ?',84,gold,b=1,a=max(.25,cue(6)))
    txt(465,570,'喂几个电子',50,gold,b=1,a=cue(6))
    for i,t in enumerate(('2 个','4 个','6 个')):tag(1310,230+140*i,t,'ffffff',340,cue(7+i),64)
    qmark(1310,645,110,cue(10,.4))


def s03():
    def right():
        v=cue(4);f=max(.25,1-v);p=max(.25,v)
        for q,m in(('ff7f3a',1.),('ffc04a',.62),('fff0a8',.3)):poly([(1030-75*m,540),(1030-95*m,470),(1030-50*m,420-60*m),(1030-20*m,440-40*m),(1030+5*m,540-240*m*(1+.07*sin(9*g.T))),(1030+45*m,430-50*m),(1030+92*m,480),(1030+75*m,540)],q,a=f)
        arr(1150,440,1215,440,'8a4a28',10,max(.3,v));bolt(1340,420,2.0*(1+.03*sin(8*g.T)),'d98a1a',p);txt(1170,650,'热，换成电',52,'8a4a28',b=1,a=v)
    signpost('*§10.6','电有机合成简介','第六版下册　第 157–160 页','',right)


def s04():
    for x,k,t,i,q in((130,0,'挂两个氧',4,OXY),(630,3,'挂两个氢',5,'ffffff')):
        a=max(.35,cue(2));mol(x+50,370,1.25,k,a,blend('e7edf0',mint,cue(6)*(.5+.5*sin(4*g.T))) if cue(6)>.02 else 'e7edf0');txt(x+150,600,t,56,q,b=1,a=max(.15,cue(i)));glow(x+237,370,110,NIT,.5*cue(3)*max(0,1-cue(4)))
        txt(x+50,225,('硝基苯','苯胺')[k>0],48,g.sub,b=1,a=a)
    arr(480,370,575,370,gold,12,1);txt(530,690,'环一点没动',52,mint,b=1,a=cue(7));tag(1310,300,'只差尾巴',gold,360,cue(1),66);tag(1310,460,'环不动',mint,340,cue(6),68)


def s05():
    A,B,C=ease(cue(3,1.)),ease(cue(6,1.)),ease(cue(7,1.))
    for j,(x,z) in enumerate(((240,A),(560,B))):
        Y=400;ball(x,Y,62,OXY,OXYD,1)
        for s in(-1,1):t=pi/2+s*.95;ball(mix(x+s*75,x+72*cos(t),z),mix(185+10*sin(3*g.T+s),Y+72*sin(t),z),38,HYD,HYDD)
        txt(x,590,'1 个水',54,'7cc4ea',b=1,a=(cue(4) if j==0 else cue(6)))
    x=870;ball(x,400,62,NIT,NITD)
    for s in(-1,1):t=pi/2+s*.95;ball(mix(x+s*75,x+78*cos(t),C),mix(185+10*sin(3*g.T+s),400+78*sin(t),C),38,HYD,HYDD)
    txt(870,590,'氮自己',54,'8fb0ff',b=1,a=cue(7));txt(555,690,'2 + 2 + 2 = 6',70,gold,b=1,a=cue(8))
    tag(1310,290,'氧不白走',coral,360,cue(1),64);tag(1310,440,'1 个带走 2 个','ffffff',400,cue(3),56);tag(1310,600,'一共 6 个',gold,360,cue(8),66)


def s06():
    box(80,170,70,480,'aab4bb',8);box(80,170,70,480,'7cc4ea',8,7);txt(115,695,'阴极',50,'7cc4ea',b=1,a=max(.3,cue(6)))
    for k in range(6):
        X,Y=450+230*(k%3),280+230*(k//3);w=wob(k,7);X+=w[0];Y+=w[1];f=clamp(during(6,6)*6.5-k) if cue(6)>.01 else 0;a=max(.35,cue(1));ball(X,Y,62,HYD,HYDD,a);txt(X-16,Y,'H',52,'3a4a55',b=1,a=a);c=cue(3)
        u=ease(f);ex,ey=mix(130,X+34,u),mix(240+66*k,Y-30,u);dot(X+34,Y-30,19,'0c2533',a=max(.3,c)*a);dot(X+34,Y-30,19,coral,5,a=c*(1-f));el(ex,ey,16,max(cue(5)*.95,f))
        if f<.9:txt(X+80,Y-66,'+',52,coral,b=1,a=cue(2)*(1-f))
    tag(1310,290,'一个缺一个',coral,380,cue(3),60);tag(1310,450,'电子 6 个',gold,370,cue(5),66)


def s07():
    v=clamp(during(4,5)*1.15)*3 if cue(4)>.01 else 0;n=int(min(3,v));f=v-int(v) if v<3 else 0
    for k in range(4):
        x=40+255*k;on=v>=k;mol(x+55,330,.66,k,1 if on else .16)
        if k<3:arr(x+217,330,x+252,330,gold,8,.3+.7*(v>k))
    for k in range(6):
        x=150+132*k;z=clamp(v*2-k);box(x,520,112,80,'0c2533',14);box(x,520,112,80,gold,14,6,a=.4+.6*max(z,cue(2)));el(x+56,560,24,max(z,cue(2)*(1-clamp(cue(4)*3))*.9))
    for k in range(3):path([(155+264*k,625),(155+264*k,645),(391+264*k,645),(391+264*k,625)],mint,7,clamp(v-k+.2)*cue(4));txt(273+264*k,690,'2 个',48,mint,b=1,a=clamp(v-k+.2)*cue(4))
    tag(1310,290,'6 个',gold,300,cue(2),92);tag(1310,450,'两个两个喂',mint,390,cue(4),60);tag(1310,600,'中间换两次样','ffffff',400,cue(5),54)


def s08():
    a=max(.3,cue(1));b=max(.3,cue(5));box(60,160,450,500,'123a4d',20,a=a);box(60,160,450,500,GLASS,20,6,a=a);box(560,160,450,500,'123a4d',20,a=b);box(560,160,450,500,gold,20,6,a=b);txt(285,212,'老办法',52,b=1,a=a);txt(785,212,'新办法',52,gold,b=1,a=b)
    for k in range(3):w=wob(k,9);h2(150+130*k+w[0],310+w[1],1.5,g.T+k,max(.3,cue(3))*a)
    for k in range(13):dot(120+55*(k%7)+(27 if k>6 else 0),560-42*(k>6),27,'9aa7a0',a=max(.3,cue(4))*a);dot(112+55*(k%7)+(27 if k>6 else 0),552-42*(k>6),8,'dfe8e2',a=max(.3,cue(4))*a)
    txt(285,415,'3 个氢气',48,b=1,a=cue(3));txt(285,620,'镍',50,b=1,a=cue(4))
    box(600,280,44,330,'aab4bb',6,a=b);mol(780,440,.95,0 if cue(6)<.9 else 3,b)
    for k in range(6):u=(g.T*.5+k/6)%1;el(mix(645,915,u),440+(-110 if k%2 else 110)*(1-u**4),14,cue(6)*min(1,6*u,6*(1-u)))
    txt(810,620,'不留渣',52,mint,b=1,a=cue(8));tag(1310,300,'电子当药用',gold,400,cue(6),60);tag(1310,460,'干净',mint,300,cue(8),76)


def knob(x,y,r,v,q,a=1):
    dot(x,y,r,'aab7bf',a=a);dot(x,y,r,q,9,a=a);t=pi*.75+pi*1.5*v;line(x+.2*r*cos(t),y+.2*r*sin(t),x+.8*r*cos(t),y+.8*r*sin(t),'2a3238',13,a)
    for k in range(9):z=pi*.75+pi*1.5*k/8;line(x+1.16*r*cos(z),y+1.16*r*sin(z),x+1.3*r*cos(z),y+1.3*r*sin(z),q,6,a*(1 if k/8<=v+.01 else .3))


def s09():
    a,b=max(.35,cue(2)),max(.35,cue(4));I=.2+.65*cue(3,1.1);knob(240,300,88,I,gold,a);txt(240,475,'电流管快慢',48,gold,b=1,a=a);n=10
    for k in range(n):u=(g.T*(.25+.75*I)*.6+k/n)%1;el(90+310*u,575,15,clamp(I*n*1.15-k)*a*min(1,8*u,8*(1-u)))
    U=.25+.5*ease(cue(5,1.1));knob(660,300,88,U,mint,b);txt(660,475,'电压管去向',48,mint,b=1,a=b);line(510,590,620,590,'2c5263',34,b)
    for s in(-1,1):path([(620+200*i/16,590+s*62*ease(i/16)) for i in range(17)],'2c5263',34,b)
    s=-1 if U<.5 else 1
    for k in range(5):u=(g.T*.5+k/5)%1;x=mix(505,815,u);y=590+(s*62*ease((x-620)/200) if x>620 else 0);ball(x,y,14,mint if s>0 else coral,'14252e',b*min(1,8*u,8*(1-u)))
    thermo(960,230,300,.3,max(.3,cue(6)));txt(960,645,'25 ℃',48,b=1,a=cue(6));tag(1310,290,'拧快慢',gold,340,cue(3),68);tag(1310,440,'挑去向',mint,340,cue(5),68);tag(1310,600,'不用烧','ffffff',340,cue(7),66)


def s10():
    p=cue(5);box(90,560,360,130,'2b6f8c',10,a=.7);box(90,560,360,130,GLASS,10,7);box(640,250,360,130,'123a4d',10);h=100*clamp(.12+.8*during(5,7)) if cue(5)>.01 else 8;box(646,374-h,348,h,'2b6f8c',6,a=.9);box(640,250,360,130,GLASS,10,7)
    line(400,600,545,600,'5f7a86',34);line(545,600,545,210,'5f7a86',34);line(545,210,700,210,'5f7a86',34);line(700,210,700,250,'5f7a86',34)
    R=[(400,600),(545,600),(545,210),(700,210),(700,340)];L=[hypot(R[i+1][0]-R[i][0],R[i+1][1]-R[i][1]) for i in range(4)]
    for k in range(12):
        d=((g.T*.28+k/12)%1)*sum(L)
        for i in range(4):
            if d<=L[i]:u=d/L[i];dot(mix(R[i][0],R[i+1][0],u),mix(R[i][1],R[i+1][1],u),12,'bfe6f5',a=p);break
            d-=L[i]
    dot(545,500,66,'aab7bf');dot(545,500,66,gold,9);[line(545,500,545+48*cos(2*pi*k/4+6*g.T*p),500+48*sin(2*pi*k/4+6*g.T*p),'3a4a55',12) for k in range(4)];line(611,500,760,500,gold,8,max(.3,cue(4)));bolt(810,500,1.,gold,max(.3,cue(4))*(.75+.25*sin(8*g.T)))
    txt(270,520,'低处',48,b=1,a=max(.4,cue(3)));txt(940,430,'高处',48,b=1,a=max(.4,cue(3)));tag(1310,290,'自己不肯走',coral,390,cue(2),60);tag(1310,440,'电是一台泵',gold,390,cue(5),60);tag(1310,600,'推得上去',mint,370,cue(7),62)


def s11():
    cellw(110,230,860,430,1);m=max(.25,cue(2));box(524,232,32,420,'d9c49a',4,a=m);[line(524,250+26*k,556,262+26*k,'8a744a',4,m) for k in range(15)]
    for k in range(7):
        for s,q,i in((0,mint,3),(1,'c792ea',4)):x,y=spots(70+s,7,320+260*s,350,160,260,60)[k];w=wob(k+9*s,10);ball(x+w[0],y+w[1],23,q,'14252e',max(.12,clamp(cue(i)*7-k)))
    for k in range(4):u=(g.T*.3+k/4)%1;dot(mix(640,440,u),340+80*k,8,'ffffff',a=m*min(1,8*u,8*(1-u)))
    txt(540,190,'膜',56,'e8d6aa',b=1,a=cue(2));tag(1310,290,'隔张膜','e8d6aa',350,cue(2),68);tag(1310,440,'这头归这头',mint,390,cue(3),60);tag(1310,600,'不掺和','ffffff',340,cue(5),66)


def scale_(x,y,v,a=1,w=300):
    box(x-w/2,y,w,120,'dfe8ec',18,a=a);box(x-w/2+40,y+26,w-80,68,'173238',8,a=a);txt(x,y+60,v,54,mint,b=1,a=a);box(x-w/2-10,y-24,w+20,26,'aab7bf',8,a=a)


def s12():
    a=max(.35,cue(2));box(90,210,170,170,'f4efe0',30,a=a);line(140,210,140,172,'aab7bf',14,a);line(210,210,210,172,'aab7bf',14,a);bolt(175,295,.85,'d98a1a',a);txt(175,435,'2 安',60,gold,b=1,a=cue(3));v=during(4,4)*.95+.05*cue(5) if cue(4)>.01 else 0;watch_(470,300,100,v*.25,max(.35,cue(4)));txt(470,465,f'{3*v:.1f} 小时',54,mint,b=1,a=cue(4))
    for k in range(6):el(110+62*k,570+6*sin(3*g.T+k),17,max(.15,cue(5)))
    txt(265,650,'6 个换 1 个',50,gold,b=1,a=cue(5));arr(470,575,560,575,gold,10,cue(5));G=3.47*v;scale_(820,540,f'{G:.1f} 克',1)
    n=int(36*v)
    for k in range(n):
        row=0;q=k
        while q>=10-row:q-=10-row;row+=1
        dot(820-9*13+13*row+26*q,500-22*row,13,'f0d9a0');dot(820-9*13+13*row+26*q-4,496-22*row,4,'ffffff')
    txt(820,330,'苯胺',50,'f0d9a0',b=1,a=max(.3,v));tag(1310,300,'最多',g.sub,260,cue(6),60);tag(1310,440,'3.5 克',gold,360,cue(7),90)


def s13():
    cellw(90,240,560,430,1,plates=False);box(150,190,44,420,'aab4bb',6);box(150,190,44,420,'7cc4ea',6,6);mol(420,420,.9,3 if cue(1)>.5 and (g.T*.6)%1<.5 else 0)
    for k in range(10):
        u=(g.T*.3+k/10)%1;f=min(1,8*u,8*(1-u))
        if k==4:
            c=cue(2)
            if u<.3:el(mix(200,250,u/.3),600,15,f)
            else:z=(u-.3)/.7;h2(250+8*sin(6*z),mix(590,270,z),1.,2*z,c*f);el(250,600,15,(1-c)*f)
        else:el(mix(200,545,u),420+(-108 if k%2 else 108)*(1-u**4),15,f)
    txt(260,705,'氢气跑了',48,coral,b=1,a=cue(3));v=ease(cue(5,1.));scale_(850,540,f'{mix(3.47,3.13,v):.1f} 克',1,280)
    for k in range(36):
        row=0;q=k
        while q>=10-row:q-=10-row;row+=1
        z=1-v*(k>31);dot(850-117+13*row+26*q,500-22*row-60*(1-z),13,'f0d9a0',a=z)
    for k in range(10):dot(728+27*k,270,11,gold if k<9 else coral,a=max(.25,cue(4)))
    txt(850,330,'10 个跑 1 个',46,coral,b=1,a=cue(4));tag(1310,290,'开小差',coral,340,cue(1),68);tag(1310,440,'电流效率','ffffff',370,cue(6),62);tag(1310,600,'九成',gold,300,cue(7),84)


def s14():
    z=ease(cue(7,1.));J=ease(cue(8,1.2));e=cue(6,1.)
    for s in(-1,1):
        X=540+s*mix(230,72,J);Y=400
        for t in(-.94,.94):ball(X+s*40,Y+68*sin(t),25,HYD,HYDD)
        ball(X+s*72,Y,25,HYD,HYDD);ball(X,Y,46,'4a545b','aab4ba');cx=540+s*mix(230,300,z);cy=mix(520,230,z)
        if z<.5:line(X,Y+40,cx,cy-20,'aab4ba',13,1-2*z)
        with layer(cx,cy,1.,0):
            for d in(-1,1):ball(d*58,34*(1-z),33,OXY,OXYD)
            ball(0,0,38,'4a545b','aab4ba')
        u=ease(e);el(mix(cx+s*40,540+s*400,u) if e<.99 else 540+s*400,mix(560,660,u),18,max(.4,cue(5)))
    if J>.5:line(540-28,400,540+28,400,gold,16,2*J-1)
    txt(540,660,'两头一接，乙烷' if J>.5 else '两个醋酸根',52,gold if J>.5 else 'ffffff',b=1,a=max(cue(5)*(J<.5),J));txt(540,160,'二氧化碳',46,g.sub,b=1,a=z);tag(1310,290,'1834',gold,340,cue(2),96);tag(1310,440,'法拉第','ffffff',340,cue(3),66);tag(1310,600,'出来乙烷',mint,370,cue(4),62)


def s15():
    a=max(.3,cue(4));pts=[(90+135*k,365-32*k) for k in range(7)]
    for k in range(6):
        z=max(.3,clamp(during(5,5)*7-k) if cue(5)>.01 else 0);x,y=pts[k];box(x,y,128,24,'8fa0aa',4,a=z*a);line(x+6,y+24,x+6,395,'5f7a86',6,z*a);txt(x+64,y-34,str(k+1),48,coral,b=1,a=z*a)
    txt(145,440,'老路',52,coral,b=1,a=a);b=max(.3,cue(6));dash(80,480,1010,480,GLASS,5,.4);box(110,540,40,150,'aab4bb',6,a=b);box(110,540,40,150,'7cc4ea',6,6,a=b);c=ease(cue(7,1.))
    for s in(-1,1):
        X=560+s*mix(190,105,c);Y=615+8*sin(3*g.T+s)*(1-c)
        for k in range(3):ball(X+s*(k-1)*62,Y+(14 if k%2 else -10),33,'4a545b','aab4ba',b)
        ball(X+s*124,Y-10,31,NIT,NITD,b)
        if c<.95:t=0 if s<0 else pi;hand(X-s*62,Y-10,33,t,b,1.1)
    line(518,606,602,606,gold,15,clamp(4*c-3))
    for k in range(4):u=(g.T*.5+k/4)%1;el(mix(152,330,u),560+36*k,13,cue(6)*(1-c*.6)*min(1,6*u,6*(1-u)))
    txt(930,530,'新路',54,mint,b=1,a=b);tag(1310,290,'1965',gold,340,cue(2),96);tag(1310,440,'尼龙的原料','ffffff',390,cue(3),60);tag(1310,600,'拉手就接上',mint,390,cue(7),60)


def s16():
    box(90,190,56,460,'aab4bb',8);box(90,190,56,460,coral,8,7);txt(118,695,'阳极',50,coral,b=1);core='e7edf0';v=cue(6)
    u=(g.T*.16)%1 if cue(5)>.01 else .25;go=u<.5;z=ease(u*2 if go else 2-2*u);X=mix(230,600,z);Y=420-(70 if go else -70)*sin(pi*z);chg=go
    path([(230+370*k/24,420-70*sin(pi*k/24)) for k in range(25)],coral,6,.5);path([(230+370*k/24,420+70*sin(pi*k/24)) for k in range(25)],'7cc4ea',6,.5)
    a=max(.35,cue(4));ball(X,Y,50,'e070c0' if chg else 'f0c8dc','5a2048',a);txt(X,Y,'锰',46,'3a1030',b=1,a=a)
    if cue(5)>.01 and (u>.93 or u<.07):el(160,420,18,1);flash(190,420,70,.8)
    txt(415,255,'丢了一个电子',44,coral,b=1,a=cue(5));txt(415,590,'又捡回一个',44,'7cc4ea',b=1,a=cue(7))
    k=(u>.5) if v>.01 else 0
    with layer(770,420,1.3):
        V=[(70*cos(pi/3*i),70*sin(pi/3*i)) for i in range(6)];path(V+[V[0]],core,11);[line(V[i][0]*.76,V[i][1]*.76,V[(i+1)%6][0]*.76,V[(i+1)%6][1]*.76,core,8) for i in(0,2,4)];line(70,0,130,0,core,11)
        if k:
            for d in(-.9,.9):line(140,0,140+58*cos(d),58*sin(d),core,9);ball(140+58*cos(d),58*sin(d),25,OXY,OXYD)
        else:
            for d in(-1,0,1):ball(140+48*cos(d*1.2),48*sin(d*1.2),18,HYD,HYDD)
        ball(140,0,30,'4a545b','aab4ba')
    txt(830,600,'苯甲酸' if k else '甲苯',54,gold,b=1,a=max(.4,v));tag(1310,290,'找个跑腿的',gold,390,cue(3),60);tag(1310,440,'跑去干活',coral,370,cue(6),62);tag(1310,600,'回来再充','7cc4ea',370,cue(7),62)


def s17():
    cellw(130,240,820,430,1,q='5a3a5c',plates=False);a,b=cue(3,1.5),cue(4,1.5);box(526,242,28,420,'d9c49a',4,a=.7)
    for x,q,v,c in((250,'7cc4ea',a,'c9d3d8'),(790,coral,b,'2a1f22')):
        box(x,180,40,400,'8a949a',5);box(x,180,40,400,q,5,6);line(x+20,180,x+20,140,q,9)
        for k in range(30):
            R=Random(k+int(x));s=-1 if k%2 else 1;z=clamp(v*30-k);X=x+20+s*(24+R.random()*26);Y=330+240*R.random();dot(X,Y,(13+9*R.random())*z,c,a=1);dot(X,Y,(13+9*R.random())*z,'6a7880' if c!='2a1f22' else '7a5a60',3,a=z)
    for k in range(7):
        u=(g.T*.35+k/7)%1;s=k%2;ball(mix(470,315,u) if s else mix(610,765,u),370+36*k,13,'f0c8dc','5a2048',min(1,6*u,6*(1-u)))
    txt(270,705,'锰',54,'c9d3d8',b=1,a=max(.3,cue(3)));txt(810,705,'二氧化锰',54,'d9a0a8',b=1,a=max(.3,cue(4)));tag(1310,290,'两头都干活','ffffff',390,cue(2),60);tag(1310,450,'1 份电',gold,340,cue(5),68);tag(1310,600,'2 份活',mint,340,cue(6),68)


def s18():
    v=cue(2,2.);box(110,200,90,330,blend('aab4bb','4a4038',v),8);box(110,200,90,330,'7cc4ea',8,7)
    for k in range(26):R=Random(k);dot(125+60*R.random(),220+290*R.random(),11*clamp(v*26-k),'6b5a42')
    for k in range(4):u=(g.T*.5+k/4)%1;el(mix(205,260,u),250+70*k,13,(1-.9*v)*min(1,6*u,6*(1-u)))
    txt(155,590,'变懒',50,b=1,a=max(.3,cue(2)));m=cue(3);box(330,200,60,330,'d9c49a',5,a=max(.4,m))
    for k in range(9):dot(360+(-14 if k%2 else 14),225+35*k,15*m,'5a4a30')
    for k in range(4):u=(g.T*.4+k/4)%1;x=mix(290,430,u);x=min(x,310) if m>.5 and k!=1 else x;dot(x,250+70*k,10,'ffffff',a=min(1,6*u,6*(1-u)))
    txt(360,590,'堵',50,b=1,a=max(.3,m))
    for k in range(40):
        x,y=490+60*(k%8),210+66*(k//8);z=max(.35,clamp(cue(5)*44-k));ok=k in(11,29);f=cue(6) if ok else 0;h=clamp(cue(6)) if not ok else 0;A=z*(1-.6*h)
        poly([(x,y+14),(x+34,y+14),(x+34,y+40),(x,y+40)],mint if f>.5 else '2b6f8c',a=A);path([(x,y),(x,y+40),(x+34,y+40),(x+34,y)],GLASS,5,A)
        if f>.02:glow(x+17,y+22,44,mint,.5*f)
    txt(715,590,'试成的',50,b=1,a=max(.3,cue(5)));txt(715,665,'真进工厂的',50,mint,b=1,a=cue(6));tag(1310,290,'电极变懒','ffffff',370,cue(2),62);tag(1310,440,'料跟不上',coral,370,cue(4),62);tag(1310,600,'工厂里不多',gold,390,cue(7),60)


def s19():
    v=cue(4,1.2);jeans(200,190,1.08,mix(.15,.95,v));cellw(440,290,560,380,1);mol(660,520,.95,3 if v>.5 else 0);bolt(720,210,.85,gold,.75+.25*sin(7*g.T))
    for k in range(6):f=clamp(cue(6,1.2)*7-k);el(592+50*k,410,15,max(.15,f))
    for k in range(5):
        w=wob(k,8);x,y=590+62*k,630+8*(k%2);ball(x+w[0],y+w[1]*.5,17,HYD,HYDD,cue(7))
    txt(200,695,'苯胺做的蓝',46,'8fb4f0',b=1,a=v);tag(1310,290,'能',mint,260,cue(4),110);tag(1310,450,'1 个喂 6 个',gold,390,cue(6),62);tag(1310,600,'别去冒泡',coral,370,cue(9),62)


def s20():
    box(60,655,940,22,'6f8894',8);box(80,677,900,40,'2c4a58',4);oil(330,655,.94,0,0,a=max(.3,cue(4)));cal(800,300,1+11*during(5,5) if cue(5)>.01 else 1,'天',max(.3,cue(5)),1.15);txt(800,475,'还清亮',50,OIL,b=1,a=cue(6))
    for k in range(5):u=g.T*.9+k*1.26;o2(330+190*cos(u)*(.7+.1*k),185+(k%3)*22+22*sin(1.7*u),.8,u,cue(7))
    tag(1310,290,'该走的',gold,340,cue(2),66);tag(1310,440,'就走得快吗','ffffff',390,cue(3),60);qmark(1310,620,140,cue(8,.4,.1))


def poster():
    g.T=1.;jeans(250,170,1.25,.95);mol(560,420,1.6,0);bolt(960,220,1.5);[el(560+80*k,640,26) for k in range(6)];qmark(1330,420,240,1)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
