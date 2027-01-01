"""第 098 集（§9.4 可逆电池的热力学）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


def s01():
    v=cue(3);f1=1-.97*during(4,5) if cue(4)>.02 else 1;f2=1-.3*during(4,5) if cue(4)>.02 else 1
    for x,h,w,t,f,y0 in((150,180,64,'五号',f1,360),(150,240,150,'大号',f2,665)):
        stand(x,y0,h,w,1,fill=max(.02,f));txt(x+(95 if w<100 else 120),y0-h+20,t,50,'ffffff',-1,b=1);plate(x+(165 if w<100 else 190),y0-70,'1.5',v,140,76,54);torch(x+560,y0-90 if w<100 else y0-110,(1 if f>.06 else 0)*max(.0,cue(4)),.78)
    txt(900,390,'灭了',50,g.sub,b=1,a=cue(5)*(f1<.06));txt(900,690,'还亮着',50,gold,b=1,a=cue(5)*cue(6));tag(1310,290,'电压一样',mint,370,cue(6),66);tag(1310,440,'活差好几倍',coral,400,cue(7),60);qmark(1310,620,140,cue(8,.4,.1))


def halves(d,n=12,a=1):
    """A cell pulled into two halves d pixels apart with n charges inside."""
    for s in(-1,1):
        x0=430+s*d/2-(160 if s<0 else 0);box(x0,270,160,260,'2f8f6a',10,a=a);box(x0,270,160,260,'0c2533',10,6,a=a);box(x0+10,300,140,200,'0c2533',6,a=.55*a)
        if s>0:box(x0+160,345,22,110,'cfd8df',4,a=a);box(x0+112,276,42,248,gold,6,a=a)


def s02():
    d=150*ease(cue(1,1.2));halves(d);dash(430,230,430,570,coral,7,1-cue(1))
    for s in(-1,1):X=430+s*(d/2+90);path([(X-50,540),(X-50,600)],'8fa0aa',7,cue(3));path([(X+50,540),(X+50,600)],'8fa0aa',7,cue(3));plate(X,635,'？',cue(3))
    for i,t in enumerate(('剩一半','不变','一点没有')):tag(1310,230+140*i,t,'ffffff',350,cue(4+i),66)
    qmark(1310,645,110,cue(7,.4))


def s03():
    def right():
        q='8a4a28';P=[(1180+120*cos(-pi+pi*k/24),340+120*sin(-pi+pi*k/24)) for k in range(25)];path(P+[(1300,370),(1060,370),(1060,340)],q,9);t=-pi/2+.5*sin(2.2*g.T);line(1180,340,1180+92*cos(t),340+92*sin(t),'c2452a',10);a=cue(4)
        for k,(h,c,w) in enumerate(((150,'c2452a','力'),(90,'d9913a','热'),(120,'5f97b8','远近'))):x=1040+120*k;hh=h*clamp(3*a-.6*k);box(x,600-hh,80,max(3,hh),c,5);txt(x+40,645,w,48,q,b=1,a=a)
        line(1020,602,1380,602,q,8)
    signpost('§9.4','可逆电池的热力学','第六版下册　第 73–77 页','',right)


def s04():
    d=170*ease(cue(6,1.));halves(d)
    for k in range(12):
        s=-1 if k%6<3 else 1;x=430+s*(d/2)+(-135+46*(k%3) if s<0 else 30+34*(k%3));y=340+(0 if k<6 else 92);el(x,y+4*sin(3*g.T+k),14);box(x-13,y-50,26,28,'ff9a5a',4,a=max(.25,cue(4)));glow(x,y-36,26,'ff9a5a',.5*cue(5))
    for s in(-1,1):plate(430+s*(d/2+90),620,'1.5',cue(8))
    plate(430,620,'1.5',cue(2)*(1-clamp(3*cue(6))));tag(1310,290,'不变',gold,330,cue(2),76);tag(1310,440,'份数少了','ffffff',370,cue(7),66);tag(1310,600,'每份一样大劲','ff9a5a',410,cue(8),56)


def s05():
    for x,w,t,q in((90,110,'小箱',1),(560,300,'大箱',.3)):
        tw=170 if w<200 else 330;box(x,330,tw,330,'2a4f60',4);[box(x+22+74*i,360+72*j,42,42,'f2dc9a' if (i+j)%3 else '4a6a78',3) for i in range(2 if tw<200 else 4) for j in range(4)]
        lv=1-during(2,5)*q*.95;box(x+(tw-w)/2,180,w,120,'0c2533',8);box(x+(tw-w)/2,298-112*max(.02,lv),w,112*max(.02,lv),'7cc4ea',6);box(x+(tw-w)/2,180,w,120,GLASS,8,6);line(x+(tw-w)/2+w*.3,300,x+(tw-w)/2+w*.3,330,'5f7480',8);line(x+(tw-w)/2+w*.7,300,x+(tw-w)/2+w*.7,330,'5f7480',8)
        X=x+tw+14;path([(x+(tw+w)/2,285),(X,285),(X,590)],'8fa0aa',9);f=1 if lv>.07 else 0
        if f:
            path([(X+2,590)]+[(X+2+110*(j/10),590+66*(j/10)**2) for j in range(1,11)],'7cc4ea',12);[dot(X+2+110*u,590+66*u*u,8,'dff3fb') for u in[(g.T*1.1+j/5)%1 for j in range(5)]]
        txt(x+tw/2,700,t,50,b=1)
    arr(480,655,480,300,gold,11,cue(3));arr(480,300,480,655,gold,11,cue(3));tag(1310,290,'楼高：多大劲',gold,410,cue(3),58);tag(1310,440,'箱大：多久','7cc4ea',390,cue(5),62)


def s06():
    w=ease(cue(5,1.4));line(130,620,130,200,GLASS,7);line(130,620,620,620,GLASS,7);h=300*max(.06,cue(4,.8));box(134,620-h,max(8,440*w),h-4,'ff9a5a',0,a=.85);txt(350,470,'活',110,'3a1a0c',b=1,a=clamp(2*w-1));txt(72,470,'1.5',52,gold,b=1,a=cue(4));txt(360,670,'送得出多少电',50,'7cc4ea',b=1,a=cue(5));c=cue(6)
    box(740,420,180,200,'2b6f8c',14,a=.5*max(.3,c));box(740,470,180,150,'5fa8c8',14,a=.7*max(.3,c));path([(740,410),(740,606),(756,622),(904,622),(920,606),(920,410)],GLASS,8,max(.3,c))
    for k in range(9):R_=Random(k);u=(g.T*(.5+.4*R_.random())+k*.37)%1;bub(760+140*R_.random(),mix(605,478,u),5+8*u,c*min(1,6*u,6*(1-u)))
    for k in range(3):path([(785+45*k+12*sin(j*.9+4*g.T+k),450-14*j) for j in range(9)],'dff3fb',6,.6*c)
    txt(830,670,'两三口水，烧开',46,b=1,a=c);tag(1310,290,'劲 × 份数',gold,370,cue(1),66);tag(1310,440,'= 总的活','ff9a5a',370,cue(2),68)


def s07():
    tank(70,280,330,350,BLUE);r=cue(3);rodz(235,250,270*(1-.25*r),1,70)
    for k in range(5):path([(130+52*k+10*sin(j*.8+4*g.T+k),265-15*j) for j in range(7)],'ff9a5a',7,r*.9*(k!=2))
    glow(235,430,170,'ff9a5a',.45*r);txt(235,680,'直接碰：发热',48,'ff9a5a',b=1,a=r);a=max(.3,cue(5));tank(500,330,500,300,'2b6f8c',a);rodz(600,290,280,a,60);box(870,290,60,280,CUQ,6,a=a);box(870,290,60,280,'6a3212',6,5,a=a);path([(600,290),(600,225),(705,225)],'8fa0aa',8,a);path([(900,290),(900,225),(795,225)],'8fa0aa',8,a);bulb(750,165,cue(6),.95,a)
    for k in range(4):u=(g.T*.35+k/4)%1;el(mix(600,705,u),225,13,cue(5)*min(1,6*u,6*(1-u)));el(mix(795,900,u),225,13,cue(5)*min(1,6*u,6*(1-u)))
    txt(750,680,'绕着走：发电',48,gold,b=1,a=cue(5));tag(1310,290,'自己就要反应','ffffff',410,cue(3),56);tag(1310,440,'放出一份能','ff9a5a',390,cue(4),60);tag(1310,600,'变成电',gold,350,cue(6),70)


def s08():
    for y,t,f,i,sp in((230,'慢慢放',.97,1,.14),(470,'急着放',.52,3,.9)):
        a=max(.35,cue(i));txt(70,y+48,t,52,'ffffff',-1,b=1,a=a);p=cue(i,1.3);box(250,y,620,96,'0c2533',12,a=a);box(256,y+6,max(4,608*f*p),84,gold,8,a=a);hw=608*(1-f)*p
        if i==3 and hw>4:box(256+608*f*p,y+6,hw,84,coral,8);[path([(600+70*k+9*sin(j*.9+5*g.T+k),y-8-12*j) for j in range(5)],'ff9a5a',7,cue(4)) for k in range(4)];txt(256+608*(f+.24),y+50,'热',56,'3a100c',b=1,a=cue(4))
        txt(256+608*f*.5,y+50,'电',56,'3a2a10',b=1,a=p*a)
        for k in range(4):u=(g.T*sp+k/4)%1;el(256+608*f*u,y+130,13,a*min(1,8*u,8*(1-u)))
    glow(950,520,70,coral,cue(5)*(.6+.3*sin(6*g.T)));txt(950,520,'烫',60,'ffd0c0',b=1,a=cue(5));tag(1310,290,'慢：全是电',gold,390,cue(2),62);tag(1310,440,'急：一截变热',coral,410,cue(4),56);tag(1310,600,'不干活','ffffff',350,cue(6),68)


def s09():
    p=ease(during(2,4));meter(250,350,180,-1+1.55*p,-1,1);plate(250,480,'1.10 伏',cue(2),240,84,60);arr(470,370,570,370,gold,15,cue(3));x,y=620,200
    box(x,y,120,420,'0c2533',12);h=404*.88*p;box(x+8,y+412-h,104,h,'ff9a5a',8);box(x,y,120,420,GLASS,12,7);txt(770,360,str(int(213*p)),100,'ff9a5a',-1,b=1,a=max(.3,cue(3)));txt(775,450,'千焦',52,'ffffff',-1,b=1,a=cue(3));txt(680,670,'最多的活',50,b=1,a=cue(4));tag(1310,290,'量个电压',gold,370,cue(2),66);tag(1310,440,'就知道出多少力','ff9a5a',430,cue(4),54);tag(1310,600,'不烧也不称',mint,390,cue(6),60)


def s10():
    p=during(2,6) if cue(2)>.02 else 0;tank(80,200,520,450,BLUE);P=spots(17,20,120,290,440,320,80);n=int(len(P)*(.9-.75*p))
    for k,(x,y) in enumerate(P):b=wob(k,7);io('铜' if (k*7)%len(P)<n else '锌',x+b[0],y+b[1],24)
    L=300-200*p;arr(680,400,680+L,400,mint,26);txt(820,330,'往前推',52,mint,b=1);box(680,500,300,46,'0c2533',10);box(685,505,290*(1-.3*p),36,gold,8);txt(830,590,'电压',50,gold,b=1);tag(1310,290,'能反应的少了',CUQ,410,cue(3),56);tag(1310,440,'生成的多了',ZNQ,390,cue(4),60);tag(1310,600,'劲小一截',coral,370,cue(6),66)


def s11():
    X=lambda u:150+820*u;f=lambda u:250+70*u+(330*max(0,(u-.9)/.1)**2.2 if u>.9 else 0);arr(150,640,1020,640,GLASS,7);arr(150,655,150,160,GLASS,7);txt(110,200,'电',46,b=1);txt(110,250,'压',46,b=1);p=.3*cue(1,1.)+.62*during(2,4)+.08*cue(5,1.4) if cue(2)>.02 else .3*cue(1,1.)
    for k in range(7):line(X(.13*k+.05),630,X(.13*k+.05),650,GLASS,5)
    txt(560,690,'每格差 10 倍',48,g.sub,b=1,a=cue(2));path([(X(p*k/100),f(p*k/100)) for k in range(101)],gold,11);glow(X(p),f(p),45,gold,.8);dot(X(p),f(p),15,'ffffff');a=cue(3);dash(X(.18),f(.18),X(.31),f(.18),'ffffff',5,a);txt(X(.25),205,'一格：0.03 伏',50,coral,b=1,a=a);txt(610,400,'一直都还行',54,mint,b=1,a=cue(5));tag(1310,290,'掉得很慢','ffffff',370,cue(1),66);tag(1310,440,'10 倍掉 0.03',coral,410,cue(3),56);tag(1310,600,'最后才栽',gold,370,cue(5),66)


def s12():
    p=ease(cue(1,1.2));a=cue(3);b=cue(4);L1,L2=mix(360,240,p),mix(120,240,p);arr(430-L1/2,300,430+L1/2,300,mint,24);arr(430+L2/2,420,430-L2/2,420,coral,24);txt(430,235,'往前走',52,mint,b=1,a=max(.35,a));txt(430,490,'往回走',52,coral,b=1,a=max(.35,b))
    for k in range(4):
        u=(g.T*.35+k/4)%1;io('铜',130+600*u,565+14*sin(6*u),21,min(1,8*u,8*(1-u)));io('锌',730-600*u,640+14*sin(6*u),21,min(1,8*u,8*(1-u))*max(.3,p))
    meter(880,330,125,.8*(1-p),0.,1);bulb(880,520,.9*(1-p),.95);txt(880,412,'0',60,gold,b=1,a=clamp(20*p-19));tag(1310,290,'劲到零',coral,350,cue(1),70);tag(1310,440,'推不动了','ffffff',370,cue(2),66);tag(1310,600,'这就是平衡',mint,390,cue(6),60)


def s13():
    for j,(x,v,t,n,i) in enumerate(((90,'0.1 伏','剩一些',7,1),(560,'1.1 伏','几乎没剩',0,4))):
        a=max(.35,cue(i)) if j else 1;e=ease(during(1,3)) if j==0 else ease(during(4,6))*(cue(4)>.02);P=spots(40+j,14,x+35,350,290,230,72);tank(x,270,360,360,blend('2f7fc0','2b4f5c',e*(.5 if j==0 else 1)),a);plate(x+180,200,v,a,210,86,58)
        for k,(u,w) in enumerate(P):b=wob(k,7);io('铜',u+b[0],w+b[1],23,a*clamp(len(P)*(1-e)+n*e-k))
        txt(x+180,680,t,52,(gold,mint)[j],b=1,a=cue(2+4*j))
    tag(1310,290,'看开头电压',gold,390,cue(1),60);tag(1310,440,'知道走多远','ffffff',390,cue(2),60);tag(1310,600,'铜几乎不剩',CUQ,390,cue(6),60)


def s14():
    t=ease(cue(4,1.3));box(170,160,76,420,'0c2533',38);dot(208,600,64,coral);h=150+170*t;box(190,600-h-20,40,h+10,coral,18);box(170,160,76,420,GLASS,38,7);[line(246,230+38*k,272,230+38*k,GLASS,5) for k in range(9)];arr(310,430,310,262,coral,11,t);txt(335,345,'+10 度',54,coral,-1,b=1,a=cue(4));v='1.103' if t<.5 else '1.098';box(560,250,420,190,'f4efe0',18);box(560,250,420,190,gold,18,9);txt(770,348,v+' 伏',86,'3a2a24',b=1);txt(770,520,'掉 0.005',64,gold,b=1,a=cue(5));tag(1310,290,'也会挪一点','ffffff',390,cue(2),60);tag(1310,440,'热 10 度',coral,360,cue(4),68);tag(1310,600,'掉 0.005 伏',gold,400,cue(5),60)


def s15():
    for j,(x,s,q,t,i) in enumerate(((90,1,coral,'往外放热',2),(570,-1,'7cc4ea','从外吸热',5))):
        a=max(.3,cue(i));p=cue(i,1.2);arr(x,400,x+400,400,GLASS,6,a);arr(x,410,x,160,GLASS,6,a);txt(x+360,440,'热',46,b=1,a=a);y0=220 if s>0 else 350;path([(x+15,y0),(x+15+350*p,y0+130*s*p)],q,13,a);aa(x+190,560,1.2,a)
        for k in range(6):
            u=(g.T*.5+k/6)%1;r=mix(95,165,u if s>0 else 1-u);t_=pi/3*k+.3;X_,Y_=x+190+r*1.15*cos(t_),560+r*.62*sin(t_);dot(X_,Y_,9,'ff9a5a',a=cue(4 if j==0 else 7)*min(1,6*u,6*(1-u)))
        txt(x+190,695,t,50,q,b=1,a=cue(4 if j==0 else 7))
    tag(1310,290,'越热越掉：放热',coral,420,cue(4),54);tag(1310,440,'越热越涨：吸热','7cc4ea',420,cue(7),54)


def s16():
    p=cue(2,1.2);x0,W=90,900;box(x0,240,W*p+.1,90,'ffb45a',8);txt(x0+W/2,287,'一共放出 239',58,'3a2208',b=1,a=clamp(2*p-1));a,b=cue(3,1.2),cue(4);w=W*213/239;box(x0,420,max(.1,w*a),100,gold,8,a=a);txt(x0+w/2,472,'电 213',64,'3a2a10',b=1,a=clamp(2*a-1));box(x0+w+4,420,W-w-4,100,coral,8,a=b);txt(x0+w+50,575,'热 26',54,coral,b=1,a=b)
    dash(x0+w,335,x0+w,420,'ffffff',5,b)
    for k in range(3):path([(x0+w+18+30*k+7*sin(j*.9+5*g.T+k),412-11*j) for j in range(6)],'ff9a5a',6,cue(6))
    for k in range(8):u=(g.T*.3+k/8)%1;el(x0+20+(w-40)*u,550,14,a*min(1,8*u,8*(1-u)))
    tag(1310,290,'一共 239','ffb45a',370,cue(2),66);tag(1310,440,'电 213',gold,350,cue(3),70);tag(1310,600,'热 26，省不掉',coral,410,cue(6),56)


def s17():
    box(90,300,560*max(.05,cue(4,.9)),90,'ffb45a',8);txt(370,345,'反应放的热',52,'3a2208',b=1,a=cue(4));p=cue(3,1.);z=cue(6,1.1);box(90,450,560*p+.1,100,gold,8);box(654,450,max(.1,190*z),100,'7cc4ea',8,a=z);txt(370,502,'送出的电',54,'3a2a10',b=1,a=p);txt(750,502,'借来的',48,'0c2533',b=1,a=clamp(2*z-1));box(50,170,960,510,GLASS,20,5,a=.5*cue(1));txt(150,215,'屋里',48,g.sub,b=1,a=cue(1))
    for k in range(12):
        R_=Random(k);u=(g.T*(.25+.1*R_.random())+k/12)%1;x,y=(930,200+440*R_.random()) if k%2 else (640+330*R_.random(),640 if k%4 else 205);dot(mix(x,750,u),mix(y,500,u),9,'ff9a5a',a=cue(5)*min(1,6*u,5*(1-u)))
    tag(1310,290,'碰上吸热的','7cc4ea',390,cue(1),60);tag(1310,440,'电比热还多',gold,390,cue(4),60);tag(1310,600,'空气里借的','ff9a5a',390,cue(6),60)


def s18():
    meter(210,330,140,.5+.05*sin(3*g.T),-1,1);txt(210,440,'电压表',50,b=1);box(380,180,44,210,'0c2533',22);dot(402,400,36,coral);box(392,290-40*sin(1.3*g.T),20,110+40*sin(1.3*g.T),coral,9);box(380,180,44,210,GLASS,22,6);txt(402,490,'温度计',50,coral,b=1);arr(480,350,560,350,gold,14,cue(3))
    for k,(t,q,w,i) in enumerate((('出多少力','ff9a5a',300,3),('放多少热',coral,140,4),('能走多远',mint,340,5))):y=215+150*k;a=max(.3,cue(i));txt(610,y-8,t,50,q,-1,b=1,a=a);box(610,y+28,380,44,'0c2533',10,a=a);box(615,y+33,max(4,w*cue(i,1.)),34,q,8,a=a)
    tag(1310,290,'一只表','ffffff',330,cue(1),72);tag(1310,440,'一支温度计',coral,390,cue(2),62);tag(1310,600,'全摸清了',gold,370,cue(6),66)


def s19():
    c=cue(3);e=cue(6,1.2)
    for x,h,w,t,y0,W in((140,180,64,'五号',360,90),(140,240,150,'大号',665,500)):
        stand(x,y0,h,w,1,fill=1.);txt(x+(90 if w<100 else 110),y0-h+20,t,50,'ffffff',-1,b=1);H=150;X=400;Y=y0-5;line(X,Y-H-25,X,Y,GLASS,6);line(X,Y,X+560,Y,GLASS,6);WW=mix(20,W,e);box(X+4,Y-H*max(.05,c),WW,H*max(.05,c)-3,gold if c<.5 else 'ff9a5a',0,a=.9);txt(X-46,Y-H/2,'1.5',48,gold,b=1,a=cue(4))
        for k in range(1,int(WW/30)):line(X+4+30*k,Y-H*c,X+4+30*k,Y-4,'7a3a14',4,c)
    txt(680,290,'送出的电少',48,g.sub,b=1,a=e);tag(1310,290,'劲一样大',gold,370,cue(3),66);tag(1310,440,'料多，电多','7cc4ea',390,cue(6),60);tag(1310,600,'活就多','ff9a5a',350,cue(7),70)


def s20():
    u=ease(cue(6,.8))
    if u<.5:
        a=1-2*u;box(150,280,34,260,'cfd8df',4,a=a);box(184,280,18,260,'e7d9a0',0,a=.8*a);box(202,280,34,260,'cfd8df',4,a=a);txt(195,600,'隔一层塑料膜',50,'e7d9a0',b=1,a=a*cue(4));path([(150,400),(90,400),(90,170),(540,170),(540,250)],'8fa0aa',8,a);path([(236,400),(540,400),(540,370)],'8fa0aa',8,a);bulb(540,290,.06*cue(5),1.2,a);txt(540,490,'不亮',54,g.sub,b=1,a=a*cue(5))
        for k in range(3):el(167,330+70*k,13,a*.9*max(.3,cue(3)));plus(219,330+70*k,12,'ffb39a',a*.9*max(.3,cue(3)))
    else:
        a=2*u-1;sup(80,210,460,400,.3+.7*cue(7,.9),a);txt(310,670,'两块炭，泡盐水',50,'7cc4ea',b=1,a=a*cue(7));z=during(8,9)*(cue(8)>.02);d=300*z;line(570,600,1020,600,'5f7480',9,a);[line(570+((60*k-d*1.3)%450),612,600+((60*k-d*1.3)%450),612,'40606e',6,a) for k in range(7)];bus(780+60*z,598,1.15,a*max(.35,cue(8)),d)
    tag(1310,290,'不靠反应？','ffffff',390,cue(1),60);tag(1310,440,'也能存电',mint,370,cue(8),66);qmark(1310,620,140,cue(9,.3,.3))


def poster():
    g.T=1.;stand(260,640,230,90);stand(560,640,400,230);plate(820,300,'1.5',1,220,120,80);qmark(1250,430,240,1)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
