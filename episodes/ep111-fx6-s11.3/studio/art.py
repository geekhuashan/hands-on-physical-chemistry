"""第 111 集（§11.3 化学反应的速率方程）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


def s01():
    bag(110,150);txt(300,300,'配料',46,'7a4f22',b=1)
    for k,t in enumerate(('面粉','水','酵母','盐')):c=cue(3+k);txt(300,370+62*k,t,48,'3a2a24',b=1,a=c)
    a=max(.3,cue(8));box(590,190,440,460,'123a4d',18,a=a);dashed_box(590,190,440,460,GLASS,6,a,18);txt(810,250,'做法',54,gold,b=1,a=a)
    for k,t in enumerate(('揉面','发面')):
        c=cue(9+k);w=10*sin(3*g.T+k*2);box(660,320+130*k+w*.3,300,88,'e7c98f',16,a=c);txt(810,364+130*k+w*.3,t,54,'3a2a24',b=1,a=c);txt(620,364+130*k,'?',60,coral,b=1,a=c)
    txt(810,595,'没写',52,coral,b=1,a=a);tag(1310,270,'放了什么：有',mint,390,cue(7),54);tag(1310,410,'先做什么：没有',coral,410,cue(8),52);tag(1310,540,'方程式呢','ffffff',340,cue(11),60);qmark(1310,650,90,cue(12,.4))


def s02():
    c=ease(cue(4,1.))
    for j in range(3):
        y=250+150*j;b=wob(j,5);pairm('H','H',150+b[0],y+b[1],1.15,.4*j)
        d=wob(j+4,5);pairm('C','C',370+d[0],y+d[1],1.15,.5*j)
        d=wob(j+8,5);pairm('C','C',mix(370,520,c)+d[0],y+20+d[1],1.15,-.4*j,c)
    arr(640,400,770,400,mint,14);u=(g.T*.5)%1;dot(mix(650,740,u),400,10,'ffffff')
    for j in range(3):
        b=wob(j+12,5);pairm('C','H',845+b[0],250+150*j+b[1],1.05,.3*j,max(.4,cue(2)));pairm('C','H',965+b[1],250+150*j+b[0],1.05,-.3*j,max(.4,cue(2)))
    txt(150,670,'氢气',50,b=1);txt(mix(370,445,c),670,'氯气 ×2' if c>.5 else '氯气',50,CHL,b=1);txt(905,670,'氯化氢',50,b=1,a=max(.4,cue(2)))
    for i,(t,y) in enumerate((('老样子',230),('1.4 倍',370),('2 倍',510))):tag(1310,y,t,'ffffff',340,cue(7+i),62)
    qmark(1310,645,110,cue(10,.4))


def s03():
    def right():
        n=(g.T*1.3)%7
        for k in range(6):
            x=890+92*k;y=470-34*k+(26 if k%2 else -26);a=.25+.75*clamp(n-k)
            with layer(x,y,1.,1.1,a):dot(0,0,24,'8a5a2a');box(-15,18,30,36,'8a5a2a',14);[dot(-20+10*j,-30+2*abs(j-2),6,'8a5a2a') for j in range(5)]
        txt(1150,640,'没写出来的步子',48,'8a4a28',b=1,a=cue(4))
    signpost('§11.3','化学反应的速率方程','第六版下册　第 174–177 页','',right)


def recipe(y,k,a=1,s=1.,x=0):
    pairm('H','H',x+190,y,s,0,a);txt(x+290,y,'+',58,b=1,a=a);pairm(k,k,x+400,y,s,0,a);arr(x+500,y,x+620,y,mint,10,a);pairm(k,'H',x+730,y,s,0,a);pairm(k,'H',x+870,y,s,0,a)


def s04():
    for k,y,i,n in(('I',230,2,'碘'),('C',400,3,'氯'),('B',570,4,'溴')):
        c=max(.22,cue(i));box(70,y-70,960,140,'123a4d',16,a=.7*c);recipe(y,k,c,1.1,45);u=(g.T*.6)%1;dot(mix(550,645,u),y,8,'ffffff',a=c);txt(120,y,n,50,(HAL[k][0] if k!='B' else 'e08a5a'),b=1,a=c)
    dash(70,690,1030,690,gold,6,cue(5));tag(1310,290,'一个样',gold,350,cue(5),68);tag(1310,450,'1 份加 1 份','ffffff',380,cue(6),58);tag(1310,600,'出来 2 份','ffffff',380,cue(7),58)


def s05():
    for j,(k,n,i,t) in enumerate((('I',2,3,'碘'),('C',4,5,'氯'),('B',5,7,'溴'))):
        x=90+325*j;q=HAL[k][0] if k!='B' else 'd9774a';box(x,150,290,540,'123a4d',16,a=.75);box(x,150,290,540,q,16,5);pairm('H','H',x+70,215,.9);txt(x+130,215,'+',44,b=1);pairm(k,k,x+205,215,.9);c=cue(i+1,1.)
        for m in range(n):
            z=clamp(c*(n+.5)-m);w=(g.T*.9+m*.3)%1
            if z>.02:box(x+30,285+62*m,230*z,46,q,8,a=.85);dot(x+45+200*w,308+62*m,8,'ffffff',a=z)
        txt(x+145,640,f'{n} 步',62,q,b=1,a=c)
    tag(1330,300,'里头差得远',coral,370,cue(2),56);tag(1330,470,'外头是总账',gold,370,cue(10),56)


def s06():
    v=ease(cue(2,1.2));m=ease(cue(6,1.2));d=mix(20,170,v)*(1-m)+62*m;y=390;done=clamp((cue(7,.9)-.2)*1.4)
    for k in(-1,1):one('I',540+k*(d+130*done),y,1.7,1,v>.6 and m<.9)
    hy=mix(160,y,m);a=max(.25,cue(5))
    for k in(-1,1):one('H',540+k*(mix(16,22,m)+done*218) ,hy,1.6,a)
    flash(540,y,210,clamp(1-abs(m-.95)*14)*(1-done)*.9)
    txt(540,600,'碘分子' if v<.5 else ('两个碘原子' if m<.5 else ('三个凑一块儿' if done<.5 else '两个碘化氢')),58,gold if m>.5 else 'c9a6f5',b=1);tag(1310,290,'第 1 步：拆','c9a6f5',380,cue(2),60);tag(1310,450,'第 2 步：凑',gold,380,cue(6),60);txt(1310,590,'外头的方程式不写',42,g.sub,b=1,a=cue(7))


def s07():
    a=cue(5);box(110,150,880,540,'0f2f40',22,a=.8*a);dashed_box(110,150,880,540,gold,8,a,22);txt(550,650,'总反应',60,gold,b=1,a=a)
    for k in range(3):
        c=1 if k==0 else cue(4,.5,.25*(k-1));x=mix(550,270+280*k,ease(cue(4,.8))) if k==0 else 270+280*k;s=mix(1.45,1.,ease(cue(4,.8))) if k==0 else 1
        with layer(x,370,s,opacity=c):
            box(-120,-130,240,250,'1d5063',18);box(-120,-130,240,250,mint,18,5);u=(g.T*.6+k*.3)%1;z=clamp(abs(2*u-1)*1.15-.15)
            l,r=(('C','H'),('I','I'),('B','H'))[k];one(l,-22-62*z,-30,1.1);one(r,18+62*z,-30,1.1);flash(0,-30,80,1-z*5) if z<.2 else None;txt(0,80,'一小步',42,mint,b=1)
    tag(1310,300,'碰一下就成','ffffff',390,cue(2),58);tag(1310,450,'基元反应',mint,370,cue(3),64);tag(1310,600,'总反应',gold,350,cue(5),64)


def s08():
    n1=3 if (g.T%4)<2 or cue(4)<.9 else 5;n2=4
    for x,n,q,e,i in((90,n1,coral,'5a1a10',3),(480,n2,'7cc4ea','1b3c55',3)):
        box(x,170,300,270,'123a4d',16);box(x,170,300,270,GLASS,16,6)
        for k in range(n):w=wob(k+x,9);ball(x+70+80*(k%3)+w[0],240+105*(k//3)+w[1],28,q,e)
    c=cue(4);txt(435,305,'×',96,gold,b=1,a=c);txt(240,540,str(n1),110,coral,b=1,a=max(.3,c));txt(435,540,'×',90,gold,b=1,a=c);txt(630,540,str(n2),110,'7cc4ea',b=1,a=max(.3,c));txt(780,540,'=',90,b=1,a=c);h=18*n1*n2*c;box(880,640-h,120,h+.1,mint,6);txt(940,640-h-42,'快慢',48,mint,b=1,a=c)
    line(860,640,1020,640,GLASS,7);tag(1310,280,'谁碰，乘谁',gold,390,cue(4),62);tag(1310,450,'质量作用定律',mint,400,cue(5),54)


def s09():
    d=ease(cue(5,1.1));R=[(190,210+mix(190,88,d)*k) for k in range(3)]+[(190,210+88*(k+3)) for k in range(3)];B=[(700,210+145*k) for k in range(4)];v=cue(4,1.2);n=0
    for i in range(6):
        for j in range(4):
            w=clamp(v*13-(4*i+j)) if i<3 else clamp(cue(6,1.)*13-(4*(i-3)+j))*d
            if w>.02:line(*R[i],mix(R[i][0],B[j][0],w),mix(R[i][1],B[j][1],w),gold,4,.75);n+=w>.5
            u=(g.T*.8+.13*i+.21*j)%1
            if w>.9:dot(mix(R[i][0],B[j][0],u),mix(R[i][1],B[j][1],u),6,'ffffff')
    for i,(x,y) in enumerate(R):ball(x,y,mix(40,32,d),coral,'5a1a10',cue(2) if i<3 else d)
    for x,y in B:ball(x,y,38,'7cc4ea','1b3c55',cue(3))
    txt(900,370,str(n),130,gold,b=1,a=cue(4));txt(900,470,'对',56,b=1,a=cue(4));tag(1310,290,'3 × 4 = 12','ffffff',390,cue(4),60);tag(1310,460,'6 × 4 = 24',gold,390,cue(6),60)


def watch_(x,y,r,v,a=1,q=mint):
    if a<.02:return
    box(x-13,y-r-28,26,26,'aab7bf',5,a=a);dot(x,y,r,'f4efe0',a=a);dot(x,y,r,q,9,a=a)
    for k in range(12):t=2*pi*k/12;line(x+.8*r*cos(t),y+.8*r*sin(t),x+.9*r*cos(t),y+.9*r*sin(t),'6d5630',4,a)
    t=2*pi*v-pi/2;line(x,y,x+.68*r*cos(t),y+.68*r*sin(t),'b5402a',8,a);dot(x,y,9,'3a2a24',a=a)


def s10():
    a=max(.3,cue(2));box(90,190,390,250,'1d5063',18,a=a);box(90,190,390,250,mint,18,6,a=a);u=(g.T*.6)%1;z=clamp(abs(2*u-1)*1.15-.15);one('C',260-70*z,290,1.25,a);one('H',310+70*z,290,1.25,a);txt(285,395,'一小步',50,mint,b=1,a=a);c=cue(2);path([(235,540),(275,580),(350,490)],mint,18,c)
    a=max(.3,cue(3));dashed_box(600,190,410,250,gold,7,a,18);pairm('H','H',670,290,.9,0,a);txt(735,290,'+',44,b=1,a=a);pairm('B','B',805,290,.9,0,a);arr(860,290,915,290,mint,8,a);pairm('B','H',962,290,.8,0,a);txt(805,395,'总反应',50,gold,b=1,a=a);c=cue(4)
    if c>.02 and cue(5)<.5:line(760,500,850,590,coral,18,c);line(850,500,760,590,coral,18,c)
    watch_(805,570,72,(g.T*.35)%1,cue(5));tag(1310,290,'能照着乘',mint,370,cue(2),60);tag(1310,450,'不能照着乘',coral,390,cue(4),58);tag(1310,600,'得动手量',gold,370,cue(5),60)


def dial(x,y,r,v,q,a=1):
    """Speed gauge, 0..2.5 times."""
    A=lambda s:pi+pi*s/2.5;path([(x+r*cos(A(2.5*k/40)),y+r*sin(A(2.5*k/40))) for k in range(41)],GLASS,10,a)
    for s in(0,1,2):t=A(s);line(x+.84*r*cos(t),y+.84*r*sin(t),x+r*cos(t),y+r*sin(t),GLASS,6,a);txt(x+.66*r*cos(t),y+.66*r*sin(t)-(8 if s==0 else 0),str(s),36,g.sub,b=1,a=a)
    t=A(v+.03*sin(7*g.T));line(x,y,x+.78*r*cos(t),y+.78*r*sin(t),q,10,a);dot(x,y,14,q,a=a)


def s11():
    for x,i,e,v,n,q in((220,1,1,1.,'原来','ffffff'),(560,2,3,2.,'氢气 ×2',ice),(900,4,5,1.414,'氯气 ×2',CHL)):
        a=max(.25,cue(i));s=mix(1.,v,ease(cue(e,.9)));dial(x,340,135,s,gold,a);txt(x,410,f'{s:.1f}' if v!=1 else '1',76,gold,b=1,a=max(.25,cue(e)))
        for j in range(2 if i>1 else 1):
            if i==2:pairm('H','H',x-90+j*70,520,1.,0,a);pairm('C','C',x+85,520,.95,0,a) if j==0 else None
            elif i==4:pairm('H','H',x-110,520,1.,0,a) if j==0 else None;pairm('C','C',x-15+j*110,520,.95,0,a)
            else:pairm('H','H',x-55,520,1.,0,a);pairm('C','C',x+50,520,.95,0,a)
        txt(x,620,n,52,q,b=1,a=a)
    tag(1310,290,'氢气：快 1 倍',ice,400,cue(3),54);tag(1310,450,'氯气：1.4 倍',CHL,400,cue(5),56);txt(1310,590,'不是 2 倍',52,coral,b=1,a=cue(5,.5,.3))


def s12():
    X,Y,W,H=130,600,900,400;frame_(X,Y,W,H,'','氯原子几倍');txt(X+W/2,Y+92,'氯气几倍',42,g.sub,b=1);P=lambda c:(X+W*c/4.6,Y-H*.9*c**.5/2.15);v=during(1,4);n=int(70*v)
    if n>0:path([P(4.5*k/70) for k in range(n+1)],CHL,12)
    dot(*P(1),15,'ffffff',a=cue(3));txt(P(1)[0],Y+44,'1',46,b=1,a=cue(3))
    for c,i,j,q,t in((4,4,5,gold,'2'),(2,6,7,mint,'1.4')):
        a,b=cue(i),cue(j);x,y=P(c);dash(x,Y,x,mix(Y,y,a),q,6,a);dash(x,y,mix(x,X,b),y,q,6,b);dot(x,y,19,q,a=a);txt(x,Y+44,str(c),50,q,b=1,a=a);txt(X-42,y,t,50,q,b=1,a=b)
    d=26+46*abs(sin(1.2*g.T))
    for k in(-1,1):one('C',640+k*d,520,1.1,cue(3),d>50)
    tag(1330,260,'干活的是原子',CHL,380,cue(3),54);tag(1330,420,'氯气 4，原子 2',gold,380,cue(5),50);tag(1330,570,'氯气 2，原子 1.4',mint,390,cue(7),48)


def s13():
    v=during(2,5)
    for k in range(18):
        c=clamp(2+16*v-k)
        if c>.02:w=wob(k,3);pairm('B','H',120+100*(k%6)+w[0],600-100*(k//6)-60*(1-c)+w[1],.85,.2,c)
    box(60,240,640,420,GLASS,16,6);txt(380,705,'溴化氢越攒越多',50,'e08a5a',b=1,a=cue(2));h=390/(1+2.2*v);box(820,640-390,130,390,'0c2533',6);box(820,640-h,130,h,mint,6);box(820,250,130,390,GLASS,6,5);txt(885,690,'快慢',50,mint,b=1);c=cue(3)
    if c>.02:
        path([(mix(600,800,k/40*c),215-45*sin(pi*k/40*c)) for k in range(41)],coral,11);arr(785,202,812,232,coral,11,c);txt(440,175,'回头捣乱',50,coral,b=1,a=c)
    tag(1310,290,'越攒越多','e08a5a',370,cue(4),60);tag(1310,440,'越走越慢',coral,370,cue(5),60);tag(1310,600,'乘法写不下','ffffff',390,cue(7),56)


def s14():
    Y=630;c=ease(cue(2,1.2));S=130
    for x,n,q,t in((130,1.,'9aa6ad','一氧化碳'),(440,1.5,CHL,'氯气')):
        for k in range(2):
            h=clamp(n-k)*S
            if h>1:box(x,Y-k*S-h,S,h-5,q,8);txt(x+S/2,Y-k*S-h/2,'1' if h>100 else '0.5',46,'14252e',b=1)
        txt(x+S/2,Y+48,t,48,q,b=1);txt(x+S/2,Y-n*S-44,f'{n:g}',64,b=1)
    for y0,h,q,k in((0,S,'9aa6ad',0),(S,S,CHL,1),(2*S,S/2,CHL,2)):
        z=clamp(c*3.2-k)
        if z>.02:box(800,Y-y0-h-90*(1-z),S,h-5,q,8,a=z)
    line(100,Y,1000,Y,GLASS,7);txt(865,Y-2.5*S-52,'2.5',84,gold,b=1,a=cue(2,.5,.6));txt(355,Y-170,'+',80,b=1);txt(700,Y-170,'=',80,b=1,a=c);txt(865,Y+48,'级数',52,gold,b=1,a=cue(3))
    glow(865,Y-1.25*S*((g.T*.5)%1)*2,46,gold,.45*cue(3));tag(1310,290,'量出来几就几','ffffff',400,cue(5),54);tag(1310,450,'1，2，2.5',gold,390,cue(8),68)


def s15():
    for j,(n,i,L) in enumerate(((1,5,'I'),(2,6,'BH'),(3,7,'ICH'))):
        x=190+290*j;a=max(.3,cue(i));dot(x,330,125,'123a4d',a=a);dot(x,330,125,mint,6,a=a);u=.5+.5*cos(3*g.T+j)
        if n==1:
            for k in(-1,1):one('I',x+k*(24+20*u),330,1.15,a)
        elif n==2:one('B',x-22-36*u,330,1.2,a);one('H',x+30+36*u,330,1.4,a)
        else:
            for k,q in enumerate('IIH'):t=2*pi*k/3-pi/2;r=34+34*u;one(q,x+r*cos(t),330+r*sin(t),1. if q=='I' else 1.3,a)
        txt(x,520,str(n),100,gold,b=1,a=cue(i))
    c=cue(8);txt(480,660,'半个',60,b=1,a=c);line(400,690,560,630,coral,12,c);tag(1310,300,'分子数',mint,360,cue(3),68);tag(1310,460,'数人头','ffffff',350,cue(4),62);tag(1310,610,'没有半个',coral,370,cue(8),62)


def s16():
    for y,t,q,st,i in((260,'一步？',g.sub,1,5),(520,'其实两步',gold,2,6)):
        a=max(.25,cue(i));pairm('H','H',130,y-30,1.,0,a);pairm('I','I',130,y+40,1.,0,a);n=st
        for k in range(n):
            x0=230+k*(430/n);x1=230+(k+1)*(430/n)-14;arr(x0,y,x1,y,q if q!=g.sub else '8fa0aa',13,a);u=(g.T*.5)%1;dot(mix(x0,x1-24,u),y,9,'ffffff',a=a)
        pairm('I','H',740,y-38,1.,0,a);pairm('I','H',740,y+44,1.,0,a);txt(440,y-64,t,50,q if q!=g.sub else 'ffffff',b=1,a=a)
        if st==1:line(390,y-50,500,y+50,coral,14,cue(6));line(500,y-50,390,y+50,coral,14,cue(6))
        dial(930,y+40,92,2.,mint,max(.3,cue(3)))
    txt(930,395,'读数一样',42,mint,b=1,a=cue(4));tag(1310,290,'量出来 1 乘 1','ffffff',410,cue(4),52);tag(1310,440,'像一步',g.sub,350,cue(5),60);tag(1310,600,'其实两步',gold,370,cue(6),62)


def s17():
    txt(140,230,'快慢 =',62,mint,-1,b=1);c=cue(2);box(390,170,120,120,'123a4d',18,a=c);box(390,170,120,120,gold,18,7,a=c);v=.25+.6*ease(cue(7,1.2));txt(450,230,'k',76,gold,b=1,a=c);txt(545,230,'×',60,b=1);txt(640,230,'甲',66,coral,b=1);txt(725,230,'×',60,b=1);txt(820,230,'乙',66,'7cc4ea',b=1)
    for x,q in((640,coral),(820,'7cc4ea')):txt(x,305,'1 份',40,g.sub,b=1,a=cue(4))
    x,y,r=450,500,125;dot(x,y,r,'2a4d5e');dot(x,y,r,gold,8)
    for k in range(9):t=.75*pi+1.5*pi*k/8;line(x+(r+14)*cos(t),y+(r+14)*sin(t),x+(r+32)*cos(t),y+(r+32)*sin(t),gold if k/8<=v else GLASS,7)
    t=.75*pi+1.5*pi*(v+.01*sin(6*g.T));line(x+.3*r*cos(t),y+.3*r*sin(t),x+.85*r*cos(t),y+.85*r*sin(t),'ffffff',14);thermo(760,410,170,mix(.3,.85,ease(cue(7,1.2))),max(.3,cue(7)));w=cue(8);helper(930,520,1.5,max(.2,w));txt(930,630,'催化剂',44,gold,b=1,a=max(.2,w))
    tag(1310,300,'速率常数',gold,380,cue(3),66);tag(1310,460,'一换就变',coral,370,cue(9),62)


def s18():
    X,Y,W,H=100,590,520,390;frame_(X,Y,W,H,'过了多久','还剩多少');v=max(.25,during(1,3));f=lambda u:E(-2.6*u);P=lambda u:(X+W*u,Y-H*.93*f(u));path([P(.25*k/20) for k in range(21)],mint,12);z=(v-.25)/.75
    for k in range(int(24*z)):
        a,b=P(.25+.75*k/24),P(.25+.75*(k+.55)/24);line(*a,*b,gold,10)
    dot(*P(v),18,gold);txt(X+330,Y-260,'往后算得出',46,gold,b=1,a=cue(3));c=cue(4);s=mix(1.,.75+.3*sin(1.6*g.T),cue(5));w,h=230*s,360*s;x=850;box(x-w/2,620-h,w,h,'8fa0aa',40*s,a=max(.25,c));box(x-w/2+16,620-h*.72,w-32,h*.72-16,'3f86b3',24*s,a=max(.25,c));box(x-w/2,620-h,w,h,'dfe8ec',40*s,7,a=max(.25,c));line(x-w/2+20,620,x-w/2+20,650,'8fa0aa',14,c);line(x+w/2-20,620,x+w/2-20,650,'8fa0aa',14,c);arr(x+w/2+30,620-h/2,x+w/2+30,620-h,gold,7,cue(5));arr(x+w/2+30,620-h/2,x+w/2+30,620,gold,7,cue(5))
    tag(1310,300,'能往后算',gold,370,cue(3),62);tag(1310,460,'罐子做多大','ffffff',390,cue(5),58)


def s19():
    bag(110,150);txt(300,300,'配料',46,'7a4f22',b=1)
    for k,t in enumerate(('面粉','水','酵母','盐')):txt(300,370+62*k,t,48,'3a2a24',b=1)
    box(590,190,440,460,'123a4d',18);dashed_box(590,190,440,460,GLASS,6,1,18);txt(810,250,'步子' if cue(4)>.3 else '做法',54,gold,b=1);c=cue(5,1.6)
    for k in range(3):
        z=clamp(c*3.4-k);y=345+105*k;txt(650,y,str(k+1),60,gold,b=1,a=max(.25,z));box(700,y-36,290,72,'1d5063',12,a=max(.3,z))
        if z>.02:
            u=(g.T*.5+k*.3)%1;l,r=(('C','C'),('C','H'),('H','C'))[k];d=16+46*u;one(l,845-d,y,.85,z);one(r,845+d,y,.85,z)
    watch_(1110,585,62,(g.T*.35)%1,cue(6));tag(1350,260,'放了什么','ffffff',320,cue(2),56);tag(1350,400,'没说怎么做',coral,350,cue(3),54);tag(1350,560,'得去量快慢',gold,350,cue(6),54)


def s20():
    t=during(5,7) if cue(5)>.01 else 0;k=.5**t
    for x,c,n,i in((90,100,'浓',4),(600,50,'淡',4)):glassful(x,180,330,420,c*k,3 if c>60 else 4);txt(x+165,650,n,60,'f0a04a' if c>60 else 'f2d9a8',b=1);txt(x+412,400,f'{c*k:.0f}',74,b=1);txt(x+405,480,f'掉 {c-c*k:.0f}',48,coral,b=1,a=cue(6) if c>60 else cue(7))
    clock(1310,250,80,t);txt(1310,375,'1 小时',48,g.sub,b=1,a=cue(5));txt(1310,470,'浓的更容易坏',48,gold,b=1,a=cue(8));qmark(1310,620,130,cue(9,.4))


def poster():
    g.T=1.;bag(90,160);txt(280,310,'配料',50,'7a4f22',b=1)
    for k,t in enumerate(('面粉','水','酵母','盐')):txt(280,380+62*k,t,50,'3a2a24',b=1)
    dashed_box(590,200,440,460,gold,8,1,18);txt(810,430,'步子？',90,gold,b=1);qmark(1310,420,240,1)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
