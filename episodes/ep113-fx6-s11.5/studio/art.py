"""第 113 集（§11.5 几种典型的复杂反应）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


def s01():
    v=1-E(-4.2*during(4,7)) if cue(4)>.01 else 0;tiles(70,150,980,510);sticker(310,400,mix(1.,.75,v),1.15);sticker(800,400,mix(.25,.75,v),1.15)
    txt(310,205,'深',52,'3a2a70',b=1,a=1-v);txt(800,205,'浅',52,'3a2a70',b=1,a=1-v);tag(1310,250,'停住了','ffffff',340,cue(8),64);tag(1310,410,'分子也停了',gold,390,cue(9),60);qmark(1310,590,160,cue(10,.4))


def swapper(x,y,w1,w2,a=1,s=1.):
    """Dark and light form with an arrow each way."""
    ball(x-210*s,y,72*s,DK,'2a1a55',a);ball(x+210*s,y,72*s,LT,'2a1a55',a);arr(x-118*s,y-30*s,x+118*s,y-30*s,LT,w1,a);arr(x+118*s,y+34*s,x-118*s,y+34*s,'9a6cf0',w2,a)


def s02():
    c=ease(cue(4,.9));swapper(520,330,mix(14,6,c),mix(26,11,c),1,1.3);txt(520,190,'变浅',50,LT,b=1);txt(520,470,'变深',50,'b090ff',b=1,a=1)
    for k in range(3):
        u=(g.T*mix(.9,.45,c)*.6+k/3)%1;f=min(1,8*u,8*(1-u));dot(mix(380,660,u),291,9,'3a2a70',a=f);dot(mix(660,380,u),374,9,'ffffff',a=f)
    txt(520,620,'两头都 ÷ 2',66,gold,b=1,a=c)
    for i,(t,y) in enumerate((('更深',230),('更浅',370),('不变',510))):tag(1310,y,t,'ffffff',340,cue(6+i),62)
    qmark(1310,645,110,cue(9,.4))


def s03():
    def right():
        k='8a4a28';a=.45+.55*cue(3)
        for y,i in((270,3),(430,4),(590,5)):
            A=max(.35,cue(i));u=(g.T*.5)%1;D=lambda x,q='d8922b':ball(x,y,28,q,'5a3a1a',A)
            if i==3:D(960);D(1260,'7a5cc0');arr(1005,y-14,1215,y-14,k,7,A);arr(1215,y+18,1005,y+18,k,7,A);dot(mix(1005,1200,u),y-14,9,'ffffff',a=A)
            if i==4:D(960);ball(1260,y-42,26,'4f9fd0','5a3a1a',A);ball(1260,y+42,26,'5fae57','5a3a1a',A);arr(1005,y-8,1220,y-40,k,7,A);arr(1005,y+8,1220,y+40,k,7,A);dot(mix(1005,1210,u),y-8-32*u,9,'ffffff',a=A)
            if i==5:D(960);D(1110,'4f9fd0');D(1260,'5fae57');arr(995,y,1075,y,k,7,A);arr(1145,y,1225,y,k,7,A);dot(mix(995,1215,u),y,9,'ffffff',a=A)
            txt(1390,y,('回头','分岔','一串')[i-3],46,k,b=1,a=A)
    signpost('§11.5','几种典型的复杂反应','第六版下册　第 197–205 页','',right)


def s04():
    s=mix(1.,.8,during(2,4)) if cue(2)>.01 else 1.;field(90,150,620,500,s,g.T*1.6);a=.35+.65*cue(2);ball(850,280,50,DK,'2a1a55',a);arr(910,280,970,280,LT,9,a);ball(1030,280,50,LT,'2a1a55',a);a=.3+.7*cue(3);ball(850,450,50,LT,'2a1a55',a);arr(910,450,970,450,'9a6cf0',9,a);ball(1030,450,50,DK,'2a1a55',a)
    txt(940,600,'两头一起走',48,b=1,a=cue(4));tag(1330,320,'能回头',gold,340,cue(1),62);tag(1330,480,'对峙反应',mint,360,cue(5),62)


def s05():
    t=3.4*during(1,6);s=.75+.25*E(-t) if cue(1)>.01 else 1.;x,y=12*s*1.,36*(1-s);field(90,150,470,500,s,g.T,r=18);Y=620
    for X,h,q,n in((680,x,LT,'变浅'),(870,y,'9a6cf0','变深')):box(X,Y-32*h-.1,130,32*h+.1,q,6);txt(X+65,Y+46,n,48,q,b=1);txt(X+65,Y-32*h-38,f'{h:.0f}',56,b=1)
    line(650,Y,1030,Y,GLASS,7);txt(840,175,'每秒翻几个',44,g.sub,b=1);tag(1310,260,'深的多，走得多','ffffff',410,cue(2),52);tag(1310,420,'来回一样多',gold,390,cue(6),60);tag(1310,580,'颜色停了',mint,360,cue(7),62)


def s06():
    on=cue(4);T0=0 if cue(4)<.02 else during(4,7)*7.5;st=[k for k in range(48) if (ORD[k]/48)%1<.7 and (ORD[k]/48)>.05];M=sorted(st,key=lambda k:(ORD[k]*7)%48)[:8]
    field(90,150,640,500,.75,T0,{k:on for k in M});n=sum(dark(k,.75,T0)>.5 for k in M)
    sticker(900,300,.75,.95);txt(900,470,'颜色没动',48,gold,b=1,a=cue(8));tag(1310,250,'画上圈',gold,340,cue(4),62);txt(1310,395,f'还深着 {n} 个',60,b=1,a=cue(5));tag(1310,540,'别的补上来',mint,390,cue(7),58);txt(900,580,'画了 8 个圈',44,g.sub,b=1,a=on)


def s07():
    for y,q,n,t,i in((240,LT,1,'变浅',2),(390,'9a6cf0',3,'变深',3)):
        a=max(.3,cue(i));txt(110,y,t,54,q,-1,b=1,a=a);L=150*n*ease(cue(i,.9));arr(260,y,262+L,y,q,18,a);txt(310+L,y,str(n),70,b=1,a=cue(i+(1 if n==3 else 0)))
        u=(g.T*.8)%1;dot(262+max(1,L-30)*u,y,9,'2a1a55',a=a*(1 if L>40 else 0))
    for k in range(4):c=cue(6,.4,.14*k);X=150+150*k;box(X,510,125,125,'123a4d',12);box(X,510,125,125,DK if k<3 else LT,12,a=c);box(X,510,125,125,GLASS,12,5)
    txt(900,575,'3 : 1',84,gold,b=1,a=cue(6));sticker(950,290,.75,.85,cue(5));tag(1310,300,'看两个的比',gold,390,cue(2),58);tag(1310,470,'深的占 3/4','b090ff',390,cue(6),58)


def s08():
    X,Y,W,H=110,610,900,430;frame_(X,Y,W,H,'过了多久','深的占几成');P=lambda u,s:(X+W*u,Y-H*(s-.2)/.85);ye=P(0,.75)[1];dash(X,ye,X+W,ye,gold,7);v=during(1,3);N=60
    for s0 in(1.,.25):
        for k,q,i in((7.,'9a6cf0',0),(3.5,mint,1)):
            m=int(N*v)
            if m>0:path([P(j/N,.75+(s0-.75)*E(-k*j/N)) for j in range(m+1)],q,10)
    w=(g.T*.35)%1
    for k,q in((7.,'9a6cf0'),(3.5,mint)):dot(*P(w*v,.75-.5*E(-k*w*v)),14,'ffffff')
    txt(X+520,ye+110,'原来',50,'b090ff',-1,b=1);txt(X+520,ye+185,'砍一半',50,mint,-1,b=1);txt(X+W-10,ye-42,'老地方 75%',50,gold,1,b=1,a=cue(3))
    tag(1310,290,'比没变',gold,350,cue(2),64);tag(1310,440,'还停老地方','ffffff',390,cue(3),58);tag(1310,590,'只是晚到',mint,360,cue(4),62)


def s09():
    X,Y,W,H=330,640,330,470;z=E(-3*((g.T*.3)%1));o=150*(z if cue(3)>.05 else 1);base=250;box(X,Y-H,W,H,'123a4d',10);box(X,Y-base,W,base,DK);box(X,Y-base-o,W,o+.1,'9a6cf0',a=.75);S=[(X+W*i/20,Y-base-o+4*sin(3*g.T+i)) for i in range(21)];path(S,LT,5);path([(X,Y-H),(X,Y),(X+W,Y),(X+W,Y-H)],GLASS,9)
    dash(X-60,Y-base,X+W+60,Y-base,gold,7);txt(X+W+75,Y-base,'停的地方',44,gold,-1,b=1);txt(X+W/2,Y-base-o/2,'多出来的',46,b=1,a=cue(3)*clamp((o-45)/20))
    for x,t,i,q in((230,'多走',4,LT),(760,'少来',5,'b090ff')):
        a=max(.25,cue(i));j=10*sin(5*g.T);arr(x,200+j,x,330+j,q,18,a);txt(x,160,t,54,q,b=1,a=a)
    tag(1310,280,'看两个的和',gold,390,cue(2),58);tag(1310,450,'两头往回拉',mint,390,cue(6),58)


def ring(x,y,s=1.,a=1,tails=(),q='e7edf0',cl=None):
    """A benzene ring; tails are angles in units of 60 degrees."""
    if a<.02:return
    R=70*s;V=[(x+R*cos(pi/3*k-pi/2),y+R*sin(pi/3*k-pi/2)) for k in range(6)]
    with layer(opacity=a):
        for t,kind in tails:
            X,Y=V[t];u,v=(X-x)/R,(Y-y)/R
            if kind=='me':line(X,Y,X+62*s*u,Y+62*s*v,q,11*s);ball(X+70*s*u,Y+70*s*v,24*s,gold,'5a3a1a')
            if kind=='et':line(X,Y,X+55*s*u,Y+55*s*v,q,11*s);ball(X+62*s*u,Y+62*s*v,22*s,gold,'5a3a1a');d=1 if u>=0 else -1;line(X+62*s*u,Y+62*s*v,X+62*s*u+52*s*d*(1 if abs(u)<.1 else .5),Y+62*s*v-(26 if abs(u)<.1 else 45)*s,q,10*s);ball(X+62*s*u+56*s*d*(1 if abs(u)<.1 else .5),Y+62*s*v-(28 if abs(u)<.1 else 50)*s,22*s,gold,'5a3a1a')
            if kind=='cl':line(X,Y,X+50*s*u,Y+50*s*v,q,11*s);ball(X+66*s*u,Y+66*s*v,31*s,CHL,CHLD)
            if kind=='mecl':line(X,Y,X+62*s*u,Y+62*s*v,q,11*s);line(X+66*s*u,Y+66*s*v,X+66*s*u+50*s,Y+66*s*v-16*s,q,11*s);ball(X+66*s*u+62*s,Y+66*s*v-20*s,31*s,CHL,CHLD);ball(X+70*s*u,Y+70*s*v,24*s,gold,'5a3a1a')
        path(V+[V[0]],q,11*s);path([(x+42*s*cos(2*pi*i/30),y+42*s*sin(2*pi*i/30)) for i in range(31)],q,6*s)


def s10():
    ring(180,410,1.1,1,((0,'me'),));cl2(180,590,1.);p=cue(3);u=(g.T*.5)%1
    for y,q,i in((265,ice,6),(570,coral,7)):
        a=max(.3,p);arr(310,405+(20 if y>400 else -20),620,y,q,15,a);dot(mix(310,590,u),mix(405,y,u),11,'ffffff',a=a*min(1,8*(1-u)));b=max(.22,cue(i));ring(790,y+35 if y<400 else y+45,.95,b,((0,'me'),(2,'cl')) if y<400 else ((0,'mecl'),))
    txt(1000,300,'上环',56,ice,b=1,a=cue(6));txt(1010,620,'上尾巴',56,coral,b=1,a=cue(7));tag(1330,280,'1 份原料','ffffff',340,cue(2),60);tag(1330,430,'2 条路',gold,340,cue(3),64);tag(1330,580,'平行反应',mint,360,cue(4),60)


def s11():
    n=10*during(1,4);n=max(.6,n);Y=630
    for x,k,q in((110,3,ice),(620,1,coral)):
        line(x-10,Y,x+400,Y,GLASS,7)
        for i in range(k*10):
            c=clamp(n*k-i)
            if c>.02:ball(x+32+42*(i%9 if k==3 else i%5),Y-26-46*(i//(9 if k==3 else 5))-50*(1-c),20,q,'1c3a48',c)
        txt(x+190,Y-310,f'{int(n*k+.01)}' ,110,q,b=1);txt(x+190,Y+48,'上环' if k==3 else '上尾巴',48,q,b=1)
    txt(545,Y-310,':',110,b=1);tag(1310,280,'3 比 1',gold,350,cue(2),72);tag(1310,440,'什么时候都是','ffffff',400,cue(4),54);tag(1310,600,'等多久没关系',ice,400,cue(5),54)


def s12():
    for x,i,t,c,sh,q in((80,3,'27–47 ℃',.35,.9,ice),(590,6,'117–127 ℃',.8,.1,coral)):
        a=max(.22,cue(i));box(x,150,460,540,'123a4d',18,a=.75*a);box(x,150,460,540,q,18,5,a=a);r=.5+(sh-.5)*ease(cue(i+2))
        if i==3:
            for k,(X,Y) in enumerate(spots(71,11,x+60,190,150,110,30)):ball(X,Y,15,'c9762b','5a2d10',a)
            txt(x+135,345,'铁盐',48,'e0975a',b=1,a=a)
        else:
            dot(x+135,255,42,'fff0a8',a=a);[line(x+135+56*cos(z),255+56*sin(z),x+135+76*cos(z),255+76*sin(z),gold,7,a) for z in [2*pi*k/10+g.T*.4 for k in range(10)]];txt(x+135,350,'光',48,gold,b=1,a=a)
        thermo(x+330,185,110,c,a);txt(x+325,410,t,38,coral,b=1,a=a);L=380;box(x+40,500,L*r,60,ice,4,a=a);box(x+40+L*r,500,L*(1-r),60,coral,4,a=a);txt(x+40,610,'上环',44,ice,-1,b=1,a=a);txt(x+420,610,'上尾巴',44,coral,1,b=1,a=a)
    tag(1310,280,'动那个比',gold,360,cue(2),62);tag(1310,430,'铁盐：上环',ice,380,cue(5),56);tag(1310,580,'光：上尾巴',coral,380,cue(8),56)


def s13():
    u=(g.T*.5)%1
    for x,T,i,t,q in((170,(),1,'苯','ffffff'),(530,((1,'et'),),2,'乙苯：要的',gold),(890,((1,'et'),(2,'et')),4,'又接一个',coral)):
        a=max(.22,cue(i));ring(x,400,1.15,a,T);txt(x+20,600,t,50,q,b=1,a=a)
    for x,i in((300,2),(660,4)):a=max(.25,cue(i));arr(x-20,400,x+100,400,mint,13,a);dot(mix(x-20,x+60,u),400,9,'ffffff',a=a)
    glow(545,390,170,gold,.25*cue(3));txt(910,685,'过了',56,coral,b=1,a=cue(5));tag(1310,290,'一步接一步',mint,390,cue(1),60);tag(1310,440,'要当中那个',gold,390,cue(3),60);tag(1310,590,'别过头',coral,350,cue(5),62)


K1,K2=1.,.4
def ca(t):return E(-K1*t)
def cb(t):return K1/(K2-K1)*(E(-K1*t)-E(-K2*t))
CX,CY,CW,CH_=110,600,900,410
def pc(f,t):return CX+CW*t/7,CY-CH_*f(t)
def three_curves(v,a=1,names=True,m=1.):
    frame_(CX,CY,CW,CH_+10,'过了多久','还有多少')
    for f,q,t,x in((ca,ice,'原料',0),(cb,gold,'半成品',1),(lambda t:1-ca(t)-cb(t),coral,'成品',2)):
        n=int(70*v);A=m if x==1 else a
        if n>0:path([pc(f,7*k/70) for k in range(n+1)],q,12 if x==1 else 9,A)
    if names:txt(CX+95,CY-CH_*.86,'原料',48,ice,-1,b=1,a=a);txt(CX+260,CY-CH_*.65,'半成品',48,gold,b=1,a=m);txt(CX+CW*.7,CY-CH_*.93,'成品',48,coral,1,b=1,a=a)


def s14():
    v=during(1,5);three_curves(v);p=pc(cb,7*v);ball(*p,20,gold,'5a3a1a');c=cue(6);x,y=pc(cb,1.527);dash(x,CY,x,y,gold,7,c);glow(x,y,60,gold,.7*c);dot(x,y,17,'ffffff',a=c);txt(x+20,CY+44,'最高',46,gold,b=1,a=c)
    tag(1310,260,'先变多',gold,350,cue(2),62);tag(1310,410,'再变少',coral,350,cue(5),62);tag(1310,560,'鼓个包','ffffff',350,cue(6),62);txt(1310,655,'重绘自图 11.5',34,g.sub)


def s15():
    frame_(CX,CY,CW,CH_+10,'过了多久','半成品');path([pc(lambda t:1.55*cb(t),7*k/70) for k in range(71)],gold,12);w=7*((g.T*.12)%1);dot(*pc(lambda t:1.55*cb(t),w),12,'ffffff')
    for t,i,q,n in((.4,3,ice,'早了'),(4.6,5,coral,'晚了'),(1.527,7,gold,'正好')):
        c=cue(i);x,y=pc(lambda t:1.55*cb(t),t);line(x,CY,x,mix(CY,y,c),q,10,c);ball(x,y,26 if i==7 else 20,q,'2a1a0c',c);txt(x+(34 if i==3 else 0),y-52 if i!=3 else y-20,n,54,q,-1 if i==3 else 0,b=1,a=c)
        if i==7:glow(x,y,80,gold,.6*c)
    tag(1310,290,'掐着点',gold,350,cue(2),66);tag(1310,450,'早：没做够',ice,380,cue(4),56);tag(1310,600,'晚：变过头',coral,380,cue(6),56)


def bread(x,y,v,s=1.,a=1):
    """v 0 raw, 1 golden, 2 burnt."""
    q=blend('f5ead0','dfa04a',v) if v<1 else blend('dfa04a','33231a',v-1);r=blend('d9b98a','8a5426',v) if v<1 else blend('8a5426','1a110c',v-1)
    P=[(-95,110),(-95,-30)]+[(-60+60*cos(z)-5,-45+52*sin(z)) for z in [pi+pi*i/14*.75 for i in range(15)]]+[(65-60*cos(z),-45+52*sin(z)) for z in [pi+pi*i/14*.75 for i in range(14,-1,-1)]]+[(95,-30),(95,110)]
    with layer(x,y,s,opacity=a):poly(P,q);path(P+[P[0]],r,14)


def s16():
    v=clamp(during(2,4)*1.0)*2 if cue(2)>.01 else 0
    for x,w,i,t,q in((200,0,2,'生的','ffffff'),(540,1,3,'黄的',gold),(880,2,4,'糊的','b08a70')):
        a=max(.22,cue(i));up=14*abs(sin(3*g.T)) if i==3 and cue(5)>.1 else 0;bread(x,330-up,w,1.15,a);txt(x,530,t,58,q,b=1,a=a)
    glow(540,330,210,gold,.35*cue(5));box(90,620,900,26,'0c2533',13);box(90,620,900*max(.02,v/2),26,coral,13);txt(540,690,'烤了多久',42,g.sub,b=1);tag(1310,320,'要黄的',gold,360,cue(5),66);tag(1310,490,'盯着它','ffffff',360,cue(6),62)


def s17():
    line(60,600,1060,600,'8fa0aa',16)
    for k in range(17):x=70+((60*k+80*g.T)%1000);dot(x,600,6,'4b5a63')
    for x,n,q,sp,i in((330,'快',mint,9,3),(780,'慢',coral,1.4,4)):
        a=max(.4,cue(i));box(x-85,250,170,240,'1d5063',14,a=a);box(x-85,250,170,240,q,14,7,a=a);txt(x,300,n,66,q,b=1,a=a);wheel(x,410,46,sp*g.T,q,a);h=34*abs(sin(sp*g.T/2));box(x-26,490,52,32+h,'c9d3d8',4,a=a)
    for k in range(3):u=(g.T*1.0+k/3)%1;ball(mix(80,300,u),572,22,ice,'1c3a48',min(1,8*u))
    n=int(4+14*during(3,5));P=[(455+46*j+23*i,572-40*i) for i in range(5) for j in range(5-i)]
    for k in range(min(n,15)):ball(*P[k],22,gold,'5a3a1a')
    u=(g.T*.22)%1;ball(mix(850,1040,u),572,22,coral,'5a1a10',min(1,8*u,8*(1-u)));txt(560,350,'堆着等',50,gold,b=1,a=cue(5));tag(1310,290,'看慢的那步',coral,390,cue(2),58);tag(1310,450,'速控步',gold,360,cue(7),72)


def s18():
    for x,i,t,q in((80,2,'能回头',mint),(415,4,'会分岔',ice),(750,6,'一步接一步',gold)):
        a=max(.25,cue(i));box(x,170,300,400,'123a4d',16,a=.7*a);box(x,170,300,400,q,16,5,a=a);txt(x+150,630,t,50,q,b=1,a=cue(i+1));X,Y,W,H=x+35,520,230,290;line(X,Y,X+W,Y,GLASS,5,a);line(X,Y,X,Y-H,GLASS,5,a);w=(g.T*.3)%1
        if i==2:
            dash(X,Y-H*.45,X+W,Y-H*.45,gold,5,a)
            for s in(.95,.05):path([(X+W*k/40,Y-H*(.45+(s-.45)*E(-5*k/40))) for k in range(41)],q,9,a);dot(X+W*w,Y-H*(.45+(s-.45)*E(-5*w)),10,'ffffff',a=a)
        elif i==4:
            for s in(.9,.3):path([(X+W*k/40,Y-H*s*(1-E(-3*k/40))) for k in range(41)],q if s>.5 else coral,9,a);dot(X+W*w,Y-H*s*(1-E(-3*w)),10,'ffffff',a=a)
            txt(X+W-50,Y-H*.55,'3 : 1',46,b=1,a=a)
        else:path([(X+W*k/40,Y-H*1.5*cb(7*k/40)) for k in range(41)],q,11,a);dot(X+W*w,Y-H*1.5*cb(7*w),10,'ffffff',a=a)
    tag(1310,280,'停半路',mint,350,cue(2),62);tag(1310,420,'比例咬死',ice,370,cue(4),60);tag(1310,560,'鼓个包',gold,350,cue(6),62)


def s19():
    c=ease(during(6,7)) if cue(6)>.01 else 0;s=mix(.75,.4,c);tiles(70,150,980,510)
    for x in(310,800):sticker(x,400,s,1.3)
    for x,o in((310,0),(800,24)):
        for k in range(16):X=x-105+70*(k%4);Y=300+65*(k//4);d=dark(k+o,s,g.T*2);b=wob(k+o,3);ball(X+b[0],Y+b[1],19,blend(LT,DK,d),'ffffff')
    thermo(1130,210,300,mix(.45,.8,c),cue(5));tag(1360,270,'一来一去',mint,330,cue(3),58);tag(1360,420,'不是停工',gold,330,cue(4),58);tag(1360,580,'又走起来',coral,330,cue(7),58)


def s20():
    hidden(g.T,cue(5)>.4);tag(1310,250,'人走来走去',ice,380,cue(4),58);tag(1310,400,'人数不变',gold,360,cue(6),64);qmark(1310,580,170,cue(7,.4))


def poster():
    g.T=1.;tiles(70,140,980,560);sticker(310,420,1.,1.35);sticker(800,420,.3,1.35);qmark(1310,420,260,1)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
