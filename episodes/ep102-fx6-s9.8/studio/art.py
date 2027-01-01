"""第 102 集（§9.8 内电位、外电位和电化学势）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


def s01():
    z=cue(6)>.35;cup('锌' if z else '铜','0' if z else '约 1',cue(6) if z else max(.0,cue(3)),cue(7) if z else cue(5));dash(265,470,330,470,gold,6,cue(2));txt(424,470,'差几伏',50,gold,b=1,a=cue(2))
    tag(1310,290,'铜针：约 1 伏',CUQ,410,cue(5),56);tag(1310,440,'锌针：0',ZNQ,370,cue(7),66);txt(850,350,'还是这根锌棒',48,b=1,a=cue(6));txt(850,430,'还是这杯水',48,'7cc4ea',b=1,a=cue(6));qmark(1310,620,140,cue(8,.4,.1))


def s02():
    cup('针','？',0,1)
    box(545,222,30,330,'f4f7f9',5);poly([(545,552),(575,552),(560,592)],'f4f7f9');glow(560,570,90,gold,.4+.25*sin(4*g.T));txt(850,300,'最好的针',56,'ffffff',b=1,a=cue(1));arr(780,360,610,500,gold,10,cue(1));dash(265,470,330,470,gold,6,cue(2));txt(424,470,'差几伏',50,gold,b=1,a=cue(2))
    for i,t in enumerate(('量得出来','量不准','压根量不出')):tag(1310,230+140*i,t,'ffffff',390,cue(3+i),60)
    qmark(1310,645,110,cue(6,.4))


def s03():
    def right():
        q='8a4a28';box(1180,250,230,380,'d9c9a4',6);box(1180,250,230,380,q,6,9);[line(1190+44*k,250,1180,262+44*k,q,4,.5) for k in range(1,5)]
        u=(g.T*.22)%1;a=min(1,8*u,8*(1-u));x=mix(930,1320,u);dash(930,440,1390,440,q,5,.7);dot(x,440,32,'c2452a',a=a);line(x-16,440,x+16,440,'fff8ea',8,a);line(x,424,x,456,'fff8ea',8,a);txt(1290,680,'里头的电位',50,q,b=1,a=cue(3))
    signpost('§9.8','内电位、外电位和电化学势','第六版下册　第 107–112 页','',right)


def s04():
    cup('铜','？',1,1);a=cue(5)
    for x0,x1,t,q,v in((262,350,'差一','ffb39a',max(.35,cue(2))),(532,440,'差二',mint,a)):
        arr(x1,470,x0,470,q,10,v);txt((x0+x1)/2+(14 if x0<400 else -40),425,t,48,q,b=1,a=v)
    dashed_box(523,212,74,396,gold,6,cue(4),20)
    for k in range(6):t=g.T*1.4+k*1.05;dot(560+36*cos(t),590-30-60*k,7,mint,a=cue(3)*.7)
    txt(850,290,'表上读到的',50,b=1,a=cue(6));txt(850,390,'差一 − 差二',56,gold,b=1,a=cue(7));tag(1310,290,'量不出来',coral,370,cue(2),68);tag(1310,440,'针也是棒',gold,370,cue(4),66);tag(1310,600,'两个差搅一起','ffffff',410,cue(7),56)


def s05():
    y=470;box(110,y,680,34,'b98a4a',5);box(110,y,680,34,'5c3a18',5,5)
    for x in(170,720):box(x-16,y+34,32,246,'7a5a34',0)
    for k in range(6):box(110,y+110+30*k,680,31,'071a26',0,a=.16*(k+1))
    person(300,y-2,'e7c06a',1,.04*sin(3*g.T),1.25);person(600,y-2,'7cc4ea',1,.04*sin(3*g.T+1),.95);d=cue(4)
    h1,h2=y-2-PH(1.25),y-2-PH(.95);dash(230,h1,930,h1,gold,6,d);dash(530,h2,930,h2,gold,6,d);arr(890,(h1+h2)/2,890,h1+4,gold,9,d);arr(890,(h1+h2)/2,890,h2-4,gold,9,d)
    txt(450,620,'离地多高？',54,g.sub,b=1,a=cue(3));arr(880,y+40,880,690,g.sub,9,.7*cue(2));tag(1310,290,'台子：不知道','ffffff',410,cue(3),58);tag(1310,440,'谁高：看得见',gold,410,cue(5),58)


def walk(x,a=1,wall=620):
    """A metal slab at the right; the test charge at x; potential bar segments drawn by callers."""
    box(wall,190,390,300,ZNQ,4,a=a);box(wall,190,390,300,'39456a',4,6,a=.8*a)
    for k in range(4):
        for j in range(3):b=wob(4*j+k,3);dot(wall+70+84*k+b[0],245+95*j+b[1],23,'b9c6e0',a=.75*a)


def s06():
    p=during(3,5)*.96+.02;x=mix(110,830,ease(p));walk(x);dash(80,340,830,340,gold,5,.5);arr(x-95,340,x-38,340,coral,14);plus(x,340,30);txt(90,250,'老远',46,g.sub,-1,b=1);txt(815,535,'金属里',48,'c9d4ec',b=1);box(110,590,760,56,'0c2533',12);box(115,595,max(6,750*ease(p)),46,coral,9);txt(490,690,'花的力气',50,coral,b=1,a=cue(4));tag(1310,290,'一份正电',gold,370,cue(2),66);tag(1310,440,'往里搬','ffffff',350,cue(3),68);tag(1310,600,'= 里头电位',coral,390,cue(5),60)


def seg(p1,p2):
    for x,w,p,q,t in((110,470,p1,mint,'外电位'),(584,290,p2,'ff9a5a','表面电势')):
        box(x,585,w,60,'0c2533',8);box(x,585,max(.1,w*p),60,q,8,a=1 if p>.01 else 0);txt(x+w/2,690,t,48,q,b=1,a=clamp(3*p-1.5))


def s07():
    p=ease(during(2,4));x=mix(110,560,p);walk(x);dash(565,170,565,520,mint,7,cue(3));dash(80,340,620,340,gold,5,.5);arr(x-95,340,x-38,340,mint,14);plus(x,340,28);seg(p,0);txt(470,150,'0.001 毫米',46,mint,b=1,a=cue(3));tag(1310,290,'走到门口',gold,370,cue(2),66);tag(1310,440,'外电位',mint,350,cue(4),70);tag(1310,600,'量得到',mint,350,cue(5),70)


def s08():
    p=ease(during(1,2));x=mix(560,735,p);walk(x);dash(565,170,565,520,mint,5,.6);glow(620,340,110,'ff9a5a',(1-abs(2*p-1))*.9);box(606,190,22,300,'ff9a5a',0,a=.35+.5*cue(2));arr(x-95,340,x-38,340,'ff9a5a',14,1);plus(x,340,28);seg(1,p);c=cue(5);path([(110,566),(110,548),(874,548),(874,566)],gold,7,c);tag(1310,290,'穿过表面','ff9a5a',370,cue(2),66);tag(1310,440,'表面电势','ff9a5a',370,cue(4),66);tag(1310,600,'合起来：内电位',gold,420,cue(6),54)


def sheets(xo,xi,n=6,a=1,y0=185,y1=600,r=20):
    for k in range(n):
        y=mix(y0,y1,(k+.5)/n);minus(xo+4*sin(2*g.T+k),y,r,a);plus(xi,y,r,'ffb39a',a)


def s09():
    box(520,160,490,490,ZNQ,0);line(520,160,520,650,'39456a',8)
    for k in range(4):
        for j in range(4):b=wob(4*j+k,3);dot(610+110*k+b[0],220+122*j+b[1],34,'b9c6e0',a=.75)
    c=cue(2,1.2)
    for k in range(7):
        y=200+66*k;out=ease(clamp(c*1.4-.05*k));x=mix(600,452,out)+10*sin(3*g.T+k*1.3)*(.4+out);minus(x,y,23);plus(562,y,21,'ffb39a',cue(3)*clamp(2*out-1))
    txt(240,330,'外面',56,b=1);txt(790,700,'金属里头',50,'c9d4ec',b=1);arr(420,150,300,150,'5fb8ec',12,cue(2));txt(450,700,'一层负',50,'5fb8ec',b=1,a=cue(4));tag(1310,290,'外：一层负','5fb8ec',390,cue(4),60);tag(1310,440,'里：一层正','ffb39a',390,cue(5),60);tag(1310,600,'紧紧贴着','ffffff',370,cue(6),66)


def s10():
    xo,xi=480,580;sheets(xo,xi,4,1,150,390,19);p=during(3,6);h=150;Y=640;f=lambda x:Y-h*clamp((x-xo)/(xi-xo));m=mix(100,980,ease(p));P=[(100+ (m-100)*k/80,f(100+(m-100)*k/80)) for k in range(81)];box(xi+30,140,400,250,ZNQ,0,a=.35);path(P,gold,12);plus(m,f(m)-34,22);line(90,665,1000,665,'40606e',6);txt(220,590,'外面',48,b=1,a=.8);txt(820,565,'里头',48,b=1,a=cue(5));arr(870,640,870,500,coral,10,cue(6));txt(960,600,'跳',56,coral,b=1,a=cue(6));txt(530,425,'加起来 0',46,g.sub,b=1,a=cue(4));tag(1310,290,'薄薄一层','ffffff',370,cue(2),66);tag(1310,440,'合起来 0',g.sub,370,cue(4),64);tag(1310,600,'跳零点几伏',gold,400,cue(6),60)


def s11():
    d=ease(cue(1,1.2));q=ease(cue(3,1.2));xo=330;xi=xo+90+90*d;n=4 if q<.5 else 8;sheets(xo,xi,n,1,140,420,19 if n==4 else 15);dash(xo,120,xi,120,gold,6);Y=670;u=62;h=u*(1+d+2*q)
    path([(90,Y),(xo,Y),(xi,Y-h),(640,Y-h)],gold,12)
    for k,(t,hh,i) in enumerate((('原来',u,1),('远一倍',2*u,2),('再密一倍',4*u,4))):
        x=710+100*k;a=1 if k==0 else cue(i);box(x,Y-hh,80,hh,(ice,mint,coral)[k],6,a=a);txt(x+40,Y-hh-34,('1','2','4')[k],54,(ice,mint,coral)[k],b=1,a=a)
    tag(1310,290,'远一倍：×2',mint,400,cue(2),60);tag(1310,440,'密一倍：×2',coral,400,cue(4),60)


def s12():
    p=ease(cue(4,1.));x=mix(430,700,p);box(560,160,450,330,ZNQ,0,a=.9);line(560,160,560,490,'39456a',8);minus(535,215,18);minus(535,325,18);minus(535,435,18);[plus(590,y,17,'ffb39a') for y in(215,325,435)]
    A=[(790,215),(890,330),(790,440)];c=cue(5)
    for k,(X,Y_) in enumerate(A):
        b=wob(k,4);dot(X+b[0],Y_+b[1],38,'b9c6e0');t=atan2(330-Y_,x-X);L=hypot(330-Y_,x-X);e=mix(.0,L-34,c);line(X+30*cos(t),Y_+30*sin(t),X+max(30,e)*cos(t),Y_+max(30,e)*sin(t),mint,13,c)
    plus(x,330,30);txt(220,250,'量这一跳？',52,b=1,a=cue(1));line(120,290,320,210,coral,11,cue(3));box(110,575,800,76,'0c2533',12);s=cue(6);f=.5+.22*sin(2.2*g.T)
    for k in range(40):z=k/40;w=clamp(.5+(z-f)*3.2);box(115+19.7*k,580,20.4,66,blend('ff9a5a','4adbc8',w),0,a=s)
    txt(210,700,'电的',50,'ff9a5a',b=1,a=s);txt(800,700,'拉的',50,mint,b=1,a=cue(7));txt(510,612,'？',60,'0c2533',b=1,a=cue(8));tag(1310,290,'量不了',coral,360,cue(3),70);tag(1310,440,'原子也拉它',mint,400,cue(5),60);tag(1310,600,'分不开',gold,360,cue(8),70)


def s13():
    j=ease(cue(2,1.1));xa,xb=mix(150,330,j),mix(700,510,j);y=mix(260,330,j)
    for x,t,q,i in((xa,'电的','ff9a5a',3),(xb,'化学的',mint,4)):
        box(x,y+10*sin(2*g.T+i)*(1-j),180,150,q,12);txt(x+90,y+75+10*sin(2*g.T+i)*(1-j),t,54,'0c2533',b=1)
    txt(515,335,'+',80,b=1,a=1-j);box(300,300,420,210,gold,22,8,a=j);glow(510,405,200,gold,.2*j*(1+sin(3*g.T)));txt(510,590,'电化学势',80,gold,b=1,a=cue(5,.7));tag(1310,290,'合成一笔',gold,370,cue(2),66);tag(1310,440,'电 + 化学','ffffff',380,cue(4),64)


def s14():
    p=ease(during(3,5));hl,hr=mix(380,265,p),mix(150,265,p)
    for x,h,t in((120,hl,'这边'),(620,hr,'那边')):
        box(x,200,330,440,'0c2533',6);box(x,640-h,330,h,'c9953a',0,a=.8);box(x,200,330,440,GLASS,6,8);txt(x+165,695,t,50,b=1)
        for k in range(int(h/40)):b=wob(k+int(x),7);plus(x+60+70*(k%4)+b[0],612-58*(k//4)+b[1],17,'ffe2a0',.9)
    box(446,520,178,60,'0c2533',0);line(446,520,624,520,GLASS,7);line(446,580,624,580,GLASS,7)
    for k in range(4):u=(g.T*.45+k/4)%1;plus(mix(440,630,u),550,17,'ffe2a0',cue(4)*(1-p*.97)*min(1,7*u,7*(1-u)))
    arr(470,480,600,480,gold,12,cue(4)*(1-.9*p));dash(120,640-265,950,640-265,mint,7,cue(5));tag(1310,290,'看这一笔',gold,370,cue(2),66);tag(1310,440,'往低处去','ffffff',370,cue(4),66);tag(1310,600,'平了就停',mint,370,cue(6),66)


def rod(ne,out,back=0.,a=1):
    """Zinc rod, ne electrons left behind, out ions leaving 0..1, back 0..1 pulled home."""
    box(330,170,680,480,'2b6f8c',0,a=.6);box(90,140,240,520,ZNQ,4);line(330,140,330,660,'39456a',8)
    for k in range(8):dot(135+60*(k%3),215+130*(k//3)+(30 if k%3==1 else 0),24,'b9c6e0',a=.7)
    for k in range(ne):el(300-44*(k//7),180+68*(k%7),16)
    for k in range(6):
        u=(g.T*.2+k*.38)%1;y=205+78*k;R=520-60*(k%3);w=min(1,8*u,8*(1-u))
        if back>.5:x=370+(300-70*(k%3))*sin(pi*u)
        else:x=mix(345,370+R,u)
        ion('锌',x,y,30,1,out*w)


def s15():
    o=cue(3);n=int(1+12*during(3,6)) if cue(3)>.05 else 0;rod(n,max(.0,o));txt(210,700,'锌棒',50,'c9d4ec',b=1);txt(670,700,'水',50,'7cc4ea',b=1);arr(380,150,620,150,coral,12,cue(3));tag(1310,290,'往水里跑',coral,370,cue(3),66);tag(1310,440,'电子留下',gold,370,cue(5),66);tag(1310,600,'棒越来越负','5fb8ec',400,cue(6),60)


def s16():
    rod(14,1,1 if cue(2)>.3 else 0);arr(620,150,380,150,gold,12,cue(2));p=cue(4,1.)
    for x,h,t,q in((780,mix(300,225,p),'棒','c9d4ec'),(900,mix(150,225,p),'水','7cc4ea')):box(x-10,270,110,360,'0c2533',6,a=.85);box(x,620-h,90,h,gold,5);txt(x+45,245,t,46,q,b=1)
    dash(770,620-225,1000,620-225,mint,7,p);txt(560,700,'差几伏，停住',52,mint,b=1,a=cue(6));tag(1310,290,'拽着不放',gold,370,cue(2),66);tag(1310,440,'没跑几个','ffffff',370,cue(3),66);tag(1310,600,'拉平，停',mint,360,cue(4),68)


def s17():
    tank(90,330,590,330,'2b6f8c');path([(210,260),(210,165),(560,165),(560,260)],CUQ,11);box(172,250,76,340,ZNQ,6);box(522,250,76,340,CUQ,6);txt(128,290,'锌',50,ZNQ,b=1);txt(644,290,'铜',50,CUQ,b=1);dash(385,350,385,655,'bfe6f5',6,.7);box(290,120,190,92,'f4efe0',12);box(290,120,190,92,gold,12,7);txt(385,167,'1.1 伏',50,'3a2a24',b=1,a=cue(7));glow(210,200,40,CUQ,cue(3));glow(560,200,40,CUQ,cue(3))
    for k in range(5):u=(g.T*.35+k/5)%1;el(210,mix(570,230,u),13,min(1,8*u,8*(1-u))*.9);el(560,mix(230,570,u),13,min(1,8*u,8*(1-u))*.9)
    c=cue(4);z=ease(cue(5,1.))
    for k,x in enumerate((740,880)):
        X=x+(70 if k==0 else -70)*z;a=c*clamp(1-2*z);path([(X,560),(X+45,560),(X+45,450),(X+100,450)],'ff9a5a',11,a)
    txt(870,400,'一样的一跳',46,'ff9a5a',b=1,a=c*clamp(1-2*z));txt(870,505,'减没了',56,mint,b=1,a=clamp(2*z-1));tag(1310,290,'两头都是铜',CUQ,400,cue(3),60);tag(1310,440,'一跳一减',mint,370,cue(5),66);tag(1310,600,'剩电池电压',gold,400,cue(7),60)


def s18():
    x=430;Y=lambda v:420-300*v;box(x-14,160,28,500,'173f50',12);box(x-14,160,28,500,GLASS,12,7);dash(90,Y(0),900,Y(0),'ffffff',6,cue(2))
    for v in(-.6,-.4,-.2,0,.2,.4,.6,.8):line(x-14,Y(v),x+6,Y(v),GLASS,5)
    for v,t,q,i,s,k in((0,'氢','f1f5f7',3,-1,'0'),(.34,'铜',CUQ,4,1,'+0.34'),(-.76,'锌',ZNQ,5,1,'−0.76')):
        a=cue(i,.8);yy=Y(0)+(Y(v)-Y(0))*a;X=x+s*120;line(x+s*16,yy,X-s*40,yy,q,7,a);dot(X,yy,42,q,a=a);txt(X,yy,t,48,'1c2a3a',b=1,a=a);txt(X+s*62,yy-(44 if not v else 0),k,54,q,s*-1,b=1,a=a)
        if v:arr(x+s*400,Y(0),x+s*400,yy,q,9,a)
    tag(1310,290,'认一个零','ffffff',370,cue(2),66);tag(1310,440,'都跟氢比',gold,370,cue(3),66);tag(1310,600,'表就来了',mint,370,cue(5),66)


def s19():
    z=cue(4)>.35;cup('锌' if z else '铜','0' if z else '约 1',cue(4) if z else 1,1);qmark(330,480,110,max(.0,cue(6)));txt(850,300,'锌和铜差多少',48,CUQ,b=1,a=cue(3));txt(850,400,'自己和自己比',48,ZNQ,b=1,a=cue(5));txt(385,715,'跟水差几伏：没量到',50,coral,b=1,a=cue(7));tag(1310,290,'铜针：锌和铜',CUQ,410,cue(3),58);tag(1310,440,'锌针：锌和锌',ZNQ,410,cue(5),58);tag(1310,600,'和水：不知道',coral,410,cue(7),58)


def s20():
    two=cue(8)>.35;b=cue(9,.7)*two;rig(2 if two else (1 if cue(6)>.3 else 0),.9*b if two else .2*cue(6)*(1-cue(7,.5)),.25*cue(6),b);txt(850,420,'两节' if two else '一节',66,gold if two else 'ffffff',b=1,a=cue(8) if two else cue(6));txt(850,520,'直冒泡' if two else '没动静',52,mint if two else g.sub,b=1,a=cue(9) if two else cue(7));tag(1310,280,'倒过来推',gold,370,cue(2),66);tag(1310,430,'推水试试','7cc4ea',370,cue(3),66);qmark(1310,620,140,cue(9,.4,.3))


def poster():
    g.T=1.;cup('铜','？');qmark(1150,420,260,1)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
