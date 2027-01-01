"""第 101 集（§9.7 电动势测定的应用）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


ZNC,MNO='c3cfd6','2a262b'


def can(x,y,w,h,zn=.16,used=0.,eat=0.,a=1,lab=False):
    """A sliced-open dry cell; zn is the zinc wall as a share of the width, used greys the powder, eat thins the wall."""
    if a<.02:return
    with layer(opacity=a):
        t=zn*w*(1-eat);box(x+w/2-34,y-30,68,34,'b98f4a',6);box(x,y,w,h,'3a4a52',16);box(x,y,w,h,ZNC,16);box(x+t,y+18,w-2*t,h-18-max(14,t*.8),'d8c9a0',6);m=t+12;box(x+m,y+26,w-2*m,h-52-max(6,t*.7),blend(MNO,'8d878c',used),6)
        for k in range(46):R=Random(k);dot(x+m+8+(w-2*m-16)*R.random(),y+36+(h-76-t*.7)*R.random(),5,blend('5a5060','a8a2a6',used))
        box(x+w/2-15,y-8,30,h*.78,'6b747a',5);box(x,y,w,h,GLASS,16,7)


def bulb(x,y,on,s=1.,a=1):
    if a<.02:return
    glow(x,y,150*s,'ffe28a',.75*on*a)
    with layer(x,y,s,opacity=a):
        dot(0,0,52,blend('3a4a52','ffe9a8',on),a=.95);dot(0,0,52,GLASS,7);box(-24,46,48,40,'8fa0aa',5);path([(-18,46),(-14,6),(-5,20),(5,6),(14,20),(18,46)],blend('8a949a','ff9a2e',on),6)


def torch(x,y,on,s=1.):
    """A torch pointing right, head at x,y."""
    with layer(x,y,s):
        if on>.02:poly([(60,-62),(330,-170),(330,170),(60,62)],'ffe28a',a=.35*on)
        box(-250,-38,210,76,'4a6a7a',14);poly([(-50,-38),(20,-78),(60,-78),(60,78),(20,78),(-50,38)],'5f8496');box(54,-80,14,160,blend('8a949a','fff3c0',on),5);box(-170,-52,54,18,'c8453a',6)
        for k in range(4):line(-235+14*k,-28,-235+14*k,28,'35505c',5)


VIN,GAS,SODA='e7c06a','d8f1fb','f4efe6'


def bub(x,y,r,a=1):
    if a>.02:dot(x,y,r,'bfe6f5',a=.25*a);dot(x,y,r,GAS,max(3,r*.13),a=a);path([(x+.6*r*cos(t),y+.6*r*sin(t)) for t in [3.5+.9*k/8 for k in range(9)]],'ffffff',max(3,r*.13),.8*a)


def brew(x,y,w,h,f=1.,n=14,a=1,seed=0,split=0):
    """Vinegar in a glass; f is how hard it bubbles."""
    if a<.02:return
    with layer(opacity=a):
        poly([(x+5,y+80),(x+w-5,y+80),(x+w-5,y+h-22),(x+w-22,y+h-5),(x+22,y+h-5),(x+5,y+h-22)],VIN,a=.55);S=[(x+5+(w-10)*i/24,y+80+(3+4*f)*sin(4*g.T+i*.9)) for i in range(25)];path(S,'fff1cc',6);path([(x,y),(x,y+h-20),(x+20,y+h),(x+w-20,y+h),(x+w,y+h-20),(x+w,y)],GLASS,9)
        for k in range(6):dot(x+w/2+(k-2.5)*w/9,y+h-16-5*(k%2),11,SODA)
        for k in range(n):
            z=clamp(f*n-k)
            if z<.05:continue
            R=Random(k+41*seed);u=(g.T*(.35+.25*R.random())+R.random())%1;X=x+30+(w-60)*((k+.5)/n if n>6 else R.random())+8*sin(5*g.T+k);r=(8+12*u)*(.7+.5*R.random());bub(X,mix(y+h-30,y+84,u),r,z*min(1,8*(1-u)))


FEC,RST,SEA='9aa7b0','a8562a','3f8fb8'


def dome(u,H):return H*(max(0,1-(2*u-1)**2))**.55


def drop(cx,Y,W,H,pit=0.,rust=0.,a=1,slab=(70,1010),D=150,wet=1.):
    """A drop on sheet iron in section; pit 0..1 eats the middle, rust 0..1 builds the ring."""
    if a<.02:return
    with layer(opacity=a):
        L,R=slab;dp=lambda x:92*pit*E(-((x-cx)/(.17*W))**2);N=60;top=[(L,Y)]+[(cx-W/2+W*k/N,Y+dp(cx-W/2+W*k/N)) for k in range(N+1)]+[(R,Y)]
        poly(top+[(R,Y+D),(L,Y+D)],FEC)
        if wet>.02:
            arc=[(cx-W/2+W*k/N,Y-dome(k/N,H)-2*sin(2.4*g.T+k*.3)*(0<k<N)) for k in range(N+1)];poly(arc+top[::-1][1:-1],SEA,a=.5*wet);path(arc,'bfe6f5',8,wet)
        path(top,'dfe8ec',7)
        for s in(-1,1):
            for k in range(26):
                z=clamp(rust*26-k)
                if z>.02:R_=Random(k+(s>0)*50);x=cx+s*W*(.33+.14*(R_.random()-.5)*2*.8);dot(x,Y-6-20*R_.random()*(1-abs(abs(x-cx)/W-.33)*5),(9+9*R_.random())*z,blend(RST,'d98a4a',R_.random()))


def fe(x,y,s=1.,ion=0.,a=1):
    ball(x,y,27*s,blend('8f9ca5','d9b27a',ion),'2a343a',a);txt(x,y,'铁',int(32*s),'1c2428',b=1,a=a)
    if ion>.5:txt(x+30*s,y-26*s,'2+',int(32*s),coral,b=1,a=a*(2*ion-1))


def oh(x,y,s=1.,a=1):ball(x-10*s,y,19*s,OXY,OXYD,a);ball(x+15*s,y-5*s,12*s,HYD,HYDD,a)


def rack(x,y,v,wet=1.,a=1,coat=0.):
    """An iron shelf; v is how rusty, wet shows hanging drops, coat paints it."""
    with layer(x,y,1,opacity=a):
        q=blend('7f8d97','3f9a86',coat)
        B=[(0,0,22,420),(430,0,22,420),(0,60,452,22),(0,230,452,22),(0,390,452,22)]
        for X,Y,w,h in B:box(X,Y,w,h,q,4);box(X,Y,w,h,'2a343a',4,4)
        for k in range(6):line(60+66*k,82,60+66*k,230,q,9)
        for k in range(44):
            R_=Random(k);b=B[k%5];z=clamp(v*44-k)*(1-coat);X,Y=b[0]+b[2]*R_.random(),b[1]+b[3]*R_.random();dot(X,Y,(8+10*R_.random())*z,blend(RST,'d98a4a',R_.random()),a=.95)
        for k in range(11):
            X,Y=20+41*k,(82,252,412)[k%3];s=1+.12*sin(2*g.T+k)
            if wet>.02:dot(X,Y+13*s,12,SEA,a=.85*wet);poly([(X-9,Y+8),(X+9,Y+8),(X,Y-7)],SEA,a=.85*wet);dot(X-4,Y+10,3,'ffffff',a=wet)


def rain(a):
    for k in range(18):
        R_=Random(k);u=(g.T*(.9+.3*R_.random())+R_.random())%1;x=70+620*R_.random();line(x,120+560*u,x-7,146+560*u,'7cc4ea',5,a*.8*min(1,6*(1-u)))


KQ={'银':('e9eff3','5f6c74'),'铜':('d07c3c','5a2c10'),'锌':('9db4d6','2f4260'),'氢':('ffffff','6a7780')}
SC={'银':.80,'铜':.34,'氢':-.41,'锌':-.76}


def ion(k,x,y,r=34,ch=1.,a=1):
    """An ion; ch fades the plus signs as it becomes metal."""
    if a<.02:return
    q,e=KQ[k];ball(x,y,r,q,e,a);txt(x,y,k,int(r*1.05),'1c2428',b=1,a=a)
    if ch>.05:txt(x+r*.95,y-r*.9,{'银':'+','氢':'+','铜':'2+','锌':'2+'}[k],max(30,int(r*.95)),coral,b=1,a=a*ch)


def tank(x,y,w,h,q='2b6f8c',a=1):
    if a<.02:return
    with layer(opacity=a):
        poly([(x+5,y+60),(x+w-5,y+60),(x+w-5,y+h-22),(x+w-22,y+h-5),(x+22,y+h-5),(x+5,y+h-22)],q,a=.5);path([(x+5+(w-10)*i/24,y+60+3*sin(3*g.T+i*.9)) for i in range(25)],'bfe6f5',6);path([(x,y),(x,y+h-20),(x+20,y+h),(x+w-20,y+h),(x+w,y+h-20),(x+w,y)],GLASS,9)


def screw(x,y,s=1.,coat=0.,a=1):
    """An iron screw; coat 0..1 covers it from the tip up with bright zinc."""
    if a<.02:return
    with layer(x,y,s,opacity=a):
        I='77848d';e='2a343a';box(-75,-170,150,56,I,12);box(-30,-114,60,250,I,4);poly([(-30,136),(30,136),(0,190)],I);z=clamp(coat);H=190-360*z
        if z>.02:
            q='cfe0f2'
            if H<190:poly([(-30,max(136,H)),(30,max(136,H)),(0,190)],q)
            if H<136:box(-30,max(-114,H),60,136-max(-114,H),q,2)
            if H<-114:box(-75,max(-170,H),150,-114-max(-170,H),q,12)
        for k in range(9):line(-40,-96+26*k,40,-82+26*k,blend(e,'5f7c9c',z),7)
        box(-75,-170,150,56,e,12,6);path([(-30,-114),(-30,136),(0,190),(30,136),(30,-114)],e,6);line(-28,-142,28,-142,e,8)


def crowd(seed,n,x,y,w,h,kinds,X,Y,sp=.16,a=1,r=27,stop=()):
    """Ions drifting along separate lanes from the liquid to the metal at X."""
    n=min(n,6);far=x if X>x else x+w
    for k in range(n):
        t=kinds[k%len(kinds)];py=y+h*(k+.5)/n+3*sin(2*g.T+k);u=(g.T*sp+k*.38+seed*.07)%1;ion(t,mix(far,X,ease(u)),py,r,1-clamp(6*u-5),a*min(1,7*u,9*(1-u)))


def scale(x=330,top=170,bot=650,hi=.95,lo=-1.25,a=1,zero=True):
    """Upright score ruler; returns the height of a score."""
    Y=lambda v:mix(top,bot,(hi-v)/(hi-lo))
    with layer(opacity=a):
        box(x-18,top-10,36,bot-top+20,'173f50',10);box(x-18,top-10,36,bot-top+20,GLASS,10,6)
        for k in range(-5,4):y=Y(k*.25);top-4<y<bot+4 and line(x-18,y,x+(2 if k%2 else 12),y,GLASS,4,.7)
        if zero:dash(x-120,Y(0),x+120,Y(0),g.sub,4,.6);txt(x-155,Y(0),'0',48,g.sub,b=1)
    return Y


def tagm(k,x,y,t='',a=1,side=1):
    """A name plate pinned on the ruler at height y."""
    if a<.02:return
    q=KQ[k][0];line(x+side*18,y,x+side*80,y,q,8,a);ball(x+side*118,y,40,q,KQ[k][1],a);txt(x+side*118,y,k,42,'1c2428',b=1,a=a)
    if t:txt(x+side*175,y,t,50,q,-side,b=1,a=a)


CUQ,BLUE='d07c3c','2f7fc0'


def badge(x,y,s=1.,v=0.,a=1):
    """A round badge with a star; v 0 bare steel, 1 copper."""
    if a<.02:return
    with layer(x,y,s,opacity=a):
        q=blend('a9b4bc',CUQ,v);e=blend('4a555c','6a3212',v);line(0,-250,0,-84,'8fa0aa',8);dot(0,-92,15,e,6);dot(0,0,88+7*v,q);dot(0,0,88+7*v,e,7);dot(0,0,66,e,5,a=.7);P=[(r*cos(pi/2*3+pi*k/5),r*sin(pi/2*3+pi*k/5)) for k in range(10) for r in [48 if k%2==0 else 20]];poly(P,blend('dfe6ea','f0b080',v));path(P+[P[0]],e,5)


def meter(x,y,r,v,eq=0.,a=1,lab=True):
    """Half-dial potential meter; v and eq in -1..1, left is down."""
    if a<.02:return
    with layer(x,y,1,opacity=a):
        A=lambda u:-pi/2+1.15*u;P=[(r*cos(A(-1+k/15)),r*sin(A(-1+k/15))) for k in range(31)];poly(P+[(r*.25,r*.22),(-r*.25,r*.22)],'f4efe0');path(P+[(r*.25,r*.22),(-r*.25,r*.22),P[0]],gold,8)
        for k in range(9):t=A(-1+k/4);line(.84*r*cos(t),.84*r*sin(t),.94*r*cos(t),.94*r*sin(t),'6d5630',5)
        t=A(eq);line(.6*r*cos(t),.6*r*sin(t),.95*r*cos(t),.95*r*sin(t),'2f9a7a',9)
        if abs(v-eq)>.02:poly([(0,0)]+[(.58*r*cos(A(mix(eq,v,k/12))),.58*r*sin(A(mix(eq,v,k/12)))) for k in range(13)],coral,a=.35)
        t=A(v);line(0,0,.8*r*cos(t),.8*r*sin(t),'b5402a',9);dot(0,0,13,'3a2a24')


H2Q,O2Q='dff3fb','ff9a88'


def aa(x,y,s=1.,a=1):
    """A lying dry cell, plus end on the right."""
    if a<.02:return
    with layer(x,y,s,opacity=a):box(-68,-32,126,64,'2f8f6a',8);box(28,-32,30,64,gold,6);box(58,-13,12,26,'cfd8df',3);box(-68,-32,126,64,'0c2533',8,5);line(-52,0,-32,0,'ffffff',7);line(33,0,53,0,'5a3a10',7);line(43,-10,43,10,'5a3a10',7)


def ring(x,y,r,q,a=1):dot(x,y,r,q,a=.3*a);dot(x,y,r,q,4,a=a)


def film(x,y0,y1,n,q,g_,a=1,r=11):
    """Gas beads clinging to both sides of a rod; g_ 0..1."""
    for k in range(n):
        R_=Random(k+n);s=-1 if k%2 else 1;rr=r*(.7+.5*R_.random())*clamp(1.6*g_-.6*k/n)
        if rr>1.5:ring(x+s*(14+rr),mix(y0,y1,(k+.5)/n),rr,q,a)


def rise(x,y0,y1,n,q,b,w=60,seed=1,a=1,ph=.37):
    """Bubbles leaving a rod; b 0..1 sets how many."""
    for k in range(n):
        R_=Random(seed*50+k);u=(g.T*(.28+.14*R_.random())+k*ph)%1;s=-1 if k%2 else 1
        ring(x+s*(26+w*R_.random()*u),mix(mix(y1,y0,.55*R_.random()),y0,u),7+10*u,q,a*clamp(b*n-k)*min(1,8*u,8*(1-u)))


def rig(n,i=0.,gas=0.,bb=0.,m=None,liquid='2b6f8c',q=(H2Q,O2Q),a=1,core='3a3f44'):
    """Two rods in a cup; n cells on top or a meter m. i>0 sends electrons down the left rod."""
    L,Rr,Y=210,560,172;tank(90,300,590,380,liquid,a);path([(L,250),(L,Y),(Rr,Y),(Rr,250)],'8fa0aa',8,a)
    for x in(L,Rr):box(x-15,232,30,350,core,6,a=a);box(x-15,232,30,350,'9fb0ba',6,3,a=.7*a)
    if n==1:aa(385,Y,1.1,a)
    if n==2:aa(310,Y,1.,a);aa(458,Y,1.,a)
    if m is not None:
        meter(385,Y+62,112,m,0.,a)
    film(L,388,560,10,q[0],gas,a);film(Rr,388,560,6,q[1],gas,a);rise(L,378,560,14,q[0],bb,seed=1,a=a);rise(Rr,378,560,7,q[1],bb,seed=2,a=a)
    for k in range(8):
        u=(g.T*.35+k/8)%1;v=u if i>0 else 1-u;f=a*clamp(8*abs(i)-(k*3)%8*.8)*min(1,8*u,8*(1-u))
        if f>.02:el(L,mix(205,560,v),13,f);el(Rr,mix(560,205,v),13,f)


def column(x,y,h,w,q,t,a=1,f=48,cap=''):
    """A bar standing on y."""
    box(x,y-max(4,h),w,max(4,h),q,8,a=a);txt(x+w/2,y+44,t,f,b=1,a=a)
    if cap:txt(x+w/2,y-h-32,cap,50,q,b=1,a=a)


ZNQ='8fa3c8'
PH=lambda s:192*s


def plus(x,y,r,q=gold,a=1):
    if a<.02:return
    glow(x,y,2.1*r,q,.5*a);dot(x,y,r,q,a=a);line(x-.55*r,y,x+.55*r,y,'5a3a10',.28*r,a);line(x,y-.55*r,x,y+.55*r,'5a3a10',.28*r,a)


def minus(x,y,r,a=1):
    if a<.02:return
    dot(x,y,r,'5fb8ec',a=a);line(x-.55*r,y,x+.55*r,y,'0c2533',.28*r,a)


def cup(k2,val,a2=1,num=1,a=1,x=0):
    """Zinc rod and a probe (k2 is 铜 or 锌) in one cup with a number meter."""
    with layer(x,0,1,opacity=a):
        tank(90,300,590,370,'2b6f8c');path([(210,230),(210,170),(560,170),(560,230)],'8fa0aa',8);box(172,222,76,370,ZNQ,6);box(172,222,76,370,'39456a',6,5,a=.7);q=CUQ if k2=='铜' else ZNQ
        if a2>.02:box(545,222,30,330,q,5,a=a2);poly([(545,552),(575,552),(560,592)],q,a=a2);txt(625,262,k2,52,q,b=1,a=a2)
        txt(130,262,'锌',52,ZNQ,b=1);box(290,125,190,92,'f4efe0',12);box(290,125,190,92,gold,12,7);txt(385,172,val,58,'3a2a24',b=1,a=num)


VIN,SOAP,PENQ='c9953a','7f8fe0','3f6ea8'
for k_,v_ in(('钾',('b48fe0','4a2a78')),('钙',('e7c06a','6b4a12')),('氟',('8fd36a','2f5a1c')),('氯',('7fd36a','2f6b22')),('钠',('ff9a5a','6b3010'))):KQ.setdefault(k_,v_)


def io(k,x,y,r=26,a=1):
    """Any small ion, sign included."""
    if a<.02:return
    q,e=KQ[k];ball(x,y,r,q,e,a);txt(x,y,k,int(r*1.05),'1c2428',b=1,a=a);txt(x+r*.95,y-r*.9,{'铜':'2+','锌':'2+','钙':'2+','氟':'−','氯':'−'}.get(k,'+'),max(30,int(r*.95)),coral,b=1,a=a)


def pen(x,y,val='',a=1,q='bfe6f5',on=1,body=PENQ):
    """An acid pen whose glass bulb sits at x,y."""
    if a<.02:return
    with layer(x,y,1,opacity=a):
        box(-13,-150,26,135,'dfe9ee',5);dot(0,0,30,q,a=.55);dot(0,0,30,'e8f6fb',5);box(-48,-300,96,160,body,16);box(-82,-375,164,100,body,16);box(-82,-375,164,100,'14252e',16,5);box(-66,-360,132,70,'cfe3c0',8);txt(0,-324,val,54,'1c2a20',b=1,a=on)


def water(x,y,w,h,q,t,a=1,tq='ffffff'):tank(x,y,w,h,q,a);txt(x+w/2,y+h+40,t,50,tq,b=1,a=a)


def hop(u,x0,x1,y):
    """Lift the pen, fade, and set it down in the next cup."""
    u=clamp(u);return (x0 if u<.5 else x1),y-34*sin(pi*u),abs(2*u-1)**.6


def s01():
    water(90,340,340,310,VIN,'醋');water(570,340,340,310,SOAP,'肥皂水');u=clamp(1.15*cue(4,1.2));dip=cue(2,.7);x,y,v=hop(u,260,740,mix(496,534,dip));pen(x,y,'10' if u>.97 and cue(5)>.1 else ('3' if u<.5 and cue(3)>.05 else '…'),v)
    for k in range(5):
        for X in(260,740):b=(g.T*.3+k/5)%1;path([(X+(40+50*b)*cos(t),540+16*b*sin(t)) for t in[2*pi*i/24 for i in range(25)]],'ffffff',3,.3*(1-b)*(1 if abs(X-x)<9 else 0))
    tag(1310,290,'只会量电压',gold,390,cue(7),60);tag(1310,440,'怎么认出酸？','ffffff',410,cue(9),58);qmark(1310,620,140,cue(9,.4,.2))


def s02():
    water(90,250,340,390,VIN,'酸');water(570,250,340,390,VIN,'浓 10 倍');P=spots(5,20,620,340,250,270,52)
    for k,(x,y) in enumerate(P):b=wob(k,8);io('氢',x+b[0],y+b[1],20,cue(1)*clamp(20*cue(1)-k))
    for k,(x,y) in enumerate([(190,420),(330,540)]):b=wob(k+30,14);io('氢',x+b[0],y+b[1],20)
    arr(450,430,550,430,gold,13,cue(1))
    for i,t in enumerate(('涨十倍','涨一倍','挪一点点')):tag(1310,230+140*i,t,'ffffff',360,cue(3+i),62)
    qmark(1310,645,110,cue(6,.4))


def s03():
    def right():
        q='8a4a28';path([(960,360),(960,620),(1240,620),(1240,360)],q,9);path([(964+17*k,420+5*sin(k*.8+3*g.T)) for k in range(17)],'5f97b8',7);line(1100,200,1100,480,q,18);dot(1100,500,30,'f3ead8');dot(1100,500,30,'c2452a',7)
        for k in range(6):u=(g.T*.2+k/6)%1;t=k*1.05;dot(1100+mix(120,38,u)*cos(t),510+mix(90,36,u)*sin(t),8,'c2452a',a=min(1,6*u,6*(1-u)))
        P=[(1380+110*cos(-pi+pi*k/24),330+110*sin(-pi+pi*k/24)) for k in range(25)];path(P,q,8);t=-pi/2+.55*ease(cue(3))+.03*sin(6*g.T);line(1380,330,1380+88*cos(t),330+88*sin(t),'c2452a',9);path([(1100,200),(1100,170),(1240,170),(1380,170),(1380,214)],q,6)
    signpost('§9.7','电动势测定的应用','第六版下册　第 89–107 页','',right)


def s04():
    p=cue(2,1.) if cue(4)<.05 else 1+2*during(4,7);X=lambda k:90+225*k;Yy=lambda k:600-120*k
    for k in range(4):
        a=1 if k==0 else max(.3,clamp(p-k+1));box(X(k),Yy(k),220,660-Yy(k),'2a4f60',4,a=a);line(X(k),Yy(k),X(k)+220,Yy(k),GLASS,7,a);txt(X(k)+110,695,str(10**k)+' 倍',50,b=1,a=a)
        n=(1,4,9,16)[k]
        for j,(x,y) in enumerate(spots(9+k,n,X(k)+22,Yy(k)+22,176,max(30,620-Yy(k)),30) if k else [(X(k)+110,Yy(k)+32)]):dot(x,y,11,'f1f5f7',a=a)
        if k:arr(X(k)-22,Yy(k-1)-4,X(k)-22,Yy(k)+6,gold,9,a);txt(X(k)-90,Yy(k)+44,'0.06',48,gold,b=1,a=a)
    i=int(min(2.999,p));f=p-i;x=mix(X(i),X(i+1),ease(f))+110;y=mix(Yy(i),Yy(i+1),ease(clamp(1.7*f)))-30*sin(pi*f);person(x+10,y-2,'e7c06a',1,.6*(f>.02),.62)
    tag(1310,290,'浓 10 倍','ffffff',360,cue(3),68);tag(1310,440,'上 0.06 伏',gold,380,cue(3),62);tag(1310,600,'格格一样高',mint,400,cue(8),60)


def s05():
    n=7*during(3,6);x0,w=110,118
    for k in range(7):
        f=clamp(n-k);box(x0+w*k,330,w-6,100,'0c2533',6);box(x0+w*k,330,max(.1,(w-6)*f),100,blend(VIN,SOAP,k/6),6,a=clamp(5*f))
    for k in range(8):txt(x0+w*k-3,295,str(3+k),54,gold if n>=k-.01 and cue(1)>.5 else g.sub,b=1)
    txt(x0,480,'醋',52,'e7b45a',b=1);txt(x0+7*w-30,480,'肥皂水',52,'a9b4f0',b=1);z=int(n+.02);txt(510,600,'1'+'0'*z+' 倍',96,'ffffff',b=1,a=cue(3));glow(x0+w*n,380,60,gold,.5);tag(1310,290,'差 1 格',gold,360,cue(3),68);tag(1310,440,'酸差 10 倍','ffffff',380,cue(4),62);tag(1310,600,'7 格：千万倍',coral,410,cue(6),56)


def s06():
    w=ease(cue(4,1.2));box(70,150,940,500,blend(VIN,SOAP,.5+.5*sin(1.1*g.T) if cue(5)>.1 else 0),0,a=.35);X,Y,R=430,420,165;box(X-34,120,68,160,'dfe9ee',4,a=.5);dot(X,Y,R+14,'e8f6fb',a=.35);dot(X,Y,R,'1b4a5c');dot(X,Y,R+7,'e8f6fb',12);glow(X,Y,R+40,mint,cue(3)*(.2+.1*sin(4*g.T)))
    for k in range(7):t=2*pi*k/7;r=0 if k==6 else 105;b=wob(k,8);io('氢',X+r*cos(pi*k/3)+b[0],Y+r*sin(pi*k/3)+b[1],27,max(.3,cue(2)))
    P=[p for p in spots(21,24,110,200,860,410,90) if hypot(p[0]-X,p[1]-Y)>R+50]
    m=len(P)*(.5+.5*sin(1.1*g.T-.8)) if cue(4)>.05 else 3
    for k,(x,y) in enumerate(P):b=wob(k+9,9);io('氢',x+b[0],y+b[1],24,clamp(m-k)*w)
    txt(430,700,'泡里：定好的',50,mint,b=1,a=cue(3));txt(830,700,'泡外：要测的',50,gold,b=1,a=cue(5));tag(1310,290,'玻璃泡','ffffff',350,cue(1),70);tag(1310,440,'里头不变',mint,370,cue(3),66);tag(1310,600,'外头要测',gold,370,cue(5),66)


def s07():
    box(70,160,430,490,VIN,0,a=.4);box(580,160,430,490,VIN,0,a=.2);box(500,150,80,510,'dff3fb',4,a=.5);box(500,150,80,510,'e8f6fb',4,6)
    for s,n,i,R in((-1,7,3,1),(1,3,4,2)):
        for k in range(n):
            u=(g.T*.16+k*.38)%1;y=200+66*((k*3)%7) if n>3 else 250+150*k;near=540+s*68;far=540+s*(190+60*(k%4));x=mix(far,near,sin(pi*u)**.6);io('氢',x,y,25,max(.35,cue(i)))
            if sin(pi*u)>.93:glow(near,y,34,gold,.7*cue(2))
    d=cue(5);arr(650,690,440,690,gold,13,d);txt(330,690,'电压差',50,gold,b=1,a=d);txt(785,690,'挨着的少',48,b=1,a=cue(4));tag(1310,290,'这面挨着多','ffffff',390,cue(3),60);tag(1310,440,'那面挨着少','ffffff',390,cue(4),60);tag(1310,600,'差出电压',gold,370,cue(5),66)


def s08():
    water(90,370,340,280,'3f9a8a','标准水：7');water(570,370,340,280,VIN,'要测的');d=ease(cue(3,.9));u=clamp(1.1*cue(5,1.2));v=7.42-.42*ease(cue(4,1.1));x,y,w=hop(u,260,740,mix(496,552,d));pen(x,y,('%.2f'%v) if u<.5 else ('…' if u<.98 else '3.10'),w,on=max(.25,d));txt(500,250,'拨准',54,mint,b=1,a=cue(4)*(1-clamp(4*u)));arr(450,240,370,240,mint,10,cue(4)*(1-clamp(4*u)));tag(1310,290,'脾气不一样','ffffff',390,cue(2),60);tag(1310,440,'先蘸标准水',mint,390,cue(3),60);tag(1310,600,'再蘸别的',gold,370,cue(5),66)


def s09():
    for x,t,f,i,n,q in((130,'普通的表',1-.66*ease(cue(3,1.)),2,8,coral),(610,'几乎不取电',1,5,1,mint)):
        a=max(.35,cue(i));box(x,200,130,430,'0c2533',14);h=414*f;box(x+8,622-h,114,h,'5fa8c8' if i==2 else mint,8);box(x,200,130,430,GLASS,14,7);dash(x-20,210,x+150,210,gold,5,1);meter(x+280,430,92,-1+2*.85*f*a,-1,a);line(x+130,560,x+280,560,'8fa0aa',8,a);line(x+280,560,x+280,452,'8fa0aa',8,a)
        for k in range(n):u=(g.T*(.5 if n>1 else .12)+k/n)%1;L=u*258;el(x+130+min(150,L),560-max(0,L-150),13,a*min(1,8*u,8*(1-u)))
        txt(x+170,690,t,50,q,b=1,a=a)
    tag(1310,290,'吃掉一截',coral,370,cue(3),66);tag(1310,440,'数就歪了',coral,370,cue(4),66);tag(1310,600,'不取电，才准',mint,410,cue(5),58)


def s10():
    water(90,210,350,420,VIN,'放得少');water(560,210,420,420,VIN,'放得多')
    for k,(x,y) in enumerate([(180,350),(350,400),(170,520),(340,560)]):b=wob(k,26);arr(x+b[0],y+b[1],x+b[0]+84*cos(k*2+g.T),y+b[1]+84*sin(k*2+g.T),mint,7,.9);io('氢' if k%2 else '氯',x+b[0],y+b[1],26)
    Q=[(615+78*(k%5)+(20 if k//5%2 else 0),320+80*(k//5)) for k in range(20)];c=cue(4);Q=[(x+wob(k+4,7)[0],y+wob(k+4,7)[1]) for k,(x,y) in enumerate(Q)]
    for k,(x,y) in enumerate(Q):
        for j in(k+1,k+5):
            if j<20 and(j!=k+1 or k%5!=4):line(x,y,Q[j][0],Q[j][1],coral,7,c*(.6+.3*sin(4*g.T+k)))
    for k,(x,y) in enumerate(Q):io('氢' if (k+k//5)%2 else '氯',x,y,24,cue(3)*(1 if k%5!=3 else 1-.65*cue(5)))
    tag(1310,290,'互相扯着',coral,370,cue(4),66);tag(1310,440,'劲打了折',gold,370,cue(5),66);tag(1310,600,'只读使劲的',mint,390,cue(7),60)


def s11():
    tank(90,300,590,370,VIN);path([(210,230),(210,170),(560,170),(560,230)],'8fa0aa',8);a,b=max(.35,cue(3)),max(.35,cue(4));box(190,222,40,350,'5f6b74',5,a=a);box(535,222,50,350,'dfe6ea',5,a=b);box(535,400,50,172,'f7f4ea',5,a=b);box(535,222,50,350,'6b757c',5,4,a=.7*b);rise(210,385,565,9,H2Q,1,a=cue(3));txt(130,262,'氢气',48,H2Q,b=1,a=a);txt(655,262,'氯化银',48,'f7f4ea',b=1,a=b);box(280,125,210,92,'f4efe0',12);box(280,125,210,92,gold,12,7);txt(385,172,'0.352',58,'3a2a24',b=1,a=cue(5));txt(385,715,'同一杯盐酸',50,'e7b45a',b=1,a=cue(5))
    for x,v,t,q,i in((760,1.,'配',ice,6),(890,.8,'顶',gold,7)):
        c=cue(i,.9);box(x,330,100,300,'0c2533',8);box(x,630-max(4,300*v*c),100,max(4,300*v*c),q,8);txt(x+50,675,t,50,q,b=1);txt(x+50,295,'1' if v==1 else '0.8',54,q,b=1,a=c)
    tag(1310,290,'打几折？','ffffff',360,cue(1),68);tag(1310,440,'配 1 份',ice,360,cue(6),68);tag(1310,600,'只顶 0.8 份',gold,400,cue(7),60)


def s12():
    tank(90,300,590,370,'2b6f8c');P=[(110+28*k,655-22-34*abs(sin(k*.9))*(.6+.4*sin(k*.4))) for k in range(20)];poly([(112,655)]+[(min(660,x),y) for x,y in P]+[(660,655)],'f1f1ec');[dot(130+27*k,640-14*(k%3),10,'ffffff') for k in range(19)]
    a=cue(4);path([(230,230),(230,170),(540,170),(540,230)],'8fa0aa',8,a);[(box(x-22,222,44,300,'dfe6ea',5,a=a),box(x-22,222,44,300,'6b757c',5,4,a=.7*a)) for x in(230,540)];box(290,125,190,92,'f4efe0',12,a=a);box(290,125,190,92,gold,12,7,a=a);txt(385,172,'比一比',46,'3a2a24',b=1,a=a)
    for k,(x,y) in enumerate([(330,420),(450,500),(385,560),(155,470)]):b=wob(k,16);io('银' if k%2 else '氯',x+b[0],y+b[1],24,cue(3))
    txt(385,715,'氯化银',50,'f1f1ec',b=1);txt(850,340,'1 升水里',52,'7cc4ea',b=1,a=cue(6));txt(850,430,'1.9 毫克',76,gold,b=1,a=cue(6));box(830,500,40,8,'f1f1ec',2,a=cue(6));[dot(836+7*k,496-4*(k%2),5,'ffffff',a=cue(6)) for k in range(5)];tag(1310,290,'看着没化','ffffff',370,cue(2),66);tag(1310,440,'也能称',mint,350,cue(3),70);tag(1310,600,'不到 2 毫克',gold,400,cue(6),60)


def s13():
    c=cue(4,.9)
    for j in range(6):
        for k in range(10):
            x,y=120+94*k,175+88*j;b=wob(10*j+k,5)
            if j==3 and k==5:
                glow(x,y,95,gold,.6*cue(4));io('氢',x+66*c,y-34*c,21,c);ball(x-20*c,y+8*c,23,OXY,OXYD);ball(x-44*c-16*(1-c),y+26,15,HYD,HYDD);ball(x+18,y+22,15,HYD,HYDD,1-c);txt(x-2-20*c,y-22,'−',44,'7fd3ff',b=1,a=c)
            else:h2o(x+b[0],y+b[1],.72,.4*sin(g.T+j+k),1-.45*cue(4))
    tag(1310,290,'水也会裂','7cc4ea',370,cue(1),66);tag(1310,440,'5 亿多个',"ffffff",370,cue(3),66);tag(1310,600,'裂开 1 个',gold,370,cue(4),68)


def s14():
    X=lambda p:150+59*p;Y=lambda e:385-165*e;E1=-.62;c=(cue(3),cue(4),cue(5))
    R=([(0,-1.5),(14,-1.5),(14,-.905),(9.22,E1),(0,E1)],[(0,E1),(9.22,E1),(1.37,.771),(0,.771)],[(0,.771),(1.37,.771),(9.22,E1),(14,-.905),(14,1.3),(0,1.3)])
    for P,q,k in zip(R,('8f9aa5','3f9a6a','a8532a'),range(3)):poly([(X(p),Y(e)) for p,e in P],q,a=.3+.6*c[k]);path([(X(p),Y(e)) for p,e in P+[P[0]]],'0c2533',5)
    arr(150,640,1020,640,GLASS,7);arr(150,655,150,135,GLASS,7);txt(560,690,'酸  →  碱',50,b=1,a=cue(1));txt(104,340,'电',48,b=1);txt(104,392,'压',48,b=1)
    txt(X(7),Y(-1.1),'铁好好的',50,'1c2428',b=1,a=c[0]);txt(X(3),Y(-.15),'烂掉',52,b=1,a=c[1]);txt(X(9.5),Y(.5),'裹上锈',54,'ffe2c8',b=1,a=c[2])
    W=[(6,-.85),(5,-.35),(7.2,.2)];u=clamp(cue(4))+clamp(cue(5));i=min(1,int(u));f=u-i;p,e=mix(W[i][0],W[i+1][0],ease(f)),mix(W[i][1],W[i+1][1],ease(f));glow(X(p),Y(e),50,gold,.9*cue(3));dot(X(p),Y(e),17,'fff4d0',a=cue(3));tag(1310,290,'一张地图',gold,370,cue(2),66);tag(1310,440,'铁在哪一块？','ffffff',410,cue(3),58);tag(1310,600,'一查就知道',mint,390,cue(6),60)


def s15():
    box(70,150,940,215,'2b6f8c',0,a=.35);box(70,445,940,205,'6a4a9a',0,a=.4)
    for k in range(27):
        x=88+35*k
        if k in(13,14):continue
        for s in(-1,1):y=405+s*36;[path([(x+d+3*sin(j*1.5+3*g.T+k),y-s*(8+6*j)) for j in range(5)],'e7c987',4) for d in(-5,5)];dot(x,y,13,'ffb45a')
    for x in(528,594):box(x-16,352,32,106,'4f9a7a',14)
    for k,(x,y) in enumerate([p for p in spots(61,22,105,486,870,142,78) if abs(p[0]-567)>72]):b=wob(k,5);io('钾',x+b[0],y+b[1],22,max(.5,cue(2)))
    b=wob(3,15);io('钾',250+b[0],250+b[1],22,max(.5,cue(3)))
    for k in range(3):u=(g.T*.16+k/3)%1;io('钾',561+(6 if u<.5 else 130*(u-.5)),mix(520,210,u),20,cue(2)*min(1,8*u,8*(1-u)))
    txt(130,190,'外头',50,b=1);txt(180,690,'细胞里头',50,'c9b0f0',b=1);arr(900,520,900,290,gold,13,cue(5));txt(800,250,'0.09 伏',54,gold,b=1,a=cue(5));tag(1310,290,'里头：35','b48fe0',370,cue(3),64);tag(1310,440,'外头：1','7cc4ea',370,cue(3),64);tag(1310,600,'差不到 0.1 伏',gold,420,cue(5),56)


def s16():
    ph=(g.T*.9)%1;bt=1+.11*E(-((ph-.16)/.07)**2);poly([(150,650),(165,420),(120,300),(210,230),(300,200),(400,200),(490,230),(580,300),(535,420),(550,650)],'e8b48e',a=.35);path([(150,650),(165,420),(120,300),(210,230),(300,200),(400,200),(490,230),(580,300),(535,420),(550,650)],'f0c6a4',8)
    H=[];n=50
    for k in range(n):t=2*pi*k/n;H.append((375+5.4*bt*16*sin(t)**3,390-5.4*bt*(13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t))))
    poly(H,'e0473f');path(H+[H[0]],'7a1a18',6);glow(375,390,150,coral,.5*(bt-1)*9)
    for k,(x,y) in enumerate(((230,300),(510,300),(250,540))):dot(x,y,24,'f4f7f9',a=cue(3));dot(x,y,11,'5f7480',a=cue(3));path([(x,y),(mix(x,640,.5),y-30+20*k),(650,360+30*k)],'8fa0aa',6,cue(3))
    box(650,230,360,300,'0c2533',14);box(650,230,360,300,GLASS,14,6)
    def ecg(z):z%=1;return 18*E(-((z-.02)/.03)**2)-16*E(-((z-.115)/.012)**2)+120*E(-((z-.15)/.016)**2)-30*E(-((z-.19)/.014)**2)+32*E(-((z-.42)/.05)**2)
    m=max(.02,cue(4,1.)) if cue(3)>.2 else .02;path([(664+332*k/160,420-ecg(g.T*.9-(1-k/160)*2)) for k in range(int(160*(1-m)),161)],mint,7);txt(830,590,'心电图',52,mint,b=1,a=cue(5));txt(350,700,'电极片',50,b=1,a=cue(3));tag(1310,290,'一起变',coral,350,cue(2),70);tag(1310,440,'贴电极片','ffffff',370,cue(3),66);tag(1310,600,'描成心电图',mint,390,cue(5),60)


def s17():
    box(70,330,940,330,'2b6f8c',0,a=.5)
    for j,(k0,t,i) in enumerate((('氟','牙膏',3),('钙','水',4),('钾','血',5))):
        x=220+310*j;a=max(.35,cue(i));q=KQ[k0][0];box(x-50,130,100,290,'dfe9ee',12,a=.5*a);box(x-50,130,100,290,'e8f6fb',12,6,a=a);box(x-54,410,108,30,q,6,a=a);txt(x,265,k0,64,'0c2533',b=1,a=a);txt(x,700,t,50,q,b=1,a=a)
        for m in range(3):u=(g.T*.3+m/3)%1;io(k0,x-36+36*m,mix(620,468,ease(u)),22,cue(i)*min(1,6*u,6*(1-u)))
        u=(g.T*.35+j*.3)%1;y=mix(620,480,sin(pi*u));io('钠',x+102,y,22,a*.9)
    line(70,330,1010,330,'bfe6f5',6);tag(1310,290,'换一张膜','ffffff',370,cue(1),66);tag(1310,440,'认一种离子',mint,390,cue(2),60);tag(1310,600,'一笔认一样',gold,390,cue(6),60)


def s18():
    aa(230,560,1.6);path([(120,560),(90,560),(90,330),(190,330)],'8fa0aa',8);path([(345,560),(390,560),(390,330),(270,330)],'8fa0aa',8);bulb(230,280,max(.3,cue(2)),1.25);txt(230,690,'有多大劲',50,gold,b=1,a=cue(2));line(480,170,480,660,'40606e',6)
    water(560,330,400,320,'2b6f8c','有多少离子',1,mint);P=spots(12,16,600,410,310,200,56);n=16*during(3,4) if cue(3)>.02 else 0
    for k,(x,y) in enumerate(P):b=wob(k,7);io('氢',x+b[0],y+b[1],22,.45+.55*clamp(n-k));dashed_box(x+b[0]-32,y+b[1]-32,64,64,gold,4,clamp(n-k)*clamp(2.5-(n-k)),12)
    box(660,170,200,110,'0c2533',14);box(660,170,200,110,mint,14,6);txt(760,226,str(int(n)),80,mint,b=1);tag(1310,290,'量出劲',gold,350,cue(2),70);tag(1310,440,'数出离子',mint,370,cue(3),66);tag(1310,600,'看不见也能数','ffffff',410,cue(4),56)


def s19():
    tank(90,330,340,290,VIN);tank(570,330,340,290,SOAP);u=during(5,6);x,y,w=hop(u,260,740,524);pen(x,y,'3' if u<.5 else ('10' if u>.97 else '…'),w);txt(125,300,'醋',48,'e7b45a',b=1);txt(960,300,'皂水',48,'a9b4f0',b=1)
    for k in range(7):f=clamp(7*u-k);box(95+118*k,655,108,52,'0c2533',6);box(95+118*k,655,max(.1,108*f),52,gold,6,a=clamp(4*f));txt(149+118*k,682,'0.06',34,'0c2533' if f>.6 else g.sub,b=1,a=.9)
    for k in range(5):b=wob(k,5);dot(x-12+6*(k%5)+b[0]*.3,y-8+8*(k%3),4,'ffffff',a=w)
    tag(1310,290,'不尝，也不称','ffffff',410,cue(3),58);tag(1310,440,'先拨准',mint,350,cue(7),70);tag(1310,600,'再数格子',gold,370,cue(8),66)


def s20():
    z=cue(6)>.35;cup('锌' if z else '铜','0' if z else '约 1',1 if cue(4)>.01 else .35,max(.0,cue(5)));dash(265,470,330,470,gold,6,cue(5));txt(424,470,'差几伏',50,gold,b=1,a=cue(5));txt(850,350,'一头是它',50,ZNQ,b=1,a=cue(1));txt(850,430,'一头是针',50,ZNQ if z else CUQ,b=1,a=cue(2));tag(1310,280,'只量一头？',gold,390,cue(3),62);tag(1310,430,'换针，数就变',coral,410,cue(7),58);qmark(1310,620,140,cue(7,.4,.3))


def poster():
    g.T=1.;water(90,340,340,310,VIN,'');water(570,340,340,310,SOAP,'');pen(260,520,'3');pen(740,520,'10');qmark(1280,420,240,1)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
