"""第 109 集（§11.1 化学动力学的任务和目的）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


def stove(a=1,x=60,w=940):box(x,655,w,22,'6f8894',8,a=a);box(x+20,677,w-40,40,'2c4a58',4,a=a)


def s01():
    stove();oil(330,655,.94,0,0);d=during(2,4);cal(800,260,1+11*d);txt(800,420,'开盖以后',44,g.sub,b=1);c=cue(6)
    for k in range(5):u=g.T*.9+k*1.26;o2(330+190*cos(u)*(.7+.1*k),185+(k%3)*22+22*sin(1.7*u),.8,u,c)
    txt(610,200,'氧气',46,OXY,b=1,a=c)
    tag(1310,290,'算着该坏',coral,370,cue(7),64);tag(1310,440,'却没坏',mint,340,cue(8),66);qmark(1310,620,140,cue(8,.4,.5))


PT=spots(31,18,160,300,380,330,82)
def jarh(w=0.,a=1,x0=0,still=1.):
    """Hydrogen and oxygen in a jar; w is the share already turned to water."""
    flask(110+x0,140,480,530,a)
    for k,(x,y) in enumerate(PT):
        b=wob(k,10*still);X,Y=x+x0+b[0],y+b[1];z=clamp(w*12-(k%12)) if w else 0;th=.6*g.T+k
        if k%3==2:o2(X,Y,.85,th,a*(1-z))
        else:h2(X,Y,.95,th,a*(1-z))
        if k%3!=2:h2o(X,Y,1.,th,a*z)


def s02():
    jarh(0,max(.35,cue(3)));cal(820,290,1+364*ease(during(6,6)) if cue(6)>.02 else 1,'天',cue(4)*.999+.001);txt(820,455,'不点火',54,b=1,a=cue(5))
    for x,t,f in((250,'氢气',0),(450,'氧气',1)):txt(x,715,t,46,(HYD,OXY)[f],b=1,a=cue(2))
    for i,(t,y) in enumerate((('全变成水',230),('变一半',370),('几乎没动',510))):tag(1310,y,t,'ffffff',360,cue(7+i),58)
    qmark(1310,645,110,cue(10,.4))


def turtle(x,y,s,q='4f8a4a',e='2f5a34'):
    with layer(x,y,s):
        k=sin(5*g.T)
        for d in(-50,-20,25,52):line(d,-14,d+8*k*(1 if d%4 else -1),8,e,16)
        poly([(70*cos(pi+pi*i/16),-14+62*sin(pi+pi*i/16)) for i in range(17)],q);path([(70*cos(pi+pi*i/16),-14+62*sin(pi+pi*i/16)) for i in range(17)],e,6);dot(92,-34,20,q);dot(98,-38,5,'1c2a1c')


def hare(x,y,s,q='b98a5a',e='7a5230'):
    with layer(x,y-14*abs(sin(7*g.T)),s):
        k=sin(14*g.T)
        for d in(-34,30):line(d,-20,d+30*k*(1 if d>0 else -1),6,e,13)
        poly([(56*cos(2*pi*i/24),-40+32*sin(2*pi*i/24)) for i in range(24)],q);dot(66,-72,24,q)
        for d in(0,16):line(56+d,-90,36+d,-142,q,13)
        dot(74,-76,5,'2a1a10');dot(-56,-48,12,'f4efe0')


def s03():
    def right():
        for y in(330,520):line(880,y+14,1490,y+14,'b79b78',7);[line(880+120*k,y+14,880+120*k,y+28,'b79b78',5) for k in range(6)]
        v=clamp(.1+.9*during(3,5));turtle(mix(920,1060,v),505,.95);hare(mix(940,1400,ease(v)),322,.95);txt(1170,650,'这章问多快',52,'8a4a28',b=1,a=cue(5))
    signpost('§11.1','动力学的任务和目的','第六版下册　第 168–170 页','',right)


def slope(k):return 100+880*k,mix(270,620,ease(clamp((k-.18)/.66)))


def s04():
    P=[slope(k/50) for k in range(51)];poly(P+[(980,715),(100,715)],'17394a');path(P,GLASS,9);b=wob(1,5)
    h2(130+b[0],205,1.1,.5*g.T);h2(210-b[0],215,1.1,-.4*g.T+1);o2(290+b[1],205,1.,.3*g.T);c=cue(4)
    for k in range(3):h2o(850+55*k,560-(k%2)*6,1.,.4*g.T+k,max(.3,c))
    u=(g.T*.35)%1
    for k in range(4):
        v=(u+k/4)%1;x,y=slope(.25+.5*v);X,Y=slope(.27+.5*v);z=atan((Y-y)/(X-x));dot(x+25*sin(z),y-28*cos(z),9,gold,a=cue(5)*min(1,8*v,8*(1-v)))
    e=cue(7);dash(330,270,760,270,gold,6,e);arr(720,280,720,545,gold,11,e);txt(745,345,'−237',72,gold,-1,b=1,a=e);txt(745,420,'千焦',48,gold,-1,b=1,a=e)
    tag(1310,290,'几乎没动',coral,370,cue(2),64);tag(1310,450,'却是大下坡',mint,390,cue(5),60)


def dent(k):
    """A slope with a dent near the top; the lip is at about k=.37."""
    return 90+900*k,300-70*E(-((k-.37)/.055)**2)+350*ease(clamp((k-.40)/.5))-40*clamp((.12-k)/.12)


def s05():
    P=[dent(k/120) for k in range(121)];poly(P+[(990,715),(90,715)],'3a4a3a');path(P,'9fb36a',11);c=ease(cue(6,.7));d=clamp((cue(7,1.5)))**1.7;k=mix(mix(.25+.012*sin(3*g.T),.37,c),.94,d);x,y=dent(k);X,Y=dent(k+.004);z=atan((Y-y)/(X-x));R=46
    with layer(x+R*sin(z),y-R*cos(z)+2,1,11*(k-.25)*1.7):poly([(R*(1+.1*sin(3*i))*cos(2*pi*i/11),R*(1+.1*sin(3*i))*sin(2*pi*i/11)) for i in range(11)],'a9a097');path([(R*(1+.1*sin(3*i))*cos(2*pi*i/11),R*(1+.1*sin(3*i))*sin(2*pi*i/11)) for i in range(12)],'5a544e',7);line(-16,-12,6,6,'5a544e',6)
    p=cue(5);person(185-10+40*c,290,'e7c06a',p*(1-d),.3,.85);line(195+40*c,205,245+40*c,228,'e7c06a',15,p*(1-d));q=cue(4);txt(430,180,'坑沿',50,gold,b=1,a=q);arr(430,205,423,222,gold,8,q)
    tag(1310,290,'是下坡','ffffff',340,cue(1),64);tag(1310,440,'不等于马上滚',gold,420,cue(2),54);tag(1310,600,'先翻过坑沿',mint,390,cue(6),58)


def s06():
    b=cue(2,.25);jarh(1. if b>.95 else 0,1,160,1+1.3*b);f=cue(2,.15)*max(0,1-cue(2,1.5))
    u=cue(1,1.3)
    if b<.5:
        x,y=510,mix(150,420,u);glow(x,y,70,gold,.9);flash(x,y,46,1,'ffd76a',8)
    glow(510,430,420,'ffd27a',.95*f);flash(510,430,330*(.6+.4*f),f,'ffe7a0',16);thermo(860,210,360,.35+.6*cue(4,1.2));txt(880,690,'800 ℃',56,coral,b=1,a=cue(4))
    tag(1310,290,'一点火星',gold,360,cue(1),64);tag(1310,440,'全成了水','7cc4ea',360,cue(3),62);tag(1310,600,'烧热也一样',coral,390,cue(5),58)


def s07():
    a=cue(2);box(130,560,820,80,'aab4bb',10,a=max(.3,a));box(130,560,820,18,'d9e1e5',8,a=max(.3,a));txt(540,612,'钯',50,'2a3238',b=1,a=max(.3,a));v=max(.25,cue(5))
    for k in range(5):
        u=(g.T*(.12+.3*v)+k/5)%1;x=220+160*k;w=wob(k,6)
        if u<.42:z=u/.42;h2(x-36+w[0],mix(200,535,z),1.,2*z+k,min(1,6*z));o2(x+44-w[0],mix(170,530,z),.75,1-z+k,min(1,6*z)*.9)
        elif u<.55:
            for d in(-60,-26):ball(x+d,538,19,HYD,HYDD)
            ball(x+44,533,24,OXY,OXYD);glow(x,535,70,gold,.55)
        else:z=(u-.55)/.45;h2o(x+10+20*sin(4*z),mix(520,160,z),1.05,2*z,min(1,5*(1-z)))
    c=cue(7);txt(540,690,'一点没少',52,mint,b=1,a=c);tag(1310,290,'不用火','ffffff',340,cue(3),66);tag(1310,440,'做得飞快',gold,370,cue(5),62);tag(1310,600,'钯还是钯',mint,370,cue(7),62)


def s08():
    for x,q,t,i in((90,mint,'热力学',2),(570,gold,'动力学',5)):
        a=max(.3,cue(i));line(x+210,560,x+210,690,'8a6a3a',22,a);box(x,160,420,400,'123a4d',20,a=a);box(x,160,420,400,q,20,8,a=a);txt(x+210,515,t,66,q,b=1,a=cue(4 if i==2 else 6))
    a=max(.3,cue(2));P=[(130+340*k/30,250+130*ease(k/30)) for k in range(31)];path(P,GLASS,8,a);u=(g.T*.3)%1;dot(130+340*u,250+130*ease(u)-20,17,'ffffff',a=a*min(1,8*u,8*(1-u)));c=cue(3);line(462,380,462,270,mint,8,max(.3,c));poly([(462,270),(400,292),(462,314)],mint,a=max(.3,c));txt(205,420,'往哪走',46,b=1,a=cue(2));watch_(780,290,82,(g.T*.25)%1,max(.3,cue(5)),gold);txt(780,425,'走多久',46,b=1,a=cue(5))
    tag(1310,290,'两件事','ffffff',340,cue(1),70);tag(1310,450,'走到哪儿',mint,370,cue(3),62);tag(1310,600,'要多久',gold,340,cue(5),66)


GRE,GREE='4fd08a','14503a'
def share(k,t):return .75*(1-E(-.04*k*t))


def grid(x,y,f,seed,a=1,n=10,st=42):
    O=list(range(100));Random(seed).shuffle(O);box(x-28,y-28,st*9+56,st*9+56,'123a4d',14,a=.7*a)
    for r,k in enumerate(O):z=clamp(f*100-r+.5);dot(x+st*(k%10),y+st*(k//10),17,blend('4a8fe0',GRE,z),a=a)


def s09():
    t=5*clamp(during(5,7)*1.25) if cue(5)>.02 else 0;c=cue(2)*(1-clamp(t*3))
    for x,k,s in((105,1,5),(600,10,8)):grid(x,190,share(k,t),s)
    txt(294,665,f'{int(100*share(1,t)+.5)} 个',60,GRE,b=1);txt(789,665,f'{int(100*share(10,t)+.5)} 个',60,GRE,b=1);tag(1310,250,'来回快 ×10',gold,390,cue(4),60);watch_(1310,440,85,t/5*.42,1,mint);txt(1310,590,f'{t:.0f} 分钟',60,b=1)


def s10():
    X,Y,W,H=110,610,900,420;frame_(X,Y,W,H,'过了多久','绿了几成');v=during(1,3);N=80
    dash(X,Y-.75*H,X+W,Y-.75*H,gold,7,max(.25,cue(3)));txt(X+W,Y-.75*H-42,'七成五',50,gold,1,b=1,a=cue(3))
    for k,q,t in((10,coral,'快 ×10'),(1,'7cc4ea','原来')):
        f=lambda u:share(k,110*u);n=int(N*v);P=[(X+W*i/N*.999,Y-H*f(i/N)) for i in range(n+1)]
        if k==10 and n:P=[(X,Y),(X+W*.005,Y-H*f(.005)),(X+W/N*.999,Y-H*f(1/N))]+P[2:]
        if n:path(P,q,12)
        dot(X+W*v,Y-H*f(v),16,'ffffff')
    txt(285,345,'快 ×10',48,coral,0,b=1,a=max(.01,cue(2)));txt(470,545,'原来',50,'7cc4ea',b=1,a=max(.01,cue(2)))
    tag(1310,300,'快慢不一样',coral,390,cue(4),60);tag(1310,460,'终点一个样',gold,390,cue(5),60)


def tower(x,y,w,h,fe=0.,a=1):
    box(x,y,w,h,'2a4552',46,a=a);box(x,y,w,h,'b9c4ca',46,10,a=a);box(x+w/2-26,y-34,52,36,'b9c4ca',5,a=a);box(x+w/2-26,y+h-2,52,34,'b9c4ca',5,a=a)
    if fe>.02:
        for k in range(40):X=x+36+(k%8)*(w-72)/7+(8 if (k//8)%2 else -4);Y=y+h*.36+(k//8)*h*.1;dot(X,Y+wob(k,1.5)[1],15,'6b5a50',a=clamp(fe*40-k)*a);dot(X-4,Y-4,5,'a8978a',a=clamp(fe*40-k)*a)


def n2(x,y,s=1.,t=0.,a=1):
    for k in(-1,1):ball(x+19*k*s*cos(t),y+19*k*s*sin(t),25*s,'5b7fd6','1c2f66',a)
def nh3(x,y,s=1.,t=0.,a=1):
    for k in range(3):ball(x+29*s*cos(t+2.1*k),y+29*s*sin(t+2.1*k),17*s,HYD,HYDD,a)
    ball(x,y,26*s,'5b7fd6','1c2f66',a)


def cells(x,y,mx,now,a=1,lab=True):
    """A 10x10 board whose lower 26 cells are the ceiling."""
    for k in range(100):
        r,c=9-k//10,k%10;X,Y=x+34*c,y+34*r;box(X,Y,28,28,'2c5263',5,a=.7*a)
        if k<mx:box(X,Y,28,28,gold,5,4,a=a)
        z=clamp(now-k)
        if z>.02:box(X,Y,28,28,mint,5,a=z*a)


def s11():
    tower(60,190,280,430);
    for k,(x,y) in enumerate(spots(8,13,100,250,200,320,62)):
        b=wob(k,9)
        (n2 if k%4==0 else h2)(x+b[0],y+b[1],.9,g.T*.8+k)
    c,d=cue(3),cue(4);dial_=(495,290);dot(*dial_,62,'f4efe0',a=max(.3,c));dot(*dial_,62,gold,8,a=max(.3,c));t=pi*.8+pi*1.2*c+.04*sin(20*g.T);line(495,290,495+44*cos(t),290+44*sin(t),'b5402a',8,max(.3,c));txt(495,395,'300 大气压',40,gold,b=1,a=c);thermo(495,450,140,.3+.6*d,max(.3,d));txt(495,685,'500 ℃',44,coral,b=1,a=d)
    cells(660,230,26*cue(6),0);txt(827,620,'顶多 26',56,gold,b=1,a=cue(6));txt(827,690,'干等：0',50,coral,b=1,a=cue(9));tag(1310,290,'上限不高',gold,370,cue(6),62);tag(1310,450,'还不肯走',coral,370,cue(9),62)


def s12():
    f=cue(1,1.);tower(90,190,300,430,f);v=cue(2)
    for k in range(6):
        u=(g.T*.35+k/6)%1;x=170+28*(k%6)
        (n2 if k%3==0 else h2)(x,mix(215,320,clamp(u*2)),.8,g.T+k,(1-clamp(u*2-.8))*min(1,8*u))
        if u>.35:z=(u-.35)/.65;nh3(mix(240,560,ease(clamp(z*1.6-.5))),mix(530,690,clamp(z*1.8)),.95,2*g.T+k,v*min(1,6*(1-z)))
    n=26*clamp(during(2,4)*1.15);cells(660,230,26,n);txt(827,620,f'{int(n)} / 26',58,mint,b=1);tag(1310,290,'上限没变',gold,370,cue(4),62);tag(1310,450,'快多了',mint,340,cue(5),70)


def s13():
    for j,(t,q) in enumerate((('铁生锈','c8713a'),('塑料变脆','7cc4ea'),('油变味儿',OIL))):
        x=80+325*j;a=max(.35,cue(2+j));v=clamp(cue(2+j,2.2));box(x,180,290,400,'123a4d',18,a=a);box(x,180,290,400,q,18,6,a=a);txt(x+145,640,t,54,q,b=1,a=a)
        if j==0:
            with layer(x+145,380,1,.3,a):box(-15,-120,30,230,blend('b9c4ca','a5562a',.8*v),3);poly([(-15,110),(15,110),(0,155)],blend('b9c4ca','a5562a',.8*v));box(-46,-142,92,26,blend('d5dde1','a5562a',.8*v),8);[dot(-12+R[0],R[1],R[2]*v,'7a3a18') for R in [((k*7)%24,-105+19*k,5+3*(k%3)) for k in range(11)]]
        if j==1:
            with layer(x+145,390,1,-.35,a):
                e=14*v;box(-14,-150-e,28,140,'e9f2f5',10);poly([(-14,-10-e),(0,4-e),(14,-12-e),(14,-30),(-14,-30)],'e9f2f5');poly([(-14,4+e),(0,18+e),(14,2+e),(14,60+e),(-14,60+e)],'e9f2f5');poly([(46*cos(2*pi*i/24),104+e+62*sin(2*pi*i/24)) for i in range(24)],'e9f2f5');path([(-20,60+e),(0,90+e),(-8,120+e),(14,150+e)],'5b7f90',6,v)
        if j==2:
            oil(x+145,550,.72,v,0,.72,a)
            for k in range(3):path([(x+210+18*k+9*sin(i*.9+3*g.T+k),330-14*i) for i in range(7)],'b6c36a',6,.8*v*a)
    tag(1310,300,'巴不得慢',gold,370,cue(1),64);tag(1310,460,'能拖就拖',mint,370,cue(5),64)


def s14():
    stove();c=cue(2,.9);oil(330,655,.94,.25,c);b=cue(3)
    for k in range(5):
        u=g.T*.9+k*1.26;x,y=330+(190+60*b)*cos(u)*(.7+.1*k),180+(k%3)*18+18*sin(1.7*u);o2(x,y,.75,u,1-.55*b)
    z=1-clamp(cue(5,1.)*1.2);dot(770,225,58,'ffd25a',a=max(0,z));[line(770+74*cos(k*pi/4+.3*g.T),225+74*sin(k*pi/4+.3*g.T),770+104*cos(k*pi/4+.3*g.T),225+104*sin(k*pi/4+.3*g.T),'ffd25a',10,max(0,z)) for k in range(8)]
    z2=1-clamp(cue(6,1.)*1.2)
    if z2>.02:
        for q,m in(('5aa7e8',1.),('bfe3ff',.5)):[poly([(700+35*k-15*m,648),(700+35*k+15*m,648),(700+35*k,648-90*m*(1+.15*sin(9*g.T+k)))],q,a=z2) for k in range(5)]
        box(675,640,190,18,'4a5a62',5,a=z2)
    h=1.0-.3*c-.3*cue(5)-.25*cue(6);box(560,330,420,44,'0c2533',22);box(566,336,max(30,408*h),32,blend(mint,coral,h),16);txt(770,420,'变质有多快',46,g.sub,b=1)
    tag(1310,290,'少碰氧气',mint,370,cue(3),62);tag(1310,440,'放阴凉处','7cc4ea',370,cue(4),62);tag(1310,600,'离火远点',coral,370,cue(6),62)


def s15():
    v=ease(cue(6,1.2));J=(430,400);A=lambda u:(mix(430,960,u),400-165*ease(u));B=lambda u:(mix(430,960,u),400+190*ease(u))
    line(90,400,430,400,'2c5263',64);path([A(k/24) for k in range(25)],'2c5263',mix(50,78,v),max(.4,cue(4)));path([B(k/24) for k in range(25)],'2c5263',mix(50,26,v),max(.4,cue(5)))
    for k in range(18):
        u=(g.T*.16+k/18)%1;good=(k*7%18)<mix(9,15.01,v)
        if u<.36:x,y=mix(95,430,u/.36),400+12*sin(k*2);q='ffffff'
        else:w=(u-.36)/.64;x,y=(A if good else B)(w);q=blend('ffffff',mint if good else coral,w*3)
        ball(x,y,17,q,'14252e',min(1,15*u,15*(1-u)))
    txt(930,160,'好货',58,mint,b=1,a=max(.3,cue(4)));txt(930,675,'废料',58,coral,b=1,a=max(.3,cue(5)));txt(210,315,'同一锅料',48,b=1,a=max(.3,cue(3)));tag(1310,290,'抢道',gold,320,cue(2),76);tag(1310,440,'好的快',mint,340,cue(6),64);tag(1310,600,'坏的慢',coral,340,cue(7),64)


def s16():
    a,b=max(.3,cue(3)),max(.3,cue(7));box(70,160,440,500,'123a4d',20,a=a);box(70,160,440,500,gold,20,7,a=a);box(560,160,440,500,'123a4d',20,a=b);box(560,160,440,500,mint,20,7,a=b)
    watch_(290,320,105,(g.T*.12+.9*during(5,5))%1,a,gold);t=pi*.75+pi*1.5*(.35+.6*cue(5,.6)-.75*cue(6,.6));dot(290,545,48,'aab7bf',a=a);line(290,545,290+40*cos(t),545+40*sin(t),'b5402a',10,a);txt(165,545,'慢',50,'7cc4ea',b=1,a=a);txt(415,545,'快',50,coral,b=1,a=a)
    for k in range(5):
        x,y=625+72*k,520-62*k+(28 if k%2 else -12);z=b*max(.3,clamp(during(8,8)*6-k))
        with layer(x,y,.9,.75,z):poly([(15*cos(2*pi*i/16),30*sin(2*pi*i/16)) for i in range(16)],gold);dot(0,42,11,gold)
    u=clamp(during(8,8)*1.05);x,y=625+288*u,515-248*u;dot(x,y,66,'bfe6f5',a=.18*b);dot(x,y,66,GLASS,9,a=b);line(x+46,y+46,x+98,y+98,'b9855a',18,b)
    tag(1310,290,'量多快',gold,350,cue(4),68);tag(1310,450,'查步子',mint,350,cue(8),68)


def s17():
    X,W,Y=110,860,430;line(X,Y,X+W,Y,GLASS,8);
    for k in range(16):x=X+W*(.06+.88*max(0,(k-3)/12)) if k>=3 else X+W*.02*k;h=70 if k%3==0 else 36;line(x,Y,x,Y-h,GLASS,max(3,10-.5*k),.9)
    V=lambda e:.06+.88*(e-3)/12
    for t,e,i,q in(('千分之一',3,4,coral),('百万分之一',6,7,gold),('千万亿分之一',15,9,mint)):
        x=X+W*V(e);c=cue(i);d=65 if e==6 else 0;line(x,Y+14,x,Y+60+d,q,9,c);txt(x+(-60 if e==15 else 20 if e==3 else 50),Y+105+d,t,48,q,b=1,a=c)
    x=X+W*mix(.02,V(3),cue(4,.6));x=mix(mix(x,X+W*V(6),ease(cue(7,1.))),X+W*V(15),ease(cue(9,1.3)));glow(x,Y,70,gold,.8);dot(x,Y,20,'ffffff')
    P=[(X+W*k/200,230+55*sin(2*pi*(1+(x-X)/W*13)*k/200+4*g.T)) for k in range(201)];path(P,'7cc4ea',8);txt(540,690,'越往右，时间越短',48,g.sub,b=1,a=cue(6));tag(1310,300,'得看得够快',gold,390,cue(2),60);tag(1310,460,'一秒切得更碎',mint,410,cue(8),54)


def s18():
    cx,cy=540,420;a=max(.35,cue(4))
    for k in range(9):t=-.35+(pi+.7)*k/8+pi;x,y=cx+300*cos(t),cy+255*sin(t);h=cue(5)*(.5+.5*sin(5*g.T+k*2));glow(x,y,46,gold,.7*h);dot(x,y,25,'f4efe0');dot(x,y,25,gold,6)
    for s,q in((-1,'7cc4ea'),(1,coral)):
        box(cx+s*430-50,620,100,62,'8fa0aa',8,a=a)
        for k in range(7):u=(g.T*.75+k/7)%1;ball(mix(cx+s*395,cx,u),mix(630,cy,u),15,q,'14252e',a*min(1,9*u,12*(1-u)))
    flash(cx,cy,62,cue(4)*(.5+.5*sin(9*g.T)))
    for k in range(7):
        u=(g.T*.8+k/7)%1;t=-.25+(pi+.5)*((k*5)%7)/6+pi;ball(cx+290*u*cos(t),cy+245*u*sin(t),13,(mint,gold)[k%2],'14252e',cue(5)*min(1,6*u,8*(1-u)))
    txt(cx,690,'两束分子',50,b=1,a=a);tag(1310,290,'李远哲',gold,340,cue(3),74);tag(1310,450,'看碎片往哪飞','ffffff',410,cue(5),54);tag(1310,600,'1986 诺贝尔奖',mint,420,cue(6),54)


def s19():
    stove();v=.06+.5*during(2,7);c=cue(8,.9);oil(330,655,.94,v,c);cal(800,260,12+min(88,88*during(4,7)));txt(800,420,'一天天过',44,g.sub,b=1)
    for k in range(5):u=g.T*.9+k*1.26;o2(330+190*cos(u)*(.7+.1*k),180+(k%3)*18+18*sin(1.7*u),.75,u,1-.6*c)
    h=.45-.3*c-.1*cue(9);box(590,500,400,40,'0c2533',20);box(596,506,max(28,388*h),28,blend(mint,coral,h*2),14);txt(790,585,'变质有多快',44,g.sub,b=1);tag(1310,290,'该坏，是真的',coral,410,cue(3),54);tag(1310,440,'没坏，也是真的',mint,420,cue(5),52);tag(1310,600,'慢，可没停',gold,390,cue(7),60)


def s20():
    brew(230,210,280,450,.1+.9*cue(4,1.4),14,max(.35,cue(3)));watch_(790,360,125,(g.T*.25)%1,max(.35,cue(1)),gold)
    for k in range(3):z=max(.3,cue(6,.4,.25*k));bub(670+120*k,600,34,z);txt(670+120*k,672,str(k+1),48,gold,b=1,a=z)
    tag(1310,290,'快慢怎么报',gold,390,cue(2),60);tag(1310,440,'数泡，算数吗','ffffff',410,cue(7),54);qmark(1310,620,140,cue(7,.4,.3))


def poster():
    g.T=1.;stove(1,60,1000);oil(390,655,1.15,.1,0);cal(850,330,12,'天',1,1.5);[o2(390+190*cos(k*1.3),150+20*(k%2),.9,k) for k in range(4)];qmark(1330,420,240,1)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
