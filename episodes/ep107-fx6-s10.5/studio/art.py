"""第 107 集（§10.5 化学电源）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


def s01():
    f=1-cue(1,1.3);torch(330,225,max(0,f*(.8+.2*sin(23*g.T)))*(1 if cue(1)<.98 else 0),.85);z=max(.3,cue(2));can(660,190,300,440,.2,1,0,z);c=cue(3)
    for X in(690,930):glow(X,410,60+8*sin(4*g.T),gold,.8*cue(4))
    txt(810,690,'锌，还剩一圈',50,gold,b=1,a=c);txt(300,420,'不亮了',56,g.sub,b=1,a=cue(1));arr(460,560,640,470,gold,10,c)
    for k in range(2):can(110+110*k,500,84,160,.16,1,0,.8)
    tag(1310,290,'料还有','ffffff',340,cue(5),68);tag(1310,440,'电没了',coral,340,cue(6),68);qmark(1310,620,140,cue(6,.4,.3))


def s02():
    c=ease(cue(3,1.2));can(140,200,300,440,.13,0,0,max(.5,cue(2)));can(600-39*c,200,300+78*c,440,(39+39*c)/(300+78*c),0,0,max(.35,cue(3)));txt(290,695,'锌 1 份',52,b=1,a=max(.5,cue(2)));txt(750,695,'锌 2 份' if c>.5 else '锌 1 份',52,gold,b=1,a=max(.35,cue(3)))
    for X in(600,900):glow(X,420,80,gold,.6*cue(3)*(.6+.4*sin(4*g.T)))
    for i,t in enumerate(('多用一倍','多用一半','一点不多')):tag(1310,230+140*i,t,'ffffff',350,cue(5+i),60)
    qmark(1310,645,110,cue(8,.4))


def s03():
    def right():
        box(1010,300,300,210,'f8f0dc',20);box(1010,300,300,210,'8a4a28',20,9);box(1310,365,26,80,'8a4a28',6);v=.2+.8*during(3,5);n=int(24*v)
        for k in range(n):dot(1042+47*(k%6),478-46*(k//6),16,'e0a030')
        for k in range(3):u=(g.T*.5+k/3)%1;dot(mix(880,1030,u),mix(230,330,u),15,'e0a030',a=min(1,6*u,8*(1-u)))
        txt(1170,600,'把电装进小罐',52,'8a4a28',b=1,a=cue(5))
    signpost('§10.5','化学电源','第六版下册　第 150–157 页','',right)


def s04():
    can(90,190,330,460,.16);
    path([(410,560),(560,560),(560,420)],'8fa0aa',8);path([(255,165),(255,140),(900,140),(900,300)],'8fa0aa',8);path([(560,420),(560,400),(900,400),(900,385)],'8fa0aa',8);bulb(900,330,cue(6)*(.85+.15*sin(6*g.T)),.95)
    R=[(410,560),(560,560),(560,400),(900,400),(900,140),(255,140),(255,300)];L=[hypot(R[i+1][0]-R[i][0],R[i+1][1]-R[i][1]) for i in range(6)];e=cue(6)
    for k in range(11):
        d=((g.T*.13+k/11)%1)*sum(L)
        for i in range(6):
            if d<=L[i]:u=d/L[i];el(mix(R[i][0],R[i+1][0],u),mix(R[i][1],R[i+1][1],u),14,e);break
            d-=L[i]
    a,b=cue(3),cue(5);glow(115,420,70,gold,.6*a);line(116,600,116,690,gold,6,a);txt(116,718,'锌',50,gold,b=1,a=a);line(300,520,470,660,'c792ea',6,b);txt(560,690,'二氧化锰',50,'c792ea',b=1,a=b);tag(1310,290,'锌：送电子',gold,390,cue(6),60);tag(1310,450,'黑粉：收电子','c792ea',410,cue(7),58)


def s05():
    stop=cue(5,.5);full=clamp(during(2,4));box(70,230,260,400,'123a4d',16);box(70,230,260,400,gold,16,7);box(760,230,260,400,'123a4d',16);box(760,230,260,400,'c792ea',16,7);path([(330,300),(410,300),(410,260),(480,260)],'8fa0aa',12);path([(610,260),(690,260),(690,300),(760,300)],'8fa0aa',12);bulb(545,240,(1-stop)*cue(1)*(.85+.15*sin(7*g.T)),1.15)
    nn=int(4+12*full)
    for k in range(16):X,Y=113+58*(k%4),590-62*(k//4);el(X,Y,17,.95 if k<20-nn else .12);el(803+58*(k%4),Y,17,.95 if k<nn else .12)
    for k in range(6):
        u=((g.T*.3 if stop<.5 else 0)+k/6)%1;x=mix(330,760,u);y=300 if x<410 or x>690 else 260;el(x,y,14,0 if 470<x<620 else 1)
    txt(200,690,'送出去',50,gold,b=1);txt(890,690,'收进来',50,'c792ea',b=1);txt(545,430,'停',110,coral,b=1,a=stop);tag(1310,290,'送 1 个',gold,350,cue(1),66);tag(1310,430,'收 1 个','c792ea',350,cue(2),66);tag(1310,600,'一头停，都停',coral,400,cue(6),58)


def shoe(x,y,s,q,right=False,a=1):
    with layer(x,y,s,opacity=a):
        d=-1 if right else 1;O=lambda X,Y,A,B:[(X+A*cos(2*pi*k/20),Y+B*sin(2*pi*k/20)) for k in range(21)]
        poly(O(3*d,-22,26,38),q);poly(O(-3*d,34,19,26),q);poly([(-20+2*d,-15),(21+2*d,-15),(14-3*d,36),(-18-3*d,36)],q)
        for k in range(3):line(3*d-13,-36+13*k,3*d+13,-36+13*k,'14252e',5,.55)
        line(-3*d-9,36,-3*d+9,36,'14252e',5,.55)


def s06():
    p=clamp(during(4,4)*1.15)*6 if cue(4)>.01 else 0
    for k in range(10):
        a=max(.25,clamp(during(2,2)*11-k)) if cue(2)>.01 else .25;x=105+97*k;on=clamp(p-k);left_=cue(5) if k>5 else 0;shoe(x,290,.95,blend('7cc4ea',gold,on) if k<6 else blend('7cc4ea','5f7480',left_),False,a)
        if k<6:b=max(.2,clamp(during(3,3)*7-k)) if cue(3)>.01 else .2;shoe(x,mix(520,425,ease(on)),.95,blend('ffffff',gold,on),True,b)
        elif left_>.02:dashed_box(x-38,430-62,76,124,coral,5,left_,10)
    txt(160,175,'左脚 10 只',50,'7cc4ea',b=1,a=cue(2));txt(160,640,'右脚 6 只',50,b=1,a=cue(3));txt(490,640,'配成 6 双',58,gold,b=1,a=cue(4));txt(880,640,'4 只干放着',54,coral,b=1,a=cue(5));tag(1310,290,'只有 6 双',gold,370,cue(4),66);tag(1310,450,'4 只没用',coral,370,cue(6),64)


def s07():
    Y,H=620,380;p=during(1,3);r=ease(clamp(cue(5,.9)));q=during(5,6) if cue(5)>.9 else 0;v=clamp(p*1.15) if r<.02 else (1-r if q<.05 else clamp(q*1.3))
    Z0=.62+.36*r;M0=.5;z=Z0-.5*v;m=M0-.5*v
    for x,f0,f,c,t in((130,Z0,z,ZNC,'锌'),(480,M0,m,'5a5060','黑粉')):
        box(x,Y-H,220,H,'123a4d',14);dash(x+6,Y-H*f0,x+214,Y-H*f0,g.sub,5,.7)
        if f>.01:box(x+8,Y-H*f,204,H*f-6,c,8)
        box(x,Y-H,220,H,GLASS,14,8);txt(x+110,Y+52,t,54,b=1)
    bulb(890,360,clamp(m*12)*(.85+.15*sin(7*g.T)),1.5);txt(890,560,'灭了' if m<.02 else '亮着',56,g.sub if m<.02 else gold,b=1);txt(240,195,'添锌 ↑',52,gold,b=1,a=r);tag(1310,290,'不看谁多','ffffff',360,cue(2),64);tag(1310,440,'看谁先用完',gold,390,cue(3),60);tag(1310,600,'一点不多',coral,370,cue(6),64)


def s08():
    a=max(.35,cue(2));box(110,310,230,190,ZNC,16,a=a);box(110,310,230,190,'6a7a84',16,7,a=a);txt(225,405,'锌',80,'26343c',b=1,a=a);z=cue(7)
    for j,y in enumerate((225,485)):
        b=max(.3,cue(4)) if j==0 else max(.12,z);u=ease(clamp(cue(3,.9)));w=ease(clamp(cue(5,.8) if j==0 else z));box(700,y,300,150,MNO,16,a=b);box(700,y,300,150,'c792ea',16,7,a=b);txt(880,y+75,'二氧化锰',48,'e6d4f4',b=1,a=b);el(mix(mix(300,480,u),733,w),mix(mix(405,340+130*j,u),y+75,w),25,max(.2,cue(3)))
    txt(225,570,'送 2 个',56,gold,b=1,a=cue(3));txt(850,690,'一块收 1 个',54,'c792ea',b=1,a=cue(5));tag(1310,290,'别浪费','ffffff',340,cue(1),66);tag(1310,450,'1 份配 2 份',gold,390,cue(7),64)


def s09():
    a,b=max(.3,cue(2)),max(.3,cue(3));bob=4*sin(2*g.T)-30*ease(cue(3));box(510,290,20,340,'8a6a3a',5);box(410,625,220,26,'8a6a3a',8);line(200,300+bob,840,300-bob,'b98f4a',16);dot(520,300,20,gold)
    for x,s in((200,1),(840,-1)):Y=300+s*bob;line(x,Y,x-90,Y+190,'8fa0aa',5);line(x,Y,x+90,Y+190,'8fa0aa',5);box(x-125,Y+190,250,20,'b98f4a',8)
    for k in range(3):box(200-84+58*k,490+bob-52,50,48,ZNC,7,a=a);box(200-84+58*k,490+bob-52,50,48,'6a7a84',7,5,a=a)
    for k in range(8):i=k if k<5 else k-5;box(840-112+46*i+(23*(k>4)),490-bob-44*(1+(k>4)),42,40,MNO,7,a=b);box(840-112+46*i+(23*(k>4)),490-bob-44*(1+(k>4)),42,40,'c792ea',7,4,a=b)
    txt(200,585,'锌 3 克',56,ZNC,b=1,a=a);txt(840,592,'二氧化锰 8 克',56,'c792ea',b=1,a=b);c=cue(4)
    for k in range(9):el(110+52*k,700,16,c)
    txt(800,700,'两边电子一样多',48,gold,b=1,a=c);tag(1310,290,'3 克',ZNC,300,cue(2),84);tag(1310,430,'配 8 克','c792ea',350,cue(3),74);tag(1310,600,'一块儿用完',gold,390,cue(4),60)


def s10():
    X,Y,sx,sy=130,610,160,300;frame_(X,Y,860,400,'能撑几小时','放多大的电');z=ease(cue(6,1.3));A=mix(1,.5,z);T=2.5/A;v=max(.06,during(2,5)) if cue(2)>.01 else .06;v=1 if z>.01 else v;box(X+5,Y-A*sy,T*sx*v,A*sy-5,gold,8,a=.85)
    for k in range(1,6):line(X+k*sx,Y,X+k*sx,Y+14,GLASS,5)
    for k in range(int(T*2*v+.01)):el(X+40+(T*sx-60)*((k+.5)/max(1,T*2)),Y-A*sy/2,15)
    dash(X+T*sx*v,Y-A*sy,X+T*sx*v,Y,'ffffff',5,1);txt(X+T*sx*v-(0 if T<4 else 60),Y-A*sy-42,f'{T*v:.1f} 小时',54,b=1,a=cue(5));txt(330,690,f'{A:.1f} 安',58,gold,b=1,a=cue(4));tag(1310,290,'2.5 安时',gold,390,cue(2),74);tag(1310,450,'1 安，2.5 小时','ffffff',410,cue(5),54);tag(1310,600,'省着放，久一点',mint,410,cue(7),52)


def s11():
    Y,H=620,420;c1,c2,c3=ease(cue(4)),ease(cue(5)),ease(cue(7));h=H*(1-.16*c1-.16*c2-.18*c3);dash(90,Y-H,1000,Y-H,g.sub,5,.8);txt(200,Y-H-36,'纸面上',46,g.sub,b=1);box(130,Y-h,200,h,gold,8);txt(230,Y+50,'真能用的',50,gold,b=1,a=cue(3));line(90,Y,1000,Y,GLASS,7);y=Y-H
    for (t,f,c,q,i) in (('壳子',.16,c1,'8fa0aa',4),('架子',.16,c2,'7cc4ea',5),('够不着的料',.18,c3,'8d878c',7)):
        hh=f*H;x=mix(130,420,c);box(x,y+4,200,hh-8,q,8,a=c);txt(x+240,y+hh/2,t,50,q,-1,b=1,a=c);y+=hh
    glow(230,Y-h,90,gold,.4+.3*sin(3*g.T));tag(1310,290,'纸面上的账','ffffff',390,cue(1),60);tag(1310,450,'真电池到不了',coral,400,cue(3),56)


def s12():
    a,b=max(.3,cue(2)),max(.3,cue(4));u=during(2,3) if cue(2)>.01 else 0;y=mix(180,455,ease(clamp(u*1.6-.5)));can(190,y,110,200,.14,clamp(u*2),0,a);poly([(130,500),(360,500),(335,665),(155,665)],'2f5a4a',a=a);path([(130,500),(360,500),(335,665),(155,665),(130,500)],mint,7,a);txt(245,590,'回收',52,mint,b=1,a=a);txt(245,710,'一次电池',50,b=1,a=cue(3));line(480,180,480,700,'2c5263',5)
    w=(g.T*.22)%1;ch=w<.5;can(690,290,120,220,.14,2*w if ch else 2-2*w,0,b)
    for s in(0,1):P=[(750+190*cos(pi*s-pi/2+.35+2.3*k/20),400+190*sin(pi*s-pi/2+.35+2.3*k/20)) for k in range(21)];q=(coral,mint)[s];on=(ch and s==0) or (not ch and s==1);path(P,q,13 if on else 7,b*(1 if on else .4));d=atan((P[20][1]-P[19][1])/(P[20][0]-P[19][0]+1e-6))+(pi if P[20][0]<P[19][0] else 0);poly([(P[20][0]+28*cos(d+t),P[20][1]+28*sin(d+t)) for t in(0,2.3,-2.3)],q,a=b*(1 if on else .4))
    txt(975,400,'放',60,coral,b=1,a=b);txt(525,400,'充',60,mint,b=1,a=b);txt(750,710,'二次电池',50,b=1,a=cue(8));tag(1310,290,'用完就扔','ffffff',370,cue(2),62);tag(1310,450,'还能变回来',mint,390,cue(6),60)


def s13():
    d=clamp(cue(3,2.2))-clamp(cue(6,1.6));cellw(150,240,800,420,1,q='6a7a5a',plates=False)
    for x,c,t,sg in((280,'8a959c','铅','−'),(740,'6b4630','二氧化铅','+')):
        box(x,180,90,410,c,6)
        for k in range(44):
            R=Random(k+x);X,Yy=x+(R.random()*90 if k%2 else (0 if k%4 else 90)),300+280*R.random();dot(X,Yy,(9+8*R.random())*clamp(d*44-k*.9),'f1efe6')
        txt(x+45,145,t,46,b=1);box(x,180,90,410,GLASS,6,5)
    for k in range(7):x,y=spots(44,7,410,360,300,240,64)[k];w=wob(k,9);ball(x+w[0],y+w[1],20,'ffd25a','6a5510',1-.85*d);
    txt(550,705,'硫酸铅' if d>.3 else '硫酸',54,'f1efe6' if d>.3 else 'ffd25a',b=1);tag(1310,270,'放电：都变白','f1efe6',410,cue(5),56);tag(1310,410,'充电：变回去',mint,410,cue(7),56);tag(1310,570,'便宜，就是沉',gold,410,cue(10),56)


def s14():
    a,b=max(.35,cue(1)),max(.3,cue(4));can(130,330,170,290,.14,0,0,a);poly([(215,160),(290,290),(140,290)],'ffd25a',a=cue(3));txt(215,245,'毒',54,'5a2a10',b=1,a=cue(3));txt(215,680,'镉',60,coral,b=1,a=max(.35,cue(2)));arr(350,470,430,470,gold,12,b)
    for i in range(4):
        for j in range(4):ball(490+78*i,290+78*j,25,'9fb0d8','3a4a6a',b)
    for k in range(18):
        u=clamp(cue(4,1.6)*20-k);i,j=k%3,(k//3)%3
        if k<9:w=wob(k,4);ball(mix(430,529+78*i,u)+w[0],mix(200,329+78*j,u)+w[1],14,HYD,HYDD,u*b)
    txt(607,680,'吸氢的合金',52,'9fb0d8',b=1,a=b);h=cue(6,1.)
    for x,f,q in((820,1,coral),(930,1+h*(.75+.25*sin(1.6*g.T)),mint)):box(x,620-190*f,80,190*f,q,8,a=max(.3,cue(5)))
    line(800,620,1030,620,GLASS,6);txt(915,680,'装的电',48,b=1,a=max(.3,cue(5)));tag(1310,290,'不用镉了',mint,370,cue(4),62);tag(1310,440,'1.5 到 2 倍',gold,390,cue(6),64)


def s15():
    c=cue(4);box(360,250,340,380,'123a4d',20);box(360,250,340,380,GLASS,20,8);box(390,290,40,300,'8fa0aa',5);box(630,290,40,300,'8fa0aa',5)
    for x,q,s in((70,HYD,1),(790,OXY,-1)):
        box(x,190,210,170,'2a4552',20,a=max(.35,c));box(x,190,210,170,q,20,7,a=max(.35,c));X,Y=(280,380) if s>0 else (790,680);line(X,290,Y,290,'5f7a86',36,max(.35,c))
        for k in range(7):w=wob(k,7);ball(x+40+44*(k%4)+w[0],235+70*(k//4)+w[1],14,q,'3a4a55',max(.35,c))
        for k in range(4):u=(g.T*.5+k/4)%1;ball(mix(X,Y,u),290,12,q,'3a4a55',c*min(1,8*u,8*(1-u)))
    txt(530,410,'里头',46,g.sub,b=1,a=cue(2));txt(530,475,'不存料',46,g.sub,b=1,a=cue(2));txt(530,690,'用完就添',54,gold,b=1,a=cue(3));bulb(530,170,c*(.85+.15*sin(7*g.T)),.8);tag(1310,290,'料在外头','ffffff',370,cue(4),64);tag(1310,450,'燃料电池',mint,370,cue(5),68)


def s16():
    box(250,290,70,330,'8fa0aa',5);box(700,290,70,330,'8fa0aa',5);box(320,290,380,330,'1f4f66',0,a=.8);path([(285,290),(285,190),(445,190)],'8fa0aa',10);path([(575,190),(735,190),(735,290)],'8fa0aa',10);e=cue(3);bulb(510,180,e*cue(4)*(.85+.15*sin(6*g.T)) if cue(4)>.01 else 0,.9)
    for k in range(4):
        u=(g.T*.35+k/4)%1;h2(mix(60,235,u),360+60*k,.85,2*u+k,max(.3,cue(1))*min(1,8*u,8*(1-u)));o2(mix(980,790,u),345+62*k,.7,2*u+k,max(.25,cue(2))*min(1,8*u,8*(1-u)))
        ball(mix(330,690,u),350+66*k,15,HYD,HYDD,e*min(1,8*u,8*(1-u)));txt(mix(330,690,u)+22,350+66*k-20,'+',34,coral,b=1,a=e*min(1,8*u,8*(1-u)))
        v=(g.T*.35+k/4)%1;el(mix(295,450,v) ,190,13,e*min(1,8*v,8*(1-v)));el(mix(575,725,v),190,13,e*min(1,8*v,8*(1-v)))
    w=cue(6);line(770,590,850,590,'5f7a86',26,max(.3,w));box(845,610,110,110,'123a4d',8,a=max(.3,w));h=90*clamp(w*.3+.7*during(6,8)) if w>.01 else 1;box(851,714-h,98,h,'5fb4e0',6,a=.9);box(845,610,110,110,GLASS,8,6,a=max(.3,w))
    u=(g.T*1.1)%1;dot(880,mix(595,690,u),9,'5fb4e0',a=w*(1-u));txt(110,300,'氢气',48,b=1,a=max(.3,cue(1)));txt(930,290,'氧气',48,OXY,b=1,a=max(.3,cue(2)));txt(510,670,'氢离子穿过去',46,g.sub,b=1,a=e);tag(1310,290,'出来的是水','7cc4ea',390,cue(6),60);tag(1310,450,'飞船上能喝',mint,390,cue(8),60)


def s17():
    for x,n,i,q,t in((80,38,3,coral,'烧了再发电'),(570,80,6,mint,'燃料电池')):
        v=cue(i,1.3)*n;a=max(.35,cue(1 if i==3 else 5))
        for k in range(100):
            X,Y=x+42*(k%10),575-42*(k//10);z=clamp(v-k);box(X,Y,34,34,'2c5263',6,a=.8*a)
            if z>.02:box(X,Y,34,34,q,6,a=z*a)
        txt(x+208,655,t,50,q,b=1,a=a)
        if i==3:
            for k in range(6):path([(x+40+68*k+8*sin(j*.9+3*g.T+k),190-7*j) for j in range(6)],coral,6,.7*cue(4))
    tag(1310,290,'35 到 40 份',coral,390,cue(3),60);tag(1310,430,'别的热掉了','ffffff',380,cue(4),58);tag(1310,590,'80 份',mint,340,cue(6),84)


def s18():
    Rk=Random(4);box(80,180,920,470,'0f3346',18);P=[(230,300,120),(470,470,130),(720,300,125),(880,520,110),(250,560,95)];a=max(.4,cue(2));box(80,180,920,470,'77858f',18,a=.75*a)
    for k,(x,y,r) in enumerate(P):
        dot(x,y,r,'0f3346');w=cue(5);dot(x,y,r-9,'3f9fd0',18,a=max(.15,w));g1=cue(4);b=wob(k,9);dot(x+b[0],y+b[1],r*.5,'dff4fb',a=.25*g1);dot(x+b[0],y+b[1],r*.5,'dff4fb',5,a=g1);on=cue(7)
        for j in range(5):t=2*pi*j/5+.4*g.T+k;X,Y=x+(r-4)*cos(t),y+(r-4)*sin(t);glow(X,Y,46,gold,on*(.6+.4*sin(5*g.T+j)));dot(X,Y,11,gold,a=on)
    for k in range(26):x,y=90+900*Rk.random(),190+450*Rk.random();ok=all(hypot(x-p[0],y-p[1])>p[2]+14 for p in P);dot(x,y,8,'f1f6f8',a=.9*a if ok else 0)
    for x,t,i,q in((230,'气',4,'dff4fb'),(540,'水',5,'7cc4ea'),(850,'电极',6,'c9d3d8')):txt(x,700,t,54,q,b=1,a=max(.2,cue(i)))
    tag(1310,290,'用铂，贵',gold,350,cue(3),68);tag(1310,440,'三样碰头','ffffff',350,cue(7),66);tag(1310,600,'才干得了活',mint,380,cue(8),60)


def s19():
    d=cue(4,1.2);torch(330,225,0 if cue(5)>.3 else 1-.6*d,.85);can(660,190,300,440,.2,d,0,1)
    for X in(690,930):glow(X,410,60+8*sin(4*g.T),gold,.8*cue(3))
    txt(810,690,'锌还厚着' if cue(4)<.3 else '黑粉用完了',50,gold if cue(4)<.3 else coral,b=1,a=cue(2));
    for k in range(2):can(110+110*k,500,84,160,.16,d,0,.8)
    txt(300,420,'灯灭了',56,g.sub,b=1,a=cue(5));tag(1310,290,'锌备得多',ZNC,370,cue(3),64);tag(1310,440,'黑粉先完',coral,370,cue(4),64);tag(1310,600,'先完的说了算',gold,410,cue(8),56)


def s20():
    a=max(.35,cue(2));can(100,320,150,280,.15,0,0,1);W=[(175,600),(175,655),(330,655),(330,210),(438,210),(438,300)];path(W,gold,9,a);path([(175,290),(175,160),(642,160),(642,300)],gold,9,a);cellw(390,370,300,290,a)
    L=[abs(W[i+1][0]-W[i][0])+abs(W[i+1][1]-W[i][1]) for i in range(5)]
    for k in range(10):
        d=((g.T*.2+k/10)%1)*sum(L)
        for i in range(5):
            if d<=L[i]:u=d/L[i];el(mix(W[i][0],W[i+1][0],u),mix(W[i][1],W[i+1][1],u),12,cue(2));break
            d-=L[i]
    jeans(860,200,1.02,.15+.1*sin(2*g.T),max(.3,cue(4)));txt(860,695,'还没染',48,g.sub,b=1,a=cue(5));tag(1310,290,'电能做东西吗',gold,410,cue(3),56);tag(1310,440,'只插两根线','ffffff',390,cue(8),60);qmark(1310,620,140,cue(9,.4,.1))


def poster():
    g.T=1.;can(620,190,360,480,.2,1,0);torch(330,300,0,1.);qmark(1330,420,240,1)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
