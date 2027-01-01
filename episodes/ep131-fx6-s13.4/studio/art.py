"""第 131 集（§13.4 铺展）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


OILQ='f0b84a'


def mol(x,y,turn=0.,s=.62,a=1,tail=74):surf(x,y,turn,s,0,a,0,tail)


def bowl(x,y,r,a=1,q='8a5a2c'):
    with layer(opacity=a):
        dot(x,y,r+26,'dfe6ea');dot(x,y,r+26,'9fb0b8',5);dot(x,y,r,q)
        for k in range(7):
            t=.9*k+.05*g.T;rr=r*(.35+.09*k);dot(x+rr*cos(t),y+rr*sin(t),5,'b98345')


def slick(x,y,r,a=1,rim=0.):
    """A patch of oil seen from above, with wandering rainbow rings."""
    if r<2:return
    dot(x,y,r,OILQ,a=a*.55)
    for k,q in enumerate(('ff9f7a','9fe0c8','a9b8ff')):dot(x,y,r*(.86-.2*k+.02*sin(2*g.T+k)),q,6,a=a*.6)
    dot(x,y,r,'fff0c2',5+7*rim,a=a)


def s01():
    for k in range(2):bowl(420+760*k,390,210,.4+.6*cue(1))
    u=cue(2,.7);v=cue(4,2.)
    for k,R in enumerate((mix(34,202,v),46)):
        x=420+760*k
        if 0<u<1:dot(x,mix(150,390,u*u),26,OILQ)
        if u>=1:slick(x,390,R,1,k)
    tag(420,670,'铺开了',mint,360,cue(5),58);tag(1180,670,'守成一圈',coral,360,cue(7),58);qmark(800,390,160,cue(9,.4))


def drop(x,y,r,a=1,q=OILQ):
    pts=[(x+r*.98*cos(t),y+r*sin(t)) for t in [-.35+(pi+.7)*i/40 for i in range(41)]]+[(x,y-1.9*r)]
    poly(pts,q,a=a);dot(x-r*.35,y-.0*r,r*.17,'ffffff',a=.8*a)


def s02():
    b=.2+.0;drop(260,360,80+6*sin(2*g.T));tag(260,560,'一滴油',OILQ,300,1,60)
    v=cue(1,1.3);arr(390,370,390+150*v,370,gold,11,v)
    P=(('一只盘子',4,720),('一张桌子',5,1010),('一间屋子',6,1330))
    for k,(t,i,x) in enumerate(P):
        a=.2+.8*cue(i,.4)
        with layer(x,370,opacity=a):
            if k==0:dot(0,0,86,'e8eef0');dot(0,0,86,'9fb0b8',6);dot(0,0,54,'c9d4d9',4)
            if k==1:box(-120,-70,240,140,'a87a4c',10);box(-120,-70,240,140,'6a4726',10,5)
            if k==2:box(-170,-150,340,300,'d9c39a',6);box(-170,-150,340,300,'8e744a',6,6);line(-60,150,40,150,'0b2431',10);box(-140,-120,110,150,'7fa3b5',8);box(40,-120,100,60,'a87a4c',6)
        tag(x,590,t,ice,300,a,54)
    qmark(900,185,110,cue(7,.4))


def s03():
    def right():
        v=cue(2,1.4);w=cue(3,1.2);line(880,420,1500,420,'2f7f9c',6);box(880,423,620,150,'a9d3e0',4)
        if w<.98:
            R=mix(90,290,v);h=mix(70,16,v)
            poly([(1190+R*cos(t),418-h*max(0,sin(t))*(1)) for t in [pi*i/40 for i in range(41)]],'e0a73a',a=1-w)
        if w>.02:
            for k in range(13):
                with layer(910+47*k,424,.8,.06*sin(2*g.T+k),opacity=w):path([((5 if i%2 else -5)*(i>0),-14-10*i) for i in range(8)],'b98a2f',8);dot(0,0,16,'2f7f9c')
        txt(1190,500,'水',52,'22566a',b=1);txt(1190,250,'油',56,'9a6f16',b=1,a=1-w)
    signpost('§13.4','液-液界面的性质','第六版下册　第 352–359 页','',right)


YO,HO=440,100


def sideoil(X,a=1,h=HO,x0=110,x1=1060,wt=7,lab=True):
    """Oil film (left) on soup, edge at X; the three interfaces in three colours."""
    with layer(opacity=a):
        box(x0,YO,x1-x0,230,'7a5230',6,a=.9);r=min(h,X-x0-4)
        pts=[(x0,YO),(X,YO)]+[(X-r+r*cos(t),YO-h*sin(t)) for t in [pi/2*i/16 for i in range(17)]]+[(x0,YO-h)]
        poly(pts,OILQ,a=.75);line(X,YO,x1,YO,WAT2,wt+4);line(x0,YO,X,YO,coral,wt+4);path(pts[1:],'fff0c2',wt+4)
        if lab:txt(x0+120,YO-h/2,'油',52,'3b2a08',b=1);txt(x0+120,YO+110,'汤',56,'ffffff',b=1)


def s04():
    v=ease(during(1,2)) if cue(1,.1)>.02 else 0;X=560+230*v;sideoil(X)
    if v<1:arr(600+230*v,330,700+230*v,330,gold,11,1)
    a=cue(2);dashed_box(560,YO-HO-14,236,HO+28,mint,5,cue(1),8)
    tag(1310,250,'汤的面，没了',WAT2,440,cue(3),52);tag(1310,400,'油的上面','fff0c2',400,cue(5),52);tag(1310,530,'油和汤中间',coral,400,cue(6),52)
    b=.5+.5*sin(6*g.T)
    if cue(5)>.05:line(570,YO-HO,688,YO-HO,'ffffff',10,b*cue(5))
    if cue(6)>.05:line(570,YO,790,YO,'ffffff',10,b*cue(6))


def ledger(a,b,c,d,gain):
    """Saved 70 against spent 32 + d, drawn to scale."""
    u=8.6;x=130
    txt(x,160,'省下',48,WAT2,-1,b=1,a=a)
    if a>.02:box(x+130,125,70*u*a,70,WAT2,6);txt(x+130+35*u,162,'70',50,'0c2a3a',b=1,a=a)
    txt(x,270,'花掉',48,coral,-1,b=1,a=b)
    if b>.02:
        box(x+130,235,32*u*b,70,'fff0c2',6);txt(x+130+16*u,272,'32',50,'3b2a08',b=1,a=b)
        if c>.02:box(x+130+32*u+4,235,d*u*c-4,70,coral,6);txt(x+130+(32+d/2)*u,272,f'{d:.0f}',50,'3b0f06',b=1,a=c)
    e=32+d
    if gain>.02:
        q=mint if e<70 else 'ff4d3a';x0=x+130+min(e,70)*u;x1=x+130+max(e,70)*u
        dashed_box(x0+2,112,x1-x0-4,206,q,5,gain,6)
        txt(1160,215,('赚 ' if e<70 else '亏 ')+f'{abs(70-e):.0f}',96,q,b=1,a=gain)


def s05():
    global YO
    ledger(cue(2,.8),cue(3,.6),cue(3,.6,.5),25,cue(4))
    v=cue(5,1.8);YO=520;sideoil(480+430*v,1,70,110,1480,4);YO=440
    if v>.02:arr(530+430*v,485,640+430*v,485,mint,11,v)
    txt(1330,650,'假设读数，mN/m',34,'e8d9c8')


def puddle(x,y,w,h,a=1,up=.72):
    """An oil lens: most above, some below the soup line."""
    f=lambda s,k:[(x+w*cos(pi*i/40),y-s*h*k*sin(pi*i/40)) for i in range(41)]
    poly(f(1,up)+f(-1,1-up)[::-1],OILQ,a=a*.95);path(f(1,up),'fff0c2',7,a);path(f(-1,1-up),coral,7,a)


def s06():
    k=cue(2,1.2);ledger(1,1,1,mix(25,42,k),cue(5,.5) if k>.9 else 0)
    box(110,540,1370,140,'7a5230',6,a=.9);w=mix(330,190,cue(5,1.6));line(110,540,1480,540,WAT2,8);puddle(560,540,w,mix(80,139,cue(5,1.6)))
    tag(1120,470,'缩着',coral,300,cue(6),58);txt(200,615,'汤',52,'ffffff',b=1);txt(1330,650,'假设读数，mN/m',34,'e8d9c8')


def s07():
    v=cue(6,1.6);X=560+170*v;y=430;box(110,y,1380,230,'7a5230',6,a=.9);line(X,y,1490,y,WAT2,8)
    w=X-110;poly([(110,y-130)]+[(110+w*i/40,y-130*(1-(i/40)**2.2)) for i in range(41)]+[(110+w*(40-i)/40,y+80*(1-((40-i)/40)**2.2)) for i in range(41)],OILQ,a=.9)
    path([(110+w*i/40,y-130*(1-(i/40)**2.2)) for i in range(41)],'fff0c2',6);path([(110+w*i/40,y+80*(1-(i/40)**2.2)) for i in range(41)],coral,6)
    txt(220,y-30,'油',56,'3b2a08',b=1);s=3*sin(7*g.T)*(1-v);a,b=cue(3),cue(4)
    if a>.02:arr(X,y,X+300*a+s,y,WAT2,15)
    if b>.02:
        t=.5;arr(X,y,X-32*4.3*cos(t)*b+s,y-32*4.3*sin(t)*b,'fff0c2',11);t=.33;arr(X,y,X-25*4.3*cos(t)*b+s,y+25*4.3*sin(t)*b,coral,11)
    dot(X,y,17,'ffffff');tag(X+290,y-70,'汤面',WAT2,260,a,54);tag(X-150,y-190,'油的两面','fff0c2',340,b,50)
    if v>.03:arr(X-60,620,X+90,620,mint,12,v)
    tag(1250,620,'外拉的劲赢了',mint,460,v,52);txt(1380,200,'图 13.12',32,g.sub)


def s08():
    for k,(x0,q,L,t) in enumerate(((110,'3f8fb0',250,'清水'),(820,'7a5230',130,'浓汤'))):
        y=430;b=1 if k==0 else .3+.7*cue(2)
        with layer(opacity=b):
            box(x0,y,660,210,q,6,a=.85);line(x0,y,x0+660,y,WAT2,6);v=cue(5,1.6) if k==0 else 0;w=150+130*v;h=mix(90,26,v)
            poly([(x0,y-h)]+[(x0+w*i/30,y-h*(1-(i/30)**2.2)) for i in range(31)]+[(x0+w*(30-i)/30,y+h*.5*(1-((30-i)/30)**2.2)) for i in range(31)],OILQ,a=.95)
            if k:
                for j in range(13):mol(x0+190+36*j,y-4-150*(1-clamp(cue(2,1.2)*2-.08*j))**2,.12*sin(2*g.T+j),.6,clamp(cue(2,1.2)*4-.16*j))
            arr(x0+w+6,y+60,x0+w+6+(mix(250,L,cue(4,1.)) if k else L),y+60,WAT2,13)
            txt(x0+330,y+160,t,52,'ffffff',b=1)
    tag(1230,250,'水面被占住了',NON,460,cue(3),54);tag(1400,560 if 0 else 690,'拉不动',coral,280,cue(4),50);tag(400,250,'铺得开',mint,300,cue(5),54);tag(950,250,'？',gold,120,cue(6),70)


def s09():
    v=cue(3,2.4);pts=[(800+640*cos(t)*(1+.05*sin(3*t)),400+250*sin(t)*(1+.06*cos(2*t))) for t in [2*pi*i/70 for i in range(71)]]
    poly(pts,'2b7697');path(pts,'5b8a4a',16);R=mix(0,1.,v)
    for j in range(13):
        y=190+35*j;seg=[]
        for i in range(61):
            x=180+1240*i/60;e=((x-800)/640)**2+((y-400)/250)**2
            if e>.86:
                if len(seg)>1:path(seg,'9fd4ee',4,.8)
                seg=[];continue
            inside=((x-800)/610)**2+((y-400)/235)**2<R*R;seg.append((x,y+(0 if inside else 9*sin(i*.8+3*g.T+j))))
        if len(seg)>1:path(seg,'9fd4ee',4,.8*(1-.65*v))
    if v>.02:
        q=[(800+(x-800)*.95*R,400+(y-400)*.94*R) for x,y in pts];poly(q,'bfe3ee',a=.28);path(q,'fff0c2',5)
    u=cue(2,1.)
    if u<1 and cue(2)>.02:
        with layer(790,mix(140,360,u),1,.5):line(0,0,130,-40,'d8dfe3',14);dot(0,0,34,'d8dfe3');dot(0,0,24,OILQ)
    txt(800,400,'2000 m²',110,'ffffff',b=1,a=cue(4))


def s10():
    v=ease(clamp(during(2,4)*1.1)) if cue(2,.1)>.02 else 0;a=1-cue(5,.5)
    nm=5e6*(2.5/5e6)**v
    w=mix(200,1180,v);h=max(5,200*(200/w)**1 if v<.98 else 5);h=max(5,mix(200,5,v))
    with layer(opacity=max(.25,a)):
        box(160,560-h,w,h,OILQ,4 if h>10 else 0);line(110,562,1400,562,GLASS,6)
    txt(700,240,'一勺油，5 mL' if v<.02 else ('摊薄' if v<.98 else '2.5 nm'),100 if v>.97 else 64,mint if v>.97 else ice,b=1)
    b=cue(5,.6)
    if b>.02:
        for k in range(20):mol(190+61*k,556,0,1.1,b)
        line(1440,440,1440,566,mint,6,b);line(1426,440,1454,440,mint,6,b);line(1426,566,1454,566,mint,6,b);tag(800,655,'一个分子高',mint,420,b,56)


def s11():
    v=cue(3,2.);x,y,w,h=300,170,560,448
    box(x-16,y-16,w+32,h+32,'6a5a42',8);box(x,y,w,h,'d9c39a',4)
    for k in range(1,8):line(x,y+h*k/8,x+w,y+h*k/8,'bfa77b',3)
    with layer(opacity=1):
        R=mix(0,1,v)
        if v>.01:
            box(x,y,w*min(1,1.0*R),h,OILQ,6,a=.55);line(x+w*R,y,x+w*R,y+h,'fff0c2',6,1-.9*(v>.99))
    box(x+30,y+30,170,110,'7fa3b5',8);box(x+w-170,y+h-120,130,86,'a87a4c',6)
    u=cue(1,.9)
    if v<.05:drop(150,360,46+30*(1-u)*0)
    else:drop(150,360,46,1-v*.7)
    txt(1180,300,'20 m²',130,mint,b=1,a=cue(3,.5,.5));tag(1180,450,'一间屋子',gold,400,cue(4),64);tag(1180,570,'一滴按 0.05 mL',ice,400,cue(3),42)


def s12():
    box(110,440,1380,240,'1b5f80',8,a=.85);line(110,440,1490,440,GLASS,5,.7);v=cue(4,1.2)
    for k,(x,t,n) in enumerate(((330,60,14),(800,80,16),(1270,104,18))):
        b=cue(1,.7)
        for j in range(5):
            d=mix(74,46,v);X=x+(j-2)*d;mol(X,442+4*sin(2*g.T+j)*(1-v),.35*sin(1.3*g.T+j*2+k)*(1-v),1.15,b,t)
        c=cue(5)
        if c>.02:
            for j in range(5):dashed_box(x+(j-2)*46-22,500,44,44,gold,4,c,4)
        txt(x,610,f'{n} 个碳',46,ice,b=1,a=cue(6))
    tag(800,180,'每个 0.20 nm²',gold,520,c,64);tag(330,655 if 0 else 210,'尾巴朝天',TAIL,340,cue(3)*(1-c),50);txt(1400,180,'第 355 页',32,g.sub)


def s13():
    box(110,450,1380,220,'1b5f80',8,a=.85);line(110,450,1490,450,GLASS,5,.7);v=cue(2,1.2)
    for k in range(36):mol(130+38*k,452,.03*sin(2*g.T+k),.66,clamp(v*2.5-.04*k+.0))
    u=cue(3,1.5)
    for k,(x,w) in enumerate(((420,120),(800,160),(1200,105))):
        s=clamp(u*1.6-.25*k)
        if s>.01:
            y=mix(200,408,s*s)+3*sin(2*g.T+k);f=[(x+w*s*cos(t),y-(50 if sin(t)>0 else 24)*sin(t)) for t in [2*pi*i/50 for i in range(51)]]
            poly(f,OILQ,a=.95);path(f,'fff0c2',5)
    tag(500,600,'水面占满了',NON,400,cue(2),54);tag(1100,600,'剩下的漂着',OILQ,420,cue(4),54)


def s14():
    dot(560,400,275,'1b5f80');dot(560,400,275,GLASS,8);v=cue(4,.9);a=cue(2,.8);N=90
    pts=[]
    for i in range(N+1):
        t=2*pi*i/N;r=118+34*sin(3*t+1)+26*sin(5*t)+12*sin(8*t+2)+4*sin(3*g.T+4*t);R=168+2*sin(9*g.T)*exp_(v);r=mix(r,R,v);pts.append((560+r*cos(t),400+r*sin(t)))
    b=cue(3,.7)
    if b>.5:
        poly(pts,OILQ,a=.35*cue(3,.5,.5))
        for k,(x,y) in enumerate(spots(3,26,-105,-105,210,210,34)):
            s=cue(3,.9,.4);dx,dy=wob(k,3);dot(560+(x+dx)*s*mix(.6,1.1,v),400+(y+dy)*s*mix(.6,1.1,v),9,NON)
    path(pts,'ffe3c2',10,a)
    if 0<b<1:drop(560,mix(160,390,b*b),24)
    if v>.05:
        for k in range(8):t=2*pi*k/8;arr(560+176*cos(t),400+176*sin(t),560+232*cos(t),400+232*sin(t),mint,7,v)
    tag(1180,270,'一圈软线','ffe3c2',380,a,56);tag(1180,420,'一下子绷圆',mint,440,cue(4),60)


def exp_(v):return max(0,1-v)*0+max(0,v*(1-v)*4)


def s15():
    y=400;box(110,y,960,240,'1b5f80',8,a=.85);line(110,y,1070,y,GLASS,5,.6);p=cue(5,1.8);F=480-34*p
    b=cue(3,.9);n=13
    xb=mix(1040,900,p)
    for k in range(n):x=F+34+(xb-F-60)*k/(n-1);mol(x,y+2,.2*sin(2*g.T+k)*(1-p),.62,clamp(3*b-.15*k))
    a=cue(4);box(F-16,y-20,32,44,'ffe3c2',6,a=a);line(F,y-20,mix(480,480,p),180,'d8dfe3',5,a) if a>.02 else None
    if a>.02:dot(480,180,12,ALLOY)
    box(xb,y-62,24,110,coral,5,a=.3+.7*b)
    if p>.03:arr(F-26,y-70,F-26-90*p,y-70,mint,13,p);arr(xb+130,y-90,xb+34,y-90,coral,9,p*(1-max(0,2*p-1)))
    txt(270,y+110,'清水',54,'dff4fb',b=1,a=cue(2));txt(760,y+110,'膜',54,NON,b=1,a=cue(3))
    w=cue(7,1.)
    with layer(1310,360):
        dot(0,0,150,'12303e');dot(0,0,150,ALLOY,8)
        for k in range(9):t=(135+270*k/8)*pi/180;line(114*cos(t),114*sin(t),136*cos(t),136*sin(t),ice,6)
        t=(135+170*max(w,.0)+2*sin(8*g.T))*pi/180;line(0,0,104*cos(t),104*sin(t),coral,10);dot(0,0,15,'ffffff')
    tag(1310,580,'顶了多少',gold,360,cue(6),54);txt(590,690,'图 13.13',32,g.sub)


def iso(u):
    """Schematic pressure-area isotherm: u from 0 (roomy) to 1 (packed). Returns x, y in 0..1."""
    P=((0,1.,.05),(.22,.72,.13),(.5,.36,.13),(.72,.24,.3),(.84,.19,.42),(1.,.15,1.))
    for (a,x,y),(b,X,Y) in zip(P,P[1:]):
        if u<=b:k=(u-a)/(b-a);return mix(x,X,k),mix(y,Y,k*k if b in(1.,.72) else k)
    return P[-1][1:]


def s16():
    u=0
    if cue(1,.1)>.02:u=.18*during(1,3)+.32*during(4,5)+.5*during(6,7)
    u=clamp(u);x0,y0,h=110,170,440;W=mix(720,250,ease(u));box(x0,y0,720,h,'1b5f80',8)
    Q=spots(17,40,.05,.05,.9,.9,.115)
    C=((.25,.3),(.7,.35),(.45,.75))
    for k in range(40):
        a,b=Q[k];c=C[k%3];r=.056*sqrt(k//3+.6);t=2.4*(k//3);ia,ib=c[0]+r*1.25*cos(t),c[1]+r*1.35*sin(t)
        m=clamp((u-.2)*6)*clamp((.72-u)*8);gx,gy=(k%5+.5)/5,(k//5+.5)/8;n=ease(clamp((u-.68)*5))
        X=mix(mix(a,ia,m*.9),gx,n);Y=mix(mix(b,ib,m*.9),gy,n);dx,dy=wob(k,6*(1-u));dot(x0+14+(W-28)*X+dx*(1-n),y0+14+(h-28)*Y+dy*(1-n),15,NON);dot(x0+14+(W-28)*X+dx*(1-n),y0+14+(h-28)*Y+dy*(1-n),15,'1d7a66',3)
    box(x0+W,y0-14,24,h+28,coral,5)
    txt(x0+360,660,'像气体' if u<.25 else ('聚成岛' if u<.62 else '站直了'),58,ice,b=1,a=max(cue(3),.0))
    gx0,gy0=960,600;line(gx0,gy0,1480,gy0,ALLOY,6);line(gx0,gy0,gx0,170,ALLOY,6);f=lambda u:(gx0+500*iso(u)[0],gy0-400*iso(u)[1])
    pts=[f(u*i/50) for i in range(51)]
    if u>.01:path(pts,mint,9)
    dot(*f(u),17,'ffffff');txt(1220,650,'每个分子的地盘',42,ice,b=1);txt(gx0+10,140,'顶出来的劲',42,ice,-1,b=1);txt(1400,700,'图 13.14，示意',30,g.sub)


def s17():
    for k,x in enumerate((110,830)):
        v=cue(3,1.2)*k;poly([(x,330),(x+40,620),(x+620,620),(x+660,330)],'7a5c3c');poly([(x+30,380),(x+62,604),(x+598,604),(x+630,380)],'2b7697');line(x+30,380,x+630,380,GLASS,5)
        if k:
            for j in range(17):mol(x+48+35.5*j,382,.03*sin(2*g.T+j),.6,clamp(v*2.2-.07*j))
        n=20;live=n if (k==0 or v<.1) else mix(n,2,v)
        for j in range(n):
            R=Random(j+50);p=(g.T*.33+R.random())%1;X=x+60+540*R.random()+12*sin(3*p*pi+j)
            if j<live:dot(X,360-190*p,13*(1-.3*p),'bfe6f8',a=sin(pi*min(1,p*1.0))*.9)
    dot(770,190,48,'ffcf5a') if cue(2)>.5 else dot(770,190,48,'ffcf5a',a=max(.01,cue(2)))
    tag(440,675,'照样蒸发',coral,360,cue(3),52);tag(1160,675,'最多少九成',mint,420,cue(4),56)


def s18():
    x0,y0,w,h=110,170,620,430;box(x0,y0,w,h,'1b5f80',8);b=cue(2,1.);p=cue(3,1.)
    for k,(x,y) in enumerate(spots(12,12,x0+70,y0+60,w-170,h-120,115)):
        s=clamp(2.2*b-.1*k);dx,dy=wob(k,12)
        if s>0:
            R=Random(k);path([(x+dx+34*cos(1.1*i+k)*(.4+.08*i),y+dy+34*sin(1.1*i+k)*(.4+.08*i)) for i in range(12)],'e6a6d8',11,s);dot(x+dx,y+dy,9,'ffffff',a=.6*s)
    X=x0+w-14+16*p*1;box(X,y0-14,24,h+28,'ffe3c2',5)
    if p>.02:arr(X+34,385,X+34+110*p,385,mint,14,p)
    tag(1180,230,'推多大劲',mint,420,cue(3),54);tag(1180,360,'数出有多少个','e6a6d8',460,cue(4),54)
    c=cue(5)
    tag(1180,520,'20 µg',gold,420,c,100);txt(1180,610,'够称一回',46,ice,b=1,a=cue(6));txt(1180,690,'式 13.41，铺得很稀时才成立',32,g.sub);txt(420,660,'从上往下看水面',38,g.sub)


def s19():
    v=cue(7,1.6)
    for k in range(2):bowl(420+760*k,370,190);slick(420+760*k,370,mix(60,184,v) if k==0 else 46,1,k)
    a,b=cue(3),cue(4);u=3.1
    for x,d,i,t,q in((420,25,6,'赚了',mint),(1180,42,6,'亏了',coral)):
        x0=x-36*u;box(x0,592,70*u*a+.1,24,WAT2,4);box(x0,624,32*u*b+.1,24,'fff0c2',4);box(x0+32*u+2,624,d*u*b+.1,24,coral,4);txt(x+190,620,t,58,q,b=1,a=cue(5,.5,.3))
    txt(800,604,'盖掉一面',38,WAT2,b=1,a=a);txt(800,650,'换来两面',38,'fff0c2',b=1,a=b)


def s20():
    y=450;box(110,y,1380,230,'1b5f80',8,a=.85);line(110,y,1490,y,GLASS,5,.7);v=cue(5,2.);Y=mix(430,200,v)
    for k in range(35):
        x=130+39*k
        if abs(x-800)>80:mol(x,y+2,.05*sin(2*g.T+k),.66,cue(1,.5))
    a=cue(1,.3);box(750,Y,100,240,'a8c9d6',6,a=.85*a);line(850,Y,850,Y+240,'eaf7fb',5,a)
    if 0<v<1:arr(660,370,660,270,gold,11,1)
    w=cue(6,.4)
    if w>.02:
        for r in range(6):dashed_box(856,Y+12+38*r,58,30,mint,4,w*(.5+.5*sin(5*g.T-r)),6)
    qmark(1060,290,170,w);tag(330,580,'一个分子厚',NON,400,cue(2),54)


def poster():
    g.T=1.
    bowl(430,390,220);slick(430,390,212);bowl(1170,390,220);slick(1170,390,50,1,1);tag(430,690,'铺开',mint,300,1,64);tag(1170,690,'守着',coral,300,1,64)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
