"""第 127 集（§12.9 催化反应）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


NN, HH, IRON, IROND = '4f8fe0', 'f3f6f8', 'a4714f', '5f3d28'


def n2(x,y,a=1,t=0.,gap=17,s=1.):
    """N2; gap is the half distance between the two atoms."""
    if a<.02:return
    with layer(x,y,s,t,opacity=a):
        for k in(-1,1):dot(k*gap,0,21,NN);dot(k*gap,0,21,'1f3f73',3)


def h2(x,y,a=1,t=0.,s=1.):
    if a<.02:return
    with layer(x,y,s,t,opacity=a):
        for k in(-1,1):dot(k*9,0,12,HH);dot(k*9,0,12,'7d8a92',2)


def nh3(x,y,a=1,t=0.,s=1.,n=3):
    """NH3 on a pale disc so it stands out."""
    if a<.02:return
    with layer(x,y,s,t,opacity=a):
        if n>=3:dot(0,0,40,gold,a=.3)
        for k in range(n):u=pi/2+2*pi*k/3;dot(23*cos(u),23*sin(u),11,HH);dot(23*cos(u),23*sin(u),11,'7d8a92',2)
        dot(0,0,20,NN);dot(0,0,20,'1f3f73',3)


def iron(x,y,w,n,a=1,seed=4):
    """A heap of iron grains on the floor."""
    R=Random(seed)
    for k in range(n):
        X=x+w*(k+.5)/n+R.uniform(-8,8);r=R.uniform(15,22);Y=y-r+2
        poly([(X+r*R.uniform(.85,1.1)*cos(2*pi*j/7),Y+r*R.uniform(.85,1.1)*sin(2*pi*j/7)) for j in range(7)],IRON,a=a);dot(X-5,Y-5,5,'d8ab88',a=a*.8)


def tank(x,y,w,h,xi,grains,a=1,show=1.,lid=True):
    """Ammonia tank: 5 N2 + 15 H2, xi of 2 steps done; the lid sinks with the amount of gas."""
    with layer(opacity=a):
        top=y+(h*.02+h*.2*xi/2)*(1 if lid else 0);box(x,top,w,y+h-top,'123a4d',0,a=.8)
        path([(x,y-16),(x,y+h),(x+w,y+h),(x+w,y-16)],GLASS,7);box(x+4,top-16,w-8,18,'c9d3d8',5)
        iron(x+12,y+h-3,w-24,grains)
        P=spots(7,20,x+50,y+h*.25+40,w-100,h*.75-120,62)
        for k,(X,Y) in enumerate(P):
            dx,dy=wob(k,9);X+=dx;Y+=dy
            if k<2:n2(X,Y,show*(1-clamp(xi-k)*2),g.T*.5+k)
            elif k<5:n2(X,Y,show,g.T*.4+k)
            elif k<11:h2(X,Y,show*(1-2*clamp(xi-(k-5)//3)),g.T*.9+k)
            else:h2(X,Y,show,g.T*.8+k)
        for k in range(4):
            q=clamp(xi-k//2)*2-1;X,Y=P[(0,5,1,8)[k]];dx,dy=wob(k,9)
            if q>.01:nh3(X+dx,Y+dy,show*q,g.T*.4+k)


def reach(t,k):return 2*(1-2.718281828**(-k*t))


def s01():
    t=during(5,6)*.8 if cue(5,.1)>.02 else 0;b=cue(5,.7)
    tank(140,160,420,470,reach(t,.9),7);tank(660,160,420,470,reach(t,1.8)*1.,14 if b>.5 else 7)
    txt(350,690,'一份铁粉',48,ice,b=1,a=cue(5));txt(870,690,'两份铁粉',48,gold,b=1,a=cue(5))
    if .02<b<.98:iron(672,627-190*(1-b),396,7,b)
    a=cue(3);nh3(1260,250,a,g.T*.4,1.7);txt(1390,250,'氨',64,gold,b=1,a=a);qmark(1320,490,200,cue(7,.4))


def s02():
    tank(110,200,340,400,1.1,7);tank(530,200,340,400,1.55,14)
    for x in(110,530):box(x-14,290,368,326,'0d2836',14,a=.96*cue(1,.8));box(x-14,290,368,326,ALLOY,14,4,cue(1,.8));txt(x+170,455,'?',150,ALLOY,b=1,a=cue(1,.8))
    txt(280,675,'一份铁粉',46,ice,b=1);txt(700,675,'两份铁粉',46,gold,b=1)
    for k,(t,i) in enumerate((('一样多',3),('多一点',4),('多一倍',5))):tag(1200,230+150*k,t,ice,360,.2+.8*cue(i,.4),62)
    qmark(1450,380,150,cue(6,.4))


def s03():
    def right():
        line(880,590,1500,590,'7c6a46',7);poly([(1040,588),(1060,520),(1130,486),(1240,480),(1320,516),(1346,588)],IRON);path([(1040,588),(1060,520),(1130,486),(1240,480),(1320,516),(1346,588)],IROND,6)
        for k in range(4):
            u=(g.T*.22+k/4)%1;X=890+600*u;Y=470-200*sin(pi*u)*(.55)+(0 if u<.5 else 0)
            if u<.5:n2(X,Y+40*u,min(1,6*u),g.T*.6)
            else:nh3(X,Y+20,min(1,6*(1-u)),g.T*.4)
        txt(1190,255,'帮得上，帮不上',54,'8a4a28',b=1,a=cue(3,.5,.2))
    signpost('§12.9','催化反应动力学','第六版下册　第 304–322 页','',right)


def hump(u,top,end=-92.):
    """Energy along the path, u from 0 to 1: one smooth hill between two valley floors."""
    if u<.5:return top*(1-cos(2*pi*u))/2
    return end+(top-end)*(1-cos(2*pi*u))/2


def double(u,top=167.4,end=-92.):
    """Catalysed path with two lower hills (after Fig. 12.21)."""
    P=((0,0),(.25,top*.8),(.45,20),(.68,top),(1,end))
    for (a,p),(b,q) in zip(P,P[1:]):
        if u<=b:k=(u-a)/(b-a);return p+(q-p)*(1-cos(pi*k))/2
    return end


def hill(f,x,y,w,q,a=1,wide=10,upto=1.,s=1.):
    n=max(2,int(60*upto)+1);path([(x+w*i/60,y-s*f(i/60)) for i in range(n)],q,wide,a)


def s04():
    x,y,w,s=170,560,820,1.05;f=lambda u:hump(u,334.7);hill(f,x,y,w,coral,1,11,max(.1,cue(4,1.3)),s)
    line(x-60,y,x,y,coral,11);line(x+w,y+92*s,x+w+60,y+92*s,coral,11,cue(4))
    a=cue(1,.5)
    if cue(5)<.05:n2(330,300,a,.15*sin(3*g.T),17,2.6);tag(330,420,'抱得太紧',ice,340,cue(2)*(1-cue(4)),52)
    else:
        b=cue(5,.5);R=Random(9)
        for k in range(7):
            p=R.random();m=.16+.14*R.random();v=abs(sin(1.1*g.T+6.28*p));u=m*v;n2(x+w*u-30,y-s*f(u)-40-0*k,b,g.T+k,17,.75)
    arr(1060,y,1060,y-334.7*s*cue(4,1.),gold,10,cue(4));dash(x+w/2,y-334.7*s,1060,y-334.7*s,gold,4) if cue(4)>.6 else None
    tag(1310,330,'334.7',gold,360,cue(4,.6),84);txt(1310,420,'kJ/mol',46,g.sub,a=cue(4));tag(1310,570,'翻不过去',coral,380,cue(6),60)


def s05():
    x,y,w,s=130,520,620,.95;hill(lambda u:hump(u,334.7),x,y,w,coral,.45,8,1,s);v=cue(1,1.6);hill(double,x,y,w,mint,1,11,v,s)
    txt(x+w/2,y-334.7*s-24,'334.7',42,coral,b=1,a=.8);txt(x+w*.97,y-150,'167.4',46,mint,b=1,a=cue(5));tag(440,690,'矮了一半',gold,400,cue(5),60)
    bx=870;box(bx,440,620,140,IRON,10);box(bx,440,620,140,IROND,10,6)
    for k in range(8):dot(bx+45+76*k,452,31,'c48a63');dot(bx+45+76*k,452,31,IROND,4)
    a=cue(2,.9);o=cue(3,.9);h=cue(4,1.6);gap=17+78*o;Y=mix(250,392,a);X=bx+235
    if h<.05:n2(X,Y,1,0,gap,1.3)
    else:
        for j,sx in enumerate((-1,1)):
            px=X+sx*gap*1.3;up=clamp(h*2-1)*130;nh3(px,392-up,1,0,1.3,min(3,int(h*6)))
    for k in range(3):
        u=(0 if h<.05 else clamp(h*1.8-.1*k));h2(mix(bx+560-70*k,X+60,u),mix(190+50*(k%2),392,u),(1-u)*cue(4,.4),g.T+k,1.3)
    txt(bx+310,635,'松开，再接上氢',50,ice,b=1,a=cue(3))


def s06():
    a=cue(1,.6);v=cue(5,1.);u=3.6
    for k,(t,E,q,y) in enumerate((('没有',184.1,coral,230),('金子',104.6,gold,360))):
        b=1 if k==0 else cue(4,1.);txt(270,y,t,54,q,1,b=1,a=.3+.7*b if k else 1);box(300,y-42,max(1,u*E*(b if k else max(.05,cue(1,1.)))),84,q,8);txt(300+u*E*(b if k else 1)-22,y,str(E),52,'1b2f3a',1,b=1,a=b if k else cue(1))
    dashed_box(300+u*104.6+6,318,u*79.5-6,84,ALLOY,4,v,6);txt(1180,360,'矮四成多',52,mint,b=1,a=v)
    w=during(6,6) if cue(6,.1)>.02 else 0;e=8.26*ease(clamp(w*1.3));n=10**e;t=f'{1.8*10**8:,.0f}' if e>8.25 else f'{n:,.0f}'
    txt(800,570,'× '+(t if cue(6)>.05 else '?'),130,mint,b=1);txt(800,680,'碘化氢分解，503 K，快多少倍',42,g.sub,a=1)


def s07():
    box(140,500,900,150,IRON,10);box(140,500,900,150,IROND,10,6)
    for k in range(6):
        X=230+144*k;ph=(g.T*.2+k*.37)%1;path([(X-38,478),(X-30,508),(X+30,508),(X+38,478)],gold,9)
        if ph<.3:u=ph/.3;n2(X+60*(1-u),200+255*ease(u),min(1,3*u),1.57*(1-u)+0,15)
        elif ph<.55:u=(ph-.3)/.25;nh3(X,455,1,0,1,int(1+2.9*u)) if u>.1 else n2(X,455,1)
        elif ph<.9:u=(ph-.55)/.35;nh3(X+40*u,455-280*ease(u),1-max(0,u-.7)/.3,u*3)
    tag(1290,250,'抓住',ice,320,cue(2),58);tag(1290,380,'松手',mint,320,cue(4),58);tag(1290,560,'铁，一点没少',gold,440,cue(7),56)


def s08():
    v=ease(during(5,6)) if cue(5,.1)>.02 else 0;R=Random(12)
    top=[(150+10*i,300+v*(26*sin(i*.9+1)+22*sin(i*2.3))*(.6+.6*((i*37)%11)/11)) for i in range(91)];bot=[(150+10*i,450+v*(24*sin(i*1.1)+20*sin(i*2.7+2))*(.6+.6*((i*29)%13)/13)) for i in range(91)]
    poly(top+bot[::-1],'aab6bd');path(top,'eef3f5',7);path(bot,'64737c',7)
    if v<.5:line(190,335,1010,335,'ffffff',8,.55*(1-2*v))
    for k in range(5):
        u=(g.T*.3+k*.2)%1;nh3(160+880*u,200+20*sin(6*u+k),min(1,5*u,5*(1-u))*cue(3),g.T)
    txt(600,540,'铂网上的一根丝',48,ice,b=1,a=cue(3))
    tag(1310,290,'一点没少',gold,380,cue(1),58);tag(1310,430,'表面糙了',coral,380,cue(6),58);txt(1310,560,'几个星期' ,46,g.sub,a=cue(5));txt(600,640,'氨变成硝酸的头一步',42,g.sub,a=cue(3))


def s09():
    x,y,w,s=150,500,860,1.1;f=lambda u:hump(u,167.4);hill(lambda u:hump(u,334.7),x,y,w,coral,.3,7,1,s*.95);hill(f,x,y,w,mint,1,11,1,s);line(x-60,y,x,y,mint,11);line(x+w,y+92*s,x+w+60,y+92*s,mint,11)
    for k in range(4):
        u=(g.T*.3+k/4)%1;a=min(1,6*u,6*(1-u))
        if cue(3)>.02:n2(x+w*u,y-s*f(u)-42,a*cue(3),g.T,17,.8)
        u=(g.T*.3+k/4+.12)%1;a=min(1,6*u,6*(1-u));U=1-u
        if cue(4)>.02:nh3(x+w*U,y-s*f(U)+56,a*cue(4),g.T,.8)
    for i,X,Y,t,q,d in((3,1300,250,'去，快了',ice,1),(4,1300,430,'回，也快了',gold,-1)):
        a=cue(i);tag(X,Y,t,q,420,a,58);arr(X-90*d,Y+75,X+90*d,Y+75,q,11,a)


def s10():
    x,y,w,s=190,500,800,.88;v=ease(during(3,3)) if cue(3,.1)>.02 else 0;top=mix(334.7,167.4,v);f=lambda u:hump(u,top);hill(lambda u:hump(u,334.7),x,y,w,coral,.35,7,1,s);hill(f,x,y,w,mint,1,11,1,s);line(x-60,y,x,y,mint,11);line(x+w,y+92*s,x+w+60,y+92*s,mint,11)
    T=y-s*top;dash(x-40,T,x+w+70,T,ALLOY,4);dash(x-40,y-s*334.7,x+w+70,y-s*334.7,coral,4,.8*clamp(4*v))
    arr(x-20,y-8,x-20,T+4,ice,13);arr(x+w+30,y+92*s-8,x+w+30,T+4,gold,13)
    b=cue(4)
    for X in(x-20,x+w+30):
        if b>.02:line(X,y-s*334.7+4,X,T-6,coral,18,b)
    tag(1300,300,'两边少爬的',ice,420,b,54);tag(1300,400,'一样高',coral,420,b,66);tag(1300,590,'倍数也一样',mint,420,cue(1),56)


def s11():
    x,y,w,s=190,480,800,.85;top=mix(334.7,150,.5-.5*cos(1.3*g.T)) if cue(2)>.02 else 334.7
    hill(lambda u:hump(u,top),x,y,w,mint,1,11,1,s);b=cue(1);line(x-80,y,x+60,y,ice,13);line(x+w-60,y+92*s,x+w+80,y+92*s,gold,13)
    dash(x-80,y,1120,y,ice,4,b) if b>.02 else None;txt(x-10,y+52,'氮和氢',46,ice,b=1);txt(x+w+10,y+92*s+52,'氨',46,gold,b=1)
    d=cue(5)
    if d>.02:arr(1090,y+4,1090,y+92*s*d,coral,12,d)
    tag(1330,y+40,'两个谷底差多少',coral,440,d,48);tag(1330,230,'山头，削得动',mint,400,cue(2),50);tag(1330,650,'谷底，动不了',gold,420,cue(6),56)


def axes(x,y,w,h,a,b,low=46):
    line(x,y,x+w,y,ALLOY,6);line(x,y,x,y-h,ALLOY,6);txt(x+w/2,y+low,a,44,ice,b=1);txt(x+14,y-h-26,b,44,ice,-1,b=1)


def s12():
    axes(190,620,780,420,'时间','氨占多少');F=lambda t,k:(lambda xi:2*xi/(20-2*xi))(reach(t,k));v=ease(during(3,5)) if cue(3,.1)>.02 else 0;Y=620-.25*1400
    dash(190,Y,990,Y,ALLOY,4);txt(1010,Y,'四分之一',46,ALLOY,-1,b=1)
    for k,q,t in((1.8,gold,'两份铁'),(.9,ice,'一份铁')):
        n=int(60*v)+1
        if v>.01:path([(192+760*i/60,620-1400*F(4.6*i/60,k)) for i in range(n+1) if i<=60],q,11);dot(192+760*min(60,n)/60,620-1400*F(4.6*min(60,n)/60,k),15,q)
    txt(620,235,'两份铁',48,gold,0,b=1,a=cue(3));txt(500,460,'一份铁',48,ice,0,b=1,a=cue(4));tag(1290,470,'一样多',gold,400,cue(2),84)


def s13():
    p=cue(2,1.)*(1-cue(5,1.));cyc=0
    if cue(8,.1)>.02:cyc=.5-.5*cos(2.6*(g.T))
    down=max(ease(cue(3,1.2))*(1-ease(cue(6,1.2))),0);d=max(down,cyc*cue(8,.5))
    x,y,w,h=250,210,520,440;top=y+10+120*d;box(x,top,w,y+h-top,'123a4d',0,a=.8);path([(x,y-16),(x,y+h),(x+w,y+h),(x+w,y-16)],GLASS,7);box(x+4,top-22,w-8,24,'c9d3d8',5);line(x+w/2,top-22,x+w/2,top-90,'c9d3d8',14) if top>215 else line(x+w/2,top-22,x+w/2,125,'c9d3d8',14)
    R=Random(2)
    for k in range(16):
        X=x+50+(w-160)*R.random();u=R.random();Y=top+40+(y+h-top-130)*u;dx,dy=wob(k,8)
        if k<4:
            nh3(X+dx,Y+dy,d,g.T*.4+k);h2(X+dx,Y+dy,1-d,g.T+k);n2(X+dx+44,Y+dy,(1-d)*(k<2),g.T*.5+k)
        elif k<7:n2(X+dx,Y+dy,1,g.T*.5+k)
        else:h2(X+dx,Y+dy,1,g.T+k)
    P=max(p,d if cue(8)>.02 else 0);IX=mix(960,430,ease(P));IY=mix(600,610,P);box(IX,IY-32,160,66,IRON,10);box(IX,IY-32,160,66,IROND,10,5);txt(IX+80,IY+2,'铁',44,'ffffff',b=1)
    arr(850,330,850,430,mint,13,down) if down>.05 and cue(8)<.02 else None
    c=cue(6)*(1-cue(8))
    if c>.02:arr(850,430,850,330,coral,13,c)
    tag(1260,290,'白白动个不停',coral,460,cue(8),58);a=cue(9,.5)
    if a>.02:line(1180,390,1180+160*a,390+160*a,coral,20);line(1340,390,1340-160*a,390+160*a,coral,20)


def meoh(x,y,a=1,t=0.,s=1.):
    """Methanol CH3OH: one carbon, one oxygen, four small H."""
    if a<.02:return
    with layer(x,y,s,t,opacity=a):
        for u,v in((-34,0),(-16,-26),(-16,26),(40,-12)):dot(u,v,11,HH);dot(u,v,11,'7d8a92',2)
        dot(-14,0,21,'59656d');dot(-14,0,21,'20282d',3);dot(18,0,20,'ff6f5e');dot(18,0,20,'8c351d',3)


def co(x,y,a=1,t=0.,s=1.):
    if a<.02:return
    with layer(x,y,s,t,opacity=a):dot(-16,0,20,'59656d');dot(-16,0,20,'20282d',3);dot(16,0,19,'ff6f5e');dot(16,0,19,'8c351d',3)


def s14():
    Q=('8fa3ad','c98a4b','a98ad6');v=during(5,6) if cue(5,.1)>.02 else 0;rate=(.25,1.6,.6);m=cue(6,1.)
    txt(450,160,'平常压力，拆甲醇',46,ice,b=1,a=cue(4))
    for k in range(3):
        x=130+225*k;a=.25+.75*cue(4);box(x,210,190,380,'123a4d',10,a=.8*a);box(x,210,190,380,GLASS,10,5,a);done=clamp(rate[k]*v*1.2)
        for j in range(5):
            dx,dy=wob(k*5+j,7);X=x+60+70*(j%2)+dx;Y=262+52*j+dy;q=clamp(done*5-j);meoh(X,Y,a*(1-q),g.T*.5+j,.85);co(X-14,Y,a*q,g.T*.6+j,.8);h2(X+26,Y+18,a*q,g.T+j,.9);h2(X+18,Y-22,a*q,g.T+2*j,.9)
        if not(k==1 and m>.02):box(x+45,540,100,40,Q[k],8,a=a)
    box(135+225,205,180,390,gold,12,7,cue(6))
    X,Y=mix(400,1160,ease(m)),mix(540,590,m)
    b=.25+.75*cue(7);box(960,210,500,440,'1b2f3a',36);box(960,210,500,440,'c9d3d8',36,16);txt(1210,160,'高压，造甲醇',46,gold,b=1,a=max(cue(2),.3))
    w=during(7,7) if cue(7,.1)>.02 else 0;R=Random(8);S=spots(3,10,1020,270,380,250,80)
    for k in range(5):
        dx,dy=wob(k,8);q=clamp(w*6-k);X1,Y1=S[k];X2,Y2=S[k+5];X1+=dx;Y1+=dy;meoh(X1,Y1,q,g.T*.5+k);co(X1,Y1,1-q,g.T*.6+k);h2(X2+dx,Y2-dy,1-q,g.T+k);h2(X2+dx+20,Y2-dy+26,1-q,g.T*1.2+k)
    if m>.02:box(X,Y,100,40,Q[1],8)


def s15():
    a=cue(3)
    def etoh(x,y,o=1,s=1.):
        with layer(x,y,s,opacity=o):
            line(-44,8,0,-8,'aab4ba',8);line(0,-8,42,8,'aab4ba',8);dot(-44,8,22,'59656d');dot(0,-8,22,'59656d');dot(44,8,21,'ff6f5e');dot(-44,8,22,'aab4ba',3);dot(0,-8,22,'aab4ba',3);dot(70,-6,12,HH)
    for y,q,t,i in((270,'d98243','铜',4),(540,'dfe5e8','氧化铝',6)):
        c=.25+.75*cue(i);path([(330,405),(480,405),(600,y),(780,y)],ALLOY,8,.5*c+.2);box(680,y+45,330,48,q,8,a=c);txt(845,y+70,t,42,'1b2f3a',b=1,a=c);line(780,y,1080,y,ALLOY,8,.5*c+.2)
    etoh(210,405,max(.3,a),1.25);txt(210,500,'酒精',50,ice,b=1,a=max(.3,a))
    for y,i in((270,4),(540,6)):
        u=cue(i,1.2)
        if .02<u<.99:
            X=mix(330,1090,u);etoh(X,405 if X<480 else mix(405,y,(X-480)/120) if X<600 else y,1,.8)
    b=cue(5,.5);c=cue(7,.5)
    if b>.02:
        with layer(1180,265,1.25,opacity=b):line(-44,8,0,-8,'aab4ba',8);line(0,-15,42,1,'aab4ba',6);line(0,-3,42,13,'aab4ba',6);dot(-44,8,22,'59656d');dot(0,-8,22,'59656d');dot(44,8,21,'ff6f5e');dot(-44,8,22,'aab4ba',3);dot(0,-8,22,'aab4ba',3)
        h2(1180,345,b,g.T*.6,1.2)
    txt(1400,270,'乙醛',58,coral,b=1,a=b)
    if c>.02:
        with layer(1180,535,1.25,opacity=c):line(-26,-6,26,-6,'aab4ba',6);line(-26,6,26,6,'aab4ba',6);dot(-26,0,22,'59656d');dot(26,0,22,'59656d');dot(-26,0,22,'aab4ba',3);dot(26,0,22,'aab4ba',3)
        water(1180,612,c)
    txt(1400,540,'乙烯',58,mint,b=1,a=c)


def water(x,y,a=1,s=1.):
    if a<.02:return
    with layer(x,y,s,opacity=a):dot(-17,12,11,HH);dot(17,12,11,HH);dot(0,0,19,'ff6f5e');dot(0,0,19,'8c351d',3)


def enz(x,y,s=1.,a=1,q='7c6cc9'):
    """An enzyme: a rounded blob with a notch on top."""
    with layer(x,y,s,opacity=a):
        P=[(118*(1+.05*sin(3*t))*cos(t),96*(1+.06*cos(2*t))*sin(t)) for t in [-pi/2+.42+(2*pi-.84)*i/40 for i in range(41)]]
        P=P+[(-30,-52),(30,-52)];poly(P,q);path(P+[P[0]],'cfc6ff',6)


def s16():
    enz(470,500,1.55,cue(1,.4,.3));v=cue(3);rate=1.
    if v>.02:
        for k in range(5):
            u=(g.T*.42+k/5)%1
            if u<.5:
                w=u/.5;X=mix(130,470,ease(w));Y=mix(210+40*(k%3),405,ease(w))
                with layer(X,Y,1.15,.6*(1-w),opacity=v*min(1,5*w)):dot(-18,0,20,'ff6f5e');dot(18,0,20,'ff6f5e');dot(-18,0,20,'8c351d',3);dot(18,0,20,'8c351d',3);dot(-34,-16,11,HH);dot(34,16,11,HH)
            else:
                w=(u-.5)/.5;a=v*min(1,4*(1-w));water(mix(490,880,ease(w)),mix(405,300,w),a,1.2)
                if k%2:
                    with layer(mix(480,760,ease(w)),mix(395,170,w),1.1,w*2,opacity=a):dot(-16,0,20,'ff6f5e');dot(16,0,20,'ff6f5e');dot(-16,0,20,'8c351d',3);dot(16,0,20,'8c351d',3)
    txt(470,545,'酶',80,'ffffff',b=1,a=cue(2));n=during(4,5) if cue(4,.1)>.02 else 0
    txt(1220,370,f'{100000*clamp(n*1.15):,.0f}',120,mint,b=1,a=cue(4));txt(1220,480,'个，每秒',56,ice,b=1,a=cue(4));txt(1220,600,'过氧化氢分解酶，课本第 317 页',34,g.sub,a=cue(4))


def sub(x,y,q=gold,a=1,s=1.):
    if a<.02:return
    with layer(x,y,s,opacity=a):poly([(-28,-34),(28,-34),(28,22),(0,38),(-28,22)],q);path([(-28,-34),(28,-34),(28,22),(0,38),(-28,22),(-28,-34)],'5a4210' if q==gold else '7a2b20',4)


def s17():
    axes(850,600,600,400,'原料多少','有多快');v=clamp(during(1,5)*1.1);S=.2+6.2*v;f=lambda s:s/(1+s)
    n=max(2,int(60*S/6.5));path([(852+88*6.5*i/60,600-370*f(6.5*i/60)) for i in range(n+1)],mint,11);dot(852+88*6.5*n/60,600-370*f(6.5*n/60),16,'ffffff');dash(850,230,1450,230,coral,4,cue(4));txt(1300,195,'最快就这样',44,coral,b=1,a=cue(4))
    busy=4*f(S)*1.17
    for k in range(4):
        x=170+165*k;enz(x,560,.62);o=clamp(busy-k);b=3*sin(4*g.T+k);sub(x,mix(440,508,o)+b*(o>.9),gold,o,.68)
    R=Random(21);m=int(2+14*v);P=spots(5,16,120,170,600,210,62)
    for k in range(m):dx,dy=wob(k,8);sub(P[k][0]+dx,P[k][1]+dy,gold,1,.68)
    txt(420,690,'都忙着',52,coral,b=1,a=cue(4));txt(1150,700,'图 12.23',32,g.sub)


def s18():
    b=ease(cue(4,1.));red='e0705f'
    for k in range(3):
        x=230+310*k;blk=k<2;enz(x,530,1.05)
        if blk:sub(x,mix(230,440,b),red,max(cue(3),.25),1.1);
        ph=(g.T*.5+k*.3)%1
        if not blk or b<.02:
            if ph<.5:sub(x,mix(200,440,ease(ph/.5)),gold,min(1,6*ph)*(1 if not blk else 1-cue(3)),1.1)
            else:
                w=(ph-.5)/.5
                for d in(-1,1):dot(x+d*(20+90*w),440-170*w,20,mint,a=(1-w)*(1 if not blk else 1-cue(3)))
        elif cue(5)>.02:sub(x+95+10*sin(2*g.T+k),300+14*sin(3*g.T+k),gold,cue(5),1.1)
    sub(1160,230,gold,cue(3),1.1);txt(1220,230,'原料',48,gold,-1,b=1,a=cue(3));sub(1160,350,red,cue(3),1.1);txt(1220,350,'药，不变',48,red,-1,b=1,a=cue(3));tag(1300,560,'慢下来',coral,360,cue(6),66)


def s19():
    t=during(1,4)*5.5 if cue(1,.05)>.02 else 0;tank(140,160,420,470,reach(t,.9)if t<5.4 else 2,7);tank(660,160,420,470,min(2,reach(t,1.8)*1.01),14)
    txt(350,690,'后到',50,ice,b=1,a=cue(3));txt(870,690,'先到',50,gold,b=1,a=cue(2));tag(1310,230,'一样多',gold,360,cue(4),72)
    for k,(z,i) in enumerate((('改温度',7),('改压力',8),('抽走氨',9))):tag(1310,400+105*k,z,mint,330,cue(i),54)


FILM='bfe9ff'


def s20():
    o=1-cue(6,.5)
    with layer(opacity=o):
        box(200,330,700,330,IRON,8);R=Random(6)
        for r in range(4):
            for c in range(10):
                e=r==0;q='c48a63' if not e else (gold if cue(2)>.3 else 'c48a63');dot(240+69*c,368+76*r,32,q);dot(240+69*c,368+76*r,32,IROND,4)
        for k in range(3):
            u=(g.T*.28+k/3)%1;X=300+220*k
            if u<.5:n2(X+40*(1-2*u),170+120*min(1,2.4*u),min(1,6*u),1.57*(1-min(1,2.4*u)))
            else:nh3(X+60*(2*u-1),290-130*(2*u-1),min(1,4*(1-u)),g.T*.4)
        tag(1220,370,'待在面上',gold,380,cue(3),58);tag(1220,530,'待在里头','e0b08c',380,cue(4),58)
    b=cue(6,.5)
    if b>.02:
        X=mix(1000,620,ease(cue(7,1.4)))+10*sin(3*g.T)*(1-cue(7));x,y,w,h=300,230,820,330
        with layer(opacity=b):
            box(x+5,y+5,X-x-5,h-10,FILM,0,a=.2)
            for k,q in enumerate(('ff9fc4','ffe08a','9fe8c8','a9b8ff')):path([(x+(X-x)*i/20,y+h*(.18+.2*k)+h*.06*sin(3*i/20*pi+.8*g.T+k)) for i in range(21)],q,9,.38)
            path([(x+w,y),(x,y),(x,y+h),(x+w,y+h)],'c9d3d8',11);line(X,y-26,X,y+h+26,'e8eef0',14)
        if cue(7)>.02 and cue(7)<.97:arr(X+150,y+h/2,X+40,y+h/2,mint,13,1)
        qmark(1330,390,190,cue(8,.4))


def poster():
    g.T=1.
    x,y,w,s=170,600,900,1.05;hill(lambda u:hump(u,334.7),x,y,w,coral,.7,10,1,s);hill(lambda u:hump(u,167.4),x,y,w,mint,1,14,1,s);n2(x+w/2-60,y-167.4*s-60,1,.3,17,1.6);nh3(x+w-20,y+92*s-60,1,.3,1.6)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
