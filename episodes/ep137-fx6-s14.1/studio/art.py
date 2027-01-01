"""第 137 集（§14.1 胶体和胶体的基本特性）原创动画。请从本集目录运行，每镜只用镜内时间。"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from lesson import *
import model as m

PAPER_SHOTS = {3}
from math import radians
from random import Random

RED_, REDD, CLEAR, POW, POWD, VIO = 'e2506a', '8f2238', 'f2dfe2', 'e8b04a', '8a5a14', 'b28cff'
coral = 'ff7f63'
PACK = [(0,0),(2,0),(-2,0),(1,1.73),(-1,1.73),(1,-1.73),(-1,-1.73),(3,1.73),(-3,1.73),(3,-1.73),(-3,-1.73),(0,3.46),(2,-3.46),(-2,-3.46)]
SPOTS = {}


def arr(x,y,X,Y,q,w=6,a=1):
    """Arrow whose head grows with its weight."""
    L=hypot(X-x,Y-y)
    if a<.02 or L<2:return
    H=min(L,10+2.2*w);u,v=(X-x)/L,(Y-y)/L;B=H*.62
    with layer(opacity=a):
        line(x,y,X-u*H*.8,Y-v*H*.8,q,w)
        poly([(X,Y),(X-u*H-v*B,Y-v*H+u*B),(X-u*H+v*B,Y-v*H-u*B)],q)


def grain(x,y,r,a=1,q=POW,e=POWD):
    dot(x,y,r,q,a=a);dot(x,y,r,e,3,a=a)
    if r>11:dot(x-r*.3,y-r*.34,r*.16,'ffffff',a=.75*a)


def mix(a,b,k):return a+(b-a)*k


def wob(k,amp=5):return amp*sin(2.3*g.T+k*1.9),amp*cos(1.9*g.T+k*2.7)


def spots(seed,n,x,y,w,h,gap):
    """Random points that keep a minimum distance (repeatable)."""
    key=(seed,n,x,y,w,h,gap)
    if key not in SPOTS:
        R=Random(seed);p=[]
        for _ in range(9000):
            if len(p)==n:break
            X,Y=x+w*R.random(),y+h*R.random()
            if all(hypot(X-a,Y-b)>gap for a,b in p):p.append((X,Y))
        SPOTS[key]=p
    return SPOTS[key]


def polish(x,y,s=1,m=0.,shake=0.,a=1):
    """Nail polish. `m` = 0 settled, 1 even."""
    with layer(x+38*shake*sin(g.T*26),y+14*shake*cos(g.T*23),s,radians(7*shake*sin(g.T*26)),opacity=a):
        box(-46,-262,92,170,'20262e',14);box(-34,-250,14,146,'59636e',7)
        box(-56,-100,112,30,'aebfc6',6)
        box(-118,-74,236,270,CLEAR,34)
        with layer(opacity=m):box(-106,-50,212,234,RED_,26)
        if m<.98:
            h=64+150*m
            with layer(opacity=1-.85*m):box(-106,184-h,212,h,'c2344f',24)
        box(-118,-74,236,270,GLASS,34,6);line(-88,-36,-88,140,'ffffff',7,.45)


def clump(x,y,r,sp,far,n=14,q=POW,e=POWD,amp=4):
    """Grains packed in one clump; `sp` carries them out to `far`."""
    for k in range(n):
        u,v=PACK[k];dx,dy=wob(k,amp*(.3+sp));X,Y=far[k]
        grain(mix(x+u*r*1.02,X,sp)+dx,mix(y+v*r*1.02,Y,sp)+dy,r,1,q,e)


def cup(x,y,w,h,a=1):
    water(x+4,y+60,w-8,h-64,'2c6f8c',None,.8*a);path([(x,y),(x,y+h),(x+w,y+h),(x+w,y)],GLASS,8,a)


def jostle(k,x,y,lo,hi,top,bot,amp=8):
    dx,dy=wob(k,amp);return max(lo,min(hi,x+dx)),max(top,min(bot,y+dy))


def duo(a=1,b=1,d=0.):
    """The two cups: 6 coarse grains, 48 grains of half the radius."""
    for x,n,r,gap_,seed,v in((190,6,34,125,3,a),(790,48,17,41,5,b)):
        cup(x,200,480,430)
        for k,(u,w) in enumerate(spots(seed,n,x+44,306,392,285,gap_) if n<9 else spots(seed,n,x+26,290,428,318,gap_)):
            p=clamp(v*1.7-.7*((k*.618)%1))
            dx,dy=wob(k,5);grain(u+dx,w+dy-170*(1-p),r,min(1,5*p))


def s01():
    duo(cue(3,1.),cue(4,1.2))
    tag(430,690,'粗',ice,300,cue(3),56);tag(1030,690,'磨细一半',gold,420,cue(4),56)
    qmark(1420,410,190,cue(6,.4))


def s02():
    v=cue(2,.8);s=cue(3,.7)
    for x,r,c in((430,92,ice),(1130,mix(92,46,v),gold)):
        for j in(-1,1):grain(x+j*2*r,490,r)
        line(x-r,350,x-r,612,c,4,.8);line(x+r,350,x+r,612,c,4,.8);arr(x,630,x-r,630,c,7);arr(x,630,x+r,630,c,7)
        if s>.01:grain(x,255-30*(1-s)+8*sin(3*g.T),r if r>80 else r,s)
    tag(430,690,'缝',ice,300,1,50);tag(1130,690,'窄了一半',gold,420,v,50)
    for x in(430,1130):qmark(x+140,255,96,cue(4,.4))


def s03():
    def right():
        a=cue(2,.9);line(810,430,1450,430,g.sub,6)
        for k in range(6):
            x=840+118*k;line(x,412,x,448,g.sub,5)
        for k,t in((1,'1 nm'),(3,'100 nm')):txt(840+118*k,490,t,38,g.ink,b=1)
        with layer(opacity=a):box(958,366,236,36,'d9a12b',8)
        txt(1076,320,'胶体',54,BRICK,b=1,a=a)
        with layer(opacity=cue(3)):
            for j in(-1,1):dot(868+16*j,330+9*j,13,'2f7f9c')
            txt(868,570,'分子',44,g.ink,b=1);line(868,385,868,410,g.sub,3)
        with layer(opacity=cue(4)):
            dot(1350,300,70,'a58b62');dot(1350,300,70,'6d5a3b',4);txt(1350,570,'尘土',44,g.ink,b=1)
    signpost('§14.1','胶体和胶体的基本特性','第六版下册　第 430–433 页','',right)


def s04():
    v=cue(4,1.2);R=118;y=330
    line(400,560,1200,560,ALLOY,10);poly([(800,566),(760,650),(840,650)],ALLOY)
    for x in(470,1130):box(x-250,536,500,16,'59707b',8)
    grain(470,536-R,R)
    o=[(-1,-1),(1,-1),(-1,1),(1,1)]
    if cue(2)>.01:
        with layer(opacity=1-v):grain(1130,536-R,R,cue(3,.5))
    if v>.01:
        for k in range(8):
            j=k%4;row=k//4;X=1130+(j-1.5)*122*v;Y=536-R/2-row*R*.99*mix(.6,1,v)
            X+=(0 if row==0 else 0);grain(X,Y,mix(R*.7,R/2,v),v)
    tag(470,210,'1 颗',ice,300,cue(3),54);tag(1130,210,'8 颗',gold,300,cue(6),60)
    tag(800,690,'粉没多，颗数 × 8',mint,800,cue(5),52)


def s05():
    v=during(4,7);a=cue(3,.7);L=mix(260,130,v);r=L/4;ox,oy=150,170
    n=3 if v<.02 else 7
    with layer(opacity=a):
        for i in range(n+1):
            if L*i<=780.5:line(ox+L*i,oy,ox+L*i,oy+520,'3f7f92',3)
            if L*i<=520.5:line(ox,oy+L*i,ox+780,oy+L*i,'3f7f92',3)
    for i in range(7):
        for j in range(5):
            X,Y=ox+L*(i+.5),oy+L*(j+.5)
            if X+r<ox+781 and Y+r<oy+521:grain(X,Y,r)
    line(ox,oy,ox+780,oy,ALLOY,4);line(ox,oy+520,ox+780,oy+520,ALLOY,4);line(ox+780,oy,ox+780,oy+520,ALLOY,4)
    Y=oy+L*.5;X=ox+L*.75;b=cue(2)
    arr(X+L/4,Y,X+4,Y,gold,7,b);arr(X+L/4,Y,X+L/2-4,Y,gold,7,b)
    txt(1240,300,'缝宽',50,ice,b=1,a=b);txt(1240,400,f'{2*160*L/260/4:.0f} nm',88,gold,b=1,a=b)
    txt(1240,520,'颗粒半径',42,ice,a=b);txt(1240,590,f'{r*40/65:.0f} nm',56,ice,b=1,a=b)


def s06():
    for y,r,i,t in((290,88,3,'粗的'),(560,44,4,'细的')):
        p=cue(i,.9);a=.35+.65*cue(1 if r<50 else 1)
        for j in(-1,1):grain(520+2*j*r,y,r,a)
        x=520+620*(1-p)*(1-cue(i,.9));grain(mix(1010,520,p),y-0*(1-p),r,cue(2,.5),'7fe0c6','1d7a66')
        tag(180,y,t,ice,200,1,54)
        if p>.9:
            line(520-r,y-r-18,520-r,y+r+18,gold,5);line(520+r,y-r-18,520+r,y+r+18,gold,5)
        tag(1280,y,'刚好塞下',mint,420,cue(i,.5,-.5),56)
    base('照着个头看，没更挤',gold,52,696,cue(6))


def s07():
    a=cue(1,.6);v=cue(5,1.6);w=during(6,7)
    R=Random(4)
    if v<.99:
        with layer(340,400,opacity=a*(1-v)):box(-90,-90,180,180,'f2d492',12);box(-90,-90,180,180,POWD,12,5)
    if v>.01:
        for k,(x,y) in enumerate(spots(7,150,225,285,230,230,15)):
            dot(mix(340,x,v),mix(400,y,v),6,POW,a=v)
    tag(340,580,'1 cm³',ice,300,cue(4),52);tag(340,660,'磨到 10 nm' if v>.3 else '',gold,420,v,48)
    with layer(opacity=cue(6,.5)):
        X,Y,W,H=640,230,750,402
        box(X,Y,W,H,'9a6a3c',6)
        box(X,Y,W*.714*w,H,'4fd6bb',6,a=.8)
        box(X,Y,W,H,'ffffff',6,5);line(X+W/2,Y,X+W/2,Y+H,'ffffff',4);dot(X+W/2,Y+H/2,50,'ffffff',4)
        for j in(0,1):
            x0=X if not j else X+W;s=1 if not j else -1
            path([(x0,Y+H*.34),(x0+s*150,Y+H*.34),(x0+s*150,Y+H*.66),(x0,Y+H*.66)],'ffffff',4)
    tag(1015,688,f'外皮 {300*w:.0f} m²　·　篮球场 420 m²',mint,900,cue(6),48)
    tag(1015,170,'多了什么？' if cue(3)<.05 else '外皮',gold,500,cue(2),56)


def s08():
    v=during(3,5);d=cue(6,1.3)
    cup(180,170,760,500);far=spots(13,14,230,270,660,330,120);r=34
    for k in range(14):
        p=clamp(v*1.9-.9*k/14);p=ease(p);u,w=PACK[k];dx,dy=wob(k,7*(1-p))
        grain(mix(far[k][0],560+u*r*1.01,p)+dx,mix(far[k][1],390+w*r*1.01+122*d,p)+dy,r)
    txt(1240,230,'外皮的能量',46,ice,b=1,a=cue(1))
    for k in range(7):
        o=1-clamp((v-.14*k)*6) if k<5 else 1
        box(1120,590-46*k,240,36,'1c4355',6)
        if o>.02:
            with layer(opacity=o*cue(1)):box(1120,590-46*k,240,36,coral if k<5 else gold,6)
    tag(1240,690,'沉了' if d>.05 else '省下一点',coral if d>.05 else mint,420,cue(4),54)


def s09():
    o=during(4,4);o=cue(4,1.3)
    cup(220,190,660,470);P=[(480,215),(480,285),(405,380),(395,500),(450,590),(550,612),(650,590),(705,500),(695,380),(620,285),(620,215)]
    poly(P,'35566a',a=.8)
    for (a,b),(c,d) in zip(P,P[1:]):dash(a,b,c,d,'fff0c8',6)
    b=cue(5,.6)
    for k,(x,y) in enumerate(spots(15,7,455,370,190,170,62)):
        dx,dy=wob(k,7+5*b);coil(x+dx,y+dy,25,'ffd37a',7,k)
    R=Random(6)
    for k in range(30):
        t=2*pi*k/30+.1;x0,y0=550+110*R.random()*cos(t),460+110*R.random()*sin(t);p=clamp(o*1.6-.6*R.random())
        x1,y1=550+(215+85*R.random())*cos(t),max(275,min(635,460+(190)*sin(t)));dx,dy=wob(k,7)
        X,Y=mix(x0,x1,p)+dx,mix(y0,y1,p)+dy
        if k%2:box(X-7,Y-7,14,14,'ffffff',2)
        else:dot(X,Y,8,mint)
    tag(1230,250,'格雷厄姆，1861',ice,620,cue(2),50);tag(1230,370,'糖、盐，钻得出去',mint,620,cue(4),50)
    tag(1230,460,'蛋白，出不去','ffd37a',620,cue(5),50);tag(1230,600,'胶体',gold,420,cue(7),76)


def s10():
    a=.55+.45*cue(4,.5);b=.55+.45*cue(5,.5)
    with layer(opacity=a):
        cup(200,220,440,390);R=Random(3)
        v=cue(4,1.4)
        for k,(x,y) in enumerate(spots(23,34,235,310,370,270,50)):
            i,j=k%6,k//6;dx,dy=wob(k,6*v);X,Y=mix(340+26*i,x,v)+dx,mix(440+26*j,y,v)+dy
            dot(X,Y,13 if k%2 else 9,mint if k%2 else gold)
    with layer(opacity=b):
        cup(830,220,440,390);v=cue(6,1.)
        for c,(x,y) in enumerate(spots(24,8,880,335,340,220,98)):
            dx,dy=wob(c,7*v);X0,Y0=1050+((c%4)-1.5)*78,410+(c//4)*78
            with layer(mix(X0,x,v)+dx,mix(Y0,y,v)+dy,1,.5*sin(g.T*.9+c)*v):
                for i in range(3):
                    for j in range(3):dot(25*(i-1),25*(j-1),13 if (i+j)%2 else 9,mint if (i+j)%2 else gold)
    tag(420,670,'水里，化干净',ice,480,cue(4),50);tag(1050,670,'苯里，散成胶体',gold,520,cue(6),50)
    tag(735,165,'都是食盐',ice,500,cue(4),48);tag(1430,400,'是大小',mint,280,cue(6),52)
    tag(735,165,'另一类东西？',coral,600,cue(2)*(1-cue(3,.3)),52)


def s11():
    """Table 14.1, radius on a log axis from 0.1 nm to 10 um."""
    X=lambda p:170+250*(p+1)
    line(X(-1),420,X(4),420,ALLOY,6)
    for p,t in((0,'1 nm'),(2,'100 nm'),(4,'10 μm')):line(X(p),404,X(p),436,ALLOY,5);txt(X(p),476,t,40,ice)
    for p,q,c,i,t,s in((-1,0,mint,2,'溶液','看不见'),(0,2,gold,4,'胶体','扩散极慢'),(2,4,coral,7,'粗分散','浑的')):
        a=cue(i,.6);x=(X(p)+X(q))/2
        with layer(opacity=.15+.85*a):box(X(p)+6,360,(X(q)-X(p)-12)*max(.05,a),38,c,8)
        tag(x,290,t,c,480,a,58);tag(x,560,s,c,480,cue({2:3,4:6,7:8}[i]),48)
    f=cue(5)
    if f>.01:
        x=X(2)
        for k in range(9):line(x,160+24*k,x,172+24*k,'fff0c8',7,f)
        u=(g.T*.5)%1
        dot(mix(X(2)+190,X(2)-250,u),190,13,gold,a=f*min(1,6*u,6*(1-u)))
        c8=cue(7);q=min(1,(g.T*.6)%1*2);dot(mix(X(2)+300,X(2)+46,q),222,38,coral,a=c8)
        txt(X(2)+14,158,'滤纸',38,'fff0c8',-1,1,a=f)
    txt(800,670,'表 14.1　·　按半径分',36,g.sub)


def s12():
    W=[(150,'泡沫','气在水里',2,3,'2c6f8c'),(490,'牛奶','油在水里',4,5,'2c6f8c'),(830,'雾','水在气里',6,7,'51656f'),(1170,'烟','灰在气里',8,9,'51656f')]
    for j,(x,n_,s,i,k_,q) in enumerate(W):
        a=.18+.82*cue(i,.6);u=cue(i,1.)
        with layer(opacity=a):
            box(x,210,290,320,q,24);box(x,210,290,320,GLASS,24,5)
            for k,(X,Y) in enumerate(spots(31+j,[11,20,26,34][j],x+[46,32,26,22][j],210+[46,32,26,22][j],290-2*[46,32,26,22][j],320-2*[46,32,26,22][j],[72,52,45,38][j])):
                dx,dy=wob(k,5)
                if j==0:dot(X+dx,Y+dy,(20+12*(k%3)/2)*u+.1,'dff4fb',5)
                elif j==1:dot(X+dx,Y+dy,16*u+.1,'ffeab0')
                elif j==2:dot(X+dx,Y+dy,11*u+.1,'bfe6f7')
                else:
                    with layer(X+dx,Y+dy,max(.05,u),k):poly([(-9,-5),(3,-10),(10,2),(0,10),(-8,6)],'20272b')
        tag(x+145,590,n_,gold,300,cue(k_),60);tag(x+145,665,s,ice,320,cue(i),44)
    txt(800,165,'表 14.1',36,g.sub)


def s13():
    a,b,c=(.2+.8*cue(i,.6) for i in(2,4,5))
    with layer(330,390,opacity=a):
        P=[(-165,-70),(-90,-150),(60,-160),(160,-60),(150,80),(40,155),(-110,140),(-175,40)]
        poly(P,'a9a49b');path(P+P[:1],'6d6a64',5);u=cue(2,1.)
        for k,(x,y) in enumerate(spots(41,15,-120,-105,240,215,54)):dot(x,y,(13+8*((k*7)%3)/2)*u+.1,'3a4247')
    with layer(800,390,opacity=b):
        dot(0,0,155,'f4ece2');u=cue(4,1.)
        for r in(125,95,65,35):dot(0,0,r,'d6c6c9',5)
        for k in range(26):
            r=[140,110,80,50][k%4];t=2.4*k;dot(r*cos(t),r*sin(t),8*u+.1,'4fb3e0')
        dot(-52,-60,26,'ffffff',a=.7)
    with layer(1270,390,opacity=c):
        P=[(-150,-120),(120,-155),(165,95),(-95,150)]
        poly(P,'b8243c',a=.85);path(P+P[:1],'ff9aa8',6);u=cue(6,.9)
        for k,(x,y) in enumerate(spots(42,22,-100,-100,220,210,38)):dot(x,y,5*u+.1,'ffd76a')
    for x,t,s,i,k in((330,'浮石','气在石头里',3,2),(800,'珍珠','水在固体里',4,4),(1270,'红玻璃','金在玻璃里',5,6)):
        tag(x,600,t,gold,360,cue(i),58);tag(x,672,s,ice,400,cue(k),44)


def ion(x,y,t,a=1,r=27):
    q,e=(VIO,'5b3aa8') if t=='I⁻' else (('ffb454','8a4f0c') if t=='K⁺' else ('cfd8dd','6d7a82'))
    if a<.02:return
    with layer(opacity=a):dot(x,y,r,q);dot(x,y,r,e,3);txt(x,y,t,30,'14212b',b=1)


def s14():
    p=cue(2,1.);c=cue(4,1.1)
    cup(170,180,620,480)
    P=sorted(spots(51,16,290,300,310,310,66),key=lambda q:q[1])
    P=[q for j in range(4) for q in sorted(P[4*j:4*j+4])]
    for k,(x,y) in enumerate(P):
        t='Ag⁺' if (k%4+k//4)%2 else 'I⁻';q=p if t=='Ag⁺' else 1;dx,dy=wob(k,7*(1-c))
        ion(mix(x,384+64*(k%4),c)+dx,mix(y-(1-q)*240,366+64*(k//4),c)+dy,t,q,30)
    for k in range(12):
        dx,dy=wob(k+20,7);ion((222,666,736)[k%3]+dx,330+92*(k//3)+20*(k%2)+dy,'K⁺' if k%2 else 'I⁻',1,30)
    tag(1180,270,'硝酸银　＋　碘化钾',ice,760,cue(2),50);tag(1180,390,'碘化银小晶核',gold,620,cue(4),54)
    tag(1180,530,'约 10³ 个',mint,620,cue(6),72)
    txt(1180,680,'画面只画一小块',36,g.sub)


def micelle(x,y,na,nb,ncx,lag=0.,a=1):
    """Fig. 14.1: core, n iodide, (n-x) potassium, x loose potassium."""
    dot(x-lag,y,262,GLASS,3,.35*ncx*a*max(0,1-lag/150))
    dot(x,y,196,ice,4,.6*(nb>.5)*a)
    dot(x,y,84,'f1e6b8',a=a);dot(x,y,84,POWD,4,a=a);txt(x,y,'AgI',54,'14212b',b=1,a=a)
    for k in range(10):
        t=2*pi*k/10;s=ease(clamp(na*1.8-.8*k/10));R=mix(300,114,s);ion(x+R*cos(t),y+R*sin(t),'I⁻',s*a)
    for k in range(6):
        t=2*pi*(k+.25)/6;s=ease(clamp(nb*1.8-.8*k/6));R=mix(300,168,s);ion(x+R*cos(t),y+R*sin(t),'K⁺',s*a)
    for k in range(4):
        t=2*pi*(k+.5)/4+.12*sin(.8*g.T+k);dx,dy=wob(k,9);R=232;ion(x-lag+R*cos(t)+dx,y+R*sin(t)+dy,'K⁺',ncx*a)


def s15():
    na=cue(2,1.6);nb=cue(4,1.4)
    micelle(470,425,na,nb,0)
    tag(1180,240,'碘离子　− 10',VIO,560,cue(2,.5,-.8),56);tag(1180,340,'钾离子　+ 6','ffb454',560,cue(4,.5,-.6),56)
    line(950,400,1410,400,ALLOY,4,cue(6));tag(1180,465,'还剩　− 4',coral,560,cue(6),64)
    tag(1180,600,'胶粒',gold,420,cue(7),72);txt(1180,690,'图 14.1　·　个数是示意',36,g.sub)


def s16():
    m_=cue(6,.4)*clamp((g.T-g.playing[5][0])/2.2);o=cue(2,.9)
    with layer(opacity=cue(6,.5)):
        box(900,210,26,430,coral,6);txt(913,178,'＋',56,coral,b=1)
        box(70,210,26,430,ice,6);txt(83,178,'−',56,ice,b=1)
    micelle(440+190*m_,425,1,1,o,330*m_)
    tag(1260,250,'胶粒　− 4',coral,520,1,54);tag(1260,340,'外圈　+ 4','ffb454',520,cue(2),54)
    line(1040,396,1480,396,ALLOY,4,cue(4));tag(1260,455,'0',mint,300,cue(4),80)
    tag(1260,590,'胶团',gold,420,cue(5),72);txt(1260,690,'图 14.1',36,g.sub)


def s17():
    for j,(x,t,i) in enumerate(((150,'够小',3),(610,'有界面',4),(1070,'爱抱团',5))):
        a=.15+.85*cue(i,.5);v=cue(i,1.3)
        with layer(opacity=a):
            box(x,210,380,350,'0c3042',26);box(x,210,380,350,[mint,ice,gold][j],26,5)
            if j==0:
                line(x+40,500,x+340,500,ALLOY,5)
                for k in range(7):line(x+40+50*k,486,x+40+50*k,514,ALLOY,4)
                R=Random(2)
                for k in range(9):
                    dx,dy=wob(k,9);grain(x+70+30*k+dx,300+100*R.random()+dy,9)
            elif j==1:
                for k,(X,Y) in enumerate(spots(61,60,x+20,230,340,310,26)):
                    if hypot(X-x-190,Y-385)>108:dx,dy=wob(k,4);dot(X+dx,Y+dy,7,'5db2d6')
                grain(x+190,385,84);dot(x+190,385,96,ice,7,a=.5+.5*sin(4*g.T)**2)
            else:
                far=spots(62,14,x+40,250,300,270,58);r=23
                for k in range(14):
                    u,w=PACK[k];dx,dy=wob(k,5*(1-v));grain(mix(far[k][0],x+190+u*r,v)+dx,mix(far[k][1],385+w*r,v)+dy,r)
        tag(x+190,620,t,[mint,ice,gold][j],380,cue(i),60)
    base('三样都有，才是溶胶',coral,50,696,cue(6))


def s18():
    dry=cue(6,.9);wet=cue(7,1.3);w=cue(8,1.)
    far=spots(71,8,225,310,390,270,112)
    cup(180,210,480,430);cup(880,210,480,430)
    for k,(x,y) in enumerate(far):
        p=dry*(1-wet);dx,dy=wob(k,8*(1-p));coil(mix(x,420+((k%4)-1.5)*56,p)+dx,mix(y,600-46*(k//4),p)+dy,27,'ffd37a',7,k)
    far2=spots(72,14,930,310,390,290,84);r=25;q=cue(6,.9)
    for k in range(14):
        u,v=PACK[k];dx,dy=wob(k,7*(1-q));grain(mix(far2[k][0],1120+u*r,q)+dx,mix(far2[k][1],528+v*r,q)+dy,r)
    for k in range(3):
        for x in(420,1120):
            p=clamp((g.T-g.playing[5][1]+.5-.25*k)/.45)
            if 0<p<1:droplet(x,140+110*p,15)
    tag(420,690,'蛋白，又化开' if wet>.05 else '蛋白，没有界面',mint if wet>.05 else ice,560,cue(5),50)
    tag(1120,690,'溶胶，散不开',coral,560,w,50)


def s19():
    duo()
    for x,r,i in((430,34,3),(1030,17,4)):pass
    txt(1450,220,'缝 ÷ 个头',44,ice,b=1,a=cue(3))
    txt(1450,300,'一样',64,mint,b=1,a=cue(5))
    txt(1450,430,'外皮',44,ice,b=1,a=cue(6));v=cue(7,1.)
    box(1370,470,80*v+.1,34,ice,5);box(1370,520,160*v+.1,34,coral,5)
    txt(1450,610,'× 2',64,coral,b=1,a=cue(7,.5,-.5))
    tag(430,690,'粗',ice,300,1,56);tag(1030,690,'磨细一半',gold,420,1,56)


def s20():
    a=1-cue(3,.35)
    if a>.01:
        with layer(opacity=a):
            v=during(1,2);far=spots(81,14,330,210,520,400,110);r=38
            for k in range(14):
                u,w=PACK[k];grain(mix(far[k][0],590+u*r,v),mix(far[k][1],400+w*r,v),r)
    b=cue(3,.55,-.18)
    if b>.01:
        sink=during(4,5);sh=cue(6,.3)*(1-cue(7,.5))
        polish(560,425,1.1,max(1-sink,.95*cue(6,1.3)),sh,b)
        tag(560,700,'放了半年' if cue(6)<.05 else '摇一摇',ice if cue(6)<.05 else gold,420,cue(4),52)
    with layer(opacity=cue(7,.5)):grain(1130,400,90,1,RED_,REDD);qmark(1330,400,180)


def poster():
    g.T=1.3
    for x,r,y in((430,96,440),(1130,48,440)):
        for j in(-1,1):grain(x+2*j*r,y,r)
        grain(x,y,r,1,'7fe0c6','1d7a66')


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
