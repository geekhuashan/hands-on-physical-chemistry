"""第 133 集（§13.6 润湿作用）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


def glass(x,y,w,h,q,lev=.72,a=1,milk=0.):
    with layer(opacity=a):
        box(x+5,y+h*(1-lev),w-10,h*lev-5,q,8,a=.8)
        if milk>0:box(x+5,y+h*(1-lev),w-10,h*lev-5,'f2eef0',8,a=.75*milk)
        line(x+6,y+h*(1-lev),x+w-6,y+h*(1-lev),'ffffff',4,.7)
        path([(x,y),(x,y+h),(x+w,y+h),(x+w,y)],GLASS,7)


def flock(x,y,w,h,v,seed=3):
    """White shreds gathering in a cup."""
    for k,(u,z) in enumerate(spots(seed,14,x,y,w,h,42)):
        s=clamp(v*1.8-.06*k)
        if s>0:
            dx,dy=wob(k,5)
            for j in range(5):
                t=1.26*j+k;dot(u+dx+17*cos(t),z+dy+12*sin(t),15*s,'ffffff',a=.92)


def cups(v,mid=1.,fl=0.):
    la,lb=.72-.3*v,.72-.3*v
    glass(120,250,300,330,'4c9fd0',la);glass(1180,250,300,330,'e9a58d',lb)
    glass(650,250,300,330,'8fb4c6',.62*v+.02 if v>.01 else .02,mid,clamp(1.4*fl))
    if fl>0:flock(690,430,220,110,fl)


def cap(x,y,th,A=26000,q=WAT,a=1,rim='dff4fb',turn=0.):
    """A drop of fixed section area sitting at (x, y) with contact angle th degrees. Returns half-width, height."""
    t=min(max(th,6),174)*pi/180;R=sqrt(A/(t-sin(t)*cos(t)));c=-R*cos(t)*-1
    pts=[(R*sin(u),R*cos(t)-R*cos(u)) for u in [-t+2*t*i/60 for i in range(61)]]
    with layer(x,y,1,turn,opacity=a):
        poly(pts,q,a=.92);path(pts,rim,5)
        if th>40:dot(-R*.35*sin(t),R*cos(t)-R*.6,max(6,R*.1),'ffffff',a=.75)
    return R*sin(t),R*(1-cos(t))


def slab(x,y,w,h=70,q='5f8fa3',a=1,t=''):
    with layer(opacity=a):
        box(x,y,w,h,q,6,a=.55);line(x,y,x+w,y,'cfe6ee',5)
        if t:txt(x+70,y+h/2+4,t,40,'ffffff',b=1)


def bug(x,y,s=1.,a=1,fly=1.):
    """A mosquito."""
    if a<.02:return
    with layer(x,y,s,opacity=a):
        f=.5+.5*sin(40*g.T)*fly
        for k in(-1,1):
            path([(2,0),(k*16,26),(k*22,52)],'c9c2b4',3);path([(8,0),(8+k*26,18),(8+k*34,46)],'c9c2b4',3)
        poly([(0,-4),(-46,-40-26*f),(-70,-30-26*f),(-40,-6)],'e8f2f5',a=.65);poly([(4,-4),(-20,-52-20*f),(-46,-58-20*f),(-14,-6)],'e8f2f5',a=.65)
        path([(-52,14),(-4,0)],'a08c74',13);dot(8,-4,13,'a08c74');dot(26,-2,9,'c4b199');line(32,2,52,20,'c9c2b4',3)


def nub(x,y,w,n,h=26,r=13,a=1):
    """Lotus skin: a row of waxy bumps."""
    with layer(opacity=a):
        box(x,y,w,70,'3f8f4f',6);line(x,y,x+w,y,'246332',4)
        for k in range(n):X=x+w*(k+.5)/n;box(X-r*.8,y-h,r*1.6,h+2,'5fae6a',r*.8);dot(X,y-h,r,'8fd29a')


def scene(u,t=0.,ang=0.):
    """Tilted window pane with a stuck drop (left), tilted lotus leaf with a rolling bead (right)."""
    with layer(420,420,1,.3):
        slab(-310,0,620,44);h=cue(1,.5) if not ang else 1
        pts=None
        if h>0:
            cap(0,mix(-260,0,ease(h)),62,11000,a=min(1,3*h))
    with layer(1180,420,1,.3):
        leaf0();k=(g.T*.5)%1 if u>.02 else 0
        if u>.02:
            X=-250+620*k*k*1.1;dot(X,-44-.0*k,42,WAT,a=u*min(1,8*k)*min(1,6*(1-k)));dot(X+22*cos(9*k*6),-44+22*sin(9*k*6),8,'ffffff',a=u*min(1,8*k)*min(1,6*(1-k)))


def leaf0():
    pts=[(-310,0)]+[(-310+20*i,-10*sin(pi*i/31)) for i in range(1,31)]+[(310,0)]+[(310-20*i,70*sin(pi*i/31)) for i in range(1,31)]
    poly(pts,'3f8f4f');path(pts+pts[:1],'246332',5);line(-310,8,350,8,'246332',6)
    for k in range(6):line(-210+80*k,8,-165+80*k,44,'246332',3)


def rod(x,top,bot,w,q,a=1):box(x,top,w,bot-top,q,4,a=a)


def s01():
    scene(cue(4,.4))
    tag(420,650,'粘住',WAT,320,cue(2),60);tag(1180,650,'滚走',coral,320,cue(4),60);qmark(800,300,150,cue(6,.4))


def s02():
    a=cue(1);v=cue(2,1.)
    slab(110,560,520,64,a=.3+.7*a)
    w,h=150,110;y=560-170*v
    with layer(opacity=.3+.7*a):box(370-w,y-h,2*w,h,WAT,10,a=.9);line(370-w,y-h,370+w,y-h,'dff4fb',5)
    txt(370,y-h/2+4,'1 cm²',46,'0c2a3a',b=1,a=a)
    if v>.05:arr(370,y-h-10,370,y-h-110,gold,10,v)
    X=900;line(X,640,X,150,ALLOY,6)
    for k,(y,t,i) in enumerate(((600,'一指高',4),(450,'半米',5),(210,'一层楼',6))):
        b=.2+.8*cue(i,.4);line(X-24,y,X+24,y,ice,6);tag(X+190,y,t,ice,280,b,58)
        bug(X+440,y-10,.9,cue(i,.4)*(.35+.65*(1-cue(7))),1)
    bug(X-110,610,1.,cue(3),.3);qmark(1480,390,130,cue(7,.4))


def s03():
    def right():
        v=cue(4,1.3);line(880,560,1500,560,'7c6a46',7);box(880,563,620,50,'d8cba8',4)
        w,h=cap(1190,560,mix(150,38,v),30000,'5aa9d6',1,'2f6f92')
        for k in range(4):
            s=-1 if k%2 else 1;b=cue(3,.7)*(1-.4*v)
            arr(1190+s*(w*.55+30+40*(k//2)+70*v),535-24*(k//2),1190+s*(w*.55+130+40*(k//2)+70*v),535-24*(k//2),'a98f55',5,b*(.6+.4*sin(4*g.T+k)))
        tag(1190,660,'润湿','2f7f9c',300,cue(5),60);txt(1400,380,'空气',40,'8b7547',b=1,a=cue(3))
    signpost('§13.6','液-固界面与润湿','第六版下册　第 363–367 页','',right)


def s04():
    slab(150,480,900,90)
    w,h=cap(600,480,75,62000)
    t=75*pi/180;R=w/sin(t)
    a,b,c=cue(2),cue(3),cue(4)
    if a>.02:path([(600+R*sin(u),480+R*cos(t)-R*cos(u)) for u in [-t+2*t*i/60 for i in range(int(60*a)+1)]],WAT2,13)
    if b>.02:line(600-w,480,600-w-(450-w)*b,480,gold,13);line(600+w,480,600+w+(450-w)*b,480,gold,13)
    if c>.02:line(600-w*c,480,600+w*c,480,coral,13)
    txt(600,390,'水',60,'0c2a3a',b=1);txt(600,530,'玻璃',48,'ffffff',b=1)
    tag(1310,230,'水和空气',WAT2,400,a,56);tag(1310,370,'玻璃和空气',gold,400,b,56);tag(1310,510,'水和玻璃',coral,400,c,56)
    tag(600,655,'每一张都要花能量撑着',ice,760,cue(6),50)


def pair(gap,hot=0.):
    """Water column above, glass column below, `gap` px apart."""
    rod(200,130,340-gap/2,300,WAT,.9);rod(200,340+gap/2,620,300,'5f8fa3',.75)
    txt(350,225-gap/4,'水',62,'0c2a3a',b=1);txt(350,495+gap/4,'玻璃',56,'ffffff',b=1)
    if gap>3:line(200,340-gap/2,500,340-gap/2,WAT2,12);line(200,340+gap/2,500,340+gap/2,gold,12)
    else:line(200,340,500,340,coral,12)


def bars(v,back=0.):
    """Energy bars: 72 + 110 before, 74 after; 2.4 px per unit. v is 0 apart, 1 joined."""
    u=2.4;y0=620;line(760,y0,1180,y0,ALLOY,5)
    a=1-v
    if a>.01:
        with layer(opacity=min(1,2*a)):
            box(880,y0-110*u,170,110*u,gold,6);box(880,y0-182*u,170,72*u-4,WAT2,6)
    if v>.5:box(880,y0-74*u,170,74*u,coral,6,a=2*v-1)


def s05():
    v=ease(clamp(during(1,2)*1.25-.25));pair(120*(1-v));bars(v)
    b=cue(4,.6)
    if b>.02:
        dashed_box(880,620-182*2.4,170,108*2.4,mint,5,b,6);tag(1260,310,'少了这一截',mint,380,b,54)
    txt(965,665,'撑着要的能量',42,ice,b=1);tag(1265,530,'乐意贴',gold,320,cue(5),56)
    txt(350,672,'图 13.18',32,g.sub)


def s06():
    v=cue(3,1.3);pair(120*v)
    u=2.4;y0=620;line(760,y0,1180,y0,ALLOY,5);box(880,y0-74*u,170,74*u,coral,6,a=1-.0*v if v<.02 else max(0,1-2*v))
    if v>.02:
        with layer(opacity=min(1,2*v)):box(880,y0-110*u,170,110*u,gold,6);box(880,y0-182*u,170,72*u-4,WAT2,6)
    H=108*u;f=max(cue(2,.8)*.02,v)
    dashed_box(880,y0-182*u,170,H,coral,5,cue(2),6)
    if f>.02:arr(1095,y0-74*u,1095,y0-74*u-H*f,coral,12,1)
    tag(1300,300,'还回去',coral,300,cue(3),58);tag(1300,430,'黏附功',gold,300,cue(6,.4),64)
    txt(965,665,'撑着要的能量',42,ice,b=1);txt(350,672,'式 13.42',32,g.sub)


def s07():
    v=cue(5,1.3);z=1+.9*v
    with layer(mix(620,-60,v),480,z):
        slab(-420,0,900,90)
        w,h=cap(0,0,62,62000);line(-w,0,w,0,coral,9+5*cue(1))
    qmark(620,560,110,cue(2,.4)*(1-v)) if v<.98 else None
    tag(1280,300,'夹住了，量不着',coral,480,cue(3)*(1-min(1,2*v)),54)
    if v>.02:
        x=mix(620,-60,v)+w*z;r=72+6*sin(5*g.T);dot(x,480,r,gold,8,a=v);tag(1180,300,'看这条边',gold,420,clamp(2*v-1),64)


def ang(x,y,th,L=230,a=1,r=95,q=gold):
    """Contact angle at the right edge: tangent line and arc measured through the liquid."""
    t=th*pi/180
    if a<.02:return
    with layer(opacity=a):
        line(x,y,x-L*cos(t),y-L*sin(t),q,7);path([(x-r*cos(t*i/20),y-r*sin(t*i/20)) for i in range(21)],q,7)


def s08():
    t=mix(118,118,1);v=cue(5,1.8);th=mix(118,32,v)
    slab(120,520,980,90);w,h=cap(560,520,th,48000)
    L=250*cue(2,1.);X=560+w
    if L>5:line(X,520,X-L*cos(th*pi/180),520-L*sin(th*pi/180),gold,7)
    b=cue(4)
    if b>.02:path([(X-90*cos(th*pi/180*i/20),520-90*sin(th*pi/180*i/20)) for i in range(21)],gold,8,a=b)
    txt(1330,300,f'{th:.0f}°',130,gold,b=1,a=b);tag(1330,440,'接触角',gold,360,cue(7),62)
    tag(560,670,'角越小，贴得越开',ice,620,cue(6),54);txt(1330,560,'图 13.21',32,g.sub)


def s09():
    slab(120,500,1360,80);X=800;t=60*pi/180;k=3.1
    R=620;pts=[(X-2*R*sin(t),500)]+[(X-R*sin(t)+R*sin(u),500+R*cos(t)-R*cos(u)) for u in [-t+2*t*i/80 for i in range(81)]]
    with layer(0,0):
        pts=[(max(120,x),y) for x,y in pts];poly(pts+[(120,500)],WAT,a=.55);path([p for p in pts if p[0]>121],'dff4fb',5)
    txt(420,400,'水',62,'0c2a3a',b=1);s=3.*sin(7*g.T)*(1-cue(6))
    a,b,c=cue(3),cue(4),cue(5)
    if a>.02:arr(X,500,X+110*k*a+s,500,gold,12)
    if b>.02:arr(X,500,X-74*k*b+s,500,coral,12)
    if c>.02:arr(X,500,X-72*k*cos(t)*c+s,500-72*k*sin(t)*c,WAT2,12)
    dot(X,500,17,'ffffff');
    if cue(6)>.02:dot(X,500,34+4*sin(4*g.T),mint,7,a=cue(6))
    tag(X+330,430,'干玻璃',gold,300,a,54);tag(X-240,640,'湿玻璃',coral,300,b,54);tag(X+10,240,'水面',WAT2,260,c,54)
    tag(1280,640,'拉平了',mint,300,cue(6),58)


def s10():
    slab(90,520,640,80);w,h=cap(400,520,60,40000);ang(400+w,520,60,220,cue(1),85)
    txt(400,650,'60°',78,gold,b=1,a=cue(3))
    x0,y=820,300;u=4.;a=cue(2);b=cue(4,.8);c=cue(5,.5)
    with layer(opacity=a):box(x0,y,72*u,76,WAT2,8);txt(x0+36*u,y+40,'1 份',44,'0c2a3a',b=1)
    if b>.02:box(x0+72*u+5,y,36*u*b,76,gold,8);txt(x0+90*u+4,y+40,'半份',44,'2b1d05',b=1,a=b)
    txt(x0+36*u,y-34,'水的表面张力',38,WAT2,b=1,a=a);txt(x0+92*u,y+116,'cos 60°',36,gold,b=1,a=b)
    txt(1060,530,'10.8 µJ',112,mint,b=1,a=c);txt(1060,625,'每平方厘米',42,ice,b=1,a=c)


def ruler(x,y0,top,u,mx,step):
    box(x-34,top,68,y0-top,'e9dfc8',8)
    for k in range(int(mx/step)+1):y=y0-k*step*u;line(x-34,y,x-8,y,'6b5a38',5);txt(x-84,y,str(k*step),38,ice,b=1)


def s11():
    u=6.3;y0=640;v=cue(3,1.6)
    ruler(560,y0,210,u,60,20);txt(560,180,'cm',38,ice,b=1);line(600,y0,1100,y0,ALLOY,6)
    Y=y0-78-55*u*v;dx=8*sin(5*g.T)*v
    bug(790+dx,Y,1.5,.3+.7*cue(2),v if v else .2)
    if v>.05:line(600,y0-55*u,700,y0-55*u,mint,6,v)
    tag(1230,235,'55 cm',mint,360,cue(3,.5,.6),88);tag(1230,420,'10.8 µJ',gold,340,1,58);tag(1230,560,'一只蚊子，2 mg',ice,440,cue(2),46)


def s12():
    v=cue(2,1.6);th=mix(60,110,v);a=cue(1,1.)
    slab(90,520,640,80);box(90,508,640*a+.1,14,'f5e3a8',5);w,h=cap(400,508,th,40000);ang(400+w,508,th,200,1,80)
    txt(400,655,f'{th:.0f}°',78,gold,b=1);txt(660,655,'蜡',52,'f5e3a8',b=1,a=a)
    x0=840;u=55;k=cue(4,1.);W=mix(10.8,4.7,k)
    dashed_box(x0,280,10.8*u,90,ALLOY,4,1,8);box(x0,280,W*u,90,mint if k<.5 else coral,8)
    txt(1130,470,f'{W:.1f} µJ',104,mint if k<.5 else coral,b=1);txt(1130,570,'揭开一平方厘米',42,ice,b=1)


def s13():
    v=cue(7,1.6);slip=mix(0,620,v*v)
    nub(90,520,1420,26,44,15);a=cue(5)
    R=185;X=560+slip;y=476-R*cos(.42)*1.0
    dot(X,y,R,WAT,a=.93);dot(X,y,R,'dff4fb',6);p=slip/R;dot(X+92*cos(-2.2+p),y+92*sin(-2.2+p),20,'ffffff',a=.8)
    if a>.02 and v<.5:
        for k in range(5):dx=-110+55*k;dot(560+dx-2,500+3*sin(3*g.T+k),11,'ffffff',4,a=a*(1-2*v))
    tag(1230,200,'叶面有蜡','f5e3a8',380,cue(2)*(1-min(1,4*v)),54);tag(1230,310,'布满小疙瘩','8fd29a',380,cue(3)*(1-min(1,4*v)),54);tag(330,655,'底下垫着空气',ice,440,a,54);tag(1180,655,'贴着的地方少',gold,440,cue(6),54)


def s14():
    for k,(x,y,i) in enumerate(((110,560,1),(570,440,4),(1030,320,6))):
        b=.25+.75*cue(i,.5)
        with layer(opacity=b):
            box(x,y,455,640-y,'173f52',6);line(x,y,x+455,y,(WAT2,mint,gold)[k],9)
            txt(x+228,y+46,('贴上','钻进去','铺成一层')[k],58,(WAT2,mint,gold)[k],b=1)
            if k==0:cap(x+228,y-4,110,15000)
            if k==1:
                box(x+110,y-84,236,80,WAT,8,a=.85)
                for j in range(6):line(x+140+35*j,y-100,x+140+35*j,y-8,'f3dfae',11)
            if k==2:box(x+20,y-22,415*max(.1,cue(6,1.)),18,WAT,6);line(x+20,y-22,x+20+415*max(.1,cue(6,1.)),y-22,'dff4fb',4)
        txt(x+228,680,('角小于 180°','角小于 90°','角差不多 0°')[k],46,ice,b=1,a=b)
    txt(230,190,'课本第 364 页',32,g.sub);b=cue(7)
    if b>.02:arr(330,360,760,215,coral,11,b)


def slit(x,q,t):
    for k in(0,1):
        X=x+k*310;box(X,250,160,330,q,70)
        for j in range(5):path([(X+12,290+60*j),(X+80,305+60*j),(X+148,285+60*j)],t,4)


def s15():
    a=cue(1);b=cue(5)
    v=cue(4,1.6)
    with layer(opacity=.3+.7*a):
        slit(150,'e6d3b1','b99e6d');box(150,190,470,64,WAT,8,a=.9)
        d=mix(300,520,v);L,R=310,460;pts=[(L,250),(R,250)]+[(mix(R,L,i/20),d-46*(1-(2*i/20-1)**2)+20) for i in range(21)];poly(pts,WAT,a=.9);path(pts[2:],'dff4fb',5)
        if v>.05:arr(385,380,385,460,'0c2a3a',9,v*(1-cue(4,.3,1.4)*.0))
    with layer(opacity=.25+.75*b):
        slit(980,'4b6a86','2c4258');box(980,150,470,100,WAT,8,a=.9)
        L,R=1140,1290;h=34+7*sin(5*g.T)*b;pts=[(L,249)]+[(mix(L,R,i/20),249+h*(1-(2*i/20-1)**2)) for i in range(21)]+[(R,249)];poly(pts,WAT,a=.9);path(pts,'dff4fb',5)
    if cue(6)>.02:arr(1215,420,1215,310,coral,12,cue(6))
    tag(385,645,'毛巾，角小于 90°',mint,540,cue(3),52);tag(1215,645,'雨衣，角大于 90°',coral,540,b,52)


def s16():
    v=cue(5,1.3);w=cue(7,1.2)
    slab(90,450,620,80);slab(890,450,620,80)
    W=mix(70,300,v)
    if v<.35:cap(400,450,mix(60,14,v/.35),15000,a=max(.0,cue(1)*(1-max(0,v-.25)*10)))
    if v>.25:box(400-W,428,2*W,20,WAT,8,a=min(1,(v-.25)*8));line(400-W,428,400+W,428,'dff4fb',4,min(1,(v-.25)*8))
    a=cue(6)
    for k in range(5):path([(1200+(40+26*k)*cos(t),418+0*k+(6+5*k)*sin(t)+34) for t in [2*pi*i/40 for i in range(41)]],'e7c27a',4,a=.0*a)
    if a>.02:box(905,440,590,12,'e7c27a',6,a=a)
    if a>.02:box(905,422,590,18,WAT,8,a=a*(1-min(1,2*w)))
    for k in range(5):
        if w>.3:cap(970+115*k,440,98,2600+700*(k%3),a=min(1,(w-.3)*2.5))
    tag(400,630,'铺成一片',mint,420,cue(5),58);tag(1200,630,'缩成一颗颗',coral,420,cue(7),58)
    txt(400,300,'刚洗净',52,ice,b=1,a=cue(4));txt(1200,300,'沾了油',52,'e7c27a',b=1,a=a);tag(800,190,'角差不多是 0°',gold,520,cue(3),54)


def cupd(x,a,film,bead):
    """An upside-down tumbler with either a water film or beads."""
    P=lambda s,k:(x+s*mix(120,165,k),mix(190,560,k))
    with layer(opacity=a):
        poly([P(-1,0),P(1,0),P(1,1),P(-1,1)],'9fc6d6',a=.22)
        if film>.01:
            poly([P(-1,0),P(1,0),P(1,film),P(-1,film)],WAT,a=.5)
            for k in range(5):
                y=(g.T*.35+k*.2)%1
                if y<film:path([(x-95+48*k+5*sin(9*y+j*.6),mix(190,560,y)+j*9-36) for j in range(6) if mix(190,560,y)+j*9-36>196],'dff4fb',4,a=.6)
        path([P(-1,1),P(-1,0),P(1,0),P(1,1)],GLASS,9)
        for k,(u,z) in enumerate(spots(9,20,-100,225,200,300,44)):
            s=clamp(bead*1.8-.04*k)
            if s>0:dot(x+u,z,(11+4*(k%3))*s,WAT);dot(x+u-4,z-5,4*s,'ffffff',a=.85)


def s17():
    line(150,566,1450,566,ALLOY,7)
    cupd(450,1,cue(2,1.2),0);cupd(1150,1,0,cue(2,1.2))
    tag(450,645,'干净了',mint,360,cue(4),62);tag(1150,645,'还有油',coral,360,cue(6),62)
    txt(790,300,'水膜',54,WAT2,b=1,a=cue(3));txt(790,400,'水珠',54,WAT2,b=1,a=cue(5))
    if cue(3)>.02:arr(720,300,640,300,WAT2,6,cue(3))
    if cue(5)>.02:arr(860,400,965,400,WAT2,6,cue(5))


def s18():
    a=cue(2);tag(210,270,'贴得开',mint,300,.3+.7*a,60);tag(210,560,'贴不住',coral,300,.3+.7*cue(8),60)
    for k,(x,t,i) in enumerate(((560,'喷药',3),(900,'印刷',4),(1240,'焊接',5))):
        b=.15+.85*cue(i,.5);v=cue(i,1.)
        with layer(x,270,opacity=b):
            if k==0:
                with layer(0,10,.42,0):leaf0()
                cap(-10,6,mix(120,16,v),4200)
            if k==1:
                box(-120,-60,240,130,'f4efe2',6)
                for j in range(3):line(-95,-30+36*j,-95+190*clamp(v*3-j)+.1,-30+36*j,'23323b',13)
            if k==2:
                box(-130,20,260,40,'c77b3f',5);line(0,20,0,-90,'d8dfe3',12);cap(0,20,mix(130,35,v),5200,'d5dce0',1,'ffffff')
            txt(0,118,t,48,ice,b=1)
    for k,(x,t,i) in enumerate(((680,'雨衣',9),(1120,'防水布',10))):
        b=.15+.85*cue(i,.5)
        with layer(x,560,opacity=b):
            if k==0:poly([(-50,-90),(50,-90),(120,-20),(86,14),(62,-10),(70,76),(-70,76),(-62,-10),(-86,14),(-120,-20)],'e8b23c');line(0,-88,0,76,'a87a1c',5)
            else:poly([(-150,-30),(0,-95),(150,-30),(130,76),(-130,76)],'4f7fa3');line(0,-95,0,76,'2d536f',5)
            for j in range(4):
                p=(g.T*.7+j*.25)%1;dot(-60+40*j,mix(-60,60,p),11,'bfe6f8',a=sin(pi*p))
            txt(0,118,t,48,ice,b=1)


def s19():
    scene(cue(6,.4),0,1)
    for x,t,q,i,j,f in((420,'角小',WAT2,3,4,1.),(1180,'角大',coral,7,9,.16)):
        txt(x,600,t,54,q,b=1,a=cue(i));b=cue(j,.7)
        if b>.02:box(x-250,640,500*f*b,46,q,8);dashed_box(x-250,640,500,46,ALLOY,3,.8*b,8)
    txt(800,663,'揭开的账',44,ice,b=1,a=cue(4));txt(1180,200,'贴着的又少',46,ice,b=1,a=cue(8))


def s20():
    a=1-cue(3,.5)
    if a>.01:
        with layer(opacity=a):
            slab(300,500,1000,80);v=cue(2,1.4);cap(800,500,mix(75,26,v),36000)
            if v>.02:
                for k in range(5):
                    p=clamp(v*1.8-.12*k);dot(800-60+30*k,mix(180,440,p),12,NEG,a=1-clamp(6*p-5))
            tag(800,650,'加点洗发水',NEG,460,cue(2),58)
    b=cue(3,.6,-.05)
    if b>.01:
        with layer(opacity=b):
            v=cue(4,1.3);cups(v,1,cue(5,1.));tag(270,650,'洗发水',NEG,400,1,56);tag(1330,650,'护发素',POS,400,cue(4),56);tag(800,650,'白絮',ice,400,cue(5),56)
    qmark(800,190,120,cue(6,.4))


def poster():
    g.T=.9
    with layer(420,420,1,.3):slab(-310,0,620,44);cap(0,0,62,14000)
    with layer(1180,420,1,.3):leaf0();dot(40,-50,48,WAT);dot(24,-66,11,'ffffff')
    tag(420,650,'粘住',WAT,320,1,64);tag(1180,650,'滚走',coral,320,1,64)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
