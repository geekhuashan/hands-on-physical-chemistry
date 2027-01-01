"""第 134 集（§13.7 表面活性剂及其作用）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


def puff(x,y,r=15,a=1,done=0.):
    """One smoke molecule; `done` turns it into product."""
    if a<.02:return
    dot(x,y,r,SMOKE,a=a*(1-done));dot(x+r*.9,y-r*.5,r*.62,SMOKED,a=a*(1-done))
    if done>0:dot(x,y,r*.8,mint,a=a*done);dot(x-r*.25,y-r*.25,r*.2,'ffffff',a=.7*a*done)


def pouch(x,y,s=1,a=1,tilt=0.):
    with layer(x,y,s,tilt,opacity=a):
        box(-120,-130,240,280,'e9dfc8',26);box(-120,-130,240,280,'a8946a',26,5)
        box(-100,-118,200,34,'c8b68d',10);line(-92,-101,92,-101,'8b7547',5)
        box(-74,-40,148,96,'fffdf6',12);txt(0,8,'活性炭',44,'3b4349',b=1)
        for k in range(18):dot(-88+11*(k*7%17),88+12*(k%4),8,CARB,a=.5)


def surf(x,y,turn=0.,s=1.,kind=0,a=1,sign=1,tail=74):
    """One surfactant: head at (x, y), tail pointing up when turn is 0. kind 0 plain, -1, +1."""
    if a<.02:return
    q,e={0:(NON,'1d7a66'),-1:(NEG,NEGD),1:(POS,POSD)}[kind]
    with layer(x,y,s,turn,opacity=a):
        path([((5 if i%2 else -5)*(i>0),-14-(tail-4)*i/7) for i in range(8)],TAIL,7)
        dot(0,0,17,q);dot(0,0,17,e,3)
        if kind and sign>.02:txt(0,0,'−' if kind<0 else '+',34,'ffffff',b=1,a=sign)


def ball(x,y,R=46,n=12,s=.62,kind=0,a=1,spin=0.,sign=1):
    """A micelle: heads outside, tails in."""
    for k in range(n):
        t=2*pi*k/n+spin;surf(x+R*1.55*cos(t),y+R*1.55*sin(t),t-pi/2,s,kind,a,sign)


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


def s01():
    v=during(4,4) if cue(4)>.02 else 0
    cups(v,1,cue(5,1.2))
    if 0<v<1:
        for X,Y,q in((440,330,'7cc4ea'),(1160,330,'f3bda8')):
            for k in range(5):
                p=(1.4*v*2+k/5)%1;dot(mix(X,800+(40 if X>800 else -40),p),mix(300,420,p*p),13,q)
    tag(270,650,'洗发水',NEG,400,cue(1),56);tag(1330,650,'护发素',POS,400,cue(2),56);tag(800,650,'白絮',ice,400,cue(5),56)
    qmark(800,190,110,cue(6,.4))


def hair(x,y,w,a=1,q='4a3328'):
    with layer(opacity=a):
        for k in range(9):path([(x+w*i/40,y+22*k+16*sin(i/7+k*.35+1.2*g.T)) for i in range(41)],q if k%2 else '6b4a38',17)
        for k in range(0,9,3):path([(x+w*i/40,y+22*k-4+16*sin(i/7+k*.35+1.2*g.T)) for i in range(41)],'a87f66',3)


def tube(x,y,t,q,a=1,tilt=0.):
    with layer(x,y,1,tilt,opacity=a):
        box(-62,-110,124,210,q,24);box(-34,-144,68,40,'e8eef0',8);box(-46,-50,92,80,'fffdf6',10);txt(0,-10,t,46,'22323b',b=1)


def s02():
    hair(130,385,620);v=cue(2,.9)
    tube(250,mix(285,300,v),'洗','58b7ec',1,0);tube(620,mix(285,300,v),'护','ff8f6b',1,0)
    for k in range(7):
        s=clamp(v*2-.15*k);dot(215+70*k,452+14*(k%3),26*s+.1,'a9dcf5' if k%2 else 'ffc3ad')
    for y,t,i,q in((250,'又洗又护',3,mint),(450,'两头都落空',4,coral)):
        a=.2+.8*cue(i,.5)
        with layer(opacity=a):box(900,y,520,140,'0c3042',24);box(900,y,520,140,q,24,5)
        tag(1160,y+70,t,q,480,a,64)
    qmark(1160,660,110,cue(5,.4))


def s03():
    def right():
        a=cue(3);b=cue(4)
        with layer(1130,500,2.5,.5+.05*sin(2*g.T)):
            path([((6 if i%2 else -6)*(i>0),-14-13*i) for i in range(9)],'b98a2f',8);dot(0,0,20,'2f7f9c');dot(0,0,20,'123f52',3)
        tag(1060,620,'爱水','2f7f9c',300,a,58);tag(1330,240,'躲水','9a6f16',300,b,58)
    signpost('§13.7','表面活性剂及其作用','第六版下册　第 367–378 页','',right)


def s04():
    n=int(1+11.99*during(1,3));X=lambda i:360+86*i
    for i in range(n):
        y=400+(36 if i%2 else -36)
        if i:line(X(i-1),400+(36 if (i-1)%2 else -36),X(i),y,TAIL,11)
    for i in range(n):y=400+(36 if i%2 else -36);dot(X(i),y,24,'5f6c74');dot(X(i),y,24,'2b3439',4);txt(X(i),y,'C',30,'ffffff',b=1)
    a=.25+.75*cue(4)
    line(282,374,X(0),364,TAIL,11);dot(210,380,72,NON,a=a);dot(210,380,72,'1d7a66',5,a=a)
    for k in range(7):
        t=pi/2+2*pi*(k+.5)/9*1.0+.2;t=pi*(.45+1.1*k/6);b=cue(4,1.);R=mix(260,118,b);dx,dy=wob(k,5)
        if b>.02:
            x,y=210+R*cos(t)+dx,380+R*sin(t)+dy
            if x>50:dot(x,y,17,'5db2ff',a=b);dot(x-13,y-12,9,'ffffff',a=b);dot(x+13,y-12,9,'ffffff',a=b)
    tag(830,560,'长尾巴，8–18 个碳',gold,760,cue(3),56);tag(260,600,'小脑袋',NON,400,cue(5),56)
    tag(830,240,'躲水',gold,300,cue(1),52)


def pool(y=400,x=120,w=900,h=270):
    box(x,y,w,h,'1b5f80',10,a=.85);line(x,y,x+w,y,GLASS,6)


def s05():
    pool();P=spots(6,11,170,470,780,170,82)
    v=during(2,6)
    for k in range(11):
        j=(k*4)%11;s=ease(clamp(v*2.1-.1*k));dx,dy=wob(k,9*(1-s));t0=2.4*k
        surf(mix(P[k][0],175+79*j,s)+dx,mix(P[k][1],418,s)+dy,(1-s)*(pi*.8*sin(t0)),1.)
    tag(1280,300,'尾巴朝天',gold,480,cue(5),58);tag(1280,420,'脑袋在水里',NON,520,cue(4),54)


def dial(x,y,v,t):
    with layer(x,y):
        dot(0,0,150,'12303e');dot(0,0,150,ALLOY,8)
        for k in range(9):
            a=(135+270*k/8)*pi/180;line(114*cos(a),114*sin(a),136*cos(a),136*sin(a),ice,6)
        a=(135+270*v+1.5*sin(8*g.T))*pi/180;line(0,0,104*cos(a),104*sin(a),coral,10);dot(0,0,15,'ffffff');txt(0,-190,t,46,ice,b=1)


def s06():
    v=during(2,5) if cue(2)>.02 else 0
    pool(400);n=12
    for k in range(n):
        j=(k*5)%n;s=ease(clamp(v*1.9-.08*k))
        if s>0:surf(165+73*j,mix(560,418,s),(1-s)*2,1,0,min(1,3*s))
    for j in(-1,1):
        L=150*(1-.6*v);X=570+j*30;arr(X,330-90*.0-(60 if v>.05 else 0),X+j*L,330-(60 if v>.05 else 0),coral,mix(20,9,v))
    tag(570,190,'绷得紧' if v<.05 else '松了',coral if v<.05 else mint,400,1,60)
    dial(1270,405,mix(.85,.22,v),'表面张力')
    tag(1270,630,'站得越多，越松',gold,600,cue(4),50)


def s07():
    pool(330,120,900,340)
    for j in range(12):surf(165+73*j,348,0,1)
    v=cue(4,1.8);C=[(330,540),(600,520),(850,560)]
    a=cue(2)
    for c,(x,y) in enumerate(C):
        sp=.25*g.T+c
        for k in range(12):
            t=2*pi*k/12+sp*v;X1,Y1=x+72*cos(t),y+72*sin(t);X0,Y0=spots(17,36,160,440,820,190,52)[12*c+k]
            dx,dy=wob(k+c,6*(1-v));surf(mix(X0,X1,v)+dx,mix(Y0,Y1,v)+dy,mix(2.4*k,t-pi/2,v) if v<.999 else t-pi/2,.62,0,a)
    tag(1290,270,'水面站满了',ice,520,cue(1),56);tag(1290,400,'没处站',coral,420,cue(3),54);tag(1290,540,'胶束',gold,420,cue(6),80)
    txt(1290,670,'图 13.25',34,g.sub)


def s08():
    X,Y,W,H=170,600,820,360;c=.55
    f=lambda u:.94-.62*(min(u,c)/c)**1.7
    arr(X,Y,X+W+60,Y,ALLOY,5);arr(X,Y,X,Y-H-60,ALLOY,5);txt(X+W+50,Y+46,'放多少',42,g.sub,1);txt(X+18,Y-H-62,'表面张力',42,g.sub,-1)
    v=mix(.0,c,cue(1,.8)) if cue(2)<.02 else mix(c,1,during(2,4))
    path([(X+W*v*i/100,Y-H*f(v*i/100)) for i in range(101)],mint,10);dot(X+W*v,Y-H*f(v),16,'ffffff')
    a=cue(5);dash(X+W*c,Y-H*f(c),X+W*c,Y,gold,4,a);txt(X+W*c,Y+46,'CMC',46,gold,b=1,a=a)
    tag(X+W*.8,Y-H*.32-44,'拐平',coral,300,cue(4),56)
    pool(330,1120,380,270);n=min(5,int(6*min(1,v/c)))
    for j in range(n):surf(1160+75*j,348,0,1)
    b=clamp((v-c)/.15)
    if b>0:ball(1220,500,40,10,.55,0,b,.3*g.T)
    b=clamp((v-c)/.15-1.4)
    if b>0:ball(1400,500,40,10,.55,0,b,-.3*g.T)
    tag(1310,670,'开始抱团',gold,420,a,54);txt(580,700,'图 13.27',34,g.sub)


def s09():
    with layer(0,0):
        box(80,520,960,110,'5a3d2e',10)
        for k in range(16):line(100+60*k,524,130+60*k,626,'3f2a1f',5)
        line(80,520,1040,520,'a87f66',5)
    v=during(5,7) if cue(5)>.02 else 0;r=92
    cx,cy=480+560*max(0,v-.35)*1.2,mix(520-18,520-r-70,ease(clamp(v*2.2)))-110*max(0,v-.45)
    flat=1-ease(clamp(v*2.2))
    with layer(cx,cy):
        pts=[(mix(r,178,flat)*cos(t),mix(r,62,flat)*sin(t)*(1 if sin(t)<0 else mix(1,.3,flat))) for t in [2*pi*i/60 for i in range(61)]]
        poly(pts,OIL);path(pts,OILD,5)
    b=cue(3,1.1)
    for k in range(16):
        t=2*pi*k/16
        if flat>.3 and sin(t)>.2:continue
        rx,ry=mix(r,178,flat)+44,mix(r,62,flat)+44;far=1+1.3*(1-b)
        X,Y=cx+rx*far*cos(t),cy+ry*far*sin(t)
        surf(X,Y,t-pi/2,.85,0,min(1,2*b),tail=60)
    tag(1310,300,'尾巴扎进油',gold,480,cue(3),54);tag(1310,410,'脑袋朝外',NON,480,cue(4),54);tag(1310,540,'裹着冲走',ice,480,cue(6),58)
    tag(300,690,'一根头发',ice,420,cue(1),46)
    for k in range(5):
        u=(g.T*.5+k/5)%1;line(120+820*u,200+34*k,230+820*u,200+34*k,'7cc4ea',5,cue(7)*min(1,4*u,4*(1-u)))


def s10():
    v=cue(1,1.6);w=cue(4,1.2);R=mix(1,1.28,w)
    for k in range(16):
        t=2*pi*k/16+.12*g.T;q=1.55*80*R;surf(430+q*cos(t),420+q*sin(t),t-pi/2,1.05,0)
    for k in range(9):
        t=2.4*k;r=52*sqrt((k+.5)/9);s=ease(clamp((.35*v+.65*w)*1.9-.1*k));dx,dy=wob(k,5)
        x0,y0=70+30*(k%3),200+50*k;dot(mix(x0,430+r*cos(t),s)+dx,mix(y0,420+r*sin(t),s)+dy,15,OIL);dot(mix(x0,430+r*cos(t),s)+dx,mix(y0,420+r*sin(t),s)+dy,15,OILD,3)
    tag(430,690,'油在小球肚子里',gold,600,cue(1),50)
    a=cue(3)
    with layer(opacity=a):
        box(1000,230+mix(40,0,w),190,400-mix(40,0,w),'8fc9c0',8,a=.55);path([(995,190),(995,635),(1195,635),(1195,190)],GLASS,7)
        for k in range(1,10):line(995,635-40*k,1025,635-40*k,GLASS,4)
        txt(1095,672,'浓肥皂水 100 mL',38,ice,b=1)
    tag(1400,300,'+ 10 mL 苯',gold,360,cue(4),52);tag(1400,440,'还是清的',mint,360,cue(5),58);txt(1400,560,'增溶',48,ice,b=1,a=cue(5))


def s11():
    for x,k,t,i,j,q in((420,-1,'洗发水',4,5,NEG),(1180,1,'护发素',6,7,POS)):
        a=.35+.65*cue(i);s=cue(j,.5)
        with layer(x,470,2.6,.04*sin(2*g.T+k),opacity=a):
            path([((6 if p%2 else -6)*(p>0),-14-11*p) for p in range(9)],TAIL,8)
            dot(0,0,24,q);dot(0,0,24,NEGD if k<0 else POSD,4)
        txt(x,470,'−' if k<0 else '+',100,'ffffff',b=1,a=s)
        tag(x,620,t,q,500,cue(i),64)
    tag(800,300,'尾巴一样',ice,420,cue(2),50);tag(800,470,'脑袋不同',gold,420,cue(3),60)
    txt(800,700,'常见配方',36,g.sub)


def s12():
    with layer():
        box(80,470,1000,150,'5a3d2e',12)
        for k in range(17):line(100+60*k,474,128+60*k,616,'3f2a1f',5)
        line(80,470,1080,470,'a87f66',5)
    a=cue(2)
    for k in range(12):txt(124+83*k,505,'−',60,NEG,b=1,a=a)
    v=cue(3,1.9)
    for k in range(12):
        j=(k*5)%12;s=ease(clamp(v*2-.09*k));dx,dy=wob(k,8*(1-s))
        if s>0:surf(124+83*j+dx,mix(180,444,s)+dy,(1-s)*2.5*(1 if k%2 else -1),1.15,1,min(1,4*s))
    tag(1330,300,'尾巴朝外',gold,420,cue(5),56);tag(1330,430,'滑了',mint,420,cue(6),72)
    tag(330,690,'湿头发，带负电',NEG,560,cue(1),48)
    u=cue(6)
    if u>.02:q=(g.T*.45)%1;arr(200+500*q,290,340+500*q,290,mint,9,min(1,5*q,5*(1-q))*u)


def s13():
    v=cue(2,1.4);e=cue(3,.7);f=cue(5,1.5)
    P=spots(23,10,170,240,760,330,150)
    for k,(x,y) in enumerate(P):
        cx,cy=550+((k%5)-2)*74,[325,515][k//5];X,Y=mix(x,cx,f),mix(y,cy,f);dx,dy=wob(k,6*(1-f))
        gap=mix(95,19,v);r=mix(.9*sin(k),0,v)*(1-f)
        flip=pi if k<5 else 0
        surf(X-gap+dx,Y+dy,r+mix(0,flip,f),.95,-1,1,1-e);surf(X+gap+dx,Y+dy,-r+mix(0,flip,f),.95,1,1,1-e)
    if f>.01:dashed_box(340,270,420,310,'ffffff',5,f,40)
    tag(1290,270,'正负先抱上',gold,520,cue(2),58);tag(1290,390,'电抵掉了',ice,520,cue(3),54);tag(1290,540,'白絮','ffffff',420,cue(6),80)


def s14():
    w=during(4,6) if cue(4)>.02 else 0;n=round(mix(73,38,w));perm=list(range(100));Random(4).shuffle(perm)
    for r,p in enumerate(perm):
        x,y=170+50*(p%10)*1.15,200+44*(p//10)
        on=r<n;gp=10 if on else 17
        dot(x-gp,y,11,NEG);dot(x+gp,y,11,POS)
        if on:line(x-4,y,x+4,y,'ffffff',7)
    tag(430,676,'100 对里，抱着的',ice,560,cue(1),46)
    txt(1020,330,str(n),170,gold,b=1);glass(1180,200,260,370,'8fb4c6',mix(.3,.9,w),1,.5*(1-w))
    tag(1310,630,'冲稀 10 倍' if w>.02 else '原来的',ice,440,1,52);tag(1020,500,'没全松',mint,320,cue(8),54)
    txt(1020,690,'示例，一对一',34,g.sub)


def s15():
    hot=cue(4,1.6)
    with layer(0,0):
        path([(110+34*i,330+(12 if i%2 else -12)) for i in range(9)],TAIL,10)
        xs=[(420+62*i,330+28*sin(1.1*i)) for i in range(8)];path(xs,NON,10)
        for k,(x,y) in enumerate(xs):dot(x,y,21,'ff6b5e');dot(x,y,21,'8c231a',3);txt(x,y,'O',26,'ffffff',b=1)
        b=cue(2,1.)
        for k,(x,y) in enumerate(xs):
            for s in(-1,1):
                j=2*k+(s>0);q=ease(clamp(hot*1.7-.05*((j*5)%16)));dx,dy=wob(j,5+8*q)
                X,Y=x+dx+q*70*sin(j),y+s*(62+80*q)+dy
                if b>.02:
                    dot(X,Y,15,'5db2ff',a=b*(1-.5*q));dot(X-12,Y-10,8,'ffffff',a=b*(1-.5*q));dot(X+12,Y-10,8,'ffffff',a=b*(1-.5*q))
                    if q<.3:dash(x,y+s*24,X,Y-s*17,ice,3,b*(1-3*q))
    glass(1150,230,280,330,'4c9fd0',.76,1,cue(6,1.)*.95)
    with layer(opacity=cue(4)):box(1130,580,320,30,'59707b',8);box(1150,584,280,8,'ff8a4c',4)
    tag(560,580,'一串氧，拉住水' if hot<.5 else '水拉不住了',NON if hot<.5 else coral,620,cue(2),56)
    tag(1290,670,'变浑' if cue(6)>.02 else '清的','ffffff' if cue(6)>.02 else ice,420,1,54);txt(560,670,'非离子型　·　浊点',36,g.sub)


def s16():
    X=lambda h:200+1200*h/20;v=during(3,4);a=cue(3,.6)
    with layer(opacity=.3+.7*a):
        box(X(0),430,1200,34,'1c4355',10);box(X(0),430,1200*v+.1,34,grad(X(0),0,X(20),0,'f0b84a','58b7ec'),10)
        for h in(0,5,10,15,20):line(X(h),420,X(h),474,ALLOY,4);txt(X(h),505,str(h),44,ice,b=1)
    b=cue(5);c=cue(7)
    with layer(opacity=.25+.75*b):
        dot(X(3),312,84,OIL);dot(X(3),312,84,OILD,5)
        for k in range(7):t=2.4*k;r=64*sqrt((k+.5)/7);dx,dy=wob(k,3);dot(X(3)+r*cos(t)+dx,312+r*sin(t)+dy,14,'4c9fd0')
    with layer(opacity=.25+.75*c):
        dot(X(14),312,84,'2f7fa6');dot(X(14),312,84,GLASS,5)
        for k in range(7):t=2.4*k;r=64*sqrt((k+.5)/7);dx,dy=wob(k,3);dot(X(14)+r*cos(t)+dx,312+r*sin(t)+dy,14,OIL)
    tag(X(3),590,'水拌进油',OIL,420,cue(6),54);tag(X(14),590,'油拌进水，能洗',NEG,520,cue(8),54)
    tag(800,170,'脑袋的劲，和尾巴的劲',ice,800,cue(2),46);txt(800,690,'表 13.3　·　HLB',34,g.sub)


def leaf(x,y,a=1):
    with layer(x,y,1,.2,opacity=a):
        pts=[(-300,0)]+[(-300+20*i,-46*sin(pi*i/30)) for i in range(1,30)]+[(300,0)]+[(300-20*i,40*sin(pi*i/30)) for i in range(1,30)]
        poly(pts,'3f8f4f');path(pts+pts[:1],'246332',5);line(-300,0,340,0,'246332',6)
        for k in range(6):
            for s in(-1,1):line(-210+80*k,0,-170+80*k,s*30,'246332',3)


def s17():
    leaf(420,470);a=.3+.7*cue(4);leaf(1180,470,a)
    for k in range(2):
        u=(g.T*.42+k/2)%1;t=clamp(u*1.25);X=-170+500*ease(t);x,y=420+X*cos(.2)+20*sin(.2),470+X*sin(.2)-78-0*t
        if t>.93:y+=900*(t-.93)
        dot(x,y,40,'7cc4ea',a=min(1,6*u,8*(1-u)));dot(x-13,y-14,9,'ffffff',a=min(1,6*u,8*(1-u)))
    v=cue(5,1.3)
    if cue(4)>.02:
        with layer(1150,436,1,.2,opacity=cue(4)):
            w,h=mix(42,220,v),mix(40,13,v);pts=[(w*cos(t),(h if sin(t)<0 else h*.55)*sin(t)) for t in [2*pi*i/50 for i in range(51)]];poly(pts,'7cc4ea');path(pts,'dff4fb',4)
            for k in range(9):surf(-.84*w+.21*w*k,h*.2,pi,.34,0,v)
    tag(400,660,'一滚就掉',coral,460,cue(3),56);tag(1180,660,'摊开，贴住',mint,520,cue(5),56)


def s18():
    water(140,210,760,440,'2c6f8c');path([(140,180),(140,650),(900,650),(900,180)],GLASS,8)
    R=Random(7)
    for k in range(22):dot(180+32*k+8*R.random(),632-16*R.random(),15,'b58a55');dot(180+32*k,636,10,'8a6538')
    up=cue(5,2.6)
    for k,(x,y0) in enumerate(((300,580),(520,590),(740,575))):
        y=mix(y0,262+18*(k%2),ease(clamp(up*1.3-.13*k)));dx,dy=wob(k,4)
        b=cue(5,.6)
        if b>.02:dot(x+dx,y-62+dy,52,'dff4fb',6,a=b);dot(x-17+dx,y-80+dy,9,'ffffff',a=b)
        with layer(x+dx,y+dy,1,.3*k):
            poly([(-26,-14),(-6,-26),(22,-16),(28,10),(4,26),(-22,16)],'6d7f9a');line(-10,-12,12,-6,'d6e2f2',4)
        s=cue(2,1.1)
        for j in range(8):t=2*pi*j/8;surf(x+dx+(34+40*(1-s))*cos(t),y+dy+(34+40*(1-s))*sin(t),t+pi/2,.5,-1,s*(0 if sin(t)<-.8 and b>.5 else 1),0)
    with layer(1250,335,1.75):
        poly([(-50,-26),(-12,-48),(42,-30),(52,20),(8,48),(-42,30)],'6d7f9a')
        for j in range(12):t=2*pi*j/12;surf(64*cos(t),62*sin(t),t+pi/2,.5,-1,cue(2,1.),0)
    tag(1250,570,'尾巴朝外，怕水了',gold,620,cue(3),50);tag(1250,660,'泥沙留在水底','d6a56a',560,cue(7),48)
    txt(520,700,'图 13.28',34,g.sub)


def s19():
    with layer(0,-60):cups(1,1,.3+.7*cue(3,.6))
    tag(270,560,'洗发水',NEG,400,1,50);tag(1330,560,'护发素',POS,400,1,50);tag(800,560,'正负先抱上',gold,500,cue(3),50)
    for x,t,i,q in((330,'先洗',6,NEG),(700,'冲干净',7,ice),(1070,'再护',8,POS)):
        a=cue(i,.4);box(x-140,620,280,92,'0c3042',20,a=a);box(x-140,620,280,92,q,20,5,a=a);tag(x,666,t,q,260,a,54)
        if i<8:arr(x+150,666,x+220,666,ALLOY,9,cue(i+1))
    tag(1390,666,'二合一另配',g.sub,300,cue(9),42)


def s20():
    a=1-cue(2,.4)
    if a>.01:
        with layer(opacity=a):
            hair(300,300,900);R=Random(6)
            for k in range(26):
                p=clamp(g.T*.9-.5*R.random());dot(330+840*R.random()+300*p,330+150*R.random()+240*p,13+12*R.random(),'ffffff',a=.85*(1-p))
    b=cue(2,.5,-.15)
    if b>.01:
        with layer(opacity=b):
            box(200,180,860,480,'6b4a32',14);box(222,202,816,436,'2b1d14',8);line(222,430,1038,430,'8a6244',14)
            for x,y in((330,418),(560,418),(330,626),(840,626)):
                poly([(x-90,y),(x-90,y-50),(x-30,y-64),(x+20,y-30),(x+92,y-20),(x+96,y)],'4f6d7a');line(x-92,y-2,x+98,y-2,'dfe8ec',9)
            q=cue(4,.6)
            if q>.01:pouch(840,mix(270,320,q),.74,q)
            v=cue(5,1.4)
            for k,(x,y) in enumerate(spots(33,15,270,230,720,360,90)):
                s=ease(clamp(v*1.7-.05*k));dx,dy=wob(k,10);puff(mix(x+dx,840,s),mix(y+dy,320,s),15,1-s**4)
    tag(1310,300,'水洗不着',ice,420,cue(3),54);qmark(1310,460,190,cue(6,.4))


def poster():
    g.T=1.3
    cups(1,1,1);tag(270,650,'洗发水',NEG,400,1,60);tag(1330,650,'护发素',POS,400,1,60)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
