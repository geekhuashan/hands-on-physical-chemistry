"""第 103 集（§10.1 分解电压）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


def s01():
    two=cue(5)>.35;b=cue(6,.8);rig(2 if two else 1,.9*b if two else .25*cue(3)*(1-cue(4,.5)),.25*cue(3),b if two else 0);txt(850,420,'两节' if two else '一节',66,gold if two else 'ffffff',b=1,a=cue(3));txt(850,520,'直冒泡' if two else '没动静',52,mint if two else g.sub,b=1,a=cue(6) if two else cue(4));tag(1310,290,'一节：没泡','ffffff',390,cue(4),62);tag(1310,440,'两节：直冒',mint,390,cue(6),62);qmark(1310,620,140,cue(7,.4,.2))


def s02():
    off=cue(2)>.4;rig(0 if off else 2,0 if off else .9,.9,0 if off else 1,m=(.02*sin(5*g.T) if off else None),a=1);txt(850,330,'电池拿掉',52,b=1,a=cue(2))
    if off:aa(850,430,1.2,cue(2));line(770,480,930,380,coral,12,cue(2))
    txt(850,560,'换上电表',52,gold,b=1,a=cue(3))
    for i,t in enumerate(('没电','照原来流','倒着流')):tag(1310,230+140*i,t,'ffffff',350,cue(4+i),62)
    qmark(1310,645,110,cue(7,.4))


def s03():
    def right():
        q='8a4a28';path([(1000,300),(1000,620),(1360,620),(1360,300)],q,9);path([(1004+22*k,352+5*sin(k*.8+3*g.T)) for k in range(17)],'5f97b8',7)
        for x,n,c in((1100,8,'5f97b8'),(1260,4,'c2452a')):
            box(x-12,250,24,300,'5a3a20',5);path([(x,250),(x,205),(1180+(-26 if x<1180 else 26),205)],q,7)
            for k in range(n):R_=Random(x+k);u=(g.T*.35+k*.37)%1;s=-1 if k%2 else 1;dot(x+s*(28+26*R_.random()),mix(530,372,u),7+8*u,c,5,a=cue(3)*min(1,8*u,8*(1-u)))
        line(1160,175,1160,235,q,9);line(1198,188,1198,222,q,14)
    signpost('§10.1','分解电压','第六版下册　第 126–128 页','',right)


def s04():
    r=cue(2,.8);rig(0,-.7*r,.9-.25*during(3,6),0,m=-.62*r+.02*sin(5*g.T)*r);arr(130,540,130,350,gold,12,r);arr(640,350,640,540,gold,12,r);txt(850,330,'没有电池',52,b=1,a=cue(3));txt(850,430,'没有电源',52,b=1,a=cue(4));tag(1310,290,'有电','ffffff',340,cue(1),70);tag(1310,440,'倒着流',gold,370,cue(2),72);tag(1310,600,'哪来的？',coral,370,cue(5),68)


def s05():
    box(70,170,940,470,'2b6f8c',0,a=.55);dd=cue(6)
    for x,t,q,i,n in((270,'氢气',H2Q,2,16),(780,'氧气',O2Q,3,10)):
        box(x-34,150,68,490,'3a3f44',8);box(x-34,150,68,490,'9fb0ba',8,4,a=.7)
        for k in range(n):
            R_=Random(k*3+x);s=-1 if k%2 else 1;rr=(17+9*R_.random())*clamp(1.5*max(.45,cue(i))-.5*k/n)*(1+.05*sin(4*g.T+k));ring(x+s*(36+rr),mix(200,610,(k+.5)/n),rr,q)
        txt(x,700,t,54,q,b=1,a=cue(i))
    txt(270,118,'−',70,gold,b=1,a=dd);txt(780,118,'＋',56,gold,b=1,a=dd);box(110,148,830,505,gold,30,7,a=dd*(.6+.4*sin(5*g.T)));txt(525,420,'水',60,'bfe6f5',b=1,a=cue(4));tag(1310,290,'一边氢',H2Q,350,cue(2),68);tag(1310,440,'一边氧',O2Q,350,cue(3),68);tag(1310,600,'成了小电池',gold,390,cue(6),62)


def s06():
    p=.28+.5*during(3,7);p=p+.03*sin(3*g.T)
    line(80,650,1010,650,'40606e',8);x=420+190*p;person(x-130,646,'e7c06a',1,.3*sin(5*g.T)*.5,1.25);box(x-20,250,40,396,'b98a4a',5);box(x-20,250,40,396,'5c3a18',5,5);dot(x-4,450,9,gold)
    P=[(x+20,430)];n=13
    for k in range(1,n):P.append((mix(x+20,950,k/n),430+(34 if k%2 else -34)))
    P.append((950,430));path(P,'cfd8df',9);box(950,230,40,420,'5f7480',4)
    w=60+190*p;arr(x-60-w,200,x-50,200,gold,16);arr(x+60+w,200,x+50,200,coral,16);txt(x-60-w/2,150,'推',52,gold,b=1);txt(x+60+w/2,150,'顶',52,coral,b=1);tag(1310,290,'方向反着',coral,370,cue(2),66);tag(1310,440,'你推，它顶','ffffff',390,cue(4),62);tag(1310,600,'一样大劲',gold,370,cue(7),66)


def s07():
    k=cue(3,.7)*(1-ease(cue(5,1.)))+.03*cue(6);gs=.1+.5*during(4,5) if cue(4)>.01 else .1*cue(3);rig(1,.85*k,gs,0);meter(850,380,135,mix(-1,.5,k),-1,1);txt(850,480,'走多少电',48,b=1);tag(1310,290,'先走一下',gold,370,cue(3),66);tag(1310,440,'挂出一点气',H2Q,390,cue(4),60);tag(1310,600,'顶住，停了',coral,390,cue(6),62)


def s08():
    box(70,170,940,470,'2b6f8c',0,a=.6);box(190,150,80,490,'3a3f44',8);box(190,150,80,490,'9fb0ba',8,4,a=.7);go=max(.3,cue(3))
    for k in range(7):
        u=(g.T*.16+k/7)%1;y=215+62*((k*3)%7);gr=clamp(5*u);off=clamp((u-.35)/.65);x=294+off*(420+60*(k%3));r=26*gr*(1-.95*off*go);ring(x,y-30*off,max(2,r),H2Q,min(1,6*(1-u)))
    for k in range(4):u=(g.T*.22+k/4)%1;el(230,mix(160,590,u),15,cue(5)*min(1,8*u,8*(1-u)))
    txt(620,700,'溶进水里，跑掉',50,H2Q,b=1,a=cue(4));txt(230,700,'补上',50,gold,b=1,a=cue(6));tag(1310,290,'剩一丝丝','ffffff',370,cue(2),66);tag(1310,440,'跑多少',H2Q,350,cue(5),68);tag(1310,600,'补多少',gold,350,cue(6),68)


def gate(x,out,back,W=150,y=640,K=170,lab=True,a=1):
    """Two bars: volts put on, volts pushed back; the gold top is what is left over."""
    column(x,y,K*out,W,'5fa8c8','外加',a);column(x+W+90,y,K*back,W,coral,'反顶',a)
    d=K*(out-back)
    if d>6:box(x,y-K*out,W,d,gold,6,a=a);dash(x+W,y-K*back,x+W+90,y-K*back,gold,4,.8*a)


def s09():
    p=during(1,6);o=.5+.95*p;gate(110,o+.05,o,K=270);x=700
    box(x-16,170,32,470,'3a3f44',6);box(x-16,170,32,470,'9fb0ba',6,3,a=.7);film(x,190,630,12,H2Q,.35+.65*p,r=12+10*p);txt(x+15,690,'气在攒',48,H2Q,b=1);meter(900,400,105,-.94+.025*sin(3*g.T),-1);txt(900,490,'电',50,b=1);tag(1310,290,'你涨','5fa8c8',330,cue(4),72);tag(1310,440,'它也涨',coral,350,cue(5),72);tag(1310,600,'电起不来','ffffff',380,cue(6),64)


def s10():
    box(70,170,560,470,'2b6f8c',0,a=.6);path([(70+14*k,172+5*sin(k*.5+3*g.T)) for k in range(41)],'bfe6f5',7);box(310,190,80,450,'3a3f44',8);box(310,190,80,450,'9fb0ba',8,4,a=.7);b=cue(3);gr=.5+.5*cue(1,1.6)
    for k in range(10):
        s=-1 if k%2 else 1;y=250+40*k
        if b<.3:r=(20+8*(k%3))*gr*(1+.06*sin(9*g.T+k)*cue(1));ring(350+s*(42+r),y,r,H2Q)
        else:u=(g.T*.42+k*.37)%1;r=12+22*u;ring(350+s*(50+r+40*u),mix(y,185,u),r,H2Q,min(1,8*u,8*(1-u)))
    for k in range(5):arr(120+115*k,118,120+115*k,160,g.sub,7,.8)
    txt(350,695,'气跟大气一样足' if b<.3 else '成泡跑掉',50,H2Q,b=1,a=cue(1) if b<.3 else b)
    h=mix(300,420,cue(1,1.6));column(760,640,h,150,coral,'反顶');line(720,220,950,220,'ffffff',8,cue(5));txt(835,180,'到头了',50,b=1,a=cue(6));tag(1310,290,'憋不住',mint,350,cue(2),70);tag(1310,440,'往上跑',H2Q,350,cue(4),70);tag(1310,600,'反顶到头',coral,370,cue(6),66)


def s11():
    o=1.72+.95*during(2,6);gate(110,o,1.7,K=170);line(330,351,520,351,'ffffff',7,cue(1));v=clamp((o-1.7)/.95)
    box(640,300,340,110,'8a5a34',55);box(640,300,340,110,CUQ,55,7)
    n=9
    for k in range(n):u=(g.T*(.5)+k/n)%1;el(mix(660,960,u),355,19,clamp(n*v*1.05-(k*4)%9*.9+.15)*min(1,8*u,8*(1-u)))
    txt(810,480,'电流',52,b=1);box(660,520,300,34,'0c2533',10);box(664,524,max(8,292*v),26,gold,8)
    tag(1310,290,'反顶不动了',coral,390,cue(1),62);tag(1310,440,'多出来的',gold,370,cue(3),66);tag(1310,600,'全推电',gold,350,cue(4),70)


PX,PY=lambda v:130+300*v,lambda i:620-250*i
IV=lambda v:.045*v+.9*.11*log(1+E((v-1.7)/.11))*1.35


def axes(a=1):
    arr(110,640,1020,640,GLASS,7,a);arr(130,660,130,170,GLASS,7,a);txt(960,690,'加几伏',48,b=1,a=a);txt(215,175,'电流',48,b=1,a=a)
    for v in(1,2):line(PX(v),630,PX(v),650,GLASS,6,a);txt(PX(v),690,str(v),48,g.sub,b=1,a=a)


def s12():
    axes();m=mix(.05,2.72,during(1,4));path([(PX(.05+(m-.05)*k/90),PY(IV(.05+(m-.05)*k/90))) for k in range(91)],gold,11);glow(PX(m),PY(IV(m)),40,gold,.8);dot(PX(m),PY(IV(m)),15,'ffffff');c=cue(5);glow(PX(1.7),622,55,coral,c*(.6+.3*sin(5*g.T)));dot(PX(1.7),640,16,coral,a=c);txt(430,540,'贴着地',50,b=1,a=cue(2));txt(620,300,'拐上去',50,gold,b=1,a=cue(4));tag(1310,290,'没过：不走','ffffff',390,cue(2),62);tag(1310,440,'过了：直涨',gold,390,cue(4),62);tag(1310,600,'分解电压',coral,380,cue(6),68)


def s13():
    axes();path([(PX(.05+2.67*k/90),PY(IV(.05+2.67*k/90))) for k in range(91)],gold,11);glow(PX(1.7),PY(IV(1.7)),75,mint,cue(1)*(.5+.2*sin(5*g.T)));p=cue(4,1.6);a,b=2.55,2.15;k_=(IV(a)-IV(b))/(a-b);z=b-IV(b)/k_;e=mix(b,z-.02,p)
    X1,Y1,X2,Y2=PX(a),PY(IV(a)),PX(e),PY(max(-.08,IV(b)+k_*(e-b)));c=cue(3);t=atan2(Y2-Y1,X2-X1);L=hypot(X2-X1,Y2-Y1);nx,ny=-sin(t)*-34,cos(t)*-34
    line(X1+nx/2,Y1+ny/2,X2+nx/2,Y2+ny/2,'e7c987',34,c);line(X1,Y1,X2,Y2,'ffffff',7,c)
    for j in range(1,int(L/24)):line(X1+24*j*cos(t),Y1+24*j*sin(t),X1+24*j*cos(t)+nx*.45,Y1+24*j*sin(t)+ny*.45,'6b4a1c',4,c)
    q=cue(5);glow(PX(z),640,60,coral,q*(.6+.3*sin(5*g.T)));dot(PX(z),640,17,coral,a=q);tag(1310,290,'拐弯是圆的',mint,390,cue(1),60);tag(1310,440,'顺直线往回',gold,390,cue(4),60);tag(1310,600,'碰底就是它',coral,390,cue(6),60)


def s14():
    with layer(150,300,1.5,opacity=max(.4,cue(3))):ball(0,0,38,OXY,OXYD);ball(-38,30,23,HYD,HYDD);ball(38,30,23,HYD,HYDD)
    txt(190,430,'拆一份水',48,b=1,a=max(.4,cue(3)));c=cue(3,1.);box(320,255,660,90,'0c2533',12);box(326,261,max(6,648*c),78,'5fa8c8',8);txt(650,300,'要 237 千焦',54,'ffffff' if c<.6 else '0c2533',b=1,a=c);s=cue(4,1.2)
    for k in range(1,12):line(326+54*k,261,326+54*k,339,'0c2533',5,clamp(12*s-k))
    for k in range(12):u=(g.T*.35+k/12)%1;el(mix(330,970,u),410,15,s*min(1,8*u,8*(1-u)))
    txt(650,475,'除以走过的电',50,gold,b=1,a=s);txt(540,620,'= 1.23 伏',86,mint,b=1,a=cue(5,.6));tag(1310,290,'先算','ffffff',330,cue(2),72);tag(1310,440,'能 ÷ 电',gold,360,cue(4),70);tag(1310,600,'1.23 伏',mint,360,cue(5),74)


def s15():
    y0=630;K=235;line(80,y0,1020,y0,'40606e',8);dash(80,y0-K*1.23,1020,y0-K*1.23,mint,6,1);txt(932,y0-K*1.23-36,'算：1.23',48,mint,b=1)
    for x,t,v,i,q in((130,'硫酸',1.67,2,'e7c06a'),(400,'烧碱',1.69,3,'7cc4ea'),(670,'苛性钾',1.67,3,'b48fe0')):
        g_=cue(i,1.3) if i==2 or x==400 else cue(3,1.9);h=K*v*g_;b=K*1.23;box(x,y0-max(4,min(h,b)),150,max(4,min(h,b)),q,0)
        if h>b:box(x,y0-h,150,h-b,coral,0)
        txt(x+75,y0+46,t,48,b=1);txt(x+75,y0-h-34,('%.2f'%v),50,q,b=1,a=clamp(5*g_-4))
        for k in range(7):R_=Random(k+x);u=(g.T*.35+k*.37)%1;ring(x+20+110*R_.random(),mix(y0-15,y0-.9*max(30,min(h,b)),u),6+7*u,'0c3a4a',.6*min(1,8*u,8*(1-u)))
    tag(1310,290,'都在 1.7',gold,360,cue(4),70);tag(1310,440,'拆的都是水','7cc4ea',390,cue(5),60);tag(1310,600,'多要半伏',coral,370,cue(6),66)


def s16():
    two=cue(3)>.3;rig(2,.8,.8,1 if two else .6,q=(H2Q,'b5e04a' if two else O2Q),liquid='3f7a6a' if two else '2b6f8c',core='8b979f');txt(385,722,'盐酸' if two else '水',50,'b5e04a' if two else '7cc4ea',b=1);y=640;K=215
    column(740,y,K*1.7,110,'5fa8c8','水',1,48,'1.7');column(890,y,K*1.31*cue(5,1.),110,'b5e04a','盐酸',max(.3,cue(3)),48,'1.3' if cue(5)>.5 else '');tag(1310,290,'不拆水',"ffffff",350,cue(1),68);tag(1310,440,'冒氯气','b5e04a',360,cue(4),70);tag(1310,600,'1.3 伏就开',gold,390,cue(5),62)


def s17():
    p=cue(2,1.6);y=mix(210,574,p);line(170,160,170,650,GLASS,8);line(450,160,450,650,GLASS,8);line(170,650,450,650,GLASS,8);box(180,y,260,36,'a9b4bc',5);box(295,130,30,y-130,'a9b4bc',4);arr(390,140,390,y-14,coral,14,cue(1))
    for k,(x,y_) in enumerate(spots(44,22,195,255,230,380,46)):b=wob(k,7);yy=mix(y+50,636,(y_-255)/380);ring(x+b[0],yy+b[1]*(.5-.4*p),11-2*p,H2Q if k%3 else O2Q)
    for k in range(3):u=(g.T*.3+k/3)%1;ring(mix(620,470,u),600,13,H2Q,cue(3)*min(1,8*u,8*(1-u)))
    txt(310,705,'压到 10 倍',50,coral,b=1,a=cue(4));Yb=630;K=300;column(700,Yb,K*1.23,120,'5fa8c8','没压',1,48,'1.23');h=K*(1.23+.044*cue(5,1.));column(870,Yb,h,120,'5fa8c8','压了',max(.35,cue(4)),48,'1.27' if cue(5)>.5 else '');box(870,Yb-h,120,max(1,h-K*1.23),coral,0,a=cue(5));tag(1310,290,'越挤越难添',coral,390,cue(3),60);tag(1310,440,'压 10 倍','ffffff',370,cue(4),66);tag(1310,600,'多 0.04 伏',gold,390,cue(5),64)


def s18():
    night=cue(6);store=clamp(.15+.8*during(3,5) if cue(3)>.01 else .15)-.6*during(7,8)*(cue(7)>.01);dot(190,230,62,'ffd24a',a=1-night)
    for k in range(10):t=2*pi*k/10+.4*g.T;line(190+78*cos(t),230+78*sin(t),190+102*cos(t),230+102*sin(t),'ffd24a',8,1-night)
    dot(190,230,56,'dfe6ee',a=night);dot(216,212,48,'0d2b3a',a=night)
    for x,t,q in((400,'氢气',H2Q),(620,'氧气',O2Q)):
        box(x,230,150,300,'0c2533',30);box(x+8,522-284*store,134,max(6,284*store),q,20,a=.55);box(x,230,150,300,GLASS,30,8);txt(x+75,575,t,48,q,b=1)
        for k in range(8):R_=Random(k+x);b=wob(k,8);yy=505-240*store*R_.random();ring(x+30+90*R_.random()+b[0],yy,9,q)
    line(330,660,840,660,CUQ,10);line(475,600,475,660,CUQ,10);line(695,600,695,660,CUQ,10);line(190,330,190,660,CUQ,10,1-night*.7);line(190,660,340,660,CUQ,10,1-night*.7);line(840,660,900,660,CUQ,10);line(900,660,900,520,CUQ,10);bulb(900,430,night*cue(8),1.1)
    for k in range(6):
        u=(g.T*.3+k/6)%1;w=min(1,8*u,8*(1-u))
        el(mix(200,690,u),660,14,cue(4)*(1-night)*w);el(mix(480,895,u),660,14,cue(8)*w)
    tag(1310,290,'电多：拆开','ffd24a',390,cue(4),62);tag(1310,440,'气存着',H2Q,350,cue(5),68);tag(1310,600,'缺电：合上',gold,390,cue(7),62)


def s19():
    two=cue(5)>.35;b=cue(7,.7)*two;rig(2 if two else 1,.9*b,.3,b);y0=640;K=145;v=3. if two else 1.5;h=K*v*(cue(5,1.2) if two else max(.25,cue(2)));h=max(h,K*1.5) if two else h;box(780,y0-h,120,h,gold if two else '5fa8c8',8);dash(730,y0-K*1.7,960,y0-K*1.7,coral,9,1);txt(1005,y0-K*1.7+34,'1.7',48,coral,b=1);txt(840,690,'3 伏' if two else '1.5 伏',52,gold if two else '7cc4ea',b=1,a=cue(5) if two else max(.3,cue(2)));tag(1310,290,'一节：没迈过','ffffff',400,cue(3),56);tag(1310,440,'两节：迈过去',gold,400,cue(6),56);tag(1310,600,'泡直冒',mint,350,cue(7),70)


def s20():
    tank(80,200,480,470,BLUE);line(320,120,320,240,'8fa0aa',8);v=cue(5,2.);badge(320,420,1.15,v);d=cue(6,1.)
    for k in range(7):u=(g.T*.2+k/7)%1;t=2*pi*k/7+.3;ion('铜',320+mix(210,112,ease(u))*cos(t),435+mix(190,112,ease(u))*sin(t),25,1-clamp(5*u-4),max(.35,cue(4))*min(1,8*u,8*(1-u)))
    meter(820,380,190,-.55*d,0.,1);txt(820,490,'电势',52,b=1);arr(930,560,710,560,coral,12,cue(7));txt(820,620,'往下掉',54,coral,b=1,a=cue(7));tag(1310,280,'门槛高在哪？',gold,410,cue(2),58);tag(1310,430,'电势反倒掉',coral,390,cue(7),60);qmark(1310,620,140,cue(7,.5,.4))


def poster():
    g.T=1.3;rig(2,.9,.6,1);qmark(1250,420,240,1)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
