"""第 091 集（§8.2 离子的电迁移率和迁移数）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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
    q,e=KQ[k];ball(x,y,r,q,e,a);txt(x,y,k,int(r*1.05),'1c2428',b=1,a=a);txt(x+r*.95,y-r*.9,{'铁':'2+','铜':'2+','锌':'2+','钙':'2+','氟':'−','氯':'−'}.get(k,'+'),max(30,int(r*.95)),coral,b=1,a=a)


def pen(x,y,val='',a=1,q='bfe6f5',on=1,body=PENQ):
    """An acid pen whose glass bulb sits at x,y."""
    if a<.02:return
    with layer(x,y,1,opacity=a):
        box(-13,-150,26,135,'dfe9ee',5);dot(0,0,30,q,a=.55);dot(0,0,30,'e8f6fb',5);box(-48,-300,96,160,body,16);box(-82,-375,164,100,body,16);box(-82,-375,164,100,'14252e',16,5);box(-66,-360,132,70,'cfe3c0',8);txt(0,-324,val,54,'1c2a20',b=1,a=on)


def water(x,y,w,h,q,t,a=1,tq='ffffff'):tank(x,y,w,h,q,a);txt(x+w/2,y+h+40,t,50,tq,b=1,a=a)


def hop(u,x0,x1,y):
    """Lift the pen, fade, and set it down in the next cup."""
    u=clamp(u);return (x0 if u<.5 else x1),y-34*sin(pi*u),abs(2*u-1)**.6


for k_,v_ in(('铁',('a9b4bc','3a444a')),('金',('ffd24a','6b4a10'))):KQ.setdefault(k_,v_)
VT={'锌':-.7618,'铁':-.447,'氢':0.,'铜':.342,'银':.7996,'金':1.498}


def num(v,d=2):return ('+' if v>.004 else '−' if v<-.004 else '')+('%.*f'%(d,abs(v)) if abs(v)>.004 else '0')


def chip(x,y,k,a=1,val='',r=38,lead=0,f=52,q=None):
    """An electrode marker; lead draws a line back to the ruler."""
    if a<.02:return
    c=KQ[k][0]
    if lead:line(x,y,x-lead,y,c,7,a)
    dot(x,y,r,c,a=a);txt(x,y,k,int(r*1.2),'1c2a3a',b=1,a=a)
    if val:txt(x+r+16,y,val,f,q or c,-1,b=1,a=a)


def ruler(x,zero,K,a=1,lo=-3.,hi=3.,top=140,bot=665,step=.5,w=44,mark=True):
    """A vertical ruler whose zero sits at height zero."""
    if a<.02:return
    box(x-w/2,top,w,bot-top,'173f50',10,a=a);box(x-w/2,top,w,bot-top,GLASS,10,6,a=a)
    k=-8
    while k<=8:
        v=k*step;y=zero-K*v
        if top+12<y<bot-12 and lo<=v<=hi:line(x-w/2+4,y,x+(4 if k%2 else 12),y,GLASS,5,a)
        k+=1
    if mark and top+5<zero<bot-5:line(x-w/2-22,zero,x+w/2+22,zero,'ffffff',9,a);txt(x-w/2-34,zero,'0',54,'ffffff',1,b=1,a=a)


def rodz(x,y,h,a=1,w=64):box(x-w/2,y,w,h,ZNQ,6,a=a);box(x-w/2,y,w,h,'39456a',6,5,a=.7*a)


def book(x,y,w,h,a=1):
    if a<.02:return
    box(x,y,w,h,'f8f1e0',8,a=a);line(x+26,y,x+26,y+h,'d8c9a4',5,a);[line(x+60,y+h-40-34*k,x+w-40-(70 if k==0 else 0),y+h-40-34*k,'d8c9a4',6,a) for k in range(3)]


FEQ='a9b4bc'


def bus(x,y,s=1.,a=1,v=0.):
    """A city bus seen from the side, wheels on y; v is distance rolled."""
    if a<.02:return
    with layer(x,y,s,opacity=a):
        box(-150,-150,300,120,'3fae8c',16);box(-150,-62,300,32,'2a7a62',6);[box(-134+56*k,-134,46,46,'d5eef6',5) for k in range(5)];box(100,-134,40,72,'d5eef6',5);box(142,-60,12,18,gold,3)
        for d in(-88,88):dot(d,-26,28,'1c2830');dot(d,-26,12,'9fb0ba');line(d,-26,d+20*cos(v/28),-26+20*sin(v/28),'1c2830',5)


def grains(seed,x,y,w,h,n,a=1):
    """A porous carbon block."""
    box(x,y,w,h,'23292d',8,a=a)
    for k,(u,v) in enumerate(spots(seed,n,x+10,y+10,w-20,h-20,20)):dot(u,v,6+3*(k%3),'3b454b',a=a)


def sup(x,y,w,h,on,a=1,n=6):
    """Two carbon blocks in salt water; ions line up on the walls as on goes to 1."""
    if a<.02:return
    tank(x,y,w,h,'2f7f8c',a);bw=.2*w;L,Rr=x+.12*w,x+.68*w
    for X,k0,sg,q in((L,'钠',1,'5fb8ec'),(Rr,'氯',-1,'ffb39a')):
        grains(int(X),X,y-30,bw,h-10,26,a)
        for k in range(n):
            yy=y+90+(h-150)*k/(n-1);e=X+(bw-16 if sg>0 else 16)
            (minus if sg>0 else plus)(*((e,yy,13) if sg>0 else (e,yy,13,'ffb39a')),a*on)
            far=x+w/2-sg*34+8*sin(1.7*g.T+k*2);near=X+(bw+28 if sg>0 else -28);io(k0,mix(far,near,on),yy+4*sin(2*g.T+k),19,a)


def stand(x,y,h,w,a=1,volt='1.5',fill=1.,lab=''):
    """A cell standing upright on y."""
    if a<.02:return
    box(x-w/2,y-h,w,h,'2f8f6a',12,a=a);box(x-w/2,y-h,w,.2*h,gold,12,a=a);box(x-w/2,y-h,w,h,'0c2533',12,6,a=a);box(x-.17*w,y-h-16,.34*w,18,'cfd8df',4,a=a);txt(x,y-.89*h,'+',int(min(64,.42*w)),'5a3a10',b=1,a=a)
    hh=.66*h;box(x-.3*w,y-.06*h-hh,.6*w,hh,'0c2533',6,a=.75*a);box(x-.3*w,y-.06*h-hh*fill,.6*w,hh*fill,mint,6,a=.9*a)
    if lab:txt(x,y+42,lab,48,b=1,a=a)


def plate(x,y,t,a=1,w=170,h=84,f=56,q='3a2a24'):
    if a<.02:return
    box(x-w/2,y-h/2,w,h,'f4efe0',12,a=a);box(x-w/2,y-h/2,w,h,gold,12,7,a=a);txt(x,y+2,t,f,q,b=1,a=a)


def dmm(x,y,val,a=1,w=300):
    """A digital meter; red and black sockets below."""
    if a<.02:return
    box(x-w/2,y-100,w,210,'d9a032',18,a=a);box(x-w/2,y-100,w,210,'5a3a10',18,6,a=a);box(x-w/2+24,y-80,w-48,110,'cfe3c0',8,a=a);txt(x,y-24,val,84 if len(val)<5 else 72 if w>320 else 66,'1c2a20',b=1,a=a);dot(x-60,y+72,15,'1c2428',a=a);dot(x+60,y+72,15,'e0443a',a=a)


def lay(x,y,a=1,see=0.):
    """A big lying cell, body 440 wide, plus end on the right."""
    if a<.02:return
    box(x-220,y-85,440,170,'2f8f6a',16,a=a*(1-.55*see));box(x+130,y-85,90,170,gold,16,a=a*(1-.45*see));box(x+220,y-32,32,64,'cfd8df',6,a=a);box(x-220,y-85,440,170,'0c2533',16,6,a=a);box(x-190,y-7,50,14,'ffffff',3,a=a);box(x+150,y-7,50,14,'5a3a10',3,a=a);box(x+168,y-25,14,50,'5a3a10',3,a=a)


def leads(p,x=540,ym=230,yb=560,a=1,see=0.,val=None):
    """Meter over a cell; p 0 red on plus, 1 swapped."""
    lay(x,yb,a,see);R_=mix(x+262,x-230,p);B=mix(x-230,x+262,p);l=sin(pi*p)
    for X,x0,q,s in((B,x-60,'39464e',-1),(R_,x+60,'e0443a',1)):
        y=yb-10-(150 if s>0 else 70)*l;P=[(x0,ym+72)]+[(mix(x0,X,u)+0*s,mix(ym+72,y-95,u)+70*sin(pi*u)*(1-.5*l)) for u in[k/16 for k in range(1,17)]];path(P,q,10,a);line(X,y-95,X,y-6,q,24,a);line(X,y-6,X,y+10,'dfe8ec',8,a)
    dmm(x,ym,val or ('+1.5' if p<.35 else '−1.5' if p>.65 else '0.0'),a)


def duo(run=1,a=1,x0=0,y0=0,s=1.,top='bulb',on=1.,val='+1.10',rb=0.,names=1,wa=1.,salt=1.):
    """Zinc cup left, copper cup right, salt bridge between; run>0 sends electrons to the copper."""
    if a<.02:return
    with layer(x0,y0,s,opacity=a):
        for x,q in((90,'4a6a9c'),(600,BLUE)):tank(x,330,330,330,q)
        rodz(190,260,330,1,64);box(798,260,64,330,CUQ,6);box(798,260,64,330,'6a3212',6,5)
        if salt>.02:P=[(345,600),(345,290),(675,290),(675,600)];path(P,'f0e6c8',40,.85*salt);path(P,'c8b98a',4,.5*salt)
        path([(190,260),(190,190),(830,190),(830,260)],'8fa0aa',9,wa)
        for k in range(7):
            u=(g.T*.22+k/7)%1;v=u if run>0 else 1-u;X=mix(190,830,v)
            if abs(X-510)>(120 if top!='plate' else 150):el(X,190,14,abs(run)*wa*min(1,9*u,9*(1-u)))
        if top=='bulb':bulb(510,160,on,.95,wa)
        if top=='plate':
            plate(510,175,val,1,250,92,64);r,b=('e0443a','39464e') if rb<.5 else ('39464e','e0443a');dot(365,190,17,b);dot(655,190,17,r);dot(365,190,17,'ffffff',4);dot(655,190,17,'ffffff',4)
        if names:txt(190,222,'',40);txt(255,705,'锌盐水',48,ZNQ,b=1);txt(765,705,'铜盐水',48,CUQ,b=1)


TK=[('锌',120,ZNQ),('锌盐水',300,'b9c8e6'),('铜盐水',610,'e8a878'),('铜',790,CUQ)]


def rowt(x,y,n=7.,a=1,flip=0.,s=1.,f=60,hi=(0,0,0),paper=True):
    """One-line cell notation, 910 wide; n of its seven marks are written. flip swaps both ends."""
    if a<.02:return
    with layer(x,y,s,opacity=a):
        if paper:box(0,-75,910,150,'f4efe0',12);box(0,-75,910,150,gold,12,6)
        c=lambda X:mix(X,910-X,flip);l=-95*sin(pi*flip)
        for i,(t,X,q) in enumerate(TK):txt(c(X),(l if i<2 else -l)*.62,t,f,{0:'3f548a',1:'3f548a',2:'9a4a1c',3:'9a4a1c'}[i],b=1,a=clamp(n-2*i))
        for X,i,d in((185,1,0),(455,3,1),(725,5,0)):
            z=clamp(n-i);h=hi[{1:0,3:1,5:2}[i]]
            for e in((-9,9) if d else (0,)):
                if h>.02:glow(c(X)+e,0,60,gold,.8*h)
                line(c(X)+e,-46,c(X)+e,-46+92*z,blend('3a2a24','c8452a',h),9,clamp(3*z))


def cross(x,y,r,a=1,q=coral):line(x-r,y-r,x+r,y+r,q,15,a);line(x-r,y+r,x+r,y-r,q,15,a)


def toy(x,y,s=1.,a=1,v=0.,on=0.):
    """A toy car, wheels on y; v is distance rolled."""
    if a<.02:return
    with layer(x,y,s,opacity=a):
        poly([(-160,-40),(-150,-85),(-85,-95),(-50,-145),(50,-145),(90,-95),(155,-80),(165,-40)],'e0564a');poly([(-66,-97),(-42,-132),(-4,-132),(-4,-97)],'d5eef6');poly([(8,-97),(8,-132),(42,-132),(70,-97)],'d5eef6');box(-165,-52,335,24,'a8342c',8);dot(158,-66,11,blend('7a6a3a','fff0a8',on))
        for d in(-95,95):dot(d,-32,34,'1c2830');dot(d,-32,15,'9fb0ba');[line(d,-32,d+27*cos(v/34+k*2.1),-32+27*sin(v/34+k*2.1),'5f7480',6) for k in range(3)]


def flowon(Q,n,pos,a=1,r=14,q=None):
    """n charges spread along the open path Q, shifted by pos (0..1 per lap)."""
    D=[hypot(Q[i+1][0]-Q[i][0],Q[i+1][1]-Q[i][1]) for i in range(len(Q)-1)];W=sum(D)
    for k in range(n):
        u=(pos+k/n)%1;d=u*W;i=0
        while d>D[i] and i<len(D)-1:d-=D[i];i+=1
        el(mix(Q[i][0],Q[i+1][0],d/D[i]),mix(Q[i][1],Q[i+1][1],d/D[i]),r,a*min(1,9*u,9*(1-u)))


def rigv(val,car=0.,v=0.,a=1,x0=0,y0=0,s=1.,use=0.):
    """Old cell with a meter on top and, when car is 1, a toy car as the load."""
    if a<.02:return
    with layer(x0,y0,s,opacity=a):
        path([(250,255),(75,300),(75,420),(90,420)],'39464e',9);path([(370,255),(590,300),(590,420),(560,420)],'e0443a',9);lay(310,420);dmm(310,205,val,1,280)
        if car>.02:
            A=[(75,420),(75,610),(560,610)];B=[(590,420),(700,420),(700,560)];path(A,'8fa0aa',9,car);path(B,'8fa0aa',9,car);flowon(A,5,g.T*.3,use);flowon(B[::-1],3,g.T*.45,use);toy(720,680,1.1,car,v,use)
            line(520,684,1000,684,'5f7480',8,car)


def loopq(val,flow=1.,pos=None,a=1,eb=0.,num_=1.):
    """Cell below, meter above, one loop of wire."""
    L=[(310,545),(170,545),(170,230),(380,230)];R_=[(700,230),(900,230),(900,545),(792,545)]
    for P in(L,R_):path(P,'8fa0aa',10,a)
    t=g.T*.28 if pos is None else pos;flowon(L,4,t,flow*a);flowon(R_,4,t,flow*a);lay(540,545,a);dmm(540,225,val,a)


def cellq(x,y,d=1,w=300,h=130,q='2f8f6a',a=1,t=''):
    """A lying cell of any length; d 1 plus end right, -1 plus end left."""
    if a<.02:return
    px=x+w/2-.24*w if d>0 else x-w/2;box(x-w/2,y-h/2,w,h,q,12,a=a);box(px,y-h/2,.24*w,h,gold,12,a=a);box(x+(w/2 if d>0 else -w/2-20),y-.2*h,20,.4*h,'cfd8df',4,a=a);box(x-w/2,y-h/2,w,h,'0c2533',12,6,a=a);c=px+.12*w;line(c-18,y,c+18,y,'5a3a10',9,a);line(c,y-18,c,y+18,'5a3a10',9,a)
    if t:txt(x-d*.12*w,y+2,t,46,'ffffff',b=1,a=a)


WX=lambda cm:130+8.2*cm


def wireb(y,a=1,ticks=0,vol=0.):
    """One metre of even resistance wire; ticks draws the scale, vol fills in volts."""
    box(WX(0)-16,y-22,16,44,'8fa0aa',4,a=a);box(WX(100),y-22,16,44,'8fa0aa',4,a=a);line(WX(0),y,WX(100),y,'d9b27a',15,a);line(WX(0),y-4,WX(100),y-4,'fff0cc',3,.6*a)
    for k in range(11 if ticks else 0):
        line(WX(10*k),y+16,WX(10*k),y+(44 if k%2==0 else 32),GLASS,5,a)
        if k%2==0:z=clamp(6*vol-k/2);txt(WX(10*k),y+78,'？' if z<.5 else '0' if k==0 else '%.1f'%(.2*k),46,g.sub if z<.5 else gold,b=1,a=a*max(.35,abs(2*z-1)))


KQ.setdefault('锂',('e9a0d0','6a2a55'));KQ.setdefault('锰',('b0a0c8','40305a'))


def phone(x,y,hot=0.,fill=.5,a=1,s=1.):
    """A phone seen from the front, top centre at x,y; hot 0..1 reddens it."""
    if a<.02:return
    with layer(x,y,s,opacity=a):
        glow(0,170,260,'ff6a4a',.55*hot);box(-95,0,190,340,blend('3a4a58','c8452a',hot),26);box(-95,0,190,340,'0c1820',26,7);box(-78,26,156,288,blend('12303e','4a1c18',hot),10);box(-50,120,100,150,GLASS,10,6);box(-18,104,36,16,GLASS,4);h=136*clamp(fill);box(-43,263-h,86,max(2,h),mint if hot<.5 else gold,5)
        for k in range(3):path([(-50+50*k+9*sin(j*.9+5*g.T+k),-12-11*j) for j in range(5)],'ff9a5a',7,clamp(2*hot-1))


def cord(x,y0,y1,n,pos,a=1):
    line(x,y0,x,y1,'8fa0aa',10,a);box(x-34,y1,68,46,'f4efe0',8,a=a)
    for k in range(n):u=(pos+k/n)%1;el(x,mix(y1,y0,u),14,a*min(1,7*u,7*(1-u)))


def pairph(q,hot,f1,f2,p2,a=1):
    for x,t,h,f,n,pos,c in((290,'快充',hot,f1,4,g.T*.9,coral),(760,'慢充',.06,f2,2,p2,mint)):phone(x,196,h,f,a,.88);cord(x,496,594,n,pos,a);txt(x,690,t,56,c,b=1,a=a)


def road(y,sp,loss,a=1,n=5,seed=0,x0=90,x1=700):
    """A rough stretch; each charge sheds a blob of heat of size loss."""
    box(x0,y-34,x1-x0,68,'173f50',34,a=a)
    for k in range(13):dot(x0+40+(x1-x0-80)*k/12,y+(-24 if k%2 else 24),11,'8a6a4a',a=.8*a)
    for k in range(n):
        u=(g.T*sp+k/n)%1;x=mix(x0+20,x1-20,u);el(x,y+7*sin(25*u),16,a*min(1,9*u,9*(1-u)))
        v=(u*3)%1
        if .25<u<.95:dot(x-30*v,y-45-55*v,(6+18*loss)*(1-.4*v),'ff8a4a',a=.8*a*(1-v)*clamp(loss*3+.25))


def heatbar(x,y,h,v,t,a=1,q=coral):
    box(x,y,90,h,'0c2533',10,a=a);z=(h-12)*v;box(x+6,y+h-6-z,78,max(3,z),q,6,a=a);txt(x+45,y+h+34,t,46,q,b=1,a=a)


def tick(x,y,a=1,q=mint):dot(x,y,44,'0c2533',a=a);dot(x,y,44,q,7,a=a);path([(x-20,y),(x-5,y+17),(x+23,y-17)],q,11,a)


NEG='7cc4ea'


def mist(x,y,R,a=1,q=NEG,sx=1.):
    """A soft cloud of opposite charge."""
    if a<.02:return
    with layer(x,y,1,opacity=1):[el_(0,0,R*(1-.13*k),R*(1-.13*k)*sx,q,.09*a) for k in range(7)]


def el_(x,y,rx,ry,q,a):poly([(x+rx*cos(2*pi*k/40),y+ry*sin(2*pi*k/40)) for k in range(40)],q,a=a)


RG=[(108,'NNPNN',.22),(196,'NPNNPNP',-.16),(284,'PNPNPNPNPN',.11)]


def atm(cx,cy,s=1.,a=1,rings=3,cl=1.,c='钠',sy=1.,T=None,r=24):
    """An ion, its cloud and the crowd around it."""
    if a<.02:return
    T=g.T if T is None else T;mist(cx,cy,330*s,cl*a,sx=sy)
    for j,(R,t,w) in enumerate(RG):
        z=clamp(rings-j)*a
        for k,ch in enumerate(t):
            A=2*pi*k/len(t)+w*T+j;q=('氯','钠') if c=='钠' else ('钠','氯');io(q[0] if ch=='N' else q[1],cx+(R*s+6*sin(2*T+k))*cos(A),cy+(R*s*sy+6*sin(2*T+k))*sin(A),r*min(1,s+.25),z)
    glow(cx,cy,70*s,gold,.6*a);io(c,cx,cy,34*min(1,s+.25),a)


def share(y,v,a=1,x=130,K=390,q=mint,two=True):
    """A bar counting how many particles one share of salt is worth."""
    if a<.02:return
    box(x,y,2*K,76,'0c2533',10,a=a);box(x+5,y+5,max(4,K*v-10),66,q,8,a=a);line(x+K,y-10,x+K,y+86,GLASS,5,a);txt(x+K,y+118,'1 份',46,g.sub,b=1,a=a);txt(x+2*K,y+118,'2 份',46,g.sub,b=1,a=a);dash(x+2*K,y-16,x+2*K,y+90,gold,6,a)


SP4=spots(61,12,150,350,720,120,118)


S4=spots(52,12,150,320,720,290,150)


def shot_(k):
    R_=Random(k);O=[]
    for j in range(9):
        t=2*pi*R_.random();r=52+150*R_.random()**1.3
        if j>5:r=90+120*R_.random()
        O.append((r*cos(t),r*sin(t),j>6))
    return O


DIM=set(Random(5).sample(range(100),22))


for k_,v_ in(('镁',('a8d8b8','2a5a40')),('硫',('f0d060','6a5010')),('钡',('c8b0f0','4a3078'))):KQ.setdefault(k_,v_)
SG={'钙':'2+','镁':'2+','钡':'2+','氯':'−','硫':'2−'}


def jo(k,x,y,r=26,a=1):
    """Ion with the right sign; sulphate is written 硫."""
    if a<.02:return
    q,e=KQ[k];ball(x,y,r,q,e,a);txt(x,y,k,int(r*1.05),'1c2428',b=1,a=a);txt(x+r*.95,y-r*.9,SG.get(k,'+'),max(30,int(r*.95)),'7cc4ea' if '−' in SG.get(k,'+') else coral,b=1,a=a)


def damp(x,y,m,lev,a=1):
    """A moisture trap: beads in the tray (m is how many are gone), water level lev below."""
    if a<.02:return
    with layer(x,y,1,opacity=a):
        box(-170,0,340,300,'173f50',20);h=130*lev;box(-160,290-h,320,h,'4a9fd0',12,a=.9);line(-170,140,170,140,GLASS,7);[line(-140+40*k,140,-140+40*k,152,GLASS,5) for k in range(8)]
        for k in range(24):
            z=clamp(24*(1-m)-k)
            if z>.02:dot(-145+41*(k%8)+(8 if (k//8)%2 else 0),122-34*(k//8),16*z,'f4f6f8')
        box(-170,0,340,300,GLASS,20,8);box(-190,-22,380,30,'f4efe0',10);[line(-150+50*k,-7,-120+50*k,-7,'8a7a5a',5) for k in range(7)]
        for k in range(4):u=(g.T*.9+k/4)%1;m>.02 and dot(-120+80*k,150+(140-h)*u,8,'7cc4ea',a=(1-u)*min(1,8*u))


def split(y,salt,p,a=1,x=560,n=0):
    """One grain opening into its ions on a row."""
    if a<.02:return
    L=['钙','氯','氯'] if salt=='钙' else ['钠','氯']
    for k,c in enumerate(L):jo(c,mix(x+(0,62,124)[k],x+110*k,ease(p)),y,34,a)


SPC=spots(71,15,120,270,500,320,92)


def spoke(x,y,r,t,a=1):
    dot(x,y,r,'2a343a',18,a=a);dot(x,y,r-12,'cfd8df',5,a=a);[line(x,y,x+(r-14)*cos(t+pi/4*k),y+(r-14)*sin(t+pi/4*k),'8fa0aa',4,a) for k in range(8)];dot(x,y,13,gold,a=a)


GR7=[(130+92*(k%9),190+92*(k//9)) for k in range(45)]


def cube(x,y,w,h,d,q,a=1):
    """A block with a slanted side; x,y is the front lower left corner."""
    if a<.02:return
    e=d*.45;poly([(x,y-h),(x+e,y-h-e),(x+w+e,y-h-e),(x+w,y-h)],blend(q,'ffffff',.35),a=a);poly([(x+w,y),(x+w,y-h),(x+w+e,y-h-e),(x+w+e,y-e)],blend(q,'0c2533',.35),a=a);box(x,y-h,w,h,q,0,a=a)


HC=[(0,1.),(.005,.929),(.01,.905),(.02,.876),(.05,.832),(.1,.797),(.2,.768),(.5,.759),(1.,.811),(2.,1.009)]


KQ.setdefault('醋',('d9b27a','5a3a10'));KQ.setdefault('羟',('ff8a7a','6a1c14'))
SG.update({'醋':'−','羟':'−'})


def dip(gap=150.,dep=130.,val='2000',num_=1.,a=1,n=7,q='2b6f8c',mark=True,x0=70,w=620):
    """Two plates in a cup with a meter; gap and depth in pixels."""
    if a<.02:return
    with layer(opacity=a):
        cx=x0+w/2;tank(x0,270,w,400,q);L,R_=cx-gap/2,cx+gap/2;top=330
        box(L+13,top+6,max(1,gap-26),dep-6,'7cc4ea',0,a=.28)
        path([(L,210),(L,150),(x0+w-60,150)] if 0 else [(L,220),(L,170),(720,170)],'39464e',9);path([(R_,220),(R_,205),(720,205)],'e0443a',9)
        for X in(L,R_):box(X-13,210,26,top+dep-210,'cfd8df',4);box(X-13,210,26,top+dep-210,'39464e',4,4)
        for k in range(5):
            u=(g.T*(60/max(60,gap))*.55+k*.381)%1;c='钠' if k%2 else '氯';io(c,mix(L+34,R_-34,u if k%2 else 1-u),top+32+47*k,18,min(1,7*u,7*(1-u))*clamp((dep-54-47*k)/16))
        dmm(860,245,val,num_,290)
        if mark:yy=top+dep+40;line(L,yy,R_,yy,gold,6);line(L,yy-13,L,yy+13,gold,6);line(R_,yy-13,R_,yy+13,gold,6)


def slab2(x,y,w,h,a=1,t='',q=gold):
    """A strip of water between two plates."""
    if a<.02:return
    box(x,y,w,h,'2f7fc0',0,a=.75*a)
    for k in range(max(2,int(h/42))):
        for j in range(2):u=(g.T*90/w+j/2+k*.37)%1;yy=y+21+42*k;dot(x+w*(u if k%2 else 1-u),yy,10,'ff9a5a' if k%2 else '7fd36a',a=a*min(1,8*u,8*(1-u)))
    for X in(x-20,x+w):box(X,y-22,20,h+44,'cfd8df',4,a=a)
    txt(x+w/2,y+h+62,t,52,q,b=1,a=a)


ACX=[(.0,.0108,.0012),(.25,.0113,.002),(.5,.0118,.0035),(.7,.0122,.0068),(.82,.0123,.0115),(.91,.0125,.019),(.97,.0126,.028),(1.,.01264,.039)]


HON,SYR='d9922e','4f5f9a'


def jar(x,y,u,q,t='',a=1,w=230,h=400,r=34):
    """An upside-down bottle; u 0..1 is how far the bubble has climbed."""
    if a<.02:return
    box(x-w/2,y,w,h,q,40,a=.78*a);box(x-w/2,y,w,h,GLASS,40,7,a=a);box(x-52,y+h-4,104,60,'e9eff3',10,a=a);[line(x-34+22*k,y+h+8,x-34+22*k,y+h+44,'9fb0ba',5,a) for k in range(4)]
    Y=mix(y+h-60,y+58,u);s=1+.06*sin(7*g.T);ellip(x,Y,r*s,r/s,a);txt(x,y+h+100,t,52,'ffffff',b=1,a=a)


def ellip(x,y,rx,ry,a=1):
    with layer(x,y,1,opacity=a):path([(rx*cos(.2*k),ry*sin(.2*k)) for k in range(33)],'ffffff',6);poly([(rx*cos(.2*k),ry*sin(.2*k)) for k in range(32)],'ffffff',a=.35);dot(-.35*rx,-.35*ry,6,'ffffff')


def lane(y,q,a=1,x0=80,x1=1000,h=130):
    if a<.02:return
    box(x0,y-h/2,x1-x0,h,q,18,a=.75*a);box(x0,y-h/2,x1-x0,h,GLASS,18,5,a=.7*a)


def syrup(x,y,w,h,n,a=1,seed=4):
    for k in range(n):px,py=spots(seed,n,x,y,w,h,46)[k];b=wob(k,4);box(px+b[0]-11,py+b[1]-11,22,22,'ffe9b0',5,a=.8*a)


def pipe(y,np,nm,a,i,t):
    """Ions crossing the gold line: np to the right, nm to the left, out of four charges."""
    if a<.02:return
    lane(y,'235a70',a,80,1000,168);dash(540,y-82,540,y+82,gold,7,a);s=ease(cue(i,1.4))
    for k in range(3):jo('钠',(330+78*k if k<np else 130+78*(k-np))+(260*s if k<np else 26*s*0),y-40,25,a*(1 if k<np else .35))
    for k in range(3):jo('氯',(590+78*k if k<nm else 760+78*(k-nm))-(0 if k>=nm else (78*nm+ 10)*s),y+42,25,a*(1 if k<nm else .35))


def sharebar(y,p,c1,c2,t1,t2,a=1,x0=90,w=900,h=100):
    if a<.02:return
    box(x0,y,w*p,h,KQ[c1][0],10,a=a);box(x0+w*p,y,w*(1-p),h,KQ[c2][0],10,a=a);txt(x0+w*p/2,y+h/2+2,t1,54,'1c2428',b=1,a=a);txt(x0+w*(1+p)/2,y+h/2+2,t2,54,'1c2428',b=1,a=a)


def s01():
    jar(260,150,(.05+.55*during(1,8)),HON,'蜂蜜');u=(g.T*.62)%1.5;jar(620,150,min(1,u/.55) if cue(3)>.3 else 0,'2f7fc0','清水',max(.3,cue(3)));a=cue(7);jo('钠',900,400+10*sin(3*g.T),58,a);txt(900,520,'离子',52,'ff9a5a',b=1,a=a);tag(1310,290,'蜂蜜：慢',gold,370,cue(2),66);tag(1310,440,'清水：快','7cc4ea',370,cue(4),66);qmark(1310,620,140,cue(8,.4))


def s02():
    p=ease(cue(2,1.3));tank(80,260,900,400,blend('2f7fc0',SYR,p));syrup(190,360,680,260,int(14*p+.01),1)
    for k in range(4):
        u=clamp(1.25*p*4-k*.8);0<u<1 and box(300+130*k,170+190*u,50,50,'ffffff',8,a=min(1,6*(1-u)))
    for X in(110,930):box(X-14,220,28,380,'cfd8df',4);box(X-14,220,28,380,'39464e',4,4)
    a=cue(3)
    for k in range(4):u=(g.T*.13+k*.381)%1;y=368+66*k;jo('钠' if k%2 else '氯',mix(165,875,u if k%2 else 1-u),y,26,min(1,8*u,8*(1-u))*max(.3,a))
    txt(530,710,'稠一倍的盐水',50,gold,b=1,a=cue(2))
    for i,t in enumerate(('照跑不误','慢一点点','只剩一半')):tag(1310,230+140*i,t,'ffffff',370,cue(4+i),62)
    qmark(1310,645,110,cue(7,.4))


def s03():
    def right():
        box(985,300,450,250,'dbe6e4',20);q='8a4a28'
        for k in range(4):u=(g.T*(.2 if k%2 else .28)+k*.381)%1;s=k%2;X=mix(1030,1390,1-u if s else u);a=min(1,7*u,7*(1-u));y=335+60*k;dot(X,y,24,'3f7fa8' if s else 'c2452a',a=a);txt(X,y,'−' if s else '+',38,'fffaf0',b=1,a=a)
        arr(1010,255,1200,255,'c2452a',10,cue(4));arr(1410,595,1220,595,'3f7fa8',10,cue(4));txt(1210,670,'谁出力大？',52,q,b=1,a=cue(6))
    signpost('§8.2','离子的电迁移率和迁移数','第六版下册　第 8–16 页','',right)


def s04():
    T=(g.T*.3)%1
    for y,q,v,t,i,c in((270,'2f7fc0',1.,'清水',3,'7cc4ea'),(540,SYR,.5,'稠一倍',6,gold)):
        a=max(.35,cue(i));lane(y,q,a);v<1 and syrup(110,y-40,860,80,12,a,3);X=190+620*v*T;txt(80,y-103,t,52,c,-1,b=1,a=a)
        arr(X+44,y,X+150,y,mint,14,a*cue(3));arr(X-44,y,X-150,y,coral,14,a*cue(4));jo('钠',X,y,36,a)
        line(190,y+88,190+620*v*T+1,y+88,c,8,a)
    X=190+620*T;txt(max(440,X+97),167,'拉',50,mint,b=1,a=cue(3));txt(max(330,X-97),167,'拖',50,coral,b=1,a=cue(4));tag(1310,290,'只剩一半',mint,370,cue(2),70);tag(1310,440,'拉力没变',mint,370,cue(5),66);tag(1310,600,'一半的快慢',gold,390,cue(7),62)


def s05():
    w=cue(3);line(60,360,1020,360,'8a6a4a',16);x=60+((g.T*240)%960);person(x,352,coral,min(1,(x-60)/50,(1020-x)/50)*max(.35,1-w*.5),1,.9);txt(120,180,'岸上',50,'ffffff',b=1)
    a=max(.3,w);tank(60,520,520,170,'2f7fc0',a);e=1-E(-1.6*max(0,during(3,7)*4));X=140+290*during(3,7);person(X,676,gold,a,.5,.95);f=cue(4);arr(X+48,610,X+48+70,610,mint,13,f);d=70*e;f>.05 and arr(X-48,610,X-48-max(12,d),610,coral,13,f)
    arr(650,690,1020,690,GLASS,6,a);arr(650,700,650,440,GLASS,6,a);p=during(3,7);path([(650+340*p*k/40,690-190*(1-E(-4*p*k/40))) for k in range(41)],gold,10,a);txt(690,425,'走多快',46,g.sub,-1,b=1,a=a);dash(650,498,1000,498,'8fa0aa',4,cue(7));tag(1310,290,'越使劲',mint,350,cue(4),68);tag(1310,440,'拽得越狠',coral,370,cue(5),66);tag(1310,600,'快不起来了',gold,390,cue(7),62)


def s06():
    u=during(2,5);X=mix(295,725,u);a=cue(4);tank(80,210,860,420,'235a70');dot(510,412,215,'6b4a34',a=.55*max(.15,a));dot(510,412,215,'c99a6c',8,a=max(.15,a));txt(510,262,'头发丝',50,'e7c8a0',b=1,a=a);dash(295,420,725,420,GLASS,5,.7);jo('钠',X,420,34);line(295,490,X+.1,490,gold,10);txt(510,540,'70 微米',52,gold,b=1,a=a)
    for X_,t,c in((110,'+',coral),(910,'−','7cc4ea')):box(X_-14,180,28,380,'cfd8df',4);txt(X_,155,t,60,c,b=1)
    txt(510,695,'%.0f 秒'%(13.5*u),60,'ffffff',b=1);tag(1310,290,'1 厘米 1 伏','ffffff',390,cue(2),60);tag(1310,440,'1 秒 5 微米',gold,390,cue(3),60);tag(1310,600,'十几秒过头发',coral,410,cue(5),56)


def s07():
    s=cue(3);a=max(.3,cue(4));tank(80,160,900,230,'235a70')
    for X in(110,950):box(X-14,130,28,230,'cfd8df',4)
    c=(g.T*.45)%1;d=100*ease(min(1,c*1.5))*s
    for k in range(7):X=185+100*k+d;jo('钠',X,290,28,1 if k<6 else 1-clamp((d-45)/30)*1.);k==0 and jo('钠',185,290,28,clamp((d-88)/12))
    glow(950,290,90,gold,.9*s*clamp((d-60)/40));line(70,680,1000,680,'5f7480',10,a);st=cue(5)
    for k in range(7):person(150+100*k+d*st,672,(coral,gold,mint,'7cc4ea')[k%4],a*(1 if k<6 or st<.5 else 1-.0),st*.8,.95)
    dash(862,490,862,680,gold,6,a);txt(862,455,'终点',48,gold,-1,b=1,a=a);tag(1310,290,'一块儿动身',mint,390,cue(3),62);tag(1310,440,'齐步走','ffffff',350,cue(5),70);tag(1310,600,'队头马上到',gold,390,cue(6),62)


def knob(x,y,v,a=1,t=''):
    if a<.02:return
    dot(x,y,62,'39464e',a=a);dot(x,y,62,'cfd8df',7,a=a);th=-2.2+4.4*v-1.57;line(x,y,x+46*cos(th),y+46*sin(th),gold,12,a);txt(x,y+105,t,48,gold,b=1,a=a)


def s08():
    m=cue(4,.9);v1=mix(mix(.25,1,cue(1,1.2)),.5,m);v2=.5*max(.0,1) if m>.02 else .25
    for y,k,v,mu,i in((270,'钠',v1,1,1),(560,'氯',.25+.25*m,1.5,3)):
        a=max(.35,cue(i)) if i>1 else 1;lane(y,'235a70',a,80,810,130);P=POS8(k,v,mu);X=130+(P%610);jo(k,X if k=='钠' else 890-X,y,34,a*min(1,(X-120)/40,(750-X)/40));knob(925,y-20,v,a,'电压')
    txt(445,415,'电一样大，再比快慢',52,mint,b=1,a=m);tag(1310,290,'电猛就快',gold,370,cue(2),66);tag(1310,440,'每米 1 伏','ffffff',370,cue(5),66);tag(1310,600,'电迁移率',mint,370,cue(7),70)


def POS8(k,v,mu):
    """Distance covered with the speed knob moving: integrate in small steps."""
    n=40;s=0.
    for i in range(n):
        t=g.T*(i+.5)/n;w=lambda z:clamp((t-z)/1.);c1,c4=1.2,5.5;s+=((mix(mix(.25,1,w(.3)),.5,w(c4)) if k=='钠' else .25+.25*w(c4)))*g.T/n
    return 260*mu*s


def s09():
    for j,(k,v,t,i) in enumerate((('氢',36.24,'36',2),('钾',7.62,'7.6',4),('钠',5.19,'5.2',5),('锂',4.01,'4.0',6))):
        y=200+140*j;a=max(.35,cue(i));p=ease(cue(i,1.1));lane(y,'173f50',a,80,1010,96);X=130+19.5*v*p;line(130,y,X,y,KQ[k][0],14,a);jo(k,X,y,34,a);txt(X+58,y,t,56,'ffffff',-1,b=1,a=cue(3 if j==0 else i))
    txt(545,705,'一样大的电，谁走得远',50,g.sub,b=1);tag(1310,290,'氢最快','ffffff',350,cue(2),70);tag(1310,440,'锂最小',KQ['锂'][0],350,cue(6),70);tag(1310,600,'反倒垫底',coral,370,cue(7),68)


def s10():
    u=(.5-.5*cos(pi*clamp(during(5,6)*1.)))
    for y,k,r,n,R,v,i in((280,'锂',26,8,100,.35,2),(560,'钾',44,4,96,1,2)):
        h=ease(cue(4));X=190+560*v*u;a=1;line(90,y+148,1000,y+148,'5f7480',5)
        for m in range(n):
            th=2*pi*m/n+.35*g.T*(1 if k=='锂' else -.5);d=R+(1-h)*(50 if k=='锂' else 30);h2o(X+d*cos(th),y+d*sin(th),.62,th+1.57,max(.15,h) if k=='锂' else .8*max(.15,h))
        jo(k,X,y,r);u>.02 and arr(190,y+148,190+560*v*u+6,y+148,KQ[k][0],12)
    txt(920,210,'锂',60,KQ['锂'][0],b=1);txt(920,490,'钾',60,KQ['钾'][0],b=1);tag(1310,290,'个头小',KQ['锂'][0],350,cue(2),70);tag(1310,440,'拽住一团水','7cc4ea',390,cue(4),62);tag(1310,600,'拖着走不快',coral,390,cue(6),62)


def s11():
    tank(80,280,900,380,'235a70');[box(X-14,230,28,370,'cfd8df',4) for X in(110,950)];txt(110,195,'+',64,coral,b=1);txt(950,195,'−',64,'7cc4ea',b=1)
    for j,(k,i) in enumerate((('钠',2),('氯',1),('钠',2),('氯',1))):
        y=385+68*j
        for m in range(2):s=k=='钠';u=(g.T*(.11 if s else .16)+m/2+j*.17)%1;X=mix(165,895,u if s else 1-u);jo(k,X,y,26,min(1,8*u,8*(1-u))*max(.25,cue(2 if s else 3)));
    a=cue(5);arr(300,222,760,222,gold,18,a);txt(530,163,'电',56,gold,b=1,a=a);tag(1310,290,'正的往这头','ff9a5a',390,cue(2),62);tag(1310,440,'负的往那头','7fd36a',390,cue(3),62);tag(1310,600,'送同一路电',gold,390,cue(5),62)


def s12():
    for y,np,nm,i,j,t in((272,2,2,4,5,'一样快'),(560,3,1,6,7,'正的快三倍')):
        a=max(.3,cue(i));pipe(y,np,nm,a,j,t);txt(80,y-121,t,48,'ffffff',-1,b=1,a=a);txt(1000,y-121,'%d 份 + %d 份'%(np,nm),54,gold,1,b=1,a=cue(j if i<6 else 8))
    tag(1310,290,'一共 4 份',gold,370,cue(1),66);tag(1310,440,'各 2 份','ffffff',350,cue(5),70);tag(1310,600,'3 份和 1 份',mint,390,cue(8),62)


def s13():
    sharebar(210,.4,'钠','氯','钠 4 成','氯 6 成',max(.3,cue(1)));a=cue(4);line(90,345,990,345,'ffffff',7,a);[line(X,325,X,365,'ffffff',7,a) for X in(90,990)];txt(540,400,'合起来正好是 1',54,'ffffff',b=1,a=a);z=cue(5);lane(560,'235a70',max(.3,z),90,990,210)
    for k in range(4):y=490+46*k;s=k%2;u=(g.T*(.12 if s==0 else .18)+k*.381)%1;jo('氯' if s else '钠',mix(140,940,1-u if s else u),y,20,max(.3,z)*min(1,8*u,8*(1-u)))
    txt(540,712,'食盐水',50,g.sub,b=1,a=z);tag(1310,290,'迁移数',gold,350,cue(2),74);tag(1310,440,'钠：0.4','ff9a5a',350,cue(6),68);tag(1310,600,'氯：0.6','7fd36a',350,cue(7),68)


def s14():
    p=ease(during(3,5)*(cue(3)>.02));W=300
    for j,(t,n1) in enumerate((('正极这头',2),('中间',5),('负极这头',4))):
        x=80+312*j;box(x,230,W,360,blend('173f50','2f8fd0',mix(1,n1/5,p)),14,a=.85);box(x,230,W,360,GLASS,14,5);txt(x+W/2,645,t,50,'ffffff',b=1);n=mix(5,n1,p)
        for k in range(5):z=clamp(n-k);y=272+68*k;jo('钠',x+90,y,25,z);jo('氯',x+210,y,25,z)
        txt(x+W/2,175,'%d 份'%round(n),60,coral if j==0 else gold if j==1 else '7cc4ea',b=1,a=max(cue(2),.3))
    for X in(386,698):arr(X-36,175,X+38,175,'ff9a5a',11,cue(3)*(.5+.5*sin(6*g.T)));
    tag(1310,290,'两头留痕迹','ffffff',390,cue(2),62);tag(1310,440,'它离开那头淡',coral,410,cue(5),56);tag(1310,600,'中间不变',gold,370,cue(7),66)


def s15():
    d=ease(cue(4,1.2));q=blend('2b78c8','7fb0dc',.6*cue(3,1.2))
    for j,(X,t) in enumerate(((150,'阳极'),(330,'中间'),(510,'阴极'))):
        lv=d if j==2 else 0;c=q if j==2 else blend('2b78c8','1f5aa8',.7*cue(3,1.2)) if j==0 else '2b78c8';y0=240+300*lv;box(X-45,y0,90,540-y0+2,c,4,a=.9);line(X-45,190,X-45,540,GLASS,6);line(X+45,190,X+45,540,GLASS,6);poly([(X-45,540),(X+45,540),(X+12,590),(X-12,590)],c if lv<.9 else '173f50');line(X,590,X,612,GLASS,18);txt(X,150,t,46,'ffffff',b=1)
    for X in(195,375):box(X,255,90,40,'2b78c8',4,a=.9*(1 if X<300 else 1-d))
    for X in(150,510):box(X-9,185,18,180,'d07c3c',3)
    0<d<1 and [dot(510,625+((g.T*90+20*k)%50),8,q) for k in range(2)]
    a=cue(5);box(405,650+0,210,56,'cfd8df',8,a=max(.3,d));txt(510,680,'称一称',42,'1c2428',b=1,a=a);z=cue(7);arr(585,480,668,480,gold,12,z)
    for x,h,c,t,i in((740,.38,'d07c3c','铜',7),(900,.62,'f0d060','硫酸根',8)):H=440*h*ease(cue(i,1.));box(x-55,590-H,110,H+.1,c,8);txt(x,645,t,50,c,b=1,a=cue(i));txt(x,555-H,'%.2f'%h,52,'ffffff',b=1,a=cue(i))
    tag(1310,290,'倒着算',gold,350,cue(2),70);tag(1310,440,'少了多少？','ffffff',390,cue(5),62);tag(1310,600,'铜不到 4 成','e09a60',400,cue(7),60)


def s16():
    p=during(5,6);Y=mix(600,260,p);a=cue(2);box(330,160,110,520,'8a5a9a',14,a=.0);box(330,Y,110,690-Y,'c9a24a',4,a=.85*a);box(330,170,110,Y-170,'3f9fc8',4,a=.85*a);line(330,Y,440,Y,'ffffff',9,cue(3));glow(385,Y,90,'ffffff',.35*cue(3));path([(330,150),(330,690),(440,690),(440,150)],GLASS,7);txt(300,230,'盐酸',50,'7cc4ea',1,b=1,a=a);txt(300,660,'另一种盐水',46,gold,1,b=1,a=a)
    for k in range(3):y=Y-45-80*k;y>200 and jo('氢',385,y,22,a*clamp((y-195)/25))
    for k in range(7):y=600-340*k/6;line(470,y,500 if k%3 else 520,y,g.sub,5)
    line(470,600,470,260,g.sub,5);b=cue(4);line(495,600,495,Y-.1,gold,12,b);txt(530,Y if 0 else min(570,max(290,Y)),'%.0f 厘米'%(17*p),56,gold,-1,b=1,a=b)
    dot(870,400,105,'0c2533',a=b);dot(870,400,105,'cfd8df',9,a=b);th=-1.57+2*pi*p;line(870,400,870+80*cos(th),400+80*sin(th),coral,9,b);txt(870,560,'%d 秒'%round(200*p),58,'ffffff',b=1,a=b);tag(1310,290,'一道线','ffffff',350,cue(3),72);tag(1310,440,'线往上爬',gold,370,cue(5),66);tag(1310,600,'氢送 0.82',mint,370,cue(6),64)


def s17():
    c=cue(3,1.);h=cue(6,1.);v=mix(mix(1,.62,c),1.45,h);tt='浓' if h<.5 else '热';lane(300,blend('235a70','4a4f90',c*(1-h)),1,80,1000,330)
    for j,(k,s) in enumerate((('钠',1),('氯',1.5),('钠',1),('氯',1.5))):
        y=185+76*j;L=(95*s*v);X=300 if k=='钠' else 780;b=wob(j,6);jo(k,X+b[0],y+b[1],28);(arr(X+46,y,X+46+L,y,mint,12) if k=='钠' else arr(X-46,y,X-46-L,y,mint,12))
    txt(540,505,'水浓了：都慢' if h<.5 else '水热了：都快',54,coral if h<.5 else gold,b=1,a=max(c,h)*max(0.,abs(2*h-1)));a=max(.3,cue(7));sharebar(570,.392-.015*c+.03*h,'钠','氯','钠 4 成','氯 6 成',a);tag(1310,290,'浓：都慢',coral,370,cue(3),66);tag(1310,440,'热：都快',gold,370,cue(6),66);tag(1310,600,'分工少变',mint,370,cue(8),66)


def net(x,y,w,h,a=1):
    """Long chains tied into a mesh."""
    s=3*sin(2.2*g.T)
    for k in range(5):yy=y+h*(k+.5)/5;path([(x+w*i/30,yy+12*sin(i*.55+k*1.7)+s) for i in range(31)],'f0a8b8',7,.75*a)
    for k in range(7):xx=x+w*(k+.5)/7;path([(xx+10*sin(i*.6+k)+s,y+h*i/20) for i in range(21)],'f0a8b8',7,.75*a)


def s18():
    a=cue(2);w=4*sin(7*g.T)*cue(2);box(100+w,170,860,460,'c25a78',46,a=.38);box(100+w,170,860,460,'f0a8b8',46,7);net(110+w,180,840,440,1);b=cue(3);ellip(530+w,400,44,44,max(.3,b));txt(640+w,400,'卡住',46,'ffffff',b=1,a=b);z=cue(4)
    for k in range(4):y=268 if k<2 else 532;q=k%4>1;u=(g.T*(.2 if q else .14)+k*.5+.2)%1;jo('氯' if q else '钠',mix(150,910,1-u if q else u),y,24,z*min(1,8*u,8*(1-u)))
    txt(530,690,'网眼里还是水','' or 46,'7cc4ea',b=1,a=cue(5));tag(1310,290,'果冻','f0a8b8',350,cue(2),76);tag(1310,440,'气泡卡住','ffffff',370,cue(3),66);tag(1310,600,'离子照走',mint,370,cue(4),66)


def s19():
    jar(190,160,.05+.45*during(1,9),HON,'蜂蜜',1,210,370);a=max(.3,cue(4));b=max(.3,cue(7))
    for y,q,v,t,al,f in((265,SYR,.5,'稠一倍：慢一半',a,0),(545,'c25a78',1,'果冻：照走',b,1)):
        lane(y,q,al,370,1010,150);f or syrup(390,y-50,600,100,9,al,6)
        if f:
            with layer(opacity=al):[path([(375+630*i/20,y-50+50*k+9*sin(i*.6+k*2)) for i in range(21)],'f0a8b8',6,.8) for k in range(3)];[path([(420+90*k+7*sin(i+k),y-70+14*i) for i in range(11)],'f0a8b8',6,.8) for k in range(7)]
        u=(g.T*.3*v)%1;jo('钠',mix(410,970,u),y+(25 if f else 0),30 if not f else 20,al*min(1,9*u,9*(1-u)));txt(690,y+118,t,50,gold if not f else 'f0a8b8',b=1,a=al)
    tag(1310,290,'糖水：拖得住',gold,410,cue(6),58);tag(1310,440,'网子：拖不住','f0a8b8',410,cue(9),58)


def s20():
    p=ease(cue(5,1.));a=max(.3,cue(3));dip(mix(170,340,p),220,'%d'%(round(mix(2000,4000,p)/100)*100) if cue(4)>.3 else '',1,a=a);txt(380,636,'%.0f 厘米'%(1+round(p)),50,gold,b=1,a=a);txt(860,400,'欧',54,'ffffff',b=1,a=cue(4));tag(1310,290,'近：2000',mint,370,cue(4),66);tag(1310,440,'远：4000',coral,370,cue(6),66);qmark(1310,620,140,cue(8,.3,.3))


def poster():
    g.T=1.;jar(300,170,.35,HON);jo('钠',700,400,80);qmark(1250,430,240,1)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
