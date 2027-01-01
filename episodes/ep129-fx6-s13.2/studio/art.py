"""第 129 集（§13.2 弯曲表面）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


def surf(x,y,turn=0.,s=1.,kind=0,a=1,sign=1,tail=74):
    """One surfactant: head at (x, y), tail pointing up when turn is 0. kind 0 plain, -1, +1."""
    if a<.02:return
    q,e={0:(NON,'1d7a66'),-1:(NEG,NEGD),1:(POS,POSD)}[kind]
    with layer(x,y,s,turn,opacity=a):
        path([((5 if i%2 else -5)*(i>0),-14-(tail-4)*i/7) for i in range(8)],TAIL,7)
        dot(0,0,17,q);dot(0,0,17,e,3)
        if kind and sign>.02:txt(0,0,'−' if kind<0 else '+',34,'ffffff',b=1,a=sign)


FILM='bfe9ff'


def soap(x,y,r,a=1,glow_=0.):
    """A soap bubble with a shimmer that drifts."""
    if r<2:return
    dot(x,y,r,FILM,a=.13*a)
    for k,q in enumerate(('ff9fc4','9fe8c8','a9b8ff')):
        t0=2.1*k+.35*g.T;path([(x+(r-9-3*k)*cos(t0+1.5*i/16),y+(r-9-3*k)*sin(t0+1.5*i/16)) for i in range(17)],q,6,.65*a)
    dot(x,y,r,FILM,5+3*glow_,a=a);dot(x-r*.42,y-r*.46,max(3,r*.1),'ffffff',a=.85*a)


TY=610


def rig(r1,r2,op,x1=470,x2=1130,y=520,a=1):
    """Two bubbles on a tube with a valve; returns bubble centres."""
    with layer(opacity=a):
        for X in(x1,x2):
            line(X-15,y,X-15,TY-15 if X==x2 else TY+15,GLASS,6);line(X+15,y,X+15,TY+15 if X==x2 else TY-15,GLASS,6)
        line(x1+15,TY-15,x2-15,TY-15,GLASS,6);line(x1-15,TY+15,x2+15,TY+15,GLASS,6)
        xm=(x1+x2)/2;dot(xm,TY,34,'35586a');dot(xm,TY,34,ALLOY,6)
        with layer(xm,TY,1,pi/2*(1-op)):line(-26,0,26,0,'dff4fb',13);line(0,0,0,-64,coral,11)
    return (x1,y-sqrt(max(0,r1*r1-225)) if r1>15 else y),(x2,y-sqrt(max(0,r2*r2-225)) if r2>15 else y)


def share(r1,r2,r):
    """Radius of bubble 1 once bubble 2 has shrunk to r, volume conserved."""
    return (r1**3+r2**3-r**3)**(1/3)


def gas(x1,x2,y,v,n=16,q='ffe08a'):
    for k in range(n):
        p=(g.T*.5+k/n)%1;L=(TY-y)*2+abs(x1-x2);s=p*L
        if s<TY-y:X,Y=x2,y+s
        elif s<TY-y+abs(x2-x1):X,Y=x2-(s-(TY-y)),TY
        else:X,Y=x1,TY-(s-(TY-y)-abs(x2-x1))
        dot(X,Y+4*sin(9*p+k),7,q,a=v)


def s01():
    v=ease(during(4,6)) if cue(4,.1)>.02 else 0;r=mix(108,34,v);R=share(150,108,r);a,b=rig(R,r,cue(4,.5))
    if 0.02<v<.98:gas(470,1130,520,1)
    s=cue(1,.9);soap(a[0],520-(520-a[1])*s,R*s);soap(b[0],520-(520-b[1])*s,r*s)
    tag(200,330,'更大了',mint,260,cue(6),56);tag(1380,330,'越缩越小',coral,320,cue(5),56);qmark(800,300,170,cue(7,.4))


def s02():
    u=78
    for x,r,t,i in((270,2,'2 cm',1),(620,1,'1 cm',2)):
        b=cue(i,.7);soap(x,500-u*r,u*r*b);txt(x,560,t,60,ice,b=1,a=b)
    v=cue(3,1.2)
    if v>.02:dashed_box(835,344,156,156,ALLOY,4,v*(1),78);soap(913,500-u*mix(1,.5,v),u*mix(1,.5,v));txt(913,560,'再减半',56,gold,b=1,a=v)
    line(110,502,1020,502,ALLOY,5)
    for k,(y,t,i) in enumerate(((230,'两倍',6),(380,'三倍',7),(530,'四倍',8))):tag(1230,y,t,ice,280,.2+.8*cue(i,.4),64)
    qmark(1460,380,170,cue(9,.4))


def s03():
    def right():
        v=cue(2,1.5)
        def f(x):return 430-120*v*(1-((x-1190)/300)**2)
        pts=[(890+10*i,f(890+10*i)) for i in range(61)];poly(pts+[(1490,620),(890,620)],'a9d3e0');path(pts,'2f7f9c',8)
        b=cue(3,.8)
        if b>.02:arr(1190,f(1190)-90,1190,f(1190)+80*b,'c0392b',14,b);txt(1190,560,'往里压',54,'c0392b',b=1,a=b)
    signpost('§13.2','弯曲表面','第六版下册　第 340–346 页','',right)


def skin(bend,a1=1,a2=1,net=1,y=420,lab=True):
    """Water surface; bend > 0 bulges up. Shows the edge pulls on a small patch and their sum."""
    f=lambda x:y-170*bend*(1-((x-620)/500)**2)+85*bend
    pts=[(120+10*i,f(120+10*i)) for i in range(101)];poly(pts+[(1120,680),(120,680)],'1b5f80',a=.85);path(pts,GLASS,6)
    L,R=470,770;path([(L+10*i,f(L+10*i)) for i in range(31)],gold,14)
    s=2*170*bend*150/500**2*1.;t=atan2_(s);s0=3*sin(7*g.T)
    arr(L,f(L),L-190*cos(t)*a1-s0*0,f(L)+190*sin(t)*a1,coral,12,a1);arr(R,f(R),R+190*cos(t)*a2,f(R)+190*sin(t)*a2,coral,12,a2)
    if net>.02 and abs(bend)>.05:
        h=2*190*sin(t)*1.;X=620;arr(X,f(X),X,f(X)+h*net,mint,17,net)
    return f


def atan2_(s):
    """Small-angle safe arctangent, exaggerated for the eye."""
    return 2.2*s/(1+abs(s))


def s04():
    a=cue(3,.9);b=cue(4,.8);f=skin(0,a,max(b,a*.999) if b>.02 else a,0);dot(620,f(620),17,'ffffff',a=cue(5))
    if cue(5)>.02:dot(620,f(620),40+5*sin(4*g.T),mint,7,a=cue(5))
    tag(1330,300,'左边拉',coral,300,a,56);tag(1330,410,'右边也拉',coral,300,b,56);tag(1330,540,'正好抵掉',mint,340,cue(5),58);txt(330,640,'水',56,'ffffff',b=1);txt(620,350,'取一小块',44,gold,b=1,a=cue(1));txt(1330,670,'图 13.5',32,g.sub)


def s05():
    v=cue(1,1.2);skin(.75*v,1,1,cue(4,1.));tag(1330,300,'斜着往下拉',coral,380,cue(2),54);tag(1330,500,'往里压',mint,340,cue(5),72);txt(330,640,'水',56,'ffffff',b=1)


def s06():
    v=mix(.0,-.75,cue(1,1.2));skin(v,1,1,cue(4,1.));tag(1330,300,'斜着往上拉',coral,380,cue(3),54);tag(1330,500,'往外提',mint,340,cue(5),72);txt(330,640,'水',56,'ffffff',b=1)


def s07():
    y=390
    for k,(x,r,i) in enumerate(((270,148,1),(690,74,3),(1100,37,6))):
        b=cue(i,.7);n=cue(1 if k==0 else (5 if k==1 else 7),.9);L=30*2**k
        if b>.02:
            dot(x,y,r*b,'2b7697');dot(x,y,r*b,GLASS,6)
            for j in range(6):
                t=pi/6+2*pi*j/6
                if n>.02:arr(x+(r+L*1+14)*cos(t),y+(r+L+14)*sin(t),x+(r+14+L*(1-n))*cos(t),y+(r+14+L*(1-n))*sin(t),coral,8+2*k,n)
            txt(x,655,('1 份','2 份','4 份')[k],62,coral,b=1,a=n)
    tag(1410,200,'半径减半',gold,300,cue(6),50);tag(1410,300,'劲翻倍',mint,300,cue(7),50);txt(1410,655,'式 13.15',32,g.sub)


def s08():
    a=cue(1)
    with layer(opacity=max(.0,a)):
        pts=lambda r:[(330+r*cos(t),760+r*sin(t)) for t in [-pi*.86+pi*.72*i/40 for i in range(41)]]
        p1,p2=pts(520),pts(470);poly(p1+p2[::-1],'5db2ff',a=.6)
        path(p2,mint,8,.3+.7*cue(2));path(p1,gold,8,.3+.7*cue(3))
    b=cue(4,.8)
    if b>.02:
        for j in(-1,0,1):
            t=-pi/2+.42*j
            arr(330+640*cos(t)*1,760+640*sin(t),330+530*cos(t),760+530*sin(t),gold,10,b);arr(330+462*cos(t),760+462*sin(t),330+355*cos(t),760+355*sin(t),mint,10,b)
    txt(330,590,'泡里',54,ice,b=1,a=a);tag(690,210,'外头一面',gold,300,cue(3),46);tag(330,490,'里头一面',mint,300,cue(2),46)
    for x,r,t,i in((1000,130,'+5 Pa',5),(1370,65,'+10 Pa',7)):
        q=cue(i,.6);soap(x,400,r*q);txt(x,610,t,76,coral,b=1,a=cue(i+1))
    txt(1190,690,'表面张力取 25 mN/m',32,g.sub)


def press(x,y0,p,q,t,a=1,u=14,inn=False):
    with layer(opacity=a):box(x-55,y0-p*u,110,p*u,q,6);txt(x,y0-p*u+(p*u/2 if inn else -36),f'{p:.0f} Pa',46 if inn else 52,'0c2a3a' if inn else q,b=1);txt(x,y0+36,t,42,ice,b=1)


def s09():
    v=clamp(during(2,4))*.8 if cue(2,.1)>.02 else 0;e=ease(v/.8)*.8 if v else 0;r=mix(85,37,e);R=share(170,85,r);a,b=rig(R,r,1,330,870)
    soap(a[0],a[1],R);soap(b[0],b[1],r)
    gas(330,870,520,cue(2,.5)*1.)
    press(1210,600,850/R,mint,'大泡',1,13);press(1410,600,850/r,coral,'小泡',1,13);
    txt(1310,690,'里头多压多少',40,g.sub);tag(800,200,'越小压得越狠',coral,440,cue(4),52);tag(600,690,'回不来了',gold,360,cue(6),54)


def s10():
    v=cue(1,1.2);p=10/mix(1,.5,v);u=78
    soap(250,490-156,156);soap(560,490-u*mix(1,.5,v),u*mix(1,.5,v));line(80,492,700,492,ALLOY,5);txt(250,550,'2 cm',54,ice,b=1);txt(560,550,f'{mix(1,.5,v):.1f} cm',54,ice,b=1)
    press(900,620,5,mint,'大泡',1,20,True);press(1090,620,p,coral,'小泡',1,20)
    d=cue(4,.6);h=(p-5)*20
    dashed_box(835,620-p*20,130,h,gold,5,d,6)
    txt(1380,280,f'差 {p-5:.0f} Pa',70,gold,b=1,a=max(d,1-cue(1,.3)));tag(1380,450,'三倍',mint,300,cue(5),100)


def s11():
    v=cue(5,2.2);n=90;base=[]
    for i in range(n+1):
        t=2*pi*i/n;r=1+.42*cos(2*t+.5)+.2*sin(3*t)+.1*cos(5*t);base.append((t,r))
    k=sqrt(sum(r*r for _,r in base[:-1])/n);w=(1-v)*(1+.03*sin(3*g.T));A=[]
    for t,r in base:
        rr=mix(1,r/k,w);A.append((t,rr))
    k2=sqrt(sum(r*r for _,r in A[:-1])/n);pts=[(560+165*r/k2*cos(t),425+165*r/k2*sin(t)) for t,r in A];poly(pts,'5aa9d6',a=.9);path(pts,'dff4fb',6)
    dot(500,370,15,'ffffff',a=.8)
    for i in range(0,n,9):
        p0,p1,p2=pts[i-4 if i>=4 else i-4+n],pts[i],pts[(i+4)%n];ax,ay=p1[0]-p0[0],p1[1]-p0[1];bx,by=p2[0]-p1[0],p2[1]-p1[1]
        cr=(ax*by-ay*bx)/(hypot(ax,ay)*hypot(bx,by)*(hypot(ax,ay)+hypot(bx,by))/2+1e-6)*185;tx,ty=p2[0]-p0[0],p2[1]-p0[1];L=hypot(tx,ty);nx,ny=-ty/L,tx/L
        m=max(-95,min(105,55*cr));c=cue(3) if m>0 else cue(4)
        if abs(m)>12:
            if m>0:arr(p1[0]-nx*(m+12),p1[1]-ny*(m+12),p1[0]-nx*10,p1[1]-ny*10,coral,8,c)
            else:arr(p1[0]-nx*8,p1[1]-ny*8,p1[0]+nx*(m-8),p1[1]+ny*(m-8),mint,8,c)
    tag(1200,290,'尖的压得狠',coral,420,cue(3),58);tag(1200,420,'凹的往外提',mint,420,cue(4),58);tag(1200,560,'推成一个球',gold,420,cue(6),58);txt(560,690,'图 13.7',32,g.sub)


def capil(x,w,h,y=560,top=150,q='2b86ad',up=True,a=1):
    """Glass capillary in a dish. h > 0 column above the outer level."""
    with layer(opacity=a):
        box(x-w/2+3,y-h,w-6,h+90 if h>-80 else 10,q,0,a=.95);m=min(w*.32,26)*(1 if up else -1);Y=y-h
        pts=[(x-w/2+3+(w-6)*i/20,Y-m+2*m*(1-(2*i/20-1)**2)) for i in range(21)]
        poly(pts+[(x+w/2-3,Y+max(w*.5,20)),(x-w/2+3,Y+max(w*.5,20))],q)
        path(pts,'dff4fb',5);line(x-w/2,top,x-w/2,y+90,GLASS,6);line(x+w/2,top,x+w/2,y+90,GLASS,6)


def dish(x,y,w,q='2b86ad',h=130):
    box(x,y,w,h,q,6,a=.6);line(x,y,x+w,y,GLASS,5,.8);path([(x,y-50),(x,y+h),(x+w,y+h),(x+w,y-50)],GLASS,7)


def s12():
    v=cue(4,2.);h=300*v;dish(150,540,760);capil(530,110,h,540,140)
    if cue(3)>.02:arr(530,540-h-20,530,540-h-115,mint,15,cue(3))
    if v>.05:arr(640,540-h,640,540-h+300*v,coral,12,min(1,4*v));txt(690,540-h/2,'分量',48,coral,-1,b=1,a=min(1,4*v))
    tag(1220,280,'凹面往上提',mint,420,cue(3),58);tag(1220,470,'分量坠住',coral,420,cue(5),58);txt(1220,660,'图 13.8',32,g.sub)


def s13():
    y=630;box(130,y,900,60,'2b86ad',6,a=.6);line(130,y,1030,y,GLASS,5)
    u=30
    for k,(x,w,h,i,t) in enumerate(((270,120,1.47,3,'1.5 cm'),(560,44,4.4,1,''),(840,18,14.7,5,'14.7 cm'))):
        v=cue(i,1.4) if k!=1 else cue(1,1.2);H=h*u*v;X=x
        box(X-w/2+3,y-H,w-6,H+40,'2b86ad',0);m=min(10,w*.2);line(X-w/2+3,y-H,X+w/2-3,y-H,'dff4fb',5);line(X-w/2,160,X-w/2,y+40,GLASS,5);line(X+w/2,160,X+w/2,y+40,GLASS,5)
        if t:txt(X+(165 if k==0 else 130),y-H-10 if k==0 else y-H+20,t,52,gold,b=1,a=cue(i+1))
    txt(430,210,'粗 2 mm',46,ice,b=1,a=cue(3)) ;txt(990,420,'粗 0.2 mm',46,ice,b=1,a=cue(5))
    tag(1310,300,'越细，越高',mint,420,cue(2),62);txt(1310,420,'水，完全沾湿玻璃',40,g.sub);txt(1310,480,'式 13.17',32,g.sub);txt(560,720,'管子粗细不按比例',30,g.sub)


def s14():
    dish(140,440,520,'2b86ad',220);capil(400,100,210,440,150);txt(400,700,'水',52,WAT,b=1)
    a=cue(1);v=cue(5,1.4)
    with layer(opacity=.2+.8*a):
        dish(860,440,520,'aab6bd',220);box(1073,360,94,292,'0b2431',0)
        H=130*v;box(1073,440+H,94,652-440-H,'c3ccd1',0);pts=[(1073+94*i/20,440+H+16-32*(1-(2*i/20-1)**2)) for i in range(21)];poly(pts+[(1167,440+H+30),(1073,440+H+30)],'c3ccd1');path(pts,'ffffff',5)
        line(1070,150,1070,620,GLASS,6);line(1170,150,1170,620,GLASS,6)
        if v>.03:arr(1120,440+H-130,1120,440+H-36,coral,15,v)
        txt(1120,700,'水银',52,'d5dde1',b=1)
    tag(980,220,'鼓的',coral,160,cue(4),50);tag(1420,330,'反而低',gold,260,cue(6),54);tag(240,250,'凹的',mint,160,cue(4),50)


def s15():
    box(110,480,420,180,'1b5f80',8,a=.9);line(110,480,530,480,GLASS,6);b=cue(2,.6);dot(770,500,58,'2b86ad',a=.3+.7*b);dot(770,500,58,GLASS,6,a=.3+.7*b)
    for k in range(6):p=(g.T*.3+Random(k+3).random())%1;dot(160+66*k,480-190*p,11,'bfe6f8',a=sin(pi*p))
    if b>.02:
        for k in range(14):
            p=(g.T*.55+Random(k+9).random())%1;t=-pi/2+2.4*k;dot(770+(58+130*p)*cos(t),500+(58+130*p)*sin(t),11,'bfe6f8',a=b*sin(pi*p))
    txt(320,710,'平水面',46,ice,b=1);txt(770,710,'小水珠',46,ice,b=1)
    gx,gy=1010,600;line(gx,gy,1480,gy,ALLOY,6);line(gx,gy,gx,170,ALLOY,6);v=cue(2,1.8)
    F=lambda r:2.718281828**(1.046/r);X=lambda r:gx+20+20*r;Y=lambda f:gy-60-900*(f-1)*.38
    line(gx,Y(1),1480,Y(1),ALLOY,4,.7);rs=[22-(22-2.6)*i/50 for i in range(int(50*v)+1)]
    if len(rs)>1:path([(X(r),Y(F(r))) for r in rs],mint,9)
    txt(1250,645,'水珠半径',42,ice,b=1);txt(gx+14,145,'要多浓的水汽',42,ice,-1,b=1)
    c=cue(4,.6)
    if c>.02:line(X(10),gy,X(10),Y(F(10)),gold,5,c);dot(X(10),Y(F(10)),15,gold,a=c);txt(X(10)+10,gy-24,'10 nm',40,gold,-1,b=1,a=c)
    tag(1350,360,'浓一成',gold,260,cue(6),60)


def s16():
    P=spots(23,26,130,160,900,480,80);C=((330,300),(820,260),(560,520));u=(g.T*.28)%1;c=sin(pi*u)**2*cue(3,.6)
    with layer(opacity=.5):
        for x,y,r in((350,330,190),(600,310,180),(850,360,190),(560,470,210)):dot(x,y,r,'2a4a5c')
    for k in range(26):
        a,b=P[k];q=C[k%3];i=k//3;t=2.4*i;X,Y=q[0]+20*sqrt(i)*cos(t),q[1]+20*sqrt(i)*sin(t);m=c if i<7 else 0;dx,dy=wob(k,10*(1-m));dot(mix(a,X,m)+dx,mix(b,Y,m)+dy,13,'9fdcf8')
    tag(1290,280,'刚凑成',ice,340,cue(3),56);tag(1290,420,'又散了',coral,340,cue(5),64);txt(560,690,'云里的水汽',44,g.sub)


def s17():
    with layer(opacity=.5):
        for x,y,r in((300,300,180),(600,290,170),(880,320,180)):dot(x,y,r,'2a4a5c')
    v=ease(during(2,4)) if cue(2,.1)>.02 else 0;f=cue(5,1.6);a=cue(1,1.)
    for k,(x,y) in enumerate(((300,300),(600,250),(880,320))):
        Y=mix(mix(150,y,a),640,f*f)
        R=mix(0,62,v);
        if R>2:
            if f>.05:poly([(x+R*cos(t),Y+R*sin(t)) for t in [-.35+(pi+.7)*i/40 for i in range(41)]]+[(x,Y-R*(1+.9*f))],'5aa9d6')
            dot(x,Y,R,'5aa9d6');dot(x,Y,R,'dff4fb',4,a=1-f)
        with layer(x,Y,1,.5*k):box(-17,-17,34,34,'ffe08a',4,a=a);box(-17,-17,34,34,'9a7a1c',4,3,a=a)
        if v<1:
            for j in range(9):
                p=clamp(v*2.2-.13*j);t=2.4*j+k;r=mix(150,R,p);dot(x+r*cos(t),Y+r*sin(t),12,'9fdcf8',a=(1-clamp(6*p-5))*cue(2,.5,.3))
    tag(1290,270,'碘化银细粒','ffe08a',400,a,54);tag(1290,410,'一上来就不小',mint,460,cue(3),54);tag(1290,560,'长成雨滴',gold,360,cue(5),58)


def pot(x,y,w,h):
    box(x+6,y+50,w-12,h-56,'2c7ea6',6,a=.8);line(x+6,y+50,x+w-6,y+50,GLASS,5,.8);path([(x,y),(x,y+h),(x+w,y+h),(x+w,y)],GLASS,8)
    for k in range(5):
        t=.5+.5*sin(9*g.T+1.7*k);X=x+w*(k+.5)/5;poly([(X-16,y+h+52),(X,y+h+16-8*t),(X+16,y+h+52)],'ff9a3d')


def s18():
    pot(140,270,380,330);pot(620,270,380,330);e=cue(6,.7);h=during(4,5) if cue(4,.1)>.02 else 0
    s=cue(2,.6)*(1-cue(4,.5))
    for k in range(3):
        p=(g.T*.5+k/3)%1;X=230+100*k;R=17*(1-p);dot(X,520,R+1,'dff4fb',4,a=s)
        for t in(0,pi/2,pi,3*pi/2):arr(X+62*cos(t),520+62*sin(t),X+30*cos(t),520+30*sin(t),coral,4,s*cue(3)) if cue(3)>.05 else None
    T=mix(.25,1,h)*(1-.35*e)
    line(470,300,470,540,'dfe8ec',16);line(470,mix(530,320,T),470,540,coral,9);dot(470,552,19,coral)
    if e>.02:
        for k in range(26):
            R=Random(k);p=(g.T*.9+R.random())%1;t=-pi/2+1.5*(R.random()-.5);d=330*p;x=330+150*(R.random()-.5)+d*cos(t);y=560+d*sin(t)*1.15;dot(x,max(150,y),9+20*R.random(),'dff4fb',4,a=e*(1-p))
    c=cue(7,.7)
    for k in range(4):
        x=690+78*k
        with layer(x,mix(300,582,c),1,.4*k,opacity=min(1,3*c)):poly([(-22,8),(-10,-14),(16,-10),(22,10)],'f1ead8')
    if c>.9:
        for k in range(16):R=Random(k+90);p=(g.T*.5+R.random())%1;x=690+78*(k%4)+8*sin(7*p+k);y=mix(560,324,p);dot(x,y,5+13*p,'dff4fb',4,a=min(1,6*(1-p))*cue(8,.5,.3))
    tag(330,700,'没有种子，炸开',coral,440,cue(6),48);tag(810,700,'有种子，稳了',mint,440,cue(8),48)
    tag(1290,300,'小泡被压扁',coral,400,cue(3),54);tag(1290,430,'越烧越烫',gold,400,cue(5),54);tag(1290,560,'碎瓷片','f1ead8',340,c,54)


def s19():
    v=ease(during(3,4)) if cue(3,.1)>.02 else 0;r=mix(108,48,v);R=share(150,108,r);a,b=rig(R,r,1)
    if v>.02:gas(470,1130,520,min(1,8*v)*(1-.6*cue(6)))
    soap(a[0],a[1],R);soap(b[0],b[1],r);c=cue(3)
    if c>.02:
        for q,(x,y),rr,L in((mint,a,R,70),(coral,b,r,70*R/r*.9)):
            for j in range(5):
                t=-pi/2+(j-2)*.75;L2=min(L,150);arr(x+(rr+L2+10)*cos(t),y+(rr+L2+10)*sin(t),x+(rr+8)*cos(t),y+(rr+8)*sin(t),q,9,c)
    tag(1400,640,'小的在推',coral,300,cue(6),56);tag(180,640,'大的在收',mint,300,cue(4),56)


def s20():
    w=cue(3,1.4);x,y,W,H=160,330,760,300;poly([(x+8,y+70),(x+W-8,y+70),(x+W-50,y+H-6),(x+50,y+H-6)],'1f6a8c',a=.9);line(x+20,y+70,x+W-20,y+70,GLASS,5,.8);path([(x,y),(x+46,y+H),(x+W-46,y+H),(x+W,y)],'dfe6ea',11)
    P=spots(2,30,240,430,600,150,46);b=cue(2,1.)
    for k in range(30):
        q=clamp(w*2.4-.05*k) if k<21 else 0;dx,dy=wob(k,6);surf(P[k][0]+dx,mix(P[k][1]+dy,395,ease(q)),.9*sin(k*2.1+.4*g.T),.46,0,b*(1-clamp(6*q-5)),0)
    X,Y=mix(540,1230,ease(w)),mix(378,500,w)-150*sin(pi*w);s=cue(1,1.)
    for k,(u,z,r) in enumerate(((-150,-20,46),(-62,-34,58),(40,-30,54),(136,-22,48),(-104,-96,42),(-8,-112,52),(88,-98,44))):
        rr=r*clamp(s*2-.15*k)
        if rr>2:
            soap(X+u,Y+z,rr)
            for j in range(7):t=2*pi*j/7+k;dot(X+u+rr*cos(t),Y+z+rr*sin(t),8,NON,a=b)
    if w>.02:line(X-210,Y+34,X+210,Y+34,'d8dfe3',12);line(X+210,Y+34,X+285,Y-36,'d8dfe3',12)
    tag(540,250,'少一大截',coral,400,cue(4),56);qmark(1230,210,140,cue(5,.4))


def poster():
    g.T=1.
    a,b=rig(190,95,1);soap(a[0],a[1],190);soap(b[0],b[1],95);arr(950,540,650,540,gold,16)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
