"""第 119 集（§12.1 碰撞理论）原创动画。请从本集目录运行，每镜只用镜内时间。"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from lesson import *
import model as m

PAPER_SHOTS = {3}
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


GAS, GASD, OXY, OXYD, NIT, NITD, CHL, CHLD = 'f0a84a', '7d4c12', 'f0625a', '7a231e', '4d8dff', '1c3f8f', '7fd36a', '2f6b22'
E = lambda x:2.718281828**x


def ball(x,y,r,q,e,a=1):
    if a>.02:dot(x,y,r,q,a=a);dot(x,y,r,e,4,a=a)


def o2(x,y,s=1.,t=0.,a=1):
    for k in(-1,1):ball(x+k*13*s*cos(t),y+k*13*s*sin(t),15*s,OXY,OXYD,a)


def fuel(x,y,s=1.,t=0.,a=1):
    """Butane drawn as a short four-bead chain."""
    for k in range(4):u=(k-1.5)*19*s;v=7*s*(-1)**k;ball(x+u*cos(t)-v*sin(t),y+u*sin(t)+v*cos(t),13*s,GAS,GASD,a)


def nocl(x,y,s=1.,t=0.,a=1,far=0.):
    """Nitrosyl chloride; far moves the chlorine away."""
    P=lambda u,v:(x+s*(u*cos(t)-v*sin(t)),y+s*(u*sin(t)+v*cos(t)))
    if far<.2:line(*P(0,0),*P(40,22),'dfe7ea',9*s,a*(1-5*far))
    line(*P(0,0),*P(-34,20),'dfe7ea',9*s,a);ball(*P(40+70*far,22+20*far),27*s,CHL,CHLD,a);ball(*P(-36,20),22*s,OXY,OXYD,a);ball(*P(0,0),22*s,NIT,NITD,a)


def flash(x,y,r,a,q='fff0a8',n=10):
    if a<.02:return
    for k in range(n):t=2*pi*k/n+.2;line(x+.45*r*cos(t),y+.45*r*sin(t),x+r*cos(t),y+r*sin(t),q,6,a)


def lighter(x,y,press=0.,fire=0.,spark=0.):
    box(x-55,y-250,110,250,'d84c3e',14);box(x-55,y-250,110,250,'7c221b',14,5);box(x-40,y-215,80,150,'f07a68',10,a=.5)
    box(x-50,y-310,70,62,'b9c4ca',6);box(x-50,y-310,70,62,'5e6b73',6,5);dot(x+30,y-286+8*press,26,'8f9ba2');dot(x+30,y-286+8*press,26,'4a555b',5)
    for k in range(8):t=pi*k/4+2*spark;line(x+30+18*cos(t),y-286+8*press+18*sin(t),x+30+26*cos(t),y-286+8*press+26*sin(t),'4a555b',4)
    box(x+22,y-262+12*press,60,20,'31414a',6)
    if fire>.02:
        h=(170+14*sin(11*g.T))*fire;glow(x-15,y-310-h*.45,160*fire,'ff9d3d',.5*fire)
        for q,k in(('ff8a2e',1.),('ffd35a',.66),('fff4cf',.36)):poly([(x-15+(38*k*fire*sin(pi*u)**.8)*s_+(6*sin(9*g.T)*u*fire),y-310-h*k*u**1.1) for s_,R in((-1,range(0,13)),(1,range(12,-1,-1))) for u in [j/12 for j in R]],q)


def mist(v,still,a=1,box_=(330,150,720,500)):
    """Fuel and oxygen mixed above the lighter; short flashes mark hits that lead nowhere."""
    X,Y,W,H=box_;P=spots(31,26,X+40,Y+40,W-80,H-80,88)
    for k,(x,y) in enumerate(P):
        c=clamp(v*26-k) if k%2==0 else 1;dx=26*sin((2.6+k%3*.5)*g.T+k*1.7);dy=22*cos((2.3+k%4*.4)*g.T+k*2.9);t=.8*g.T*(1 if k%3 else -1)+k
        if k%2:o2(x+dx,y+dy,1,t,a)
        elif c>.02:
            q=ease(c);fuel(mix(235,x,q)+dx*q,mix(330,y,q)+dy*q,1,t,a*c)
    if still:
        n=int(g.T*7);R=Random(n);f=g.T*7-n
        for _ in range(3):x,y=P[R.randrange(26)];flash(x+30,y+16,40,(1-f)*still,'d6f3ff',8)


def s01():
    p=cue(1,.3);lighter(180,690,p,0,2*p);mist(during(2,4) if cue(2,.05)>.02 else 0,cue(4));tag(1310,250,'几十亿回',gold,380,cue(4),64);txt(1310,330,'一秒，每个分子',42,ice,b=1,a=cue(4));tag(1310,450,'就是不着',coral,380,cue(6),60);qmark(1310,610,150,cue(8,.4))


def meet(x,y,T,s=1.,gap=54,far=300,period=1.5,mol=None,a=1):
    """Two molecules fly in, touch and fly apart again, over and over."""
    u=(T/period)%1;d=mix(far,gap,min(1,2*u)) if u<.5 else mix(gap,far,2*u-1);f=min(1,7*u,7*(1-u))*a;h=60*max(0,2*u-1);m=mol or nocl
    m(x-d,y-h,s,.4,f);m(x+d,y+h,s,pi-.4,f);flash(x,y,62,a*clamp(1-abs(u-.5)*14),'d6f3ff');return int(T/period+.5)


def s02():
    n=meet(540,390,g.T,1.5,92,330,1.1);txt(540,620,'亚硝酰氯',56,CHL,b=1,a=cue(2));txt(540,690,'327 °C',46,ice,b=1,a=cue(3))
    for k,t in enumerate(('100 回','1,000,000 回','1,000,000,000 回')):tag(1250,220+150*k,t,ice,470,.2+.8*cue(6+k,.4),54)
    qmark(1250,660,110,cue(9,.4))


def s03():
    def right():
        u=(g.T*.5)%1;d=mix(200,38,min(1,2*u)) if u<.5 else mix(38,200,2*u-1);f=min(1,7*u,7*(1-u));dot(1160-d,420,38,'c0392b',a=f);dot(1160+d,420,38,'2f6f92',a=f);flash(1160,420,80,clamp(1-abs(u-.5)*12),'c98a2b');txt(1160,590,'几回算数',56,'8a4a28',b=1,a=cue(4,.5,.2))
    signpost('§12.1','碰撞理论','第六版下册　第 245–255 页','',right)


def s04():
    u=(g.T*.42)%1;f=min(1,8*u,8*(1-u));x=mix(170,1010,u);dash(130,235,1050,235,BLUE_,4,.5);dash(130,345,1050,345,GAS,4,.5);ball(x,235,46,GAS,GASD,f);ball(1180-x,345,46,NIT,NITD,f)
    a=max(.25,cue(4));v=(g.T*.42+.1)%1;h=max(0,2*v-1);d=mix(420,46,min(1,2*v)) if v<.5 else mix(46,330,h);f=min(1,8*v,8*(1-v))*a;ball(590-d,560-100*h,46,GAS,GASD,f);ball(590+d,560+70*h,46,NIT,NITD,f);flash(590,560,100,a*clamp(1-abs(v-.5)*10))
    tag(1310,290,'碰不上，没事',ice,400,cue(5),54);tag(1310,560,'先得碰上',gold,400,cue(4),58)


BLUE_ = '4d8dff'


def s05():
    X,Y,r=470,400,95;v=ease(clamp(cue(2,1.4)));d=mix(430,2*r,v);ball(X,Y,r,GAS,GASD);ball(X+d,Y,r,NIT,NITD);c=cue(3);line(X,Y,X+d,Y,'ffffff',7,c);dot(X,Y,9,'ffffff',a=c);dot(X+d,Y,9,'ffffff',a=c)
    for k,x in enumerate((X+r/2,X+d-r/2)):txt(x,Y-34,'半径',34,'14222b',b=1,a=c)
    w=cue(6,.9)
    if w>.02:n=max(2,int(60*w));path([(X+2*r*cos(-2*pi*k/60),Y+2*r*sin(-2*pi*k/60)) for k in range(n+1)],mint,8);dot(X,Y,2*r,mint,a=.13*w)
    txt(X,665,'这么大一个圆盘',50,mint,b=1,a=cue(6));tag(1290,300,'两个半径',gold,380,cue(3),58);tag(1290,450,'就挨上了',ice,380,cue(4),58);txt(1290,640,'重绘自图 12.1',32,g.sub)


def tube(x,y,L,R,v,P,a=1,count=True):
    """A disc of radius R sweeps to the right; returns how many centres it has caught."""
    X=x+L*v;box(x,y-R,X-x+.1,2*R,mint,2,a=.16*a);line(x,y-R,X,y-R,mint,4,a);line(x,y+R,X,y+R,mint,4,a);n=0
    for (px,py) in P:
        hit=abs(py-y)<R and x<px<X;n+=hit;ball(px,py,13,gold if hit else '6f8c99',GASD if hit else '33505c',a)
    E_=lambda q,w=0,o=1:path([(X+.28*R*cos(2*pi*k/40),y+R*sin(2*pi*k/40)) for k in range(41)],q,w,o)
    poly([(X+.28*R*cos(2*pi*k/40),y+R*sin(2*pi*k/40)) for k in range(40)],'1d5a5a',a=.9*a);E_(mint,7,a);ball(X,y,.42*R,NIT,NITD,a);return n


SWEEP=spots(77,42,190,150,830,500,66)


def s06():
    v=ease(during(1,4)) if cue(1,.05)>.02 else 0;n=tube(170,400,830,120,v,SWEEP);txt(1290,330,str(n),170,gold,b=1);txt(1290,450,'回',60,ice,b=1);txt(1290,560,'管子里几个，就撞几回',38,ice,b=1,a=cue(4))


def rows(seed,n,x,y,L,R):
    """n centres inside the tube, evenly staggered, plus a few outside."""
    q=Random(seed);return [(x+L*(k+.5)/n+q.uniform(-.2,.2)*L/n,y+q.uniform(-.72,.72)*R) for k in range(n)]


def s07():
    v1=ease(during(1,2));v3=ease(during(3,5)) if cue(3,.05)>.02 else 0
    for j,(y,n,L,t,i) in enumerate(((215,10,460,'原来',1),(400,20,460,'挤一倍',1),(585,14,650,'从 27 °C 热到 327 °C',3))):
        a=1 if j==0 else max(.25,cue(i));P=rows(5+j,n,310,y,L,56);o=rows(50+j,int(n*(820-L)/L) if L<820 else 0,310+L,y,820-L,56) if j<2 else rows(9,3,960,y,120,56)
        m=tube(310,y,L,62,v1 if j<2 else v3,P+o,a);txt(290,y,t if j<2 else '更热',46,(ice,gold,coral)[j],1,b=1,a=a);txt(1290,y,str(m),110,(ice,gold,coral)[j],b=1,a=a)
    txt(1455,215,'回',46,ice,b=1);txt(1455,400,'回',46,ice,b=1,a=max(.25,cue(1)));txt(1455,585,'回',46,ice,b=1,a=max(.25,cue(3)));txt(700,690,'从 27 °C 热到 327 °C，只多四成',38,g.sub,a=cue(6))


def s08():
    for j,(X,t,q) in enumerate(((120,'每回都算数',gold),(600,'真的样子',ice))):
        a=1 if j==0 else max(.25,cue(4));box(X,170,440,430,'123a4d',16,a=.8*a);box(X,170,440,430,GLASS,16,7,a=a);b=cue(3,.9) if j==0 else 0
        for k,(x,y) in enumerate(spots(61,14,X+50,215,340,340,84)):
            dx,dy=18*sin((3+k%3)*g.T+k),18*cos((2.6+k%4*.4)*g.T+2*k);o=a*(1-clamp(b*3-1))
            (o2 if k%2 else fuel)(x+dx,y+dy,.95,k+g.T,o)
            if j and cue(4,.2)>.1:flash(x+25,y,34,a*clamp(1-abs(((g.T*.9+k*.37)%1)-.5)*9),'d6f3ff',8)
        if b>.02:
            f=clamp(b*2)*(1-.55*clamp(2*b-1));glow(X+220,385,230,'ff9d3d',.8*f);R=.5+.5*b
            poly([(X+220+(190*R+22*sin(5*t_+9*g.T))*cos(t_),385+(180*R+22*cos(4*t_+8*g.T))*sin(t_)) for t_ in [2*pi*i/60 for i in range(60)]],'ff9d3d',a=.75*f);poly([(X+220+110*R*cos(t_),385+105*R*sin(t_)) for t_ in [2*pi*i/40 for i in range(40)]],'ffe08a',a=.8*f)
        txt(X+220,655,t,50,q,b=1,a=a)
    tag(1320,290,'一眨眼烧光',gold,380,cue(3),54);tag(1320,450,'大多白撞',coral,380,cue(6),60)


def s09():
    meet(560,265,g.T,1.35,82,330,1.7);a=max(.25,cue(2));box(150,440,820,230,'1f7a4d',12,a=a);box(150,440,820,230,'7a4a26',12,16,a=a);u=(g.T/1.7)%1;h=max(0,2*u-1);f=min(1,8*u,8*(1-u))*a
    d=mix(300,29,min(1,2*u)) if u<.5 else mix(29,290,h);ball(560-d,555-62*h,29,'f4f6f8','9aa6ad',f);ball(560+d,555+62*h,29,'d83b3b','7a1c1c',f);flash(560,555,62,a*clamp(1-abs(u-.5)*12))
    tag(1310,290,'各走各的',ice,380,cue(4),58);tag(1310,540,'还是那两个',gold,380,cue(5),56)


def s10():
    for j,(y,i,q) in enumerate(((270,3,ice),(560,6,coral))):
        a=max(.25,cue(i)) if j else 1;p=2.2 if j==0 else 1.9;u=(g.T/p)%1;X=620
        if j==0:x=mix(190,X-128,min(1,2*u)) if u<.5 else mix(X-128,250,2*u-1);nocl(x,y,1.2,.3,a*min(1,7*u,7*(1-u)));k=clamp((u-.5)*12)*(1-clamp((u-.5)*2.4));nocl(X+5*k*sin(40*g.T),y,1.5,0,a)
        else:
            w=clamp(u/.25);x=mix(190,X-128,w) if u<.25 else mix(X-128,X-230,clamp((u-.25)*2));z=clamp((u-.25)*1.8);nocl(x,y,1.2,.3,a*min(1,20*u,6*(1-u)));nocl(X,y,1.5,0,a*min(1,20*u,6*(1-u)),2.1*z)
            if u<.25:
                for s_ in(-26,0,26):line(x-170,y+s_,x-90,y+s_,coral,7,a)
            flash(X-60,y,100,a*clamp(1-abs(u-.27)*12))
    tag(1310,270,'抖抖就没事',ice,380,cue(5),54);tag(1310,560,'才断得开',coral,380,cue(7),60);txt(260,160,'轻轻碰',46,ice,b=1,a=cue(3));txt(260,430,'狠狠一下',46,coral,b=1,a=cue(6))


def s11():
    for j,(y,off,i,t,q) in enumerate(((270,0,3,'正对着',gold),(545,104,2,'擦着边',ice))):
        a=max(.25,cue(i));r=58;X=640;dx=sqrt((2*r)**2-off**2);u=(g.T*.5)%1;x=mix(180,X-dx,min(1,1.6*u));Y=y-off*.5;yb=y+off*.5;f=a*min(1,8*u,8*(1-u))
        dash(150,Y,X+40,Y,'b4c4cc',4,.6*a);ball(X,yb,r,GAS,GASD,a);ball(x,Y,r,NIT,NITD,f);c=off/(2*r);e=1-c*c;n=(dx/(2*r),c)
        if 1.6*u>=1:arr(X+r*n[0]*.2,yb+r*n[1]*.2,X+n[0]*(70+230*e),yb+n[1]*(70+230*e),coral,18,f);flash(X-r*n[0],yb-r*n[1],44,f*clamp(3-5*(u-.62)))
        txt(1000 if j==0 else 960,y-70,f'{e*100:.0f}%',58,coral,b=1,a=a);tag(1290,y,t,q,340,a,60)
    txt(1290,660,'顶上去的劲占多少',40,ice,b=1,a=cue(4));txt(260,690,'重绘自图 12.1',32,g.sub)


def s12():
    v=during(3,6)*1.05 if cue(3,.05)>.02 else 0;x=.55+.3*during(1,3)+3.1*ease(clamp(v));e=max(0,1-1/x);X,Y,R=330,370,170
    dot(X,Y,R,'1b3b48');dot(X,Y,R,'c9d3d8',6);dot(X,Y,R*sqrt(e)+.1,gold,a=.95);line(X-26,Y,X+26,Y,'ffffff',5);line(X,Y-26,X,Y+26,'ffffff',5);txt(X,600,'撞在金色里才算',46,gold,b=1,a=cue(4))
    X0,Y0=640,620;line(X0,Y0,X0+470,Y0,ALLOY,6);line(X0,Y0,X0,190,ALLOY,6);P=lambda z:(X0+115*z,Y0-420*max(0,1-1/z));n=60;path([P(.05+(x-.05)*k/n) for k in range(n+1)],gold,10);dot(*P(x),14,'ffffff');dash(X0+115,Y0,X0+115,230,coral,5,cue(1))
    txt(X0+130,240,'那条线',42,coral,-1,b=1,a=cue(1));txt(X0+440,668,'劲有多大',42,ice,1,b=1);txt(X0+12,160,'靶子有多大',42,ice,-1,b=1);tag(1320,290,'劲不到：零',coral,360,cue(2),54);tag(1320,430,'刚过线：一点',ice,360,cue(4),54);tag(1320,570,'劲大：靠边也算',gold,400,cue(6),50);txt(330,690,'重绘自图 12.2',32,g.sub)


def s13():
    X,Y,W=160,610,860;F=lambda z:400*(z*z*E(1-z*z));line(X,Y,X+W,Y,ALLOY,6);P=lambda z:(X+W*z/3.1,Y-F(z));v=cue(1,1.);n=max(1,int(90*v));path([P(3.1*k/90) for k in range(n+1)],ice,10)
    for k,(z,h) in enumerate([(.3+.16*i,j) for i in range(10) for j in range(1,9)]):
        y=h*48-20
        if y<F(z)-22:x0=X+W*z/3.1;dx,dy=wob(k,4);ball(x0+dx,Y-y+dy,12,NIT,NITD,clamp(3*cue(3 if .7<z<1.4 else 1)))
    c=cue(4);z0=2.35;poly([(P(z0)[0],Y)]+[P(mix(z0,3.1,k/20)) for k in range(21)]+[(X+W,Y)],gold,a=c);dash(P(z0)[0],Y,P(z0)[0],Y-230,coral,6,c);txt(P(z0)[0],Y-265,'够狠的线',46,coral,b=1,a=c);arr(P(2.68)[0]+20,Y-150,P(2.68)[0],Y-22,gold,11,cue(5))
    txt(X,665,'慢',46,ice,b=1,a=max(.25,cue(2)));txt(X+W,665,'快',46,ice,b=1,a=max(.25,cue(1)));txt(X+W*.33,Y-440,'大多数',48,ice,b=1,a=cue(3));tag(1310,400,'最快的一小撮',gold,420,cue(5),54)


def s14():
    for j,(X,i) in enumerate(((120,1),(480,2),(840,3))):
        c=cue(i,.7) if j else 1;n=int(1000*c);R=Random(j);lit=(17,11)
        if n<1:continue
        for k in range(n):
            a_,b_=k%25,k//25
            if (a_,b_)!=lit:box(X+11.2*a_,190+11.2*b_,8.4,8.4,'4f7f93',1)
        x,y=X+11.2*lit[0],190+11.2*lit[1];box(x-3,y-3,14.4,14.4,gold,2)
        if j<2:
            d=cue(i+1);line(x+12,y,X+360,190,gold,3,.7*d);line(x+12,y+8,X+360,190+11.2*40,gold,3,.7*d);txt(X+140,675,'一格放大一千倍',32,g.sub,a=max(.3,d))
    tag(980,690,'才一颗够劲',gold,360,cue(4),46);txt(1330,300,'10⁹',150,gold,b=1,a=cue(6));txt(1330,420,'回里一回',54,ice,b=1,a=cue(6));txt(1330,600,'327 °C，要 103 kJ/mol',34,g.sub,a=cue(2))


def s15():
    B=610;line(150,B,1010,B,ALLOY,6)
    for X,h,i,q,t in((210,1,2,ice,'1'),(360,1.02,3,ice,'1.02'),(660,1,4,gold,'1'),(810,1.95,5,gold,'1.95')):
        c=cue(i,.8);H=200*h*c;box(X,B-H,120,H+.1,q,5);txt(X+60,B-H-38,t,60,q,b=1,a=c)
    txt(345,B+50,'撞了几回',48,ice,b=1,a=max(.25,cue(2)));txt(795,B+50,'够劲的',48,gold,b=1,a=max(.25,cue(4)));tag(1300,260,'热 20 度',coral,360,cue(1),62);txt(1300,340,'从 327 到 347 °C',38,g.sub,a=cue(1));tag(1300,480,'差不多一倍',gold,400,cue(5),58)
    H=160;x=150;box(x-30,190,34,250,'0c2733',17);box(x-30,190,34,250,'c9d3d8',17,5);h=90+90*cue(1,1.);box(x-22,430-h,18,h,coral,8)


def s16():
    B=620;line(560,B,1020,B,ALLOY,6)
    for X,h,i,q,t in((620,50.9,2,gold,'算的'),(810,60,3,mint,'测的')):c=cue(i,.9);H=5.6*h*c;box(X,B-H,140,H+.1,q,5);txt(X+70,B-H-42,f'{h*c:.0f}',76,q,b=1,a=c);txt(X+70,B+50,t,50,q,b=1,a=max(.25,c))
    meet(310,360,g.T,1.1,68,190,1.4);txt(310,560,'当成硬球',48,ice,b=1,a=cue(4));tag(1310,330,'挺像样',mint,360,cue(5),64);txt(1310,450,'327 °C，课本例 12.1',34,g.sub,a=cue(2));txt(790,150,'反应快慢',46,ice,b=1,a=cue(2))


def ring(x,y,s,t,q,e,a=1):
    P=[(x+44*s*cos(t+2*pi*k/5),y+44*s*sin(t+2*pi*k/5)) for k in range(5)]
    for k in range(5):
        A,B=P[k],P[(k+1)%5];line(*A,*B,'dfe7ea',8*s,a)
        if k in(0,2):C=(mix(A[0],x,.25),mix(A[1],y,.25));D=(mix(B[0],x,.25),mix(B[1],y,.25));line(*C,*D,'dfe7ea',5*s,a)
    for p in P:ball(*p,15*s,q,e,a)


def s17():
    u=(g.T*.45)%1;d=mix(210,92,min(1,2*u)) if u<.5 else mix(92,210,2*u-1);ring(560-d,270,1.6,.6*g.T,GAS,GASD);ring(560+d,270,1.6,-.5*g.T+1,GAS,GASD);flash(560,270,64,clamp(1-abs(u-.5)*12),'d6f3ff');txt(560,420,'环戊二烯',50,ice,b=1,a=cue(2))
    c=cue(4,1.2);txt(150,520,'算的',50,gold,b=1,a=max(.3,cue(3)));txt(150,620,'测的',50,mint,b=1,a=max(.3,cue(3)));box(220,490,820*max(cue(2,1.2),.01),60,gold,5,a=max(.3,cue(3)));box(220,590,4,60,mint,1,a=cue(3));arr(330,620,240,620,mint,9,cue(4))
    txt(345,620,'画不出来，细成一丝',40,g.sub,-1,a=cue(4));txt(1320,330,'3,000,000',76,coral,b=1,a=cue(4));txt(1320,430,'倍',60,ice,b=1,a=cue(4));txt(1320,560,'课本表 12.1',32,g.sub)


def key(x,y,t,a=1):
    with layer(x,y,1,t,opacity=a):
        dot(-190,0,62,gold,22);line(-130,0,60,0,gold,24)
        for u,h in((-10,34),(22,46),(52,30)):box(u-9,0,18,h,gold,2)


def s18():
    X,Y=720,400;box(X,Y-190,260,380,'5b6a74',18);box(X,Y-190,260,380,'2f3b43',18,7);box(X,Y-15,200,30,'0b161c',3)
    for u,h in((-10,34),(22,46),(52,30)):box(X+u+80,Y+6,24,h+4,'0b161c',2)
    if cue(6,.05)>.5:v=ease(clamp(cue(6,1.)));x=mix(440,X+92,v);key(x,Y,0)
    elif cue(4,.05)>.5:key(X-262-34*abs(sin(6*g.T)),Y,pi)
    elif cue(3,.05)>.5:key(X-90-34*abs(sin(6*g.T)),Y-30,-.5)
    else:key(440,Y,-.15*sin(2*g.T))
    if .05<cue(3) and cue(6)<.5:flash(X-10,Y,46,clamp(1-abs(sin(6*g.T))*4))
    txt(430,640,'歪着' if cue(4)<.5 else '反着' if cue(6)<.5 else '对准了',56,coral if cue(6)<.5 else mint,b=1,a=cue(3));tag(1310,330,'不是光溜溜的球',ice,430,cue(1),50);tag(1310,490,'方向要对',gold,400,cue(6),60)


def s19():
    f=cue(8,.5);p=cue(7,.25);lighter(180,690,p,f,3*p);mist(1,1-f,1-.75*f)
    if p>.02 and f<.6:flash(190,380,70,p*(1-f),'ffe08a',12)
    for k,(t,q,i) in enumerate((('撞得多：有机会',ice,3),('劲要够',gold,4),('方向要对',mint,5))):tag(1310,240+130*k,t,q,430,cue(i),54)
    tag(1310,650,'先让一小撮够劲',coral,430,cue(8),50)


CHIPD, PEA, PEAD = '8a5410', '8fd060', '35661c'


def sz(u,v):return .32*u*u-.42*v*v


def sp(u,v,X,Y,s):return X+s*(u+.28*v),Y+s*(.62*v-sz(u,v))


def chip(X,Y,s,a=1,lines=True):
    """A crisp: left and right ends turn up, front and back edges drop."""
    if a<.02:return
    n=22;V=.6
    for j in range(18):
        v0,v1=-V*cos(pi*j/18),-V*cos(pi*(j+1)/18);w=lambda v:sqrt(max(0,1-(v/V)**2))
        for i in range(n):
            u=lambda k,v:w(v)*(-1+2*k/n);q=[sp(u(i,v0),v0,X,Y,s),sp(u(i+1,v0),v0,X,Y,s),sp(u(i+1,v1),v1,X,Y,s),sp(u(i,v1),v1,X,Y,s)];m=(v0+v1)/2;c=(i+.5)/n*2-1
            t=clamp(.5+.55*c*.5-.5*m);rgb=''.join(f'{int(mix(A,B,t)):02x}' for A,B in((168,250),(104,205),(28,110)));poly(q,rgb,a=a)
    path([sp(cos(2*pi*k/60),V*sin(2*pi*k/60),X,Y,s) for k in range(61)],CHIPD,6,a)
    if lines:
        path([sp(-.97+1.94*k/30,0,X,Y,s) for k in range(31)],'2f6fb5',5,.8*a);path([sp(0,-.58+1.16*k/30,X,Y,s) for k in range(31)],'b3471f',5,.8*a)


def pea(u,v,X,Y,s,r=22,a=1):
    x,y=sp(u,v,X,Y,s);ball(x,y-r*.8,r,PEA,PEAD,a)


def swing(t,a0=.42):return a0*cos(4.2*t)*E(-.25*t)


def roll(t):return .05*(E(2.3*t)+E(-2.3*t))/2


def falling(t,X,Y,s,r=22,a=1):
    """The pea leaves along the front edge and drops off the crisp."""
    v=roll(t)
    if v<.6:pea(0,v,X,Y,s,r,a)
    else:x,y=sp(0,.6,X,Y,s);d=t-1.38;ball(x+60*d,y-r*.8+260*d*d+150*d,r,PEA,PEAD,a*clamp(3-3*d))


def s20():
    if cue(3,.05)<.5:
        meet(560,390,g.T,1.5,92,330,1.3);txt(560,620,'撞上那一下',52,ice,b=1,a=cue(1));return
    X,Y,s=560,400,400;chip(X,Y,s);a=cue(5,.05);c=cue(7,.05);t3=during(5,6)*2.6;t5=during(7,9)*1.9
    if c>.5:falling(t5,X,Y,s,26)
    elif a>.5:pea(.42*ease(min(1,3*t3)) if t3<.33 else .42*cos(4.6*(t3-.33))*E(-.45*(t3-.33)),0,X,Y,s,26)
    else:pea(0,0,X,Y-260*(1-ease(cue(4,.5))),s,26,cue(4,.2))
    tag(1310,260,'滚回来',ice,340,cue(6),60);tag(1310,400,'滚走了',coral,340,cue(8),60);qmark(1310,580,170,cue(9,.4))


def poster():
    g.T=1.
    lighter(330,800,0,0);mist(1,1,1,(520,170,900,480))


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
