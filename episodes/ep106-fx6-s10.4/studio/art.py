"""第 106 集（§10.4 金属的腐蚀与防护）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


def s01():
    v=during(4,5) if cue(4)>.01 else 0;rack(110,200,v,clamp(cue(2)));rain(cue(2,.4)*(1-cue(3,.8)));cal(830,270,1+5*v,'天',max(.35,cue(4)),1.15)
    for i,(t,k) in enumerate((('没接电线',6),('没泼药水',7))):txt(830,500+80*i,t,52,g.sub,b=1,a=cue(k))
    tag(1310,290,'没人碰','ffffff',340,cue(3),66);tag(1310,440,'自己长锈',coral,380,cue(5),66);qmark(1310,620,140,cue(8,.3,.4))


def s02():
    drop(540,520,620,230,0,0,1)
    for xs,i in(((300,780),5),((540,),6)):
        for x in xs:qmark(x,615,100,cue(i)*(1-.999*clamp(cue(7)*2)))
    for k in range(5):qmark(300+120*k,615,80,cue(7)*(.6+.4*sin(5*g.T+k)))
    txt(540,210,'一滴盐水',54,'7cc4ea',b=1,a=cue(2))
    for i,t in enumerate(('水滴边上','正中间','哪儿都一样')):tag(1310,230+140*i,t,'ffffff',370,cue(5+i),60)
    qmark(1310,645,110,cue(8,.4))


def s03():
    def right():
        v,c=cue(3,1.2),cue(4,1.);q=blend('a7b3ba',RST,v*(1-c));e='5a4a3a'
        if c>.02:box(1055,255,230,90,'3f9a86',22,a=.35*c);box(1120,330,100,240,'3f9a86',18,a=.35*c);box(1055,255,230,90,'3f9a86',22,7,a=c);box(1120,330,100,240,'3f9a86',18,7,a=c)
        box(1075,270,190,60,q,10);box(1075,270,190,60,e,10,6);box(1140,330,60,210,q,4);box(1140,330,60,210,e,4,6)
        for k in range(8):line(1134,350+24*k,1206,362+24*k,e,6)
        txt(1170,650,'怎么坏，怎么护',52,'8a4a28',b=1,a=c)
    signpost('§10.4','腐蚀、防腐与钝化','第六版下册　第 144–150 页','',right)


def s04():
    drop(540,470,620,250,cue(2,1.4),cue(3,2.));a,b=cue(5),cue(6);arr(540,690,540,590,coral,11,a);txt(540,720,'烂的地方',50,coral,b=1,a=a)
    for s in(-1,1):arr(540+s*300,300,540+s*215,425,'e0a060',10,b)
    txt(175,250,'长锈的地方',50,'e0a060',b=1,a=b);tag(1310,290,'正中间烂',coral,380,cue(2),66);tag(1310,450,'外头一圈锈','e0a060',400,cue(4),60)


def s05():
    drop(540,430,800,270,.7,.0,1,D=200)
    for k in range(4):
        u=(g.T*.16+k/4)%1;go=cue(5);w=ease(clamp(u*1.5))*go;x,y=540+(k-1.5)*62,520+(0 if k in(1,2) else -24);X,Y=x+(k-1.5)*26,mix(y,250+(k%2)*55,w);f=min(1,8*(1-u)) if go>.5 else 1;fe(X,Y,1.05,w*1.4 if w>.3 else 0,f*max(.4,cue(3)))
        if cue(4)>.01:
            for d in(-1,1):el(x+d*16,mix(y,590,ease(clamp(u*2.2))),13,cue(4)*min(1,6*(1-u)))
    txt(540,690,'负极：交出电子',54,gold,b=1,a=cue(8));tag(1310,290,'一滴水','7cc4ea',340,cue(1),68);tag(1310,440,'一节小电池',gold,390,cue(2),62);tag(1310,600,'中间是负极',coral,390,cue(8),60)


def s06():
    drop(540,430,800,270,.7,0,1,D=200)
    for k in range(10):
        u=(g.T*.2+k/10)%1;s=1 if k%2 else -1;x=540+s*mix(40,330,ease(u));y=560-90*u**3;el(x,y,14,cue(1)*min(1,8*u,8*(1-u)))
    for k in range(6):
        u=(g.T*.22+k/6)%1;s=1 if k%2 else -1;a=cue(4)*min(1,8*u,8*(1-u));o2(540+s*mix(460,335,u),mix(190+30*(k%3),410,u),.72,u*2+k,a)
    for s in(-1,1):glow(540+s*335,425,80,gold,.6*cue(5)*(.6+.4*sin(5*g.T)))
    txt(140,175,'空气',50,g.sub,b=1,a=cue(3));txt(940,175,'空气',50,g.sub,b=1,a=cue(3));txt(540,690,'中间交，边上收',54,gold,b=1,a=cue(7));tag(1310,290,'电子往边跑',gold,390,cue(2),60);tag(1310,440,'边上氧气多',OXY,390,cue(4),60);tag(1310,600,'边上是正极',mint,390,cue(7),60)


def s07():
    for j,y in enumerate((280,500)):
        a=max(.35,cue(2)) if j==0 else max(.12,cue(7));x=200;fe(x,y,2.3,0,a)
        for d in(0,1):
            u=ease(clamp(cue(8,1.)));on=cue(3) if j==0 else cue(7);X0,Y0=x+105,y-38+76*d;X1,Y1=720,235+105*(2*j+d);el(mix(X0,X1,u),mix(Y0,Y1,u),24,on)
    b=max(.35,cue(4));o2(900,392,2.6,pi/2,b)
    for k in range(4):dashed_box(685,200+105*k,70,70,OXY,5,max(.2,cue(5)),35)
    txt(200,640,'1 个交 2 个',54,gold,b=1,a=cue(3));txt(820,665,'1 个接 4 个',54,OXY,b=1,a=cue(5));tag(1310,290,'2 个铁','ffffff',340,cue(7),76);tag(1310,450,'配 1 个氧气',OXY,400,cue(8),62)


def s08():
    drop(540,470,800,300,.7,cue(4)*min(1,.3+during(4,6)) if cue(4)>.01 else 0,1,D=150)
    for s in(-1,1):
        for k in range(3):
            u=(g.T*.22+k/3)%1;m=ease(u);f=min(1,8*u,7*(1-u));fe(540+s*mix(40,245,m),430-90*sin(pi*m*.8),.8,1,cue(1)*f);oh(540+s*mix(370,285,m),435-75*sin(pi*m*.7)*(1-.5*m),1.1,cue(2)*f);o2(540+s*mix(455,300,m),mix(190+40*k,395,m),.55,u+k,cue(3)*f)
    txt(540,685,'哪儿碰上，落在哪儿',52,'e0a060',b=1,a=cue(6));tag(1310,290,'碰上氢氧根','ffffff',390,cue(2),60);tag(1310,440,'再碰上氧气',OXY,390,cue(3),60);tag(1310,600,'就是锈','e0a060',340,cue(4),74)


def s09():
    w=1-cue(5)*(1-cue(7));o=1-cue(7)
    full=cue(4)*(1-cue(5))
    for x,y,q,t,i,v in((380,290,'aab7bf','铁',1,1),(290,480,'7cc4ea','水',2,w),(480,480,OXY,'氧气',3,o)):
        x,y=x+150,y+20;a=max(.3,cue(i));X=x+(x-530)*.9*(1-v);Y=y+70*(1-v);dot(X,Y,172,q,a=.25*a*(.4+.6*v));dot(X,Y,172,q,9,a=a*(.35+.65*v));d=(x-530)*.75;txt(X+d,Y+(-60 if i==1 else 45),t,66,q,b=1,a=a*(.45+.55*v))
    glow(530,440,120,'ff9a4a',full);txt(530,440,'锈',62,'ffd0a0' if full>.3 else g.sub,b=1,a=max(.15,full));tag(1310,290,'缺一样都不行',gold,410,cue(4),58);tag(1310,440,'没水，走不动','7cc4ea',400,cue(6),56);tag(1310,600,'没氧，没人接',OXY,400,cue(8),56)


def s10():
    v=ease(during(6,8)) if cue(6)>.01 else 0;Y=430;N=40;dp=[(300+480*k/N,Y+150*v*sin(pi*k/N)**1.5) for k in range(N+1)];poly([(70,Y)]+dp+[(1010,Y),(1010,690),(70,690)],FEC);w=cue(4,1.2)
    poly([(70,Y-26),(1010,Y-26)]+[(1010,Y)]+dp[::-1]+[(70,Y)],SEA,a=.65*w);path([(70,Y)]+dp+[(1010,Y)],'dfe8ec',6)
    box(300,Y-130,480,104,'7f8d97',14);box(300,Y-130,480,104,'2a343a',14,6);box(385,Y-215,310,90,'8f9da7',14);box(385,Y-215,310,90,'2a343a',14,6);line(540,Y-215,540,Y-125,'2a343a',6)
    for k in range(8):
        u=(g.T*.2+k/8)%1;s=1 if k%2 else -1;dpt=mix(470,265,u) ;o2(540+s*dpt,mix(260,Y-13,clamp(u*1.6)),.5,u+k,cue(5)*min(1,8*u,5*(1-u)))
    for k in range(5):x=430+55*k;u=(g.T*.25+k/5)%1;fe(x,Y+130*v*sin(pi*(x-300)/480)**1.5-10-16*u,.62,1,cue(6)*min(1,8*u,6*(1-u)))
    txt(540,640,'里头空了',52,'5a1a10',b=1,a=cue(8));tag(1310,290,'水进得去','7cc4ea',370,cue(4),64);tag(1310,440,'氧气进得慢',OXY,390,cue(5),60);tag(1310,600,'里头先空',coral,370,cue(8),64)


def s11():
    Y=440;a=max(.4,cue(3));box(70,Y,360,110,'c9773a',4,a=a);box(650,Y,360,110,'c9773a',4,a=a);v=cue(8,1.6)*.45+.25*cue(6);R=170*(1-v);P=[(540+R*cos(pi+pi*k/24),Y+8-(R*.72)*sin(pi*k/24)) for k in range(25)];f=max(.3,cue(4));poly([(430,Y),(650,Y),(650,Y+110),(430,Y+110)],FEC,a=f);poly(P,FEC,a=f);path(P,'2a343a',6,f);box(390,Y+108,300,54,FEC,20,a=f);w=cue(5)
    W=[(70+940*k/50,Y-28-150*E(-((k-25)/9)**2)+3*sin(2*g.T+k*.4)) for k in range(51)];poly(W+[(1010,Y),(540+R,Y)]+P[::-1]+[(70,Y)],SEA,a=.45*w);path(W,'bfe6f5',7,w)
    for k in range(8):u=(g.T*.3+k/8)%1;s=1 if k%2 else -1;el(540+s*mix(60,400,u),Y+52,14,cue(6)*min(1,8*u,8*(1-u)))
    for k in range(5):u=(g.T*.22+k/5)%1;t=pi*(.2+.15*k);fe(540+(R+46*u)*cos(t),Y-(R*.72+46*u)*sin(t),.6,1,cue(6)*min(1,8*u,6*(1-u)))
    txt(240,Y+165,'铜，不动',52,'e0a060',b=1,a=cue(7));txt(540,Y+215,'铁',60,b=1,a=f);tag(1310,290,'铁交电子',gold,360,cue(6),64);tag(1310,440,'铜不动','e0a060',340,cue(7),66);tag(1310,600,'坏的全是铁',coral,390,cue(8),60)


def s12():
    v=2.5*cue(6,1.6)
    for k in range(10):
        x=85+94*k;z=clamp(v-k);a=max(.35,clamp(during(1,4)*11-k));q=blend('9aa7b0',RST,z)
        with layer(x+34,420,1,.16*z*(1 if k%2 else -1)*.5,a):
            for X,Y,w,h in((-34,-190,68,24),(-10,-170,20,340),(-34,166,68,24)):box(X,Y,w,h,q,3)
            if z>.3:
                for j in range(12):R_=Random(j+40*k);dot(-30+60*R_.random(),-185+370*R_.random(),9*z,'5a2a12')
    txt(540,680,'一年炼 10 根，坏掉两三根',54,gold,b=1,a=cue(6));tag(1310,290,'全世界一年','ffffff',390,cue(4),60);tag(1310,450,'20%–30%',coral,390,cue(6),72)


def s13():
    Y=470;box(70,Y,940,190,FEC,4);p=cue(4,1.3);h=clamp(cue(7));L=70+940*p
    if p>.02:
        if h<.05:box(70,Y-34,940*p,34,'3f9a86',4)
        else:box(70,Y-34,420,34,'3f9a86',4);box(590,Y-34,420,34,'3f9a86',4)
    if 0<p<.99:box(L-14,Y-150,40,110,'b98f4a',6);box(L-40,Y-60,90,30,'d9c49a',4)
    for k in range(5):
        x=160+190*k;X=x if k!=2 else 540;r=46;y=Y-34*p-(0 if k!=2 else -34*h);P=[(X+r*1.3*cos(pi+pi*i/16),y-r*abs(sin(pi*i/16))) for i in range(17)];a=cue(6) if k!=2 else max(cue(6),h);poly(P,SEA,a=.7*a);path(P,'bfe6f5',6,a)
    for k in range(4):b=wob(k,9);o2(230+200*k+b[0],270+b[1],.8,g.T*.5+k,cue(6))
    v=cue(8,1.5)
    for k in range(22):R_=Random(k);dot(500+80*R_.random(),Y+6+46*R_.random()*v,(8+8*R_.random())*clamp(v*22-k),blend(RST,'d98a4a',R_.random()))
    line(250,455,250,565,'1c4a40',6,cue(4));txt(250,605,'漆',54,'1c4a40',b=1,a=cue(4));txt(540,615,'破口',52,'5a1a10',b=1,a=h);tag(1310,290,'盖住它',mint,340,cue(3),70);tag(1310,440,'水氧进不来','ffffff',390,cue(6),60);tag(1310,600,'怕破口',coral,340,cue(7),70)


def s14():
    for x,q,t,i,j in((70,'c3d3e0','镀锌',2,4),(560,'e6d9a8','镀锡',6,8)):
        a=max(.3,cue(i));c=cue(i+1,.6);v=cue(j,1.8);Y=390;gap=46+(70*v if i==2 else 0);pit=110*v if i==6 else 0;dp=[(x+225-46+92*k/20,Y+pit*sin(pi*k/20)) for k in range(21)];poly([(x,Y)]+(dp if pit>1 else [])+[(x+450,Y),(x+450,Y+230),(x,Y+230)],FEC,a=a);g_=gap*c;box(x,Y-44,225-g_,44,q,4,a=a);box(x+225+g_,Y-44,225-g_,44,q,4,a=a)
        if c>.02:P=[(x+225+80*cos(pi+pi*k/16)*(1+.5*v*(i==2)),Y-44-60*sin(pi*k/16)) for k in range(17)];poly(P+[(x+225+g_,Y-44),(x+225+g_,Y)]+(dp[::-1] if pit>1 else [])+[(x+225-g_,Y),(x+225-g_,Y-44)],SEA,a=.5*c)
        for k in range(4):
            u=(g.T*.35+k/4)%1;s=1 if k%2 else -1
            if i==2:el(x+225+s*mix(150,20,u),Y+30,12,v*min(1,8*u,8*(1-u)))
            else:el(x+225+s*mix(60,170,u),Y+40+pit*.3*(1-u),12,v*min(1,8*u,8*(1-u)))
        txt(x+225,220,t,60,q,b=1,a=a);txt(x+225,570,'铁没事' if i==2 else '铁在坏',54,'14402f' if i==2 else '6a1a10',b=1,a=cue(5) if i==2 else cue(8))
    tag(1310,290,'锌替铁坏',mint,370,cue(4),64);tag(1310,450,'锡害了铁',coral,370,cue(8),64)


def s15():
    V={'锌':-.7618,'铁':-.447,'锡':-.1375,'铜':.3419};X=lambda v:130+820*(v+.85)/1.3;line(90,500,1000,500,GLASS,9);arr(300,620,110,620,gold,12,cue(3));txt(510,620,'更爱丢电子',52,gold,b=1,a=cue(3))
    for k,(t,v) in enumerate(V.items()):
        q=('c3d3e0','9aa7b0','e6d9a8','c9773a')[k];x=X(v);on=max(.5,cue(5) if k<2 else 0,cue(6) if k in(1,2) else 0,cue(2));y=380-8*sin(2*g.T+k);line(x,500,x,y+60,q,6,on);ball(x,y,62,q,'2a343a',on);txt(x,y,t,60,'1c2428',b=1,a=on)
    for a_,b_,i,q in((-.7618,-.447,5,mint),(-.447,-.1375,6,coral)):
        c=cue(i)
        for k in range(3):u=(g.T*.5+k/3)%1;el(mix(X(a_)+30,X(b_)-30,u),290-50*sin(pi*u),13,c*min(1,7*u,7*(1-u)))
    tag(1310,290,'谁爱丢谁去顶',gold,410,cue(4),56);tag(1310,440,'锌顶铁',mint,340,cue(5),68);tag(1310,600,'铁顶锡',coral,340,cue(6),68)


def s16():
    wv=[(60+960*k/40,330+9*sin(1.8*g.T+k*.5)) for k in range(41)];poly([(150,240),(930,240),(860,520),(260,520)],'5a6a78');path([(150,240),(930,240),(860,520),(260,520),(150,240)],'2a343a',7);box(330,170,330,70,'e8ecee',6);box(400,125,90,45,'e8ecee',4);box(590,130,44,42,'c8453a',4);poly(wv+[(1020,690),(60,690)],SEA,a=.42);path(wv,'bfe6f5',7);v=during(4,6) if cue(4)>.01 else 0;n=cue(7,.8);s=(1-.65*v)*(1-n)+n
    for k in range(4):
        x=345+130*k;h=50*s;w=76*(.6+.4*s);a=cue(3);box(x-w/2,524,w,h,'d7e4ee',6,a=a);box(x-w/2,524,w,h,'6a7a84',6,5,a=a)
        for j in range(2):u=(g.T*.4+j/2+k*.2)%1;el(x+20*j-10,mix(530,440,u),12,cue(4)*min(1,7*u,7*(1-u)));z=(g.T*.3+j/2+k*.3)%1;dot(x-20+40*j,580+60*z,8,'d7e4ee',a=cue(4)*(1-z))
    txt(600,400,'船身好好的',52,'ffffff',b=1,a=cue(5));tag(1310,290,'镶上锌块','d7e4ee',370,cue(3),64);tag(1310,440,'锌去顶',mint,340,cue(4),68);tag(1310,600,'烂完就换',gold,370,cue(7),64)


def s17():
    for x,t,i,q in((90,'稀硝酸',2,'5f7f4a'),(560,'浓硝酸',4,'8a8430')):
        a=max(.3,cue(i));w=420;poly([(x+5,300),(x+w-5,300),(x+w-5,620),(x+5,620)],q,a=.5*a);path([(x,220),(x,620),(x+20,640),(x+w-20,640),(x+w,620),(x+w,220)],GLASS,9,a);v=cue(3,2.2) if i==2 else 0;W,H=130*(1-.55*v),250*(1-.4*v);X=x+w/2;box(X-W/2,600-H,W,H,FEC,6,a=a)
        if i==2:
            for k in range(12):u=(g.T*.6+k/12)%1;bub(X+(-1 if k%2 else 1)*(W/2+14+10*sin(k)),mix(590,310,u),9+5*(k%3),cue(3)*min(1,8*u,8*(1-u)))
        else:c=cue(6);box(X-W/2-12,600-H-12,W+24,H+18,gold,12,11,a=c*(.8+.2*sin(4*g.T)));glow(X,470,190,gold,.2*c)
        txt(x+w/2,695,t,54,b=1,a=a)
    tag(1310,290,'稀的，化',coral,350,cue(3),66);tag(1310,440,'浓的，不化',mint,390,cue(5),62);tag(1310,600,'别在家试',gold,370,cue(7),62)


def s18():
    X,Y,W,H=120,610,880,420;frame_(X,Y,W,H,'电压往上加','化得多快');f=lambda u:(.9*(u/.42)**2.2 if u<.42 else .9-.84*ease(clamp((u-.42)/.08)) if u<.5 else .06 if u<.86 else .06+.5*((u-.86)/.14)**2);v=mix(.42*during(3,4),.86,ease(clamp((during(5,7))*1.0))) if cue(3)>.01 else 0;n=int(120*v)
    if n:path([(X+W*k/120,Y-H*f(k/120)) for k in range(n+1)],coral if v<.43 else mint,12)
    if v>.43:path([(X+W*k/120,Y-H*f(k/120)) for k in range(51)],coral,12)
    dot(X+W*v,Y-H*f(v),18,'ffffff');txt(X+.16*W,Y-.55*H,'越化越快',50,coral,b=1,a=cue(4));txt(X+.43*W,Y-H-15,'坎',54,gold,b=1,a=cue(5));txt(X+.7*W,Y-.2*H,'不怎么化了',50,mint,b=1,a=cue(7));tag(1310,290,'钝化',gold,300,cue(1),90);tag(1310,450,'通电也行','ffffff',370,cue(2),64);tag(1310,600,'过了坎就停',mint,390,cue(7),60)


def s19():
    c=cue(9,1.);w=1-cue(8);rack(110,200,1,w,1,c);a=cue(4)*(1-cue(8));glow(330,440,130,gold,.4*a)
    with layer(800,370,1,0,max(0,a)):
        dot(0,0,185,'0f2f40');dot(0,0,185,gold,8);box(-150,40,300,70,FEC,4);P=[(130*cos(pi+pi*k/20),40-120*sin(pi*k/20)) for k in range(21)];poly(P,SEA,a=.6);path(P,'bfe6f5',6);[o2(s*125,-60+20*sin(2*g.T+s),.6,g.T+s,cue(6)) for s in(-1,1)]
        for k in range(6):u=(g.T*.35+k/6)%1;s=1 if k%2 else -1;el(s*mix(10,110,u),78-26*u**3,11,cue(5)*min(1,7*u,7*(1-u)))
    for i,(t,k) in enumerate((('擦干',8),('刷漆',9))):txt(800,340+110*i,t,70,mint,b=1,a=cue(k))
    tag(1310,290,'铁在交',coral,340,cue(5),68);tag(1310,440,'氧气在收',OXY,370,cue(6),64);tag(1310,600,'少一样就停',mint,390,cue(10),60)


def s20():
    on=cue(4)*(1-cue(5));torch(330,225,on*(.85+.15*sin(20*g.T)),.85);a=max(.35,cue(3));can(660,190,300,440,.2,cue(5),0,a)
    for X in(690,930):glow(X,410,60+8*sin(4*g.T),gold,.8*cue(7))
    txt(810,690,'锌，还剩一圈',50,gold,b=1,a=cue(8));drop(290,540,330,120,.5,.6,1-cue(5),(90,490),90);txt(290,675,'白白耗掉',48,g.sub,b=1,a=cue(2)*(1-cue(5)));txt(300,420,'没电了',56,g.sub,b=1,a=cue(5));tag(1310,290,'装进罐子',gold,370,cue(3),64);tag(1310,440,'料还有，没电了',coral,410,cue(8),52);qmark(1310,620,140,cue(9,.4))


def poster():
    g.T=1.;rack(130,210,1,1.);qmark(1330,420,240,1);drop(820,560,360,150,.8,1,1,(640,1000),100)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
