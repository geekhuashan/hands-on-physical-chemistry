"""第 105 集（§10.3 电解时电极上的竞争反应）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


def s01():
    tank(90,150,860,520);v=during(2,3) if cue(2)>.01 else 0;screw(520,420,1.15,.12+.55*v);crowd(3,12,150,250,300,360,('锌','氢'),440,420,.15,max(.2,cue(4)));crowd(9,12,640,250,270,360,('氢','锌'),600,420,.15,max(.2,cue(4)))
    tag(1310,280,'氢排在前',KQ['氢'][0],370,cue(7),64);tag(1310,430,'镀上的是锌',KQ['锌'][0],390,cue(3),60);qmark(1310,620,140,cue(8,.3,.5))


def s02():
    tank(110,190,820,480);box(490,140,60,420,'aab4bb',6);box(490,140,60,420,'7cc4ea',6,6);P=spots(12,18,160,290,720,340,82);P=[p for p in P if not 440<p[0]<600][:15]
    for k,(x,y) in enumerate(P):t='银铜锌'[k%3];b=wob(k,10);ion(t,x+b[0],y+b[1],32,1,max(.2,cue(3+k%3)))
    bolt(620,165,.7,gold,cue(7)*(.7+.3*sin(8*g.T)))
    for i,t in enumerate('银铜锌'):tag(1310,230+140*i,t,KQ[t][0],260,cue(9,.5,.2+.25*i),72)
    qmark(1310,645,110,cue(10,.4))


def s03():
    def right():
        box(880,250,150,330,'e9d8b4',12);box(880,250,150,330,'8a4a28',12,8);box(905,330,100,110,'fff8e6',6);box(905,330,100,110,'8a4a28',6,6);u=(g.T*.35)%1
        dot(955,385,20,'e0a030');line(945,385,965,385,'8a4a28',5)
        for k in range(4):x=1100+110*(k+1-u)-20;ball(x,440+8*sin(6*g.T+k),40,('d07c3c','9db4d6','ffffff','e0c060')[(k+int(g.T*.35))%4],'5a3a20',min(1,6*(1-(k-u)/3.2)) if k==3 else 1)
        line(1050,500,1500,500,'b79b78',7);txt(1190,650,'谁先拿到电子',52,'8a4a28',b=1,a=cue(4))
    signpost('§10.3','电极上的竞争反应','第六版下册　第 139–144 页','',right)


def s04():
    box(80,180,230,480,'123a4d',16);box(80,180,230,480,'7cc4ea',16,8);box(150,300,160,220,'0c2533',8);box(150,300,160,220,gold,8,6);txt(195,235,'阴极',52,'7cc4ea',b=1,a=max(.4,cue(3)));[el(185+45*(k%3),345+50*(k//3),15,max(.3,cue(4))) for k in range(9)]
    c=ease(cue(8,1.1));S={'铜':(430,mix(430,590,c)),'锌':(590,mix(590,750,c)),'银':(750,mix(750,420,c))}
    for k,(t,(_,x)) in enumerate(S.items()):y=430+10*sin(5*g.T+k)-(140*sin(pi*c) if t=='银' else 0);ion(t,x,y,56,1-(cue(9) if t=='银' else 0))
    d=ease(cue(9,.8));el(mix(290,420,d),mix(420,372,d),18,cue(8));line(340,510,1010,510,GLASS,6)
    for t,x,h in(('银',mix(750,420,c),3),('铜',mix(430,590,c),2),('锌',mix(590,750,c),1)):[bolt(x-30+30*j,585,.5,gold,cue(7)) for j in range(h)]
    txt(590,670,'要得多狠',48,gold,b=1,a=cue(7));tag(1310,290,'银先长',KQ['银'][0],340,cue(2),70);tag(1310,440,'不看先来','ffffff',360,cue(6),62);tag(1310,600,'看要得狠',gold,370,cue(7),64)


def s05():
    Y=scale(x=420,hi=.9,lo=-.9,top=155,bot=680);
    for k,i,t in(('银',2,'0.80'),('铜',3,'0.34'),('氢',4,'−0.41'),('锌',6,'−0.76')):tagm(k,420,Y(SC[k])+3*sin(2*g.T+i),t,cue(i))
    arr(200,600,200,220,gold,12,cue(8));txt(200,670,'越高越先',50,gold,b=1,a=cue(9));txt(880,Y(-.41)+2,'清水里',44,g.sub,b=1,a=cue(4));tag(1310,300,'分越高','ffffff',340,cue(8),68);tag(1310,460,'越先拿',gold,340,cue(9),72)


def s06():
    Y=scale(x=420,hi=.1,lo=-1.,zero=False);a=cue(2)
    for k,t in(('氢','−0.41'),('锌','−0.76')):tagm(k,420,Y(SC[k])+4*sin(3*g.T+ord(k)),t,1)
    glow(540,Y(-.41),90,'ffffff',.4*a*(.6+.4*sin(4*g.T)));txt(200,Y(-.41),'该它先',54,b=1,a=cue(4));txt(200,Y(-.76),'得等着',54,KQ['锌'][0],b=1,a=cue(5))
    for k in range(6):u=(g.T*.35+k/6)%1;bub(880+22*sin(4*u*pi+k),mix(640,200,u),12+12*u,cue(4)*min(1,6*u,6*(1-u)))
    line(790,210,980,620,coral,14,cue(7));line(980,210,790,620,coral,14,cue(7));tag(1310,290,'氢在前','ffffff',340,cue(2),68);tag(1310,440,'可不是这样',coral,390,cue(7),60);qmark(1310,620,130,cue(7,.5,.5))


def s07():
    Y=590;box(70,Y,940,90,'8fa3b8',4);txt(930,Y+48,'锌面',48,'1c2a3a',b=1)
    a=cue(3);ba=cue(4);p=ease(cue(5,1.));m=ease(cue(6,1.2));o=cue(7,1.4)
    for k in range(6):
        g_=k//2;s=1 if k%2 else -1;cx=(200,430,660)[g_];x=cx+s*mix(72,20,p);y=Y-30-4*abs(sin(3*g.T+k))*(1-p);f=1
        if m>.02:tx,ty=430+(-70,0,70)[g_]*.55,Y-95+(-20,25,-20)[g_];x=mix(x,tx+s*20,m);y=mix(y,ty,m)
        y-=170*o**1.2;dy=(1-a)*170;ball(x,y-dy,26,HYD,HYDD);txt(x+26,y-dy-26,'+',40,coral,b=1,a=(1-a));el(x,mix(Y+45,y,ease(a)),11,cue(3,.3)*(1-.9*p))
    if m>.3:bub(430,Y-90-170*o**1.2,110,(m-.3)*1.4)
    for i,(t,c) in enumerate((('拿电子',3),('找个伴',5),('挤成泡',6),('离开',7))):x=130+235*i;txt(x,175,t,48,gold,b=1,a=max(.25,cue(c)));(arr(x+80,175,x+145,175,gold,8,cue(c)) if i<3 else None)
    tag(1310,290,'起步难',coral,350,cue(2),74);tag(1310,450,'一路多花电压',gold,410,cue(9),56)


def s08():
    X=300;
    for k,(t,v,i,q) in enumerate((('镉',1.,6,'b9a7d8'),('锌',.7,8,KQ['锌'][0]),('铂',.04,8,'d5d8da'))):
        y=230+150*k;a=max(.35,cue(4 if k==0 else 7)) if k<2 else cue(8);ball(170,y,56,q,'2a343a',a);txt(170,y,t,56,'1c2428',b=1,a=a);w=640*v*cue(i,1.3);line(X-30,y+62,X+640,y+62,GLASS,4,.3)
        if w>6:box(X-20,y-36,w,72,coral if k<2 else mint,10,a=a)
        txt(X+w+(5 if k<2 else 12),y,('1 伏','0.7 伏','几乎没有')[k],56,gold if k<2 else mint,-1,b=1,a=cue(i,.6,.5))
    for k in range(3):u=(g.T*.5+k/3)%1;y=230+150*k;ball(mix(X,X+600*(1,.7,.1)[k],u),y-50,13,HYD,HYDD,min(1,6*u,6*(1-u))*max(.3,cue(6)))
    txt(540,685,'氢要多花的电压',50,g.sub,b=1,a=cue(1));tag(1310,290,'超电势',gold,360,cue(2),78);tag(1310,450,'看在谁上头','ffffff',390,cue(7),60)


def s09():
    Y=scale(x=420,hi=.1,lo=-1.35,zero=False);c=ease(during(2,3)) if cue(2)>.01 else 0;v=mix(-.41,-1.11,c);a=cue(1);dash(440,Y(-.41),765,Y(-.41),'ffffff',5,.6)
    if c>.02:box(765,Y(-.41),26,Y(v)-Y(-.41),coral,6,a=.85);txt(885,(Y(-.41)+Y(v))/2-30,'−0.7',60,coral,b=1,a=c)
    tagm('锌',420,Y(-.76),'−0.76',1,-1);tagm('氢',420,Y(v),f'{v:.2f}'.replace('-','−'),1);glow(302,Y(-.76),90,gold,cue(6)*(.5+.3*sin(5*g.T)));txt(150,Y(-.76)-90,'排前头了',50,gold,b=1,a=cue(6));tag(1310,290,'氢掉下去',coral,370,cue(2),64);tag(1310,440,'锌到前头',KQ['锌'][0],370,cue(6),64)


def s10():
    for x,t,q,i in((80,'锌面','8fa3b8',2),(560,'铂面','d5d8da',3)):
        a=max(.35,cue(i));tank(x,200,430,460,'2b6f8c',a);X=x+185;box(X,160,60,420,q,4,a=a)
        if i==2:
            v=cue(2,2.5)
            for k in range(34):R_=Random(k);s=-1 if k%2 else 1;dot(X+30+s*(36+14*R_.random()),300+265*R_.random(),(12+8*R_.random())*clamp(34*v-k),'9db4d6');
            for k in range(6):u=(g.T*.22+k/6)%1;s=1 if k%2 else -1;ion('锌',X+30+s*mix(165,58,ease(u)),330+40*k,24,1-clamp(5*u-4),a*min(1,8*u,8*(1-u)))
        else:
            for k in range(20):R_=Random(k+7);u=(g.T*(.3+.3*R_.random())+R_.random())%1;s=-1 if k%2 else 1;bub(X+30+s*(48+70*R_.random()*u+10),mix(570,280,u),8+12*u,cue(4)*min(1,8*u,8*(1-u)))
        txt(x+215,710,t,52,b=1,a=a)
    tag(1310,290,'锌上：长锌',KQ['锌'][0],390,cue(2),60);tag(1310,450,'铂上：冒泡','bfe6f5',390,cue(6),60)


def s11():
    v=.1+.85*during(1,3);cellw(130,240,820,420,1,q='6a7a5a',plates=False);box(300,180,90,410,'6f7a82',6);box(720,180,90,410,'6b4630',6)
    for k in range(60):R_=Random(k);s=k%3;X=300+(90*R_.random() if s==0 else (-6 if s==1 else 96));dot(X,300+282*R_.random(),(9+9*R_.random())*clamp(60*v-k),'aeb9c2')
    a=cue(3)*(1-.55*cue(5,1.,.6))
    for k in range(9):u=(g.T*.35+k/9)%1;bub(440+40*(k%3)+10*sin(5*u+k),mix(580,310,u),9+10*u,a*.55*min(1,8*u,8*(1-u)))
    txt(345,140,'铅',50,b=1);txt(765,140,'二氧化铅',50,b=1);txt(345,705,'铅长回来',52,'cfd8df',b=1,a=cue(2));txt(660,705,'要是光冒泡',50,coral,b=1,a=cue(5));line(430,330,570,560,coral,13,cue(5,.5,.8));line(570,330,430,560,coral,13,cue(5,.5,.8));tag(1310,290,'充电也靠它',gold,390,cue(2),60);tag(1310,450,'氢起步难','ffffff',370,cue(3),64)


def s12():
    Y=scale(x=240,hi=.6,lo=-1.,top=180,bot=650,zero=False);c=cue(4,1.);yy=mix(Y(.55),Y(-.2),ease(c));tagm('铜',240,Y(.34),'0.34',max(.4,cue(1)));tagm('锌',240,Y(-.76),'−0.76',max(.4,cue(1)));line(90,yy,500,yy,gold,10,cue(3));txt(125,yy-38,'电压停这',40,gold,b=1,a=cue(4))
    tank(595,200,425,460);box(777,150,60,420,'aab4bb',6);v=cue(6,2.)
    for k in range(30):R_=Random(k);s=-1 if k%2 else 1;dot(807+s*(34+12*R_.random()),290+270*R_.random(),(11+7*R_.random())*clamp(30*v-k),'d07c3c')
    for k in range(5):u=(g.T*.2+k/5)%1;s=1 if k%2 else -1;ion('铜',807+s*mix(125,60,ease(u)),320+50*k,25,1-clamp(5*u-4),min(1,8*u,8*(1-u)))
    for k,(x,y) in enumerate(((645,370),(650,470),(655,580),(968,320),(970,420),(965,550))):b=wob(k,9);ion('锌',x+b[0],y+b[1],27,1)
    tag(1310,290,'铜出来',KQ['铜'][0],340,cue(6),70);tag(1310,440,'锌不动',KQ['锌'][0],340,cue(7),70)


def s13():
    v=clamp(during(4,7)) if cue(4)>.01 else 0;dec=7*ease(v);Y=scale(x=250,hi=.5,lo=-.05,zero=False);s=.34-.0296*dec;dash(270,Y(.34),420,Y(.34),'d07c3c',5,.6);tagm('铜',250,Y(s),f'{s:.2f}',1);box(600,190,420,420,'123a4d',16);box(600,190,420,420,GLASS,16,7)
    O=spots(21,40,630,220,360,360,52);n=40*E(-.62*dec)+.999
    for k,(x,y) in enumerate(O):b=wob(k,7);z=clamp(n-k);ball(x+b[0],y+b[1],19,'d07c3c','5a2c10',z)
    txt(810,665,f'少了 {int(dec+.001)} 个零' if dec>=1 else '原来这么多',54,'e0a060',b=1);tag(1310,290,'每少 10 倍','ffffff',380,cue(4),62);tag(1310,430,'−0.03 伏',gold,370,cue(5),68);tag(1310,590,'7 回，−0.2 伏',coral,410,cue(7),56)


def s14():
    Y=scale(x=330,hi=.55,lo=-.95,top=170,bot=670,zero=False);a=max(.4,cue(5));tagm('铜',330,Y(.34),'0.34',a);tagm('锌',330,Y(-.76),'−0.76',a);c=cue(6,1.);y1,y2=Y(.34),Y(-.76);line(85,y1,85,mix(y1,y2,c),gold,10,c);line(60,y1,110,y1,gold,8,c);line(60,y2,110,y2,gold,8,cue(6,.3,.8));txt(200,(y1+y2)/2-10,'1.1 伏',54,gold,b=1,a=cue(6))
    h=Y(0)-Y(.2);b=cue(3);yb=mix(y1+h/2+6,y2-h/2-6,.5+.5*sin(1.1*g.T));box(760,yb-h/2,120,h,mint,8,a=b);txt(820,yb,'0.2',50,'0c2533',b=1,a=b);line(700,y1,960,y1,'d07c3c',8,a);line(700,y2,960,y2,KQ['锌'][0],8,a);tag(1310,290,'差 0.2 伏',mint,370,cue(3),66);tag(1310,440,'分得干净','ffffff',360,cue(4),64);tag(1310,600,'铜锌很宽绰',gold,390,cue(7),60)


def s15():
    c=ease(cue(7,1.3));w=cue(6,1.);Y=scale(x=240,hi=.6,lo=-1.,top=170,bot=650,zero=False);v=mix(.34,-.70,c);tagm('锌',240,Y(-.76)+16*c,'',1,-1);tagm('铜',240,Y(v),'',1);
    if w>.02:
        for k in range(6):t=pi*k/3+.5*g.T;ball(358+62*cos(t),Y(v)+62*sin(t),13,mint,'0c3a34',w)
    box(700,190,90,420,'aab4bb',6);m=cue(9,2.2)
    for k in range(56):R_=Random(k);s=-1 if k%2 else 1;dot(745+s*(48+18*R_.random()),210+380*R_.random(),(12+7*R_.random())*clamp(56*m-k),'d07c3c' if k%4<2 else '9db4d6')
    for k in range(6):
        u=(g.T*.2+k/6)%1;s=1 if k%2 else -1;X=745+s*mix(230,80,ease(u));yy=260+60*k;f=min(1,8*u,8*(1-u))*max(.35,m);ion(('铜' if k%4<2 else '锌'),X,yy,25,1-clamp(5*u-4),f)
        if k%4<2:[ball(X+38*cos(pi*j/2+g.T),yy+38*sin(pi*j/2+g.T),8,mint,'0c3a34',f*w*(1-clamp(5*u-4))) for j in range(4)]
    txt(745,665,'黄铜',60,'e6c04a',b=1,a=max(.3*cue(3),cue(9)));tag(1310,290,'把铜裹住',mint,370,cue(6),64);tag(1310,440,'两个拉平',gold,370,cue(8),64);tag(1310,600,'一块儿长','e6c04a',370,cue(9),64)


def s16():
    Y=600;box(70,Y,940,80,'77848d',4);h=20+110*clamp(during(3,5)) if cue(3)>.01 else 20;B=[(220,58),(430,46),(640,62),(850,50)];a=cue(3);N=94;P=[]
    for k in range(N+1):
        x=70+10*k;d=min(((abs(x-b)/(r*.95)) for b,r in B));z=1 if a<.02 else clamp((d-.55)*1.6);P.append((x,Y-h*(z if a>.5 else 1)))
    poly(P+[(1010,Y),(70,Y)],'9db4d6');path(P,'dbe8f7',7);o=cue(5,1.)
    for k,(x,r) in enumerate(B):bub(x+4*sin(3*g.T+k),Y-r-4-420*o**1.4*(1 if k%2 else .9),r,a*(1-clamp(1.3*o-.3)))
    for k in range(8):u=(g.T*.3+k/8)%1;x=(110,325,535,745,955,110,535,955)[k];ion('锌',x,mix(200,Y-h-30,ease(u)),24,1-clamp(5*u-4),min(1,8*u,8*(1-u)))
    txt(540,720,'坑坑洼洼',50,coral,b=1,a=cue(6));tag(1310,290,'怕冒泡',coral,340,cue(2),70);tag(1310,440,'泡占着地方','ffffff',390,cue(3),60);tag(1310,600,'留下小坑',coral,370,cue(5),64)


def s17():
    box(80,180,230,300,'123a4d',16);box(80,180,230,300,'7cc4ea',16,8);box(150,250,160,160,'0c2533',8);box(150,250,160,160,gold,8,6);[el(190+45*(k%3),295+62*(k//3),15) for k in range(6)];c=ease(cue(2,1.1));x=mix(980,420,c);y=330-120*sin(pi*c)
    for k in range(3):ion('氢',mix(430,620,c)+130*k,350+8*sin(5*g.T+k),46,1)
    ball(x,y,60,'c79af0','3a1a5a',cue(2));txt(x,y,'替领',44,'1c1030',b=1,a=cue(2));u=(g.T*.7)%1;el(mix(290,x,u),mix(330,y-20,u),16,cue(3)*min(1,6*u,6*(1-u)));line(520,250,520,440,'c79af0',12,cue(4));box(80,590,930,26,'77848d',3);h=70*cue(6,1.6);box(80,590-h,930,h+.1,'9db4d6',4);line(80,590-h,1010,590-h,'e6f1fd',7)
    for k in range(3):v=(g.T*.4+k/3)%1;p=100+900*v;glow(p,590-h,60,'ffffff',.35*cue(7))
    txt(540,670,'又光又匀',54,KQ['锌'][0],b=1,a=cue(7));tag(1310,290,'替氢去领','c79af0',370,cue(3),64);tag(1310,440,'氢领不着','ffffff',370,cue(4),64);tag(1310,600,'不冒泡了',mint,370,cue(5),64)


def s18():
    Y=560;box(70,Y,940,110,'b9c4cc',4);txt(540,Y+58,'铝',56,'26343c',b=1,a=cue(2));h=250*max(.02,cue(3,1.5));o=cue(5);d=cue(6,1.8)
    for k in range(10):x=70+94*k;box(x,Y-h,64,h,'7fa6b8',5);poly([(x+64,Y),(x+94,Y),(x+94,Y-14),(x+64,Y-14)],'7fa6b8')
    for k in range(10):
        x=70+94*k+64
        if k<9 and d>.02:H=(h-14)*clamp(d*1.6-.06*k);box(x,Y-14-H,30,H,'e0508a',0,a=.9)
        if k<9:
            for j in range(2):u=(g.T*.4+j/2+k*.13)%1;dot(x+15,mix(170,Y-h+30,u),9,'e0508a',a=o*min(1,6*u,6*(1-u)))
    glow(540,Y-120,420,'e0508a',.35*cue(7));line(1028,Y-h,1028,Y,gold,7,cue(4));txt(905,165,'十来微米厚',46,gold,b=1,a=cue(4));txt(200,165,'小孔吸颜料',46,'f08ab4',b=1,a=cue(6));tag(1310,290,'长出一层壳','a9cfe0',390,cue(3),60);tag(1310,440,'里头有小孔','ffffff',390,cue(5),60);tag(1310,600,'彩色铝壳','f08ab4',370,cue(7),64)


def s19():
    tank(90,150,860,520);screw(520,420,1.15,.15+.9*cue(5,2.));e=cue(3)
    for k in range(10):
        u=(g.T*.16+k/10)%1;s=1 if k%2 else -1;y=270+34*k;z=k%4<2;lim=75 if z else 175
        ion('锌' if z else '氢',520+s*mix(380,lim,ease(u) if z else ease(clamp(u*1.6))),y,28,1-(clamp(6*u-5) if z else 0),min(1,8*u,9*(1-u)))
    for s in(-1,1):dash(520+s*140,220,520+s*140,640,coral,7,e)
    txt(520,720,'氢得多花一截',50,coral,b=1,a=cue(4));tag(1310,290,'氢起步难',coral,370,cue(3),64);tag(1310,440,'锌钻空子',KQ['锌'][0],370,cue(5),64);tag(1310,600,'先镀上去',gold,370,cue(6),64)


def s20():
    screw(150,400,1.0,1);txt(150,660,'镀了锌',50,KQ['锌'][0],b=1,a=cue(1));glow(150,400,150,'ffffff',.2+.1*sin(3*g.T));v=during(7,8) if cue(7)>.01 else 0;a=max(.35,cue(4));rack(340,210,v,cue(5),a);txt(565,680,'没镀的',50,g.sub,b=1,a=cue(3))
    for k in range(14):R_=Random(k);u=(g.T*(.9+.3*R_.random())+R_.random())%1;x=320+500*R_.random();line(x,120+540*u,x-7,146+540*u,'7cc4ea',5,cue(5,.4)*(1-cue(7))*.8*min(1,6*(1-u)))
    cal(925,300,1+5*v,'天',cue(7),.9);tag(1310,290,'没人碰','ffffff',340,cue(6),66);tag(1310,440,'自己长锈',coral,380,cue(8),66);qmark(1310,620,140,cue(9,.4))


def poster():
    g.T=1.;tank(150,150,900,560);screw(600,440,1.25,.6);[ion(('锌','氢')[k%2],(250,330,260,840,930,870)[k],(300,430,580,290,430,590)[k],46) for k in range(6)];qmark(1330,420,240,1)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
