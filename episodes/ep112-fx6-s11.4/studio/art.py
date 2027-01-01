"""第 112 集（§11.4 具有简单级数的反应）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


def s01():
    t=during(4,6) if cue(4)>.01 else 0;k=.5**t
    for x,c,n,i in((90,100,'浓',2),(600,50,'淡',3)):glassful(x,180,330,420,c*k,3 if c>60 else 4);txt(x+165,650,n,60,'f0a04a' if c>60 else 'f2d9a8',b=1,a=max(.3,cue(i)));txt(x+405,400,f'{c*k:.0f}',86,b=1);txt(x+405,480,f'掉 {c-c*k:.0f}',48,coral,b=1,a=cue(7) if c>60 else cue(7,.5,.2))
    clock(1310,250,80,t);txt(1310,375,'1 小时',48,g.sub,b=1,a=cue(4));txt(1310,470,'浓的更容易坏',48,gold,b=1,a=cue(8));qmark(1310,620,130,cue(8,.4,.3))


def s02():
    glassful(110,180,360,440,50,3);txt(600,400,'50',110,b=1);txt(600,500,'还在杯里',46,g.sub);clock(880,330,110,1+ease(cue(2,1.4)));txt(880,500,'再等 1 小时',52,ice,b=1,a=cue(2));arr(690,400,755,360,gold,9,cue(2))
    for i,(t,y) in enumerate((('0',230),('25',370),('50',510))):tag(1310,y,t,'ffffff',300,cue(3+i),76)
    qmark(1310,645,110,cue(6,.4))


def s03():
    def right():
        n=(g.T*1.1)%6
        for k in range(5):
            a=clamp(n-k+.6)*clamp(6-n);h=300*.5**k;box(900+100*k,580-h*a-.1,78,h*a+.1,'d8922b',4)
        line(880,582,1410,582,'8a6a3a',7);txt(1145,650,'料少了，慢多少',48,'8a4a28',b=1,a=cue(4))
    signpost('§11.4','具有简单级数的反应','第六版下册　第 177–197 页','',right)


def s04():
    for x,n,i,q in((90,100,4,'f0a04a'),(600,50,5,'f2d9a8')):
        a=max(.35,cue(i)) if i==5 else 1;R=Random(n);go=sorted(R.sample(range(n),n//10));e=ease(cue(4,1.1)) if i==4 else ease(cue(6,1.1))
        for k in range(n):
            X=x+21+42*(k%10);Y=205+42*(k//10)
            if k in go:
                j=go.index(k);dot(X,Y,17,coral,5,a=a*.7*e);z=clamp(e*1.6-.06*j);ball(X,Y+(640-Y)*z*z,15,coral if e>.02 else q,'5a1a10',a)
            else:ball(X,Y,15,q,'5a3a12',a)
        txt(x+210,155,f'{n} 个',52,q,b=1,a=a);txt(x+210,690,f'走 {n//10} 个',56,coral,b=1,a=cue(i) if i==4 else cue(6))
    s=(g.T*1.2)%1;k=int(g.T*1.2)*37%100;dot(90+21+42*(k%10),205+42*(k//10),24,'ffffff',4,a=(1-s)*(1-cue(4)));tag(1310,300,'机会一样大',gold,400,cue(3),60);tag(1310,470,'都是 1/10','ffffff',360,cue(6),64)


def s05():
    Y=640;v=[100,50,25,12.5];L=[cue(1,.5),cue(4,.6),cue(5,.6),cue(7,.6)]
    for k,h in enumerate(v):
        p=v[k-1] if k else 0;c=L[k];x=130+230*k;hh=4.3*(mix(p,h,c) if k else h*c)
        if c>.02 or k==0:box(x,Y-hh-.1,140,hh+.1,DRK,6);txt(x+70,Y-hh-40,'12.5' if k==3 else str(h),64,b=1,a=c)
        txt(x+70,Y+46,f'{k} 小时',44,g.sub,b=1,a=max(.3,c))
        if k:arr(x-82,Y-4.3*p+30,x-8,Y-4.3*h-12,mint,9,c);txt(x-34,Y-4.3*p-34,'÷2',46,mint,b=1,a=c)
    line(100,Y,1010,Y,GLASS,7);d=cue(1,1.2)*(1-.55*cue(3))
    dash(200,Y-430,200+460*clamp(d),Y-430+430*clamp(d),coral,7,d);
    tag(1310,260,'不是减 50',coral,380,cue(1),62);tag(1310,420,'是打对折',mint,380,cue(2),66);tag(1310,590,'还剩 25',gold,360,cue(5),66)


def s06():
    t=clamp(during(4,6)) if cue(3,.05)>.05 else 0;t=max(0,min(1,(g.T*.28)%1.25)) if cue(6)>.9 else t;k=.5**t
    x,y,w,h=100,190,400,400;box(x,y,w,h,'7a4f2a',40);box(x+20,y+30+(h-50)*(1-k),w-40,(h-50)*k,DRK,16)
    for Y in(y+70,y+h-80):line(x-6,Y,x+w+6,Y,'3a2a1a',16)
    box(x+20,y+30,w-40,h-50,'ffffff',16,4,a=.5);txt(x+w/2,650,'一大桶',56,b=1,a=cue(3));a=max(.3,cue(5));X=720;box(X,430,150,160,'123a4d',12,a=a);box(X+8,438+144*(1-k),134,144*k,DRK,8,a=a);box(X,430,150,160,GLASS,12,7,a=a);txt(X+75,650,'一小口',56,b=1,a=a)
    dash(x-20,y+30+(h-50)/2,x+w+20,y+30+(h-50)/2,gold,6);dash(X-20,438+72,X+170,438+72,gold,6,a)
    clock(590,290,64,t);clock(980,490,64,t,a);tag(1310,280,'都是 1 小时',mint,380,cue(6),62);tag(1310,450,'半衰期',gold,360,cue(7),76);txt(1310,570,'跟有多少没关系',44,g.sub,b=1,a=cue(2))


def s07():
    n=10*during(1,2);x,y,w,h=130,170,780,480;box(x,y,w,h,'0c2533',4);Q=['f0a04a','e58f3a','d9822b','c97426','b96820','a85c1b','985117','884713','783d10','68340d','5a2c0b'];R=(x,y,w,h)
    for k in range(11):
        X,Y,W,H=R
        if k<=n:box(X,Y,W,H,Q[k],0);box(X,Y,W,H,'2a1408',0,4)
        L=(X,Y,W/2,H) if k%2==0 else(X,Y,W,H/2);K=(X+W/2,Y,W/2,H) if k%2==0 else(X,Y+H/2,W,H/2);z=clamp(n-k)
        if z>.02:box(*L,'0c2533',0,a=z);box(*L,GLASS,0,3,a=.35*z)
        if k<5 and z>.3:txt(L[0]+L[2]/2,L[1]+L[3]/2,f'1/{2**(k+1)}',max(34,64-10*k),g.sub,b=1,a=z)
        R=K
    box(x,y,w,h,GLASS,4,7);X,Y,W,H=R;glow(X+W/2,Y+H/2,50+10*sin(4*g.T),gold,.8*cue(3));txt(X+W/2-60,Y+H+50,'就剩这么一点',46,gold,b=1,a=cue(3))
    tag(1310,270,f'折 {int(n+.01)} 回','ffffff',360,1,66);tag(1310,420,'剩 1/1024',gold,390,cue(3),62);tag(1310,580,'掉不光',mint,340,cue(4),66)


def s08():
    X,Y,W,H=130,600,900,420;frame_(X,Y,W,H,'','还剩几成');txt(X+W+36,Y,'天',44,g.sub,b=1);f=lambda t:E(-.00507*t);P=lambda t:(X+W*t/520,Y-H*.95*f(t));v=during(1,8);n=int(80*v)
    if n>0:path([P(520*k/80) for k in range(n+1)],mint,11)
    for t,i,q,s in((14,2,ice,'93%'),(137,6,gold,'50%'),(454,8,coral,'10%')):
        c=cue(i);x,y=P(t)
        if 520*v>=t-9:line(x,Y,x,y,q,6,.7*c);dot(x,y,18,q,a=c);txt(x+(20 if t>20 else 36),y-(38 if t>20 else 2),s,50,q,-1,b=1,a=c);txt(x+(0 if t>20 else 8),Y+(44 if t>20 else 44),f'{t}',46,q,b=1,a=c)
    for k in range(3):
        u=(g.T*.5+k/3)%1;x,y=P(520*v);dot(x+70*u,y-60*u*(k-1),7,gold,a=1-u)
    dot(*P(520*v),17,gold);tag(1310,250,'14 天：掉 7%',ice,390,cue(3),54);tag(1310,400,'137 天：一半',gold,390,cue(6),54);tag(1310,550,'454 天：九成',coral,390,cue(8),54);txt(1310,650,'课本例 11.1',34,g.sub)


def two_bars(x,name,q,a0,c,f,A=1):
    Y=600;box(x,Y-380,130,380,'123a4d',6,a=A);h=380*mix(1,f,c);box(x,Y-h,130,h,q,6,a=A);box(x,Y-380,130,380,GLASS,6,4,a=.5*A);txt(x+65,Y+48,name,52,q,b=1,a=A)


def s09():
    c=ease(cue(3,1.1));d=ease(cue(4,1.1));two_bars(250,'料',DRK,1,c,.5);two_bars(620,'快慢',mint,1,d,.5);line(200,600,860,600,GLASS,7)
    for x,z in((400,c),(770,d)):txt(x+40,410,'÷2',66,gold,b=1,a=z)
    for k in range(5):
        u=(g.T*mix(1.2,.6,d)*.5+k/5)%1;ball(930,mix(230,590,u),15,mint,'0c3a34',min(1,8*u,8*(1-u))*(1 if k%2==0 or d<.5 else 1-d))
    tag(1310,290,'料剩一半','ffffff',360,cue(3),60);tag(1310,430,'快慢剩一半',mint,380,cue(4),60);tag(1310,590,'一级反应',gold,380,cue(5),68)


def s10():
    c=ease(cue(3,1.));S=92;X0,Y0=210,230
    for i in range(4):
        for j in range(4):
            on=(i<2 and j<2);A=1 if on else 1-c;x=X0+S*i;y=Y0+S*j;box(x,y,S-8,S-8,'123a4d',8);box(x,y,S-8,S-8,gold,8,a=A*(.75+.2*sin(4*g.T+i*2+j)))
    for i in range(4):A=1 if i<2 else 1-c;ball(X0+S*i+42,Y0-48,25,DRK,'5a2d10',A);ball(X0-50,Y0+S*i+42,25,'7cc4ea','1b3c55',A)
    txt(X0+180,Y0+S*4+44,'一格 = 碰一回',46,g.sub,b=1);two_bars(690,'料',DRK,1,c,.5);two_bars(880,'快慢',mint,1,ease(cue(5,1.)),.25);line(660,600,1040,600,GLASS,7);txt(755,175,'÷2',60,gold,b=1,a=c);txt(945,175,'÷4',60,gold,b=1,a=cue(5))
    tag(1330,290,'2 个碰上才行','ffffff',380,cue(2),54);tag(1330,430,'剩 1/4',mint,340,cue(5),68);tag(1330,590,'二级反应',gold,360,cue(6),66)


OQ=(ice,mint,coral)
def am(n,t):return max(0,1-t/2) if n==0 else .5**t if n==1 else 1/(1+t)


def halves(n,T,stops,v,q,X=120,Y=600,W=920,H=420,label=True):
    """Curve of order n over T hours with its halvings marked."""
    m=int(90*v);P=lambda t:(X+W*t/T,Y-H*.95*am(n,t))
    if m>0:path([P(T*k/90) for k in range(m+1)],q,12)
    t=0
    for j,(h,i) in enumerate(stops):
        c=cue(i);a,b=P(t),P(t+h);t+=h;dash(b[0],Y,b[0],b[1],q,5,c);dot(*b,15,'ffffff',a=c);txt(b[0]+12,b[1]-34,f'1/{2**(j+1)}',42,g.sub,-1,b=1,a=c)
        if c>.02:line(a[0]+4,Y+30,mix(a[0]+4,b[0]-4,c),Y+30,q,12,c);txt((a[0]+b[0])/2,Y+76,f'{h:g}' + (' 小时' if (b[0]-a[0])>230 else ''),50,q,b=1,a=c)
    u=(g.T*.2)%1;dot(*P(T*u*v),12,gold);return P


def s11():
    frame_(120,600,920,420,'','还剩几成');halves(2,8,((1,3),(2,5),(4,7)),during(1,7),coral);tag(1310,290,'一回比一回长',coral,410,cue(5),54);tag(1310,450,'1，2，4','ffffff',340,cue(7),76);tag(1310,600,'越来越磨蹭',gold,390,cue(9),56)


def nh3(x,y,a=1,s=1.):
    if a<.02:return
    for k in range(3):u=pi/2+2*pi*k/3;ball(x+27*s*cos(u),y+27*s*sin(u),13*s,HYD,HYDD,a)
    ball(x,y,23*s,'5b8fe0','1f3f73',a)


def s12():
    box(70,560,980,110,'8d98a3',8);box(70,560,980,16,'c9d3d8',6);txt(560,625,'钨面',54,'1c2b33',b=1);f=cue(4,1.2)
    for k in range(6):
        x=155+162*k;path([(x-44,560),(x-44,585),(x+44,585),(x+44,560)],'55616b',7);c=clamp(f*7-k);ph=(g.T*.33+k*.37)%1
        if c>.02:
            if ph<.72:nh3(x+wob(k,2)[0],mix(440,534,c),c,1.15)
            else:
                z=(ph-.72)/.28
                if z<.5:ball(x-16,534-420*z,20,'5b8fe0','1f3f73',1-2*z);ball(x+16,534-460*z,20,'5b8fe0','1f3f73',1-2*z);ball(x+48,540-380*z,12,HYD,HYDD,1-2*z)
                else:nh3(x,mix(430,534,2*z-1),2*z-1,1.15)
    q=cue(5)
    for j in range(24):
        c=clamp(q*26-j);w=wob(j,4);nh3(110+80*(j%12)+w[0],(215 if j<12 else 300)+w[1],c*.85,.85)
    for j in range(6):nh3(155+162*j+wob(j,6)[0],380+wob(j,6)[1],(1-f)*.9,1.)
    tag(1310,260,'位子坐满了','ffffff',380,cue(4),60);tag(1310,410,'排队也没用',coral,380,cue(5),60);tag(1310,580,'零级反应',gold,380,cue(7),68)


def s13():
    frame_(120,600,920,420,'','还剩几成');halves(0,2.25,((1,3),(.5,4),(.25,4)),during(1,5),ice);e=cue(6);x=120+920*2/2.25;dot(x,600,26,coral,a=e);txt(x+30,650,'空了',54,coral,b=1,a=e);tag(1310,300,'匀着掉',ice,360,cue(2),66);tag(1310,460,'对折越来越快',gold,410,cue(4),54);tag(1310,610,'1，0.5，0.25','ffffff',390,cue(4,.5,.3),52)


def s14():
    X,Y,W,H=120,570,920,410;frame_(X,Y,W,H,'小时','还剩几成');T=3.6;P=lambda n,t:(X+W*t/T,Y-H*.95*am(n,t));v=during(1,3) if cue(1)>.01 else 0
    for n in range(3):
        m=int(72*v)
        if m>0:path([P(n,T*k/72) for k in range(m+1)],OQ[n],11)
        u=(g.T*.25)%1;dot(*P(n,T*u*v),11,'ffffff')
    c=cue(3);x,y=P(1,1);dash(X,y,X+W,y,g.sub,4,c);dash(x,Y,x,y,gold,6,c);glow(x,y,60,gold,.7*c);dot(x,y,18,gold,a=c);txt(x,Y+46,'1',50,gold,b=1,a=c);yq=P(1,2)[1];dash(X,yq,X+W,yq,g.sub,4,cue(4))
    for n,t,i in((0,1.5,5),(1,2,6),(2,3,7)):
        a=cue(i);p=P(n,t);dot(*p,20,OQ[n],a=a);line(x,Y+84+32*n,mix(x,p[0],a),Y+84+32*n,OQ[n],12,a);txt(p[0]+22,Y+84+32*n,('0.5','1','2')[n],42,OQ[n],-1,b=1,a=a)
    txt(X+W+12,y,'1/2',40,g.sub,-1,b=1,a=c);txt(X+W+12,yq,'1/4',40,g.sub,-1,b=1,a=cue(4))
    for y_,t,i,q in((250,'零级：0.5',5,ice),(400,'一级：1',6,mint),(550,'二级：2',7,coral)):tag(1330,y_,t,q,350,cue(i),58)


def s15():
    txt(330,165,'原来',46,g.sub,b=1);txt(760,165,'料 ×2',50,gold,b=1,a=cue(3))
    for y,n,i,f,q,t in((270,'一级',4,1,mint,'没变'),(430,'二级',6,.5,coral,'短一半'),(590,'零级',8,2,ice,'长一倍')):
        a=max(.3,cue(i));txt(110,y,n,54,q,-1,b=1,a=max(a,cue(i+1)));box(250,y-27,190,54,q,8,a=a);z=ease(cue(i,.9));L=mix(190,190*f,z);box(560,y-27,L,54,q,8,a=a);box(560,y-27,190,54,'ffffff',8,4,a=.6*a);tag(1310,y,t,q,340,z,64);u=(g.T*.7)%1;dot(560+L*u,y,9,'0c2533',a=a)
    dash(500,210,500,660,GLASS,5,.5);txt(600,700,'对折要多久',44,g.sub,b=1)


def s16():
    for x,q,n,i,k in((100,mint,'一级：取对数',3,1),(600,coral,'二级：倒过来',6,2)):
        a=max(.35,cue(i-1));X,Y,W,H=x,580,400,380;line(X,Y,X+W,Y,GLASS,7,a);line(X,Y,X,Y-H,GLASS,7,a);z=ease(cue(i,1.5));L=[]
        for j in range(51):
            u=j/50;c=1-E(-3.2*u) if k==1 else 1-1/(1+6*u);y0=.93*(1-c);y1=.93-.85*u if k==1 else .07+.86*u;L.append((X+W*u,Y-H*mix(y0,y1,z)))
        path(L,q,12,a);[dot(*L[j],13,'ffffff',a=a) for j in range(4,51,9)];txt(x+200,Y+58,n,50,q,b=1,a=cue(i));txt(x+200,160,'直了',56,gold,b=1,a=cue(i+1))
        u=int(50*((g.T*.3)%1));dot(*L[u],9,gold,a=a)
    tag(1310,310,'哪个直',gold,360,cue(8),66);tag(1310,470,'就是哪个',gold,360,cue(9),66)


def sugar_(x,y,s=1.,a=1):
    for k,q in((-1,'f4efe0'),(1,'ffe08a')):P=[(x+k*44*s+40*s*cos(pi/3*i),y+40*s*sin(pi/3*i)) for i in range(6)];poly(P,q,a=a);path(P+[P[0]],'7a5a1a',6*s,a)
    dot(x,y,12*s,OXY,a=a)


def s17():
    box(80,150,620,500,'1b5f86',18,a=.7);box(80,150,620,500,GLASS,18,7)
    for k,(X,Y) in enumerate(spots(81,64,110,180,560,440,48)):
        if hypot(X-390,Y-400)<115:continue
        w=wob(k,4);t=k+.6*g.T
        for d in(-.9,.9):ball(X+w[0]+15*cos(t+d),Y+w[1]+15*sin(t+d),8,HYD,HYDD)
        ball(X+w[0],Y+w[1],14,OXY,OXYD)
    sugar_(390+wob(1,6)[0],400+wob(1,6)[1],1.25);z=ease(during(4,5))
    for x,n,q,l,t in((790,'糖',gold,1-z,'全没了'),(950,'水','58b7ec',1-.0018*z,'少不到 0.2%')):box(x,210,110,380,'0c2533',6);h=380*l;box(x,590-h,110,h+.1,q,4);box(x,210,110,380,GLASS,6,5);txt(x+55,640,n,56,q,b=1)
    txt(925,172,'水少不到 0.2%',40,'8fd0f0',b=1,a=cue(4));tag(1310,290,'水多得用不完','8fd0f0',410,cue(4),54);tag(1310,440,'像一级一样',mint,390,cue(5),58);tag(1310,600,'准一级',gold,360,cue(6),70)


def duo(k,x,y,a=1,s=1.):
    q={'H':(HYD,HYDD,17),'O':(OXY,OXYD,23),'C':(CHL,CHLD,28),'B':('a84a2c','4a1c10',30),'D':('b9c8d2','56636c',17)}[k]
    for d in(-.75,.75):ball(x+d*q[2]*s,y,q[2]*s,q[0],q[1],a)
def no_(x,y,a=1,s=1.,t=0.):ball(x-15*s*cos(t),y-15*s*sin(t),22*s,'5b8fe0','1f3f73',a);ball(x+15*s*cos(t),y+15*s*sin(t),22*s,OXY,OXYD,a)


def s18():
    u=(g.T*.33)%1;cx,cy=370,400;n=int(g.T*.33);R=Random(n)
    dot(cx,cy,70,'123a4d');dot(cx,cy,70,gold,5,a=.6)
    for k in range(3):
        t=2*pi*k/3-pi/2+.2*sin(n+k);off=(0,.16,-.2)[(k+n)%3];w=(u+off);r=300*abs(1-2*w);t2=t if w<.5 else t+2.3;x,y=cx+(r+34)*cos(t2)*.95,cy+(r+34)*sin(t2)*.75
        if k<2:no_(x,y,min(1,14*u,14*(1-u)),1.25,g.T+k)
        else:duo('O',x,y,min(1,14*u,14*(1-u)),1.3)
    txt(cx,690,'老是差一点',50,coral,b=1,a=cue(2));v=during(3,5)
    for j,k in enumerate('CBOHD'):
        y=190+108*j;c=clamp(v*6-j);no_(770,y,c,.95,.2);no_(860,y,c,.95,-.3);txt(925,y,'+',50,b=1,a=c);duo(k,1000,y,c,1.)
    tag(1310,270,'3 个一起碰','ffffff',380,cue(1),60);tag(1310,420,'少见',coral,300,cue(2),70);tag(1310,580,'只数出 5 个',gold,390,cue(4),60)


def s19():
    t=during(1,3);k=.5**t
    for x,c,n in((90,100,'浓'),(600,50,'淡')):
        glassful(x,180,330,420,c*k,3 if c>60 else 4);txt(x+165,650,n,60,'f0a04a' if c>60 else 'f2d9a8',b=1);box(x+370,200,74,400,'0c2533',6);box(x+370,200+400*(1-k),74,400*k+.1,mint,4);box(x+370,200,74,400,GLASS,6,5);dash(x+352,400,x+462,400,gold,6);txt(x+407,650,'1/2',52,gold,b=1,a=cue(6))
    tag(1310,250,'本来就多',ice,360,cue(4),62);tag(1310,400,'比例一样',mint,360,cue(5),64);tag(1310,550,'1 小时一半',gold,380,cue(6),60);txt(1310,655,'得真是一级',46,g.sub,b=1,a=cue(8))


def s20():
    if cue(5,.15)<.5:
        for y,q,i,n in((270,mint,1,'走过去'),(500,coral,3,'还能走回来')):
            a=max(.25,cue(i)) if i==3 else 1;ball(210,y,64,DRK,'5a2d10',a);ball(860,y,64,'8a5cc8','2a1a55',a);arr(300,y-(24 if i==3 else 0),770,y-(24 if i==3 else 0),mint,15,a);u=(g.T*.5)%1;dot(mix(310,730,u),y-(24 if i==3 else 0),11,'ffffff',a=a)
            if i==3:arr(770,y+34,300,y+34,coral,15,cue(4));dot(mix(750,330,u),y+34,11,'ffffff',a=cue(4))
        txt(535,390,'一条道走到底',50,g.sub,b=1,a=cue(2));qmark(1310,400,220,cue(4,.4));return
    v=1-E(-4.2*during(6,7));tiles(70,150,980,510);sticker(310,400,mix(1.,.75,v),1.15);sticker(800,400,mix(.25,.75,v),1.15);tag(1310,250,'停住了','ffffff',340,cue(7),64);tag(1310,410,'分子也停了',gold,390,cue(8),60);qmark(1310,590,160,cue(9,.4))


def poster():
    g.T=1.
    for k in range(4):h=520*.5**k;box(130+230*k,680-h,170,h,DRK,8);txt(215+230*k,680-h-46,('100','50','25','12.5')[k],70,b=1)
    line(100,680,1040,680,GLASS,8);qmark(1300,420,260,1)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
