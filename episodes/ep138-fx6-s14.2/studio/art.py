"""第 138 集（§14.2 溶胶的制备和净化）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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

RED_, REDD, CLEAR, IRON, IROND = 'e2506a', '8f2238', 'f2dfe2', 'd2703a', '7d3413'
coral = 'ff7f63'
PACK = [(0,0),(2,0),(-2,0),(1,1.73),(-1,1.73),(1,-1.73),(-1,-1.73),(3,1.73),(-3,1.73),(3,-1.73),(-3,-1.73),(0,3.46),(2,-3.46),(-2,-3.46)]


def arr(x,y,X,Y,q,w=6,a=1):
    """Arrow whose head grows with its weight."""
    L=hypot(X-x,Y-y)
    if a<.02 or L<2:return
    H=min(L,10+2.2*w);u,v=(X-x)/L,(Y-y)/L;B=H*.62
    with layer(opacity=a):
        line(x,y,X-u*H*.8,Y-v*H*.8,q,w)
        poly([(X,Y),(X-u*H-v*B,Y-v*H+u*B),(X-u*H+v*B,Y-v*H-u*B)],q)


def grain(x,y,r,a=1,q=RED_,e=REDD):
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


SPOTS = {}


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


def clump(x,y,r,sp,far,n=14,q=RED_,e=REDD,amp=4):
    """Grains packed in one clump; `sp` carries them out to `far`."""
    for k in range(n):
        u,v=PACK[k];dx,dy=wob(k,amp*(.3+sp));X,Y=far[k]
        grain(mix(x+u*r*1.02,X,sp)+dx,mix(y+v*r*1.02,Y,sp)+dy,r,1,q,e)


def ruler(x,y,r,s,a=1):
    with layer(x,y,opacity=a):
        for d in (-1,1):line(d*r,-r-34,d*r,r+10,ice,5)
        line(-r-30,-r-34,-r,-r-34,ice,5);line(r,-r-34,r+30,-r-34,ice,5)
        txt(0,-r-76,s,44,ice,b=1)


def s01():
    m=during(3,4);sh=min(1,4*m)*(1-cue(4,.5))
    polish(480,425,1.1,max(cue(4,.3),.9*m),sh)
    tag(480,700,'摇三十下' if cue(3)>.02 else '放了半年',gold if cue(3)>.02 else ice,420,1 if cue(3)>.02 else cue(1),52)
    a=cue(5,.6)
    if a>.01:
        grain(1060,330,104,a)
        with layer(opacity=cue(6,.5)):
            arr(1060,460,1060,560,gold,9);grain(1060,620,34);qmark(1300,440,190)


def s02():
    polish(390,450,1.,.95,.8*(1-cue(2,.4)))
    a=.15+.85*cue(2,.6);v=during(2,3)
    with layer(opacity=a):
        for y,d,q in((350,1,'9fb4bd'),(428,-1,'7d949f')):
            box(790,y,420,62,q,12)
            for k in range(8):
                u=(k/8+d*g.T*1.9)%1;X=1000-205*cos(pi*u)
                line(X,y+6,X,y+56,'3a5562',6)
        box(975,250,50,100,'60747c');box(975,490,50,100,'60747c')
    tag(1000,640,'胶体磨',ice,300,a,46)
    with layer(1390,420,opacity=cue(3,.5)):
        dot(0,0,112,'12303e');dot(0,0,112,ALLOY,7)
        for k in range(9):
            t=radians(135+270*k/8);line(84*cos(t),84*sin(t),102*cos(t),102*sin(t),ice,5)
        t=radians(135+270*.5*v+3*sin(g.T*17)*v);line(0,0,78*cos(t),78*sin(t),BRICK,9);dot(0,0,13,'ffffff')
        txt(0,168,f'{int(10000*v):,}'.replace(',',' '),54,gold,b=1);txt(0,222,'转 / 分',36,ice)
    qmark(660,420,140,cue(4,.3))


def s03():
    def right():
        a=cue(4,.9);b=cue(5,.9);R=Random(3)
        pts=spots(4,16,-95,-110,190,220,42)
        if a<.99:
            with layer(930,390,opacity=1-a):box(-85,-85,170,170,'9d4257',18);box(-85,-85,170,170,'5f2233',18,5)
        with layer(930,390,opacity=a):
            for k,(u,v) in enumerate(pts):dot(u*a,v*a,15,'c9506a')
        for k,(u,v) in enumerate(pts):
            c=pts[k//4*4];j=k%4
            X,Y=mix(u,c[0]+(j%2)*14-7,b),mix(v,c[1]+(j//2)*14-7,b)
            dot(1330+X,390+Y,8,'2f7f9c')
        arr(1040,390,1100,390,g.sub,7,a);arr(1225,390,1165,390,g.sub,7,b)
        tag(930,560,'弄碎',g.ink,300,a,50);tag(1330,560,'往上堆',g.ink,300,b,50)
        tag(1130,640,'分散法　·　凝聚法',g.sub,560,b,42)
    signpost('§14.2','溶胶的制备和净化','第六版下册　第 433–441 页','',right)


FAR4 = [(420,300),(610,265),(800,290),(990,265),(330,450),(520,420),(700,450),(890,410),(1080,440),(420,590),(610,600),(800,600),(980,590),(1090,300)]


def s04():
    box(230,170,960,500,'3b1a26',30,a=.75);box(230,170,960,500,GLASS,30,5)
    s=cue(4,1.3)
    clump(710,420,40,s,FAR4,amp=6)
    tag(1390,330,'一团',ice,300,cue(3)*(1-cue(5,.4)),56)
    tag(1390,330,'散了',mint,300,cue(5,.4),56)
    b=cue(6,.5)
    if b>.02:
        k=7;dx,dy=wob(k,6*1.3);ruler(FAR4[k][0]+dx,FAR4[k][1]+dy,42,'',b)
    tag(1390,450,'每一颗',ice,300,cue(6),50);tag(1390,530,'还是原来大',gold,340,cue(7),50)


def s05():
    a=cue(2,1.);d=46+60*a
    for j in(-1,1):grain(430+j*d*1.02,330,46)
    if a<.3:line(430,310,430,350,gold,10,1-a/.3)
    tag(430,470,'拆开一团',ice,420,cue(1),50)
    c=cue(4,1.);o=.2+.8*cue(3,.5)
    with layer(opacity=o):
        for j in(-1,1):
            with layer(1130+j*(4+52*c),330,1,radians(8*j*c)):
                pts=[(0,-100)]+[(-j*10*((i%2)*2-1)*1.,-100+20*i) for i in range(1,10)]+[(0,100)]
                arc=[(j*100*sin(pi*i/24),100*cos(pi*i/24)) for i in range(25)]
                poly(pts+arc,RED_);path(pts+arc+[pts[0]],REDD,4)
    tag(1130,470,'磨碎一颗',coral,420,cue(3),50)
    v=cue(5,1.);w=cue(6,.9)
    with layer(opacity=cue(5,.5)):
        for x,q,h,s in((230,ice,.06,'10⁻¹⁸ J'),(930,coral,1,'10⁻¹³ J')):
            box(x,548,400,36,'1c4355',10);box(x,548,max(12,400*h*v),36,q,10);txt(x+200,622,s,44,q,b=1)
    base('差上几万倍　·　半径 100 nm，估算',gold,42,704,w)


def s06():
    """Redrawn from fig. 14.2."""
    v=g.T
    box(560,150,80,150,ALLOY,8);box(578,150,44,150,'17384b',4)
    for y,d,q in((300,1,'a9bcc4'),(400,-1,'8299a4')):
        box(220,y,760,74,q,12)
        for k in range(13):
            u=(k/13+d*v*1.3)%1;X=600-372*cos(pi*u);line(X,y+8,X,y+66,'405b68',7)
    box(560,300,80,76,'17384b');box(560,474,80,150,ALLOY,8)
    arr(300,250,470,250,mint,9,cue(3));arr(900,530,730,530,mint,9,cue(3))
    for k in range(6):
        u=(v*.3+k/6)%1;box(588,160+205*u,24,24,RED_,5)
    R=Random(8)
    for k in range(40):
        p=(v*.32+R.random())%1;s=1 if k%2 else -1;r=9-6*p
        X=600+s*(44+(430*p));Y=387+(5*(R.random()-.5))
        if p>.84:Y+=(p-.84)*240*(R.random()-.3)
        dot(X,Y,max(2.6,r),RED_)
    tag(1250,300,'一条细缝',gold,420,cue(4),52)
    if cue(4)>.05:line(1000,387,1120,320,gold,4,cue(4))
    tag(1250,400,'扯碎',coral,420,cue(6),56)
    tag(1250,510,'1 μm 左右',mint,420,cue(7),60)
    txt(600,690,'图 14.2　·　盘式胶体磨',36,g.sub)


def s07():
    t=g.T
    with layer(430,400):
        dot(0,0,210,'17384b');dot(0,0,210,ALLOY,12)
        for k in range(11):
            a=2.4*t+k*.9;r=150-50*((k*37)%3)/2;b=.5*pi+1.15*sin(a*.5+k)
            dot(r*cos(b)*1.,r*sin(b)*.95+10,30,'c4d2d8');dot(r*cos(b)-8,r*sin(b)+2,8,'ffffff',a=.8)
        for k in range(10):
            a=radians(36*k+80*t);line(200*cos(a),200*sin(a),222*cos(a),222*sin(a),ALLOY,9)
    tag(430,680,'球磨，100 nm 以下',ice,600,cue(2),48)
    back=cue(6,1.1);st=cue(7,1.)
    far=[(1130+x*1.0,400+y) for x,y in spots(21,14,-270,-190,540,390,92)]
    sp=1-.96*back+.96*st*1
    clump(1130,400,25,max(0,min(1,sp)),far,amp=7)
    if st>.02:
        for k,(X,Y) in enumerate(far):
            dx,dy=wob(k,7*1.3)
            for j in range(8):
                a=j*pi/4;line(X+dx+27*cos(a),Y+dy+27*sin(a),X+dx+41*cos(a),Y+dy+41*sin(a),mint,5,max(0,2*st-1))
    tag(1130,680,'又抱回去',coral,500,back*(1-cue(7,.3)),52);tag(1130,680,'加稳定剂，拦着',mint,600,cue(7,.5),52)


def s08():
    """Redrawn from fig. 14.3."""
    water(250,260,640,400,'2c6f8c');path([(250,200),(250,660),(890,660),(890,200)],GLASS,8)
    on=cue(2,.5)
    box(410,590,320,34,'cfe7ef',8);line(570,624,570,690,gold,6)
    with layer(opacity=on):
        for k in range(5):
            p=(g.T*.8+k/5)%1;r=40+230*p;c=[(570+1.2*r*cos(radians(d)),600-r*sin(radians(d))) for d in range(40,141,8)]
            path(c,gold,5,.9*(1-p))
    br=cue(4,1.2)
    box(480,180,180,290,'17384b',40);R=Random(5)
    with layer(opacity=1-br):box(490,330,160,130,'5db2d6',34);box(490,240,160,100,'f0c860',6)
    with layer(opacity=br):
        box(490,240,160,220,'5db2d6',34)
        for x,y in spots(6,46,505,255,130,190,15):dx,dy=wob(x,3);dot(x+dx,y+dy,6,'f6d987')
    box(480,180,180,290,GLASS,40,6)
    tag(1230,280,'每秒 10⁶ 次',gold,520,on,60)
    tag(1230,390,'油' if br<.5 else '油滴在水里','f0c860',520,cue(4),52)
    tag(1230,500,'乳状液',mint,520,cue(5),56)
    txt(1230,680,'图 14.3　·　超声波分散',36,g.sub)


def s09():
    b=cue(6,1.4);d=cue(5,.8)
    path([(230,200),(230,640),(590,640),(590,200)],GLASS,8)
    with layer(opacity=1-b):water(234,300,352,336,'7fb3c6');poly([(238,636),(582,636),(582,560),(500,530),(400,522),(300,540),(238,566)],'7d3413')
    with layer(opacity=.9*b):box(234,300,352,336,'b23a1c',8)
    if d<.99 and cue(5)>.01:droplet(410,150+150*d,17,'e0a13a')
    box(770,190,560,420,'0c3042',28);box(770,190,560,420,GLASS,28,5)
    far=[(x,y) for x,y in spots(31,14,820,240,460,320,88)]
    clump(1050,400,27,b,far,q=IRON,e=IROND,amp=6)
    if d>.4:
        for k in range(14):
            u,v=PACK[k];dx,dy=wob(k,6*(.3+b));X=mix(1050+u*27.5,far[k][0],b)+dx;Y=mix(400+v*27.5,far[k][1],b)+dy
            txt(X,Y,'+',40,'ffffff',b=1,a=ease((d-.4)/.6))
    tag(410,696,'新鲜的沉淀' if b<.5 else '透亮的溶胶',ice if b<.5 else mint,460,cue(3),48)
    tag(1050,672,'都带上正电，互相推开',gold,700,cue(6),46)


def s10():
    R=Random(2);c=cue(4,1.);water(250,290,420,350,'2c6f8c')
    with layer(opacity=c):box(252,292,416,346,'8f3a1c',10)
    path([(250,200),(250,640),(670,640),(670,200)],GLASS,8)
    for k in range(16):
        p=(g.T*.55+R.random())%1;dot(275+370*R.random()+5*sin(6*p+k),625-325*p,5+8*p,'dff4fb',4,a=.8)
    box(270,664,380,40,'59707b',10);box(290,664,340,10,'ff8a4c',5,a=.75+.2*sin(g.T*5))
    for k in range(3):
        p=clamp((g.T-g.playing[2][0]-.42*k)/.5)
        if 0<p<1:droplet(460,130+165*p,16,'e0a13a')
    v=cue(6,1.7)
    box(840,190,560,420,'0c3042',28);box(840,190,560,420,GLASS,28,5)
    cen=[(990,300),(1250,320),(1120,420),(960,500),(1290,510)]
    for k,(x,y) in enumerate(spots(12,70,865,215,510,370,26)):
        X,Y=min(cen,key=lambda q:hypot(q[0]-x,q[1]-y));t=2.4*k;r=34*sqrt((k%14+.5)/14)
        dx,dy=wob(k,4*(1-v));dot(mix(x,X+r*cos(t),v)+dx,mix(y,Y+r*sin(t),v)+dy,7,IRON,a=cue(4,.6))
    tag(1120,672,'一点点聚起来',gold,600,cue(6),50)
    tag(1120,150,'氢氧化铁',ice,500,cue(4),44)


def s11():
    a=cue(5,1.)
    for x in(260,900):
        water(x,300,360,340,'5e8f7a' if x==260 else '2c6f8c');path([(x,210),(x,640),(x+360,640),(x+360,210)],GLASS,8)
    with layer(opacity=a):box(903,302,354,336,'e6edf0',10)
    for k,(x,y) in enumerate(spots(41,34,275,320,330,300,44)):
        dx,dy=wob(k,6);dot(x+dx,y+dy,5,'f0c860',a=cue(1))
    p=cue(3,.9)
    arr(640,420,870,420,gold,10,p)
    for k,(x,y) in enumerate(spots(42,15,930,340,300,270,72)):
        dx,dy=wob(k,5);r=5+13*a;dot(x+dx,y+dy,r,'f0c860',a=p);dot(x+dx,y+dy,r,'a87722',3,a=p*a)
    tag(440,696,'酒精里，清的',ice,460,cue(2),50);tag(1080,696,'水里，溶不下',gold,460,cue(4),50)
    tag(440,160,'松香',ice,400,cue(1),48)
    tag(1420,420,'乳白',ice,300,cue(5),58)
    txt(1420,500,'更换溶剂',38,g.sub,a=cue(5))


def s12():
    a=cue(3,.9);b=cue(4,1.4)
    for x,n,r0,seed in((180,40,14,51),(860,3,33,52)):
        box(x,200,560,400,'0c3042',28);box(x,200,560,400,GLASS,28,5)
        P=spots(seed,n,x+(40 if n>9 else 90),240+(0 if n>9 else 50),480 if n>9 else 380,320 if n>9 else 220,60 if n>9 else 150)
        for k,(u,v) in enumerate(P):
            dx,dy=wob(k,4);grain(u+dx,v+dy,(6+(r0-6)*b)*a+.1,a,'f0b84a','8a5a14')
        for k,(u,v) in enumerate(spots(seed+9,90,x+18,218,524,364,20)):dot(u,v,4,ice,a=.75*(1-b))
    tag(460,662,'芽多，长不大',mint,560,cue(6),52);tag(1140,662,'芽少，长得大',ice,560,cue(6),52)
    tag(800,150,'先冒芽' if cue(4)<.05 else '再长大',gold,600,cue(3),54)


def s13():
    """Supersaturation against time, two feeds (eq. 14.1)."""
    arr(220,620,860,620,ALLOY,5);arr(220,620,220,190,ALLOY,5)
    txt(850,664,'时间',38,g.sub,1);txt(240,178,'溶不下的料',38,g.sub,-1)
    u=during(1,3);w=during(5,7)
    fa=lambda s:330*exp(-9*s);fb=lambda s:150*exp(-1.5*s)
    pa=[(224+600*i/90,616-fa(i/90)) for i in range(91)];pb=[(224+600*i/90,616-fb(i/90)) for i in range(91)]
    path(pa[:max(2,int(91*u))],coral,8);
    if w>0:path(pb[:max(2,int(91*w))],ice,8)
    tag(470,330,'料猛，一下分光',coral,420,cue(3),46);tag(620,450,'料少，慢慢长',ice,420,cue(5),46)
    for y,n,r0,v,q,seed in((180,44,14,u,coral,61),(430,3,31,w,ice,62)):
        a=.25+.75*(cue(1) if y==180 else cue(5))
        with layer(opacity=a):
            box(960,y,420,220,'0c3042',24);box(960,y,420,220,q,24,5)
            P=spots(seed,n,990 if n>9 else 1040,y+30 if n>9 else y+75,360 if n>9 else 260,160 if n>9 else 70,32 if n>9 else 100)
            for k,(X,Y) in enumerate(P):grain(X,Y,2+(r0-2)*min(1,v*1.15),1 if v>.04 else 0,'f0b84a','8a5a14')
    txt(1170,690,'式 14.1',34,g.sub)


def s14():
    v=during(4,5)
    r1=58*sqrt(max(0,1-v));R=(118**3+58**3*(1-(r1/58)**3))**(1/3) if r1>0 else (118**3+58**3)**(1/3)
    fall=cue(6,1.)
    water(200,170,860,500,'17465c');box(200,170,860,500,GLASS,20,5)
    if r1>3:grain(400,420,r1,1,'f0b84a','8a5a14')
    grain(830,390+150*fall,R,1,'f0b84a','8a5a14')
    if 0<v<1:
        for k in range(14):
            p=(g.T*.8+k/14)%1;dot(mix(400+r1,830-R,p),420-20*sin(pi*p)*(1 if k%2 else -1)*1.6,6,gold,a=min(1,6*p,6*(1-p)))
    tag(1310,290,'溶解度 1.5 倍',gold,480,cue(3),54);txt(1310,350,'10 nm 的，和大块比',38,ice,a=cue(3))
    tag(1310,470,'小的没了，大的更大',mint,500,cue(5),48)
    tag(1310,580,'老化',coral,400,cue(7),60)
    txt(1310,690,'式 14.2　·　示例参数',34,g.sub)


def bag(x,y):
    c=[(-50,-190),(-50,-110),(-120,-10),(-140,90),(-90,160),(0,180),(90,160),(140,90),(120,-10),(50,-110),(50,-190)]
    return [(x+a,y+b) for a,b in c]


def s15():
    """Redrawn from fig. 14.5(a)."""
    w=during(7,8);out=during(5,8)
    water(240,290,640,370,'2c6f8c');path([(240,200),(240,660),(880,660),(880,200)],GLASS,8)
    poly(bag(560,440),'8a3b22',a=.75);P=bag(560,440)
    for (a,b),(c,d) in zip(P,P[1:]):dash(a,b,c,d,'fff0c8',6)
    for k in range(13):
        t=2.4*k;r=104*sqrt((k+.5)/13);dx,dy=wob(k,6);grain(560+r*cos(t)+dx,500+r*.9*sin(t)+dy,16,1,IRON,IROND)
    R=Random(7)
    for k in range(34):
        a=2*pi*R.random();r0=110*sqrt(R.random());s=clamp(out*2.4-1.3*R.random())
        x0,y0=560+r0*cos(a),500+.9*r0*sin(a);r1=215+90*R.random();x1=560+1.05*r1*cos(a);y1=max(325,min(635,490+.6*r1*sin(a)))
        fade=1-clamp((w*3.2-.4-2.2*R.random())/.5) if s>.9 else 1
        dx,dy=wob(k,7);dot(mix(x0,x1,s)+dx,mix(y0,y1,s)+dy,7,mint if k%2 else gold,a=cue(2)*max(0,fade))
    arr(960,600,900,600,ice,8,cue(7));arr(900,310,960,310,ice,8,cue(7))
    tag(1230,280,'离子，钻得出去',mint,560,cue(5),52);tag(1230,380,'颗粒，出不去',IRON,560,cue(6),52)
    tag(1230,500,f'换水　{min(3,int(3.2*w)+1)} 次',ice,560,cue(7),54)
    txt(1230,690,'图 14.5　·　渗析',36,g.sub)


def s16():
    """Redrawn from fig. 14.5(b)."""
    box(380,180,290,480,'5b1f2c',24);box(670,180,290,480,'1d5b73',24)
    box(380,180,580,480,GLASS,24,6)
    for k in range(16):box(662,190+29.4*k,16,19,'fff0c8',5)
    for k,(x,y) in enumerate(spots(71,13,410,210,210,420,86)):
        y=190+((y-190-70*g.T)%440);
        with layer(x,y,1,.35*sin(g.T+k)):
            if k%3:dot(0,0,24,'d8434f');dot(0,0,24,'8c1f2b',3);dot(0,0,9,'a92c38')
            else:dot(0,0,13,'f3dfae')
    R=Random(9);on=cue(4,.6)
    for k in range(26):
        p=(g.T*.22+R.random())%1;y=210+420*R.random()
        x=mix(415,920,p) if on>.5 else 415+230*R.random()
        if on<=.5:dot(x,y+6*sin(g.T*3+k),6,gold)
        else:dot(x,y+12*sin(p*9+k),6,gold,a=min(1,7*p,7*(1-p)))
    arr(330,620,330,230,coral,10,cue(3));arr(1010,230,1010,620,ice,10,cue(3))
    tag(200,420,'血',coral,200,cue(3),60)
    tag(1270,290,'尿素穿过去',gold,480,cue(4),54);tag(1270,400,'血细胞、蛋白留下',coral,480,cue(5),50)
    tag(1270,540,'人工肾',mint,480,cue(2),56);txt(1270,690,'图 14.5　·　血液透析',36,g.sub)


def s17():
    from colorsys import hsv_to_rgb
    hx=lambda h,s=.55,v=.98:'%02x%02x%02x'%tuple(int(255*c) for c in hsv_to_rgb(h%1,s,v))
    R=Random(4)
    for k,(x,y) in enumerate(spots(81,40,210,240,420,340,58)):
        dot(x,y,14+14*R.random(),'8c9aa1');dot(x,y,14,'6c7a81',2)
    tag(420,660,'有大有小',ice,460,cue(1),50)
    v=cue(4,1.2);P=spots(82,48,880,220,500,380,46)
    for k in range(48):
        i,j=k%8,k//8;X,Y=905+60*i+30*(j%2),270+54*j;c=ease(clamp(cue(2,1.)*2-k/48))
        h=.5+.35*sin(.45*i+.3*j+1.1*g.T)
        x,y=mix(P[k][0],X,c),mix(P[k][1],Y,c)
        dot(x,y,26,'8c9aa1')
        if v>.01:dot(x,y,26,hx(h),a=v)
        dot(x,y,26,'1b3a48',3)
    tag(1140,660,'一样大，排得齐',gold,560,cue(2),50)
    tag(1140,180,'100–200 nm',ice,400,cue(3),48)
    tag(740,420,'蛋白石',mint,240,cue(5),50)


FAR18 = [(900+x,0+y) for x,y in [(60,270),(190,240),(330,260),(450,290),(30,400),(160,370),(290,400),(420,410),(100,520),(240,530),(370,540),(470,520),(20,300),(250,310)]]


def s18():
    m=during(2,2);sh=min(1,4*m)*(1-cue(3,.4)) if m>0 else 0
    sink=during(6,7)
    polish(430,425,1.1,max(.9*m,cue(3,.3))*(1-.95*sink),sh)
    box(860,190,560,420,'3b1a26',28,a=.8);box(860,190,560,420,GLASS,28,5)
    sp=cue(3,1.)
    far=spots(91,14,910,240,460,320,88);r=24
    for k in range(14):
        u,v=PACK[k];dx,dy=wob(k,5*(.3+sp)*(1-sink))
        a,b=1140+u*r*1.02,400+v*r*1.02;c,d=1140+u*r*1.02,486+v*r*1.02
        x,y=mix(a,far[k][0],sp),mix(b,far[k][1],sp);grain(mix(x,c,ease(sink))+dx,mix(y,d,ease(sink))+dy,r)
    tag(1140,672,'团散了，颗粒没变小' if cue(5)<.05 else '放着不动，又沉又抱',gold if cue(5)<.05 else coral,700,cue(3),50)


def s19():
    n=during(2,4);s=cue(5,.5);t=radians(7*s*sin(g.T*22))
    with layer(560+10*s*sin(g.T*22),400,1,t):
        r=130;h=70*n+.1;e=r-sqrt(r*r-h*h)
        for j in(-1,1):grain(j*130,0,r)
        if n>.02:
            up=[(-e-3+(2*e+6)*i/12,-h+.3*e*sin(pi*i/12)) for i in range(13)]
            poly(up+[(x,-y) for x,y in up[::-1]],RED_);path(up,REDD,4);path([(x,-y) for x,y in up],REDD,4)
    arr(560,620,360,620,ice,10,s*.9);arr(560,620,760,620,ice,10,s*.9)
    tag(1180,300,'搭着',ice,420,cue(2)*(1-cue(4,.3)),56);tag(1180,300,'长到一块',coral,460,cue(4,.5),60)
    tag(1180,420,'摇不开',gold,420,cue(5),60);tag(1180,540,'重新磨',mint,420,cue(6),56)


def s20():
    a=1-cue(4,.35)
    if a>.01:polish(560,450,1.1,1,0,a)
    b=cue(4,.55,-.18)
    with layer(opacity=b):
        dot(520,420,215,'0c3042');dot(520,420,215,ALLOY,9)
        q=cue(7,.5)
        for k in range(12):
            t=2*pi*k*.381966;d=185*sqrt((k+.5)/12);A=10*q
            grain(520+d*cos(t)+A*(.5*sin(9.1*g.T+k*1.7)+.5*sin(15.7*g.T+k*3)),420+d*sin(t)+A*(.5*cos(8.3*g.T+k*2)+.5*sin(17*g.T+k)),13,1,'f3ead2','b9a878')
        with layer(1180,470):
            box(-190,-26,380,52,'b9d8e2',6,a=.55);box(-190,-26,380,52,ALLOY,6,4);box(-62,-20,124,40,'f3ead2',12,a=.85)
    tag(1180,580,'一滴奶',ice,400,cue(5),54);qmark(1180,290,150,cue(7,.4))
    tag(1050,420,'谁也别碰',ice,420,cue(3)*(1-cue(4,.3)),58)


def poster():
    g.T=1.3
    polish(480,440,1.25,.05)
    for k,(x,y) in enumerate(spots(95,11,900,220,440,400,110)):grain(x,y,34)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
