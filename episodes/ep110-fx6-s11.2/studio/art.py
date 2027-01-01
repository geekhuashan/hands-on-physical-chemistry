"""第 110 集（§11.2 化学反应速率的表示法）原创动画。请从本集目录运行，每镜只用镜内时间。"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from lesson import *
import model as m

PAPER_SHOTS = {3}
from math import atan,log,sqrt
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


def board(x,y,t,q,a=1,w=170):
    if a<.02:return
    line(x,y+50,x,y+130,'8a6a3a',10,a);box(x-w/2,y-52,w,104,'f4efe0',12,a=a);box(x-w/2,y-52,w,104,q,12,7,a=a);txt(x,y,t,66,'2a2420',b=1,a=a)


def s01():
    brew(400,210,280,450,clamp(.15+cue(3,1.2)));a,b=cue(4),cue(6);person(190,670,VIN,max(.3,a),0.,1.35);person(900,670,'7cc4ea',max(.3,b),0.,1.35)
    board(190,290,'少 4',VIN,cue(5));board(900,290,'多 2','7cc4ea',cue(7));txt(190,715,'盯着醋酸',44,VIN,b=1,a=a);txt(900,715,'盯着气',44,'7cc4ea',b=1,a=b);txt(540,705,'每秒',44,g.sub,b=1,a=cue(5))
    tag(1310,290,'同一杯','ffffff',340,cue(8),64);tag(1310,440,'谁数错了',gold,370,cue(9),62);qmark(1310,620,140,cue(9,.4,.3))


def s02():
    c=ease(cue(3,1.3));
    for x,s in((70,1),(325,2)):
        with layer(x+75,300,1.,.6*c,1-.6*c):brew(-75,-90,150,220,.8,6,1,s)
    brew(600,320,430,340,.15+.85*c,16,max(.35,c),5) if c>.05 else brew(600,320,430,340,0,16,.35,5);txt(815,705,'大盆',54,b=1,a=max(.35,c))
    txt(815,250,'气 ×2',66,GAS,b=1,a=cue(5));txt(270,500,'两杯',54,b=1)
    if c<.6:arr(490,300,585,300,gold,10,1-c)
    for i,(t,y) in enumerate((('快一倍',230),('一样快',370),('慢了',510))):tag(1310,y,t,'ffffff',340,cue(7+i),62)
    qmark(1310,645,110,cue(10,.4))


def s03():
    def right():
        watch_(1050,400,105,(g.T*.25)%1,1,'8a4a28')
        for k in range(6):u=(g.T*.35+k/6)%1;r=14+14*u;x=1310+40*sin(k*2.1+2*g.T);y=mix(570,250,u);dot(x,y,r,'5b9fc4',6,a=min(1,8*u,8*(1-u)))
        txt(1170,650,'快慢怎么报数',50,'8a4a28',b=1,a=cue(3))
    signpost('§11.2','反应速率的表示法','第六版下册　第 170–174 页','',right)


def s04():
    z=ease(cue(5,1.1));m=ease(cue(3,1.1));d=mix(150,0,m)
    if z<.97:
        with layer(opacity=1-z):
            if m<.95:bub(510-d,410,90);bub(510+d,410,90)
            if m>.9:bub(510,410,90*mix(1.1,1.26,clamp((m-.9)*10)))
            txt(510,620,'2 个' if m<.9 else '1 个',72,gold,b=1,a=cue(2))
    if z>.02:
        R=300*mix(.35,.8,z);bub(510,385,R,z);n=int(260*cue(6,1.4))+20
        for k in range(n):
            q=Random(k);t,r=q.uniform(0,2*pi),R*.93*sqrt(q.random());w=wob(k,5);dot(510+r*cos(t)+w[0],385+r*sin(t)+w[1],6,gold if k%3 else 'ffffff',a=z)
        txt(510,685,'1 毫米',54,b=1,a=z)
    tag(1310,290,'泡不能数',coral,370,cue(2),62);tag(1310,450,'1 亿亿个分子',gold,400,cue(6),58)


def acid(x,y,s=1.,a=1):box(x-46*s,y-32*s,92*s,64*s,VIN,20*s,a=a);box(x-46*s,y-32*s,92*s,64*s,'7a5a1a',20*s,5,a=a);txt(x,y,'醋酸',int(36*s),'3a2a10',b=1,a=a)
def soda(x,y,s=1.,a=1):box(x-46*s,y-46*s,92*s,92*s,SODA,10*s,a=a);box(x-46*s,y-46*s,92*s,92*s,'8a8478',10*s,5,a=a);txt(x,y,'碱',int(50*s),'3a352c',b=1,a=a)
def co2(x,y,s=1.,a=1):
    for d in(-44,44):ball(x+d*s,y,28*s,OXY,OXYD,a)
    ball(x,y,30*s,'4a545b','aab4ba',a)


def s05():
    a=cue(5);box(80,170,930,420,'123a4d',26,a=.35+.5*a);dashed_box(80,170,930,420,gold,8,a,26);c=ease(cue(4,.9))
    for k in range(2):acid(210+wob(k,4)[0],300+150*k,1.35,max(.25,cue(2,.5,.2*k)))
    txt(345,375,'+',80,b=1);soda(480,375,1.3,max(.25,cue(3)));arr(585,375,710,375,mint,14,max(.3,c));u=(g.T*.6)%1;dot(mix(590,680,u),375,10,'ffffff',a=c);co2(850,375-12*abs(sin(2*g.T)),1.35,max(.2,c))
    for x,t,i in((210,'×2',2),(480,'×1',3),(850,'×1',4)):txt(x,545,t,56,b=1,a=cue(i))
    txt(545,660,'= 1 份反应',70,gold,b=1,a=cue(6));tag(1310,300,'按套数',gold,350,cue(1),66);tag(1310,460,'1 套，1 份','ffffff',370,cue(5),60)


def s06():
    for y,n,d,i,q,f in((285,4,2,1,VIN,acid),(530,2,1,4,'7cc4ea',co2)):
        a=max(.25,cue(i));f(175,y,1.1,a);txt(365,y,f'少 {n}' if n==4 else f'多 {n}',74,q,b=1,a=a);b=cue(i+1);txt(520,y,'÷',74,b=1,a=b);txt(630,y,str(d),84,b=1,a=b);c=cue(i+2);txt(750,y,'=',74,b=1,a=c)
        for k in range(2):box(835+105*k,y-46,90,92,gold,12,a=cue(i+2,.4,.2*k))
        txt(930,y+92,'2 份',50,gold,b=1,a=c)
    dash(80,410,1040,410,GLASS,5,.5);glow(930,410,150,gold,.35*cue(6));tag(1310,290,'谁也没数错',mint,390,cue(7),58);tag(1310,450,'是没除',gold,360,cue(8),66)


def s07():
    Y=600;c=ease(cue(6,1.));v=.2+.8*during(1,3);H=330*(.82+.18*sin(1.2*g.T)) 
    for x,n,q,t,i in((130,1,'b98ae0','五氧化二氮',4),(440,1,coral,'四氧化二氮',4),(750,.5*(1+c),OXY,'氧气',5)):
        a=max(.35,cue(i)) if cue(4)<.9 or i==5 else 1;h=H*n;box(x,Y-h,200,h,q,8,a=a);txt(x+100,Y+50,t,46,q,b=1,a=a)
        if i==5:box(x,Y-H*.5,200,H*.5,'ffffff',8,5,a=.6*c)
    line(100,Y,980,Y,GLASS,7);dash(110,Y-H,980,Y-H,gold,6,max(.3,c));txt(850,Y-H-60,'×2',84,gold,b=1,a=cue(6));txt(230,165,'每秒变多少',44,g.sub,b=1);tag(1310,280,'反应进度',gold,370,cue(2),66);tag(1310,430,'谁数都一样',mint,380,cue(3),60);tag(1310,580,'氧气得 ×2',coral,380,cue(6),60)


def s08():
    brew(110,300,230,340,.9,5,1,1);txt(225,690,'1 升',58,b=1,a=max(.3,cue(3)));brew(520,300,470,340,1.,10,1,5);txt(755,690,'2 升',58,b=1,a=max(.3,cue(3)));c=cue(4)
    dash(755,290,755,290+340*c,gold,9,c);txt(225,235,'2',90,gold,b=1,a=cue(2))
    if c<.6:txt(755,235,'4',90,gold,b=1,a=cue(2)*(1-c))
    for x in(637,873):txt(x,235,'2',90,gold,b=1,a=clamp(2*c-.6))
    tag(1310,280,'气 ×2，水 ×2','ffffff',400,cue(3),56);tag(1310,430,'每升一样多',mint,390,cue(5),60);tag(1310,590,'一样快',gold,360,cue(7),76)


def s09():
    for x,t,s,i,q in((90,'几份','做了',3,gold),(405,'几秒','用了',4,mint),(720,'几升','摊在',5,'7cc4ea')):
        c=cue(i,.7);a=max(.35,c);box(x,190,280,330,'123a4d',20,a=a);box(x,190,280,330,q,20,7,a=a);txt(x+140,450,t,62,q,b=1,a=a);X,Y=x+140,310
        if i==3:
            for k in range(4):box(X-64+66*(k%2),Y-64+66*(k//2),58,58,gold,8,a=c*(.65+.35*sin(3*g.T+k)))
        if i==4:watch_(X,Y+6,62,(g.T*.3)%1,c)
        if i==5:brew(X-70,Y-85,140,150,.8,4,c,2)
    txt(545,620,'份 ÷ 秒 ÷ 升 = 快慢',62,b=1,a=cue(5,.5,.5));tag(1310,290,'说三件事',gold,370,cue(2),66);txt(1310,430,'少一件对不上',48,g.sub,b=1,a=cue(5))


def s10():
    c=ease(cue(4,1.));d=ease(cue(6,1.));n=0
    for k in range(40):
        row,col=k%4,k//4;X=110+88*col;Y=230+88*row;A=1 if col==0 else 1-.85*c;B=1 if row<2 else 1-.85*d;a=cue(3,.8,.01*k)*A*B;box(X,Y,74,74,gold,10,a=a);n+=1
        if col==0 and row<2 and d>.5:glow(X+37,Y+37,60,gold,.3+.2*sin(4*g.T))
    txt(545,160,'10 秒，40 份' if c<.5 else ('1 秒，4 份' if d<.5 else '1 秒，1 升，2 份'),58,b=1,a=cue(3));txt(300,650,'÷ 10 秒',56,mint,b=1,a=cue(4));txt(640,650,'÷ 2 升',56,'7cc4ea',b=1,a=cue(6));txt(900,650,'= 2',76,gold,b=1,a=cue(7));tag(1310,300,'40','ffffff',260,cue(3),80);tag(1310,440,'4',mint,260,cue(5),90);tag(1310,590,'2',gold,260,cue(7),110)


def s11():
    v=during(2,5);brew(90,200,290,460,max(.06,(1-v)**1.6) if cue(2)>.02 else .03,18);X,Y,W,H=500,610,530,410;frame_(X,Y,W,H,'过了多久','一共冒了多少');n=int(60*v);f=lambda u:1-E(-3.6*u)
    if n>0:path([(X+W*k/60,Y-H*.95*f(k/60)) for k in range(n+1)],mint,12);dot(X+W*v,Y-H*.95*f(v),17,'ffffff')
    for k in range(4 if v<.3 else 2 if v<.7 else 1):u=(g.T*(1.2-.7*v)+k/4)%1;bub(X+W*v+30+10*k,Y-H*.95*f(v)-70*u,9,min(1,6*(1-u))*.8)
    tag(1310,300,'刚开头：猛',gold,380,cue(3),60);tag(1310,460,'后来：零星','8fb7c9',380,cue(5),60)


def s12():
    f=lambda u:1-E(-3.*u);z1,z2=ease(cue(2,1.)),ease(cue(3,1.));c0=.42
    for j,(x,w,z) in enumerate(((70,.5,1),(400,.13,z1),(730,.025,z2))):
        if z<.02:continue
        box(x,210,300,320,'0f2f40',16,a=z);lo,hi=c0-w,c0+w;a0,a1=f(max(0,lo)),f(hi);P=[]
        for k in range(41):u=max(0,lo)+(hi-max(0,lo))*k/40;P.append((x+22+256*k/40,505-270*(f(u)-a0)/(a1-a0)))
        path(P,mint,13,z);box(x,210,300,320,GLASS if j<2 else gold,16,7,a=z)
        if j<2:
            nz=(z1,z2)[j];i0=(.42-.13-0)/.92 if j==0 else (.13-.025)/.26;i1=(.42+.13)/.92 if j==0 else (.13+.025)/.26;A,B=P[int(40*i0)],P[min(40,int(40*i1)+1)];box(A[0]-8,B[1]-10,B[0]-A[0]+16,A[1]-B[1]+20,gold,6,6,a=max(.5,nz));arr(x+304,370,x+328,370,gold,9,nz)
        else:
            s=cue(5);line(P[2][0],P[2][1],P[38][0],P[2][1],gold,8,s);line(P[38][0],P[2][1],P[38][0],P[38][1],gold,8,s);u=.5+.5*sin(2*g.T);q=P[int(40*u)];dot(*q,13,'ffffff')
        txt(x+150,585,('弯的','还弯','直了')[j],56,(mint,mint,gold)[j],b=1,a=z if j<2 else cue(4))
    tag(1310,300,'有多陡',gold,350,cue(5),66);tag(1310,460,'那一刻的快慢',mint,410,cue(6),56)


def s13():
    X,Y,W,H=120,610,900,430;frame_(X,Y,W,H,'过了多久','一共做了多少');f=lambda u:1-E(-2.6*u);path([(X+W*k/60,Y-H*.9*f(k/60)) for k in range(61)],mint,11);t=atan(H*.9*2.6/W)
    c=cue(1,.9)
    with layer(X,Y,1,-t,c):box(-10,-62,370,52,'f3dfae',5);[line(10+32*k,-12,10+32*k,-12-(24 if k%5==0 else 13),'6d5630',4) for k in range(11)]
    dot(X,Y,19,gold);glow(X,Y,60+12*sin(4*g.T),gold,.8);m=cue(5)
    for k in range(16):
        x,y=spots(91,16,560,330,420,230,54)[k];w=wob(k,7);z=clamp(((x-X)/W*1.6-.5)*2)*m;ball(x+w[0],y+w[1],17,coral,'5a1a10',z)
    txt(480,665,'做出来的掺进来了',46,coral,b=1,a=m);tag(1310,290,'初速',gold,300,cue(3),84);tag(1310,450,'最干净',mint,350,cue(6),64)


def fire(x,y,s,f):
    """A pile of wood; f 0 smoke only, 1 roaring."""
    for k in range(3):u=(g.T*.3+k/3)%1;dot(x+30*sin(2*u*pi+k)*s,y-(90+230*u)*s,(16+26*u)*s,'9fb0b8',a=.35*(1-u)*(1-.6*f))
    if f>.03:
        for q,m in(('ff7f3a',1.),('ffc04a',.62),('fff0a8',.3)):
            P=[(x-110*m*s*(.4+.6*f),y-20*s)]
            for k in range(7):h=(330*f*m*(1-abs(k-3)/4.2)+20)*(1+.14*sin(9*g.T+k*2.1));P+=[(x+(-90+30*k)*m*s*(.4+.6*f),y-(20+h)*s),(x+(-75+30*k)*m*s*(.4+.6*f),y-(20+h*.62)*s)]
            poly(P+[(x+110*m*s*(.4+.6*f),y-20*s)],q)
    for t in(-.35,.35,0):line(x-130*s*cos(t),y+10*s-130*s*sin(t)*.5,x+130*s*cos(t),y+10*s+130*s*sin(t)*.5,'6d4428',34*s);line(x-125*s*cos(t),y+4*s-125*s*sin(t)*.5,x+125*s*cos(t),y+4*s+125*s*sin(t)*.5,'8f5e38',10*s)


def s14():
    X,Y,W,H=100,610,520,410;frame_(X,Y,W,H,'过了多久','一共做了多少');f=lambda u:1/(1+E(-13*(u-.5)));v=during(2,5) if cue(2)>.01 else .0;n=int(60*v)
    if n>0:path([(X+W*k/60,Y-H*.95*f(k/60)) for k in range(n+1)],coral,12);dot(X+W*v,Y-H*.95*f(v),17,'ffffff')
    for u,t,i in((.16,'没动静',2),(.38,'越走越快',3),(.84,'到顶了',4)):txt(X+W*u+(-50 if i==3 else 0),Y-H*.95*f(u)-(40 if i!=3 else 120),t,44,gold,b=1,a=cue(i))
    fire(850,620,.95,clamp(min(.95,f(v))));tag(1310,300,'慢热',coral,320,cue(1),76);tag(1310,460,'得先引着',gold,370,cue(7),62)


def s15():
    brew(80,230,270,420,.8,12);c=ease(cue(3,1.3));d=ease(cue(4,.9));x=mix(300,620,c);y=mix(400,330,sin(pi*c/2));a=cue(3)
    line(x+30,y,x+190,y-130,'c9d3d8',13,a);poly([(x-52+104*k/12,y+(0 if k in(0,12) else 42*sin(pi*k/12))) for k in range(13)],VIN,a=a*(1-d));path([(x-54*cos(pi*k/12),y+44*sin(pi*k/12)) for k in range(13)],'c9d3d8',9,a)
    bx=520;box(bx,440,250,210,'bfe6f5',14,a=.28);box(bx,440,250,210,GLASS,14,7)
    for k,(X,Y) in enumerate(spots(93,9,bx+40,490,170,130,46)):
        with layer(X,Y,1,k*.7):box(-22,-22,44,44,'e8f8ff',7,a=.85);box(-22,-22,44,44,'9fd0e6',7,4)
    box(bx+80,500,90,110*d+.1,VIN,10,a=.9*d);txt(bx+125,690,'冰住',54,'bfe6f5',b=1,a=cue(4))
    for k in range(4):
        z=cue(6,.5,.25*k);X=840+62*k;box(X,300,42,230,'0c2533',20,a=max(.25,z));h=190*(.28+.2*k);box(X+6,522-h*z,30,h*z+.1,coral,12,a=z);box(X,300,42,230,GLASS,20,5,a=max(.3,z));txt(X+21,570,f'{k+1}',42,b=1,a=max(.3,z))
    txt(933,655,'慢慢数',50,coral,b=1,a=cue(6));tag(1310,300,'舀 1 勺','ffffff',350,cue(3),62);tag(1310,450,'赶紧冰住','bfe6f5',370,cue(4),62);tag(1310,600,'再数',coral,300,cue(6),66)


def s16():
    brew(70,230,250,420,.8,10)
    for j,(t,q,i,f) in enumerate((('颜色',coral,4,lambda u:E(-2.5*u)),('压力',gold,5,lambda u:1-E(-2.5*u)),('导电',mint,6,lambda u:.25+.6*u**.5))):
        y=245+175*j;a=max(.25,cue(i));line(322,420,400,y,q,6,a);dot(470,y,62,'f4efe0',a=a);dot(470,y,62,q,8,a=a);w=(g.T*.16)%1;t_=pi+pi*f(w);line(470,y+14,470+46*cos(t_),y+14+46*sin(t_),'b5402a',7,a);txt(595,y,t,50,q,b=1,a=a);X,W=680,350;line(X,y+62,X+W,y+62,GLASS,5,a);n=int(50*w)
        if n>0:path([(X+W*k/50,y+58-112*f(k/50)) for k in range(n+1)],q,9,a)
        dot(X+W*w,y+58-112*f(w),11,'ffffff',a=a)
    tag(1310,300,'不动它，光看',gold,410,cue(3),56);tag(1310,460,'一路记下来','ffffff',390,cue(7),58)


def s17():
    a=cue(4);y=400
    for s in(-1,1):
        q=(coral,'7cc4ea')[s>0]
        line(90,y+s*190,270,y+s*12,'24505f',62,max(.55,a))
        for k in range(5):u=(g.T*.8+k/5)%1;ball(mix(90,265,u),y+s*mix(190,14,u),16,q,'14252e',a*min(1,8*u))
    box(262,y-46,780,92,'24505f',10,a=max(.55,a));N=26
    for k in range(N):u=k/N;box(266+770*u,y-40,770/N+1,80,blend('3a5c74','f0b030',1-E(-3.2*u)),0,a=cue(5,1.,.02*k)*.95)
    for k in range(9):u=(g.T*.28+k/9)%1;w=wob(k,7);ball(280+740*u,y+w[1]*2.4,13,blend('ffffff','f0b030',1-E(-3.2*u)),'14252e',cue(5)*min(1,10*u,10*(1-u)))
    line(262,y-46,1042,y-46,GLASS,7,max(.55,a));line(262,y+46,1042,y+46,GLASS,7,max(.55,a));c=cue(6)
    for k in range(4):X=300+235*k;line(X,y+58,X,y+92,gold,7,c);txt(X,y+128,f'{k} 毫秒',44,gold,b=1,a=cue(7,.5,.12*k))
    txt(650,250,'离碰头越远，做得越久',50,b=1,a=c);flash(266,y,70,cue(4)*.5*(.6+.4*sin(8*g.T)));tag(1310,290,'管子里碰头','ffffff',390,cue(4),58);tag(1310,440,'往前流',mint,340,cue(5),64);tag(1310,600,'远近 = 早晚',gold,400,cue(7),58)


def s18():
    for x,i,t in((110,3,'1 克'),(600,4,'1 块表面')):
        a=max(.25,cue(i))
        if i==3:
            box(x+20,560,340,40,'8fa0aa',10,a=a);box(x+150,520,80,44,'6b7a83',4,a=a);box(x+50,496,280,26,'c9d3d8',12,a=a)
            for k in range(15):ball(x+95+48*(k%5 if k<5 else (k-5)%4+.5 if k<9 else (k-9)%3+1 if k<12 else (k-12)%2+1.5 if k<14 else 2),474-40*(0 if k<5 else 1 if k<9 else 2 if k<12 else 3 if k<14 else 4),23,'8a7f78','3a332e',a)
        else:
            poly([(x+40,560),(x+110,450),(x+390,450),(x+320,560)],'a7b3ba',a=a);poly([(x+40,560),(x+320,560),(x+320,596),(x+40,596)],'75838c',a=a);poly([(x+320,560),(x+390,450),(x+390,486),(x+320,596)],'5c6a73',a=a);path([(x+40,560),(x+110,450),(x+390,450),(x+320,560),(x+40,560)],gold,7,a)
        for k in range(6):u=(g.T*.45+k/6)%1;bub(x+(190 if i==3 else 210)+34*(k-2.5),mix(300 if i==3 else 440,170,u) if i==3 else mix(500,190,u),9+9*u,a*min(1,8*u,8*(1-u)))
        txt(x+(190 if i==3 else 205),665,t,58,gold,b=1,a=a)
    tag(1310,290,'不摊给几升','ffffff',390,cue(2),58);tag(1310,450,'摊给催化剂',gold,390,cue(3),60)


def s19():
    brew(400,210,280,450,.9);f=cue(5,.8);person(190,670,VIN,1,0.,1.35);person(900,670,'7cc4ea',1,0.,1.35)
    for x,n,q,s in((190,'少 4',VIN,'4 ÷ 2'),(900,'多 2','7cc4ea','2 ÷ 1')):
        with layer(x,290,1.):board(0,0,n if f<.5 else '2',q if f<.5 else gold,1)
        txt(x,185,s,52,gold,b=1,a=cue(5))
    txt(190,715,'盯着醋酸',44,VIN,b=1);txt(900,715,'盯着气',44,'7cc4ea',b=1);tag(1310,290,'都没数错',mint,370,cue(4),62);tag(1310,440,'各自除一下','ffffff',380,cue(5),58);tag(1310,600,'同一个快慢',gold,390,cue(6),60)


def s20():
    a=max(.3,cue(4));bag(110,150,a);txt(300,300,'配料',46,'7a4f22',b=1,a=a)
    for k,t in enumerate(('面粉','水','酵母','盐')):txt(300,370+62*k,t,48,'3a2a24',b=1,a=cue(4,.5,.15*k))
    b=max(.3,cue(5));box(590,190,440,460,'123a4d',18,a=b);dashed_box(590,190,440,460,GLASS,6,b,18);txt(810,250,'做法',54,gold,b=1,a=b)
    for k,t in enumerate(('揉面','发面')):
        c=cue(5+k);w=10*sin(3*g.T+k*2);box(660,320+130*k+w*.3,300,88,'e7c98f',16,a=c);txt(810,364+130*k+w*.3,t,54,'3a2a24',b=1,a=c);txt(620,364+130*k,'?',60,coral,b=1,a=c)
    tag(1310,280,'快慢会报了',mint,390,cue(1),58);tag(1310,430,'先走哪一步',gold,390,cue(3),60);qmark(1310,600,150,cue(6,.4))


def poster():
    g.T=1.;brew(380,170,330,520,1.);person(170,700,VIN,1,0,1.5);person(920,700,'7cc4ea',1,0,1.5);board(170,270,'少 4',VIN,1,190);board(920,270,'多 2','7cc4ea',1,190);qmark(1330,420,240,1)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
