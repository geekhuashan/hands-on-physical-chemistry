"""第 114 集（§11.6 基元反应的微观可逆性原理）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


def s01():
    hidden(g.T,cue(4)>.4)
    tag(1310,250,'人一直走',ice,360,cue(2),60);tag(1310,400,'人数不变',gold,360,cue(5),64);qmark(1310,580,170,cue(8,.4))


def hidden(T,n):
    """Corridors covered by a cloth, so the way people walk is not visible yet."""
    rooms(None,T,1,n=n)
    for i in range(3):
        for k in range(3):x,y=door(i,(.5+(k-1)*.34+.05*sin(1.5*T+k)));txt(x,y,'?',52,gold,b=1,a=.45+.4*sin(3*T+i+1.3*k))


def s02():
    a=max(.25,cue(4));rooms(1,g.T,1,x0=-30,y0=160,s=.5,n=False);rooms(0,g.T,a,x0=520,y0=160,s=.5,n=False);txt(250,620,'转圈',58,coral,b=1,a=cue(3));txt(800,620,'一进一出',58,mint,b=1,a=cue(6))
    for i,(t,y) in enumerate((('转圈',230),('一进一出',370),('都行',510))):tag(1310,y,t,'ffffff',360,cue((3,6,8)[i]),60)
    qmark(1310,645,110,cue(9,.4))


def s03():
    def right():
        t=.28*sin(2.2*g.T)*E(-.22*g.T);x,y=1150,300;line(x,y,x,600,'8a6a3a',16);poly([(x-90,620),(x+90,620),(x+40,595),(x-40,595)],'8a6a3a');c,s=cos(t),sin(t);line(x-210*c,y-210*s,x+210*c,y+210*s,'b8863b',15);dot(x,y,18,'8a4a28')
        for k,q in((-1,'e0a33a'),(1,'4f9fd0')):
            X,Y=x+k*210*c,y+k*210*s;line(X,Y,X-62,Y+120,'8a6a3a',5);line(X,Y,X+62,Y+120,'8a6a3a',5);poly([(X+80*cos(z),Y+120+36*sin(z)) for z in [pi*i/20 for i in range(21)]],'c98a2b')
            for j in range(3):ball(X-36+36*j,Y+102,19,q,'5a3a1a')
        txt(1150,680,'每一步自己打平',48,'8a4a28',b=1,a=cue(5))
    signpost('§11.6','微观可逆性原理','第六版下册　第 205–206 页','',right)


AQ,BQ='f6cf63','c0662a'
def twist(x,y,v,s=1.,a=1):
    """A molecule with two big groups; v 0: same side, 1: opposite sides."""
    if a<.02:return
    z=pi*ease(v);q=blend(AQ,BQ,v)
    with layer(x,y,s,opacity=a):
        for d in(-9,9):line(-62,d,62,d,GLASS,9)
        line(-62,0,-130,-95,GLASS,12);ball(-136,-100,46,q,'5a3a1a');line(-62,0,-125,78,GLASS,9);ball(-128,80,20,HYD,HYDD)
        k=cos(z);line(62,0,130,-95*k,GLASS,12);f=1+.25*sin(z)
        H=lambda:(line(62,0,125,78*k,GLASS,9),ball(128,80*k,20,HYD,HYDD));H();ball(136,-100*k,46*f,q,'5a3a1a')
        for d in(-62,62):ball(d,0,34,CARBD,'1c2328')


def s04():
    v=ease(cue(3,1.))*(1-ease(cue(5,1.1)));twist(500,395,v,1.45)
    if 0<v<1:
        z=.6+2*v;path([(790+70*cos(t),395+150*sin(t)) for t in [-1.2+2.4*i/20 for i in range(21)]],gold,7,.7);arr(790+70*cos(1.1),395+150*sin(1.1),765,550,gold,9)
    txt(500,665,'甲' if v<.5 else '乙',76,blend(AQ,BQ,v) if v<.5 else 'e08a4a',b=1)
    tag(1310,260,'扭一下','ffffff',340,cue(3),62);tag(1310,410,'又变回来','ffffff',340,cue(6),62);tag(1310,570,'一步就成',gold,360,cue(7),62)


def bins(nA,nB,fA,fB,a=1,names=True):
    """Two boxes and two lanes; f are streams in particles a second."""
    P=spots(61,27,120,230,270,330,54);Q=spots(62,27,690,230,270,330,54)
    for x,q,p,n in((90,AQ,P,nA),(660,BQ,Q,nB)):
        box(x,200,330,400,'123a4d',16,a=.9);box(x,200,330,400,q,16,7)
        for k,(X,Y) in enumerate(p):
            c=clamp(n-k)
            if c>.02:w=wob(k,5);ball(X+w[0],Y+w[1],19*c,q,'5a3a1a')
    for y,f,q,d in((330,fA,AQ,1),(470,fB,BQ,-1)):
        x0,x1=(430,650) if d>0 else(650,430);arr(x0,y,x1,y,q,7+5*f,.45)
        for k in range(max(1,int(f+.99))):
            u=(g.T*.55+k/max(1,int(f+.99)))%1;ball(mix(x0,x1,u),y-34,17,q,'5a3a1a',min(1,f)*min(1,8*u,8*(1-u)))
    if names:txt(255,655,'甲',60,AQ,b=1);txt(825,655,'乙',60,'e08a4a',b=1)


def s05():
    v=ease(during(4,6));nA,nB=mix(22,6,ease(cue(5))),mix(4,20,ease(cue(5)));bins(nA,nB,max(.5,nA/6),max(.5,nB/6));txt(540,255,'去',50,AQ,b=1,a=cue(1));txt(540,545,'回',50,'e08a4a',b=1,a=cue(3))
    tag(1310,260,'去：看甲多少',AQ,400,cue(2),54);tag(1310,410,'回：看乙多少','e08a4a',400,cue(4),54);tag(1310,570,'多的出来多',gold,390,cue(6),60)


def s06():
    X,Y,W,H=110,600,620,400;frame_(X,Y,W,H,'过了多久','来回多快');c=during(1,2);f=lambda u:.34+.56*E(-5*u);h=lambda u:.34*(1-E(-5*u))
    k=int(60*(c if cue(4)<.05 else 1))
    if k>1:path([(X+W*i/60,Y-H*f(i/60)) for i in range(k+1)],AQ,11);path([(X+W*i/60,Y-H*h(i/60)) for i in range(k+1)],BQ,11)
    txt(X+110,Y-H*.84,'去',52,AQ,-1,b=1);txt(X+170,Y-H*.09,'回',52,'e08a4a',-1,b=1);m=cue(2,.8,.5);txt(X+W*.72,Y-H*.45,'一样快',50,mint,b=1,a=m);glow(X+W*(.5+.48*((g.T*.3)%1)),Y-H*.34,36,mint,.6*m)
    e=E(-5*c) if cue(3)<.05 else 0;A,B=300-200*(1-e),200*(1-e)
    for x,n,q,t in((830,A,AQ,'甲'),(970,B,BQ,'乙')):h_=1.25*n;box(x,600-h_-.1,100,h_+.1,q,6);txt(x+50,644,t,46,q if t=='甲' else 'e08a4a',b=1);txt(x+50,600-h_-36,f'{n:.0f}',48,b=1)
    line(810,600,1090,600,GLASS,7);tag(1310,280,'一样快就停住',mint,400,cue(3),54);tag(1310,440,'不用一半一半','ffffff',400,cue(4),54);tag(1310,600,'100 对 200',gold,390,cue(5),62)


def s07():
    for x,q,n,t,i in((80,AQ,1,'甲 100 个',1),(600,BQ,2,'乙 200 个',4)):
        a=max(.25,cue(i))
        for b in range(n):
            for k in range(100):
                X=x+(0 if n==2 else 115)+b*230+21*(k%10);Y=190+21*(k//10);go=(k in(33,76) if n==1 else k==54);d=0
                if go and cue(i+2)>.1:u=(g.T*.5+.2*b)%1;dot(X+9,Y+9+(450-Y)*u,12,'ffffff',a=a*min(1,6*(1-u)));continue
                dot(X+9,Y+9,8,q,a=a)
        txt(x+220,145,t,48,q if i==1 else 'e08a4a',b=1,a=a);txt(x+220,500,'每秒走 2%' if i==1 else '每秒走 1%',50,b=1,a=cue(i+2));txt(x+220,620,'2 个',84,gold,b=1,a=cue(7,.5))
    txt(560,620,'=',84,mint,b=1,a=cue(8));tag(1310,300,'少的走得勤',AQ,380,cue(3),56);tag(1310,450,'多的走得懒','e08a4a',380,cue(6),56);tag(1310,600,'一乘，一样',gold,380,cue(8),60)


def strip(x,y,w,h,shift,back=False,a=1):
    box(x,y,w,h,'0a161d',10,a=a);box(x,y+44,w,h-88,'17475a',6,a=a)
    for k in range(int(w/48)+2):
        X=x+((k*48+shift)%(int(w/48+1)*48))
        if X<x+w-30:box(X+6,y+11,24,22,'c9d3d8',5,a=a);box(X+6,y+h-33,24,22,'c9d3d8',5,a=a)


def label_dir(x,y,back,a=1):
    q=coral if back else mint;txt(x,y,'倒着放' if back else '正着放',56,q,b=1,a=a)
    for k in(0,1):d=-1 if back else 1;X=x+(150+34*k)*(d);poly([(X-15*d,y-22),(X+15*d,y),(X-15*d,y+22)],q,a=a)


def balls_at(u):
    """Elastic hit of two equal balls, u 0..1."""
    c=(520,370);a0,a1,b1=(-360,-85),(215,-195),(235,185);k=(u-.5)*2
    if k<0:return (c[0]-30+a0[0]*-k,c[1]-6+a0[1]*-k),(c[0]+30,c[1]+14)
    return (c[0]-30+a1[0]*k,c[1]-6+a1[1]*k*.95),(c[0]+30+b1[0]*k,c[1]+14+b1[1]*k*.95)


def s08():
    back=cue(3,.1)>.5;u=(g.T*.45)%1;v=1-u if back else u;strip(90,140,900,500,-120*g.T if not back else 120*g.T,back)
    box(130,205,820,370,'1f6b4c',12);box(130,205,820,370,'7a4a28',12,14)
    f=min(1,10*u,10*(1-u));p,q=balls_at(v)
    for j in range(1,6):
        w=clamp(v+(.03*j if back else -.03*j));r,s=balls_at(w);dot(*r,30,'ffffff',a=.08*f);dot(*s,30,coral,a=.08*f)
    ball(*p,34,'f4efe0','6d5630',f);ball(*q,34,coral,'7a2c1a',f);label_dir(540,695,back)
    tag(1310,280,'凭什么？','ffffff',340,cue(1),62);tag(1310,430,'看得出来吗',gold,390,cue(4),60);tag(1310,580,'看不出来',mint,370,cue(5),62)


def swap(u,y=370,x=540,s=1.,a=1,A=(HYD,HYDD),B=('a84a2c','4a1c10'),C=('a84a2c','4a1c10')):
    """A + BC to AB + C along a line, u 0..1."""
    k=(u-.5)*2;l=max(0,-k);r=max(0,k);ball(x-82*s-250*l*s,y,30*s,*A,a);ball(x,y,48*s,*B,a);ball(x+74*s+250*r*s+6*s*(1-abs(k)),y,48*s,*C,a)


def s09():
    back=cue(4,.1)>.5;u=(g.T*.42)%1;v=1-u if back else u;strip(90,140,900,500,-120*g.T if not back else 120*g.T);f=min(1,10*u,10*(1-u));dash(170,370,920,370,gold,5,max(.25,cue(5)));swap(v,a=f);label_dir(540,695,back)
    txt(540,250,'同一条路',50,gold,b=1,a=cue(5));tag(1310,280,'正着能走',mint,360,cue(3),62);tag(1310,430,'倒着也能走',coral,380,cue(4),62);tag(1310,590,'微观可逆性',gold,390,cue(6),62)


def s10():
    box(330,250,560,390,'2a4d5e',6);poly([(290,255),(610,120),(930,255)],'8a4a3a');box(430,420,130,220,'6d3f2a',6);box(440,430,110,210,'0c2533',4);box(690,360,130,120,'bfe3ee',6);line(755,360,755,480,'4b5a63',7);line(690,420,820,420,'4b5a63',7);line(60,640,1080,640,'8ea2ac',7)
    txt(495,390,'门',46,gold,b=1);txt(755,330,'窗',46,ice,b=1)
    if cue(3,.1)<.5:u=(g.T*.5)%1;person(mix(110,495,u),640,mint,min(1,8*u,7*(1-u)),1,.85)
    else:u=(g.T*.5)%1;person(mix(495,110,u),640,coral,min(1,8*u,7*(1-u)),1,.85)
    c=cue(5,.5)
    if c>.02:line(675,345,835,495,coral,16,c);line(835,345,675,495,coral,16,c)
    tag(1310,270,'去：一步',mint,360,cue(2),62);tag(1310,420,'回：也一步',coral,360,cue(3),62);tag(1310,580,'不翻窗户','ffffff',360,cue(5),60)


def s11():
    X,Y,W,h,d=110,520,900,340,110;barrier(X,Y,W,h,gold,1,d,13);u=.5-.5*cos(1.5*g.T);top=(X+W*.49,Y-bump(.49,h,d))
    z=(g.T*.3)%1;f=min(1,8*z,8*(1-z));bead(X,Y,W,h,z,mint,f,d,26);bead(X,Y,W,h,1-z,coral,f,d,26);c=cue(3);glow(top[0],top[1],90,gold,.7*c);dot(*top,20,'ffffff',a=c);dot(*top,38,gold,6,a=c*(.6+.4*sin(5*g.T)))
    txt(210,Y+62,'去',56,mint,b=1);txt(900,Y+d+56,'回',56,coral,b=1);tag(1310,300,'同一道坎',gold,370,cue(2),62);tag(1310,470,'同一个最高点','ffffff',400,cue(4),56)


def s12():
    b=cue(2,.1)>.5;T=g.T*(-1 if b else 1)
    rooms(1,T,1,n=False);q=coral if b else mint
    R=70;c=(560,455);t0=-T*1.6;path([(c[0]+R*cos(t0+4.6*i/30),c[1]+R*sin(t0+4.6*i/30)) for i in range(31)],q,11);e=(t0 if not b else t0+4.6);d=-1 if not b else 1;x,y=c[0]+R*cos(e),c[1]+R*sin(e);arr(x-d*-sin(e)*12,y-d*cos(e)*12,x+d*-sin(e)*26,y+d*cos(e)*26,q,13);label_dir(260,190,b)
    k=cue(9,.4)
    if k>.02:line(330,230,790,660,coral,20,.9*k);line(790,230,330,660,coral,20,.9*k)
    tag(1310,260,'反着转了',coral,360,cue(3),62);tag(1310,410,'得看着一样',gold,390,cue(7),58);tag(1310,570,'转圈不行',coral,370,cue(9),66)


def s13():
    L=[max(.0,cue(2,.5,.5*i)) for i in range(3)];rooms(0,g.T,1,L,during(3,5),n=True);tag(1310,260,'出去几个','ffffff',360,cue(3),60);tag(1310,400,'进来几个','ffffff',360,cue(4),60);tag(1310,570,'精细平衡',gold,380,cue(6),68)


def s14():
    on=cue(5,.3)*(1-cue(6,.3));r=ease(cue(5,.9))*(1-ease(cue(7,.7)));rooms(r,g.T,1,n=False)
    if on>.02:poly([(128,178),(900,520),(430,640)],'fff4b0',a=.22*on);[ray(140,190,mix(430,760,k/2),430+40*k,(g.T*.7+k/3)%1,on*.8) for k in range(3)]
    with layer(110,165,1.,.5):box(-48,-34,96,68,'c9d3d8',14);poly([(48,-34),(92,-58),(92,58),(48,34)],'e7c65a' if on>.3 else '6a7a82')
    txt(170,290,'光' if on>.3 else '灭',54,gold if on>.3 else g.sub,b=1,a=cue(5));tag(1310,280,'外头一直推',gold,390,cue(4),60);tag(1310,440,'光一照，转圈',coral,400,cue(5),56);tag(1310,600,'光一关，停圈',mint,400,cue(7),56)


BR=('a84a2c','4a1c10')
def sp_(kind,x,y,a=1,s=1.):
    """Small species for the bromine scheme."""
    H,B=(HYD,HYDD),BR
    for dx,r,c in {'Br':[(0,32,B)],'H':[(0,20,H)],'H2':[(-15,20,H),(15,20,H)],'Br2':[(-26,32,B),(26,32,B)],'HBr':[(30,20,H),(-4,32,B)]}[kind]:ball(x+dx*s,y,r*s,*c,a)


def row(y,L,a,q=GLASS,two=False):
    if a<.02:return
    txt(300,y,'+',54,b=1,a=a);txt(790,y,'+',54,b=1,a=a) if not two else None
    for k,x in zip(L,(200,400,690,890) if not two else(200,400,700,830)):sp_(k,x,y,a)
    arr(480,y-11,600,y-11,mint,6,a);arr(600,y+13,480,y+13,coral,6,a)


def s15():
    a=max(.45,cue(4));row(215,('Br','H2','HBr','H'),a);row(345,('H','Br2','HBr','Br'),max(.45,cue(5)));c=cue(6)
    line(110,430,990,430,GLASS,6,c);y=525;row(y,('H2','Br2','HBr','HBr'),cue(7),two=True)
    for y_,x,i in((215,200,0),(345,890,0),(215,890,1),(345,200,1)):
        if c>.02:path([(x+48*cos(z),y_+42*sin(z)) for z in [2*pi*k/30 for k in range(31)]],gold if i==0 else coral,5,c)
    txt(1060,215,'比 1',46,ice,b=1,a=a);txt(1060,345,'比 2',46,ice,b=1,a=cue(5));txt(550,645,'比 1 × 比 2 = 整个的比',54,gold,b=1,a=cue(8))
    tag(1330,300,'各自打平',mint,350,cue(3),60);tag(1330,460,'两步一加','ffffff',350,cue(6),60);tag(1330,620,'两个比一乘',gold,370,cue(8),58);u=(g.T*.6)%1;dot(mix(480,600,u),204,8,'ffffff',a=a);dot(mix(600,480,u),228,8,'ffffff',a=a)


def s16():
    b=cue(3,.1)>.5;box(60,160,1000,500,'1c4a34',16);W=[120,34,104];X=[215,535,850]
    for x in X:box(x-52,160,104,500,'2f7fb0',0);[line(x-30+22*k,170+((60*g.T+90*k+x)%440),x-30+22*k,200+((60*g.T+90*k+x)%440),'8fd0f0',5) for k in range(4)]
    for x,w in zip(X,W):box(x-72,410-w/2,144,w,'b98a55',6);line(x-72,410-w/2,x+72,410-w/2,'6d4a28',6);line(x-72,410+w/2,x+72,410+w/2,'6d4a28',6)
    q=coral if b else mint;d=-1 if b else 1
    for k in range(5):
        j=k;x=535-d*(92+34*k);y=410+(k%2*2-1)*(8+9*k)+wob(k,3)[1];tiny(x,y+34,q,1,.2,.5)
    for k in range(2):u=(g.T*.35+k/2)%1;tiny(535+d*(-80+mix(0,520,u)),410+34,q,min(1,8*u,8*(1-u)),1,.5)
    for k in range(1):u=(g.T*.5)%1;tiny(535-d*mix(470,260,u),410+34+18,q,min(1,8*u,8*(1-u)),1,.5)
    txt(535,345,'最窄',48,gold,b=1,a=cue(5));txt(535,700,'往回走' if b else '往前走',54,q,b=1);tag(1310,280,'去：堵这儿',mint,380,cue(2),60);tag(1310,430,'回：还堵这儿',coral,390,cue(4),56);tag(1310,580,'最慢的一步',gold,390,cue(5),58)


def helper(x,y,s,a):path([(x+r*cos(z),y+r*sin(z)) for z,r in [(2*pi*k/10-pi/2,(44 if k%2==0 else 20)*s) for k in range(11)]],gold,7,a);dot(x,y,14*s,gold,a=a)


def s17():
    for y,i,w1,w2,ok in((265,3,20,5,False),(560,7,20,20,True)):
        a=max(.22,cue(i)) if ok else 1;f=cue(3) if not ok else cue(7);r=cue(4) if not ok else cue(8)
        for x,q,t in((170,AQ,'甲'),(730,BQ,'乙')):dot(x,y,66,q,a=a);txt(x,y,t,60,'2a1a0c' if t=='甲' else 'ffffff',b=1,a=a)
        arr(270,y-28,630,y-28,mint,mix(6,w1,f),a);arr(630,y+34,270,y+34,coral,mix(6,w2,r) if ok else 6,a);helper(450,y-88-4*sin(3*g.T),1.,a*max(.3,cue(2)))
        for k in range(4 if ok or f>.5 else 1):u=(g.T*.7+k/4)%1;dot(mix(290,590,u),y-28,8,'ffffff',a=a*min(1,8*u,8*(1-u)))
        for k in range(4 if ok and r>.5 else 1):u=(g.T*.7+k/4)%1;dot(mix(610,310,u),y+34,8,'ffffff',a=a*min(1,8*u,8*(1-u)))
        c=cue(5) if not ok else cue(8);x=940
        if c>.02:
            if ok:path([(x-50,y),(x-12,y+40),(x+58,y-44)],mint,18,c)
            else:line(x-44,y-44,x+44,y+44,coral,18,c);line(x+44,y-44,x-44,y+44,coral,18,c)
    txt(450,385,'同一条路',46,g.sub,b=1,a=cue(6));tag(1310,280,'只帮去？别信',coral,410,cue(5),56);tag(1310,560,'帮去也帮回',mint,390,cue(8),60)


def s18():
    for x,t,v,q,i,j in((90,'去的快慢','2%',AQ,2,3),(440,'最后的比','2','ffffff',4,5),(790,'回的快慢','1%','e08a4a',6,8)):
        a=max(.25,cue(i));box(x,230,270,300,'123a4d',18,a=a);box(x,230,270,300,q,18,6,a=a);txt(x+135,290,t,48,q,b=1,a=a);txt(x+135,420,v if i<6 or cue(8)>.05 else '?',96,gold if i==6 else 'ffffff',b=1,a=max(cue(j),a if i==6 and cue(8)<.05 else 0))
        txt(x+135,495,'每秒' if i!=4 else '乙比甲',38,g.sub,a=a)
    txt(400,380,'÷',80,mint,b=1,a=cue(8));txt(750,380,'=',80,mint,b=1,a=cue(8))
    for x,i in((225,2),(575,4)):
        if cue(i)>.1:dot(x,600,38,'f4efe0');dot(x,600,38,mint,6);z=-pi/2+2*pi*ease(cue(i,1.5));line(x,600,x+27*cos(z),600+27*sin(z),'b5402a',6)
    txt(925,600,'不用量',52,gold,b=1,a=cue(7));tag(1310,300,'量 1 回','ffffff',340,cue(3),60);tag(1310,440,'再量 1 回','ffffff',340,cue(5),60);tag(1310,590,'一除就有',gold,370,cue(8),64)


def s19():
    rooms(0,g.T,1,(1,1,1),during(4,5),n=True);tag(1310,240,'人数不变，不够','ffffff',410,cue(3),52);tag(1310,390,'每道门打平',mint,390,cue(5),60);tag(1310,540,'才叫平衡',gold,370,cue(6),62);txt(1310,660,'光推着的，不算',48,g.sub,b=1,a=cue(8))


def s20():
    d=5*during(7,9) if cue(6)>.02 else 0
    if cue(6,.2)<.5:bins(10,20,1,1,1);tag(1310,300,'多少：看比',gold,380,cue(3),60);tag(1310,460,'快慢：另一回事',coral,410,cue(5),54);return
    two(d);tag(1310,210,f'第 {int(d+.02)} 天','ffffff',340,1,64);tag(1310,380,'只差 4 度',ice,380,cue(11),62);qmark(1310,580,160,cue(12,.4))


def poster():
    g.T=1.2;rooms(0,1.2,1,tick=1,n=False)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
