"""第 121 集（§12.3 单分子反应理论）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


NIT, NITD, MET, METD, GAS, GASD = '4d8dff', '1c3f8f', 'aeb9c0', '4a565e', '7d93a0', '35474f'
BLUE, TEAL = '4d8dff', '3fd6c0'


def mol(x,y,s=1.,t=0.,hot=0.,br=0.,a=1,j=0.):
    """Azomethane: two end pieces and a pair of nitrogens; br = 1 once the pair has gone and the ends have joined."""
    if a<.02:return
    k=j*sin(23*g.T+x);e=54-33*br;n=-96*br
    with layer(x,y,s,t,opacity=a):
        if hot>.02:line(-50,0,50,0,gold,76,.34*hot*(1-br));dot(0,0,1,gold)
        if br<.5:line(-e-k,0,-18,n,'dfe7ea',9,1-2*br);line(18,n,e+k,0,'dfe7ea',9,1-2*br)
        if br>.7:line(-e,0,e,0,'dfe7ea',9,(br-.7)/.3)
        for s_ in(-1,1):line(-18,n+6*s_,18,n+6*s_,'dfe7ea',5)
        for s_ in(-1,1):
            X=s_*(e+k)
            for v in(-1,0,1):dot(X+s_*17*cos(.9*v),17*sin(.9*v),8,'f3f6f8')
            dot(X,0,19,MET);dot(X,0,19,METD,4);dot(s_*18,n,19,NIT);dot(s_*18,n,19,NITD,4)


def gasball(x,y,r=24,a=1):
    if a>.02:dot(x,y,r,GAS,a=a);dot(x,y,r,GASD,4,a=a)


def hopto(p,A,B,h):return mix(A[0],B[0],p),mix(A[1],B[1],p)-h*sin(pi*p)


def stage(a=1):
    """Floor on the left, a step in the middle, a drop on the right."""
    poly([(110,620),(430,620),(430,430),(720,430),(720,660),(1060,660),(1060,690),(110,690)],'1d3a48',a=a);path([(110,620),(430,620),(430,430),(720,430),(720,660),(1060,660)],ALLOY,7,a)


def trip(p,A,Q,B,up,s=.5,push=True):
    """One molecule's round: pushed onto the step, a wait, then over the edge (up) or knocked back."""
    p=clamp(p)
    if p<.3:
        v=p/.3;x,y=hopto(ease(v),A,Q,70) if v>0 else A;mol(x,y,s,0,v)
        if push and v>0:gasball(A[0]-60-90*v,A[1]+10-30*v,17,1-v)
    elif p<.6:mol(Q[0]+2*sin(20*g.T+A[1]),Q[1],s,0,1)
    elif up:v=(p-.6)/.4;x,y=hopto(v,Q,B,60);mol(x,y,s,0,1-v,clamp(1.6*v))
    else:
        v=(p-.6)/.4;x,y=hopto(ease(v),Q,A,50);mol(x,y,s,0,1-v);gasball(Q[0]+30+110*v,Q[1]-20-110*v,17,1-v)


def tank(x,y,w,h,pts,done,s=.5,a=1,q=GLASS):
    """A tin of gas; done(k) says how far molecule k has fallen apart."""
    if a<.02:return
    box(x,y,w,h,'123a4d',16,a=.8*a);box(x,y,w,h,q,16,7,a=a)
    for k,(X,Y) in enumerate(pts):dx,dy=wob(k,7);mol(X+dx,Y+dy,s,.5*sin(k*2.1+.6*g.T),0,done(k),a)


def person(x,y,q,s=1.,a=1,lean=0.):
    if a<.02:return
    with layer(x,y,s,lean,opacity=a):
        for d in(-12,12):line(0,-62,d,0,'31556a',15)
        line(0,-66,0,-128,q,34);dot(0,-170,24,'f0c6a4');path([(24*cos(t),-174+24*sin(t)) for t in [pi+pi*i/10 for i in range(11)]],'3a2a24',9)


def bike(x,y,q,d=1,roll=0.,s=1.,a=1):
    """A bicycle with its rider; d = 1 rides right, -1 left; roll is distance covered."""
    if a<.02:return
    m=lambda u:d*u
    with layer(x,y,s,opacity=a):
        for w in(-52,52):
            dot(m(w),0,36,'d8e2e6',7)
            for k in range(3):t=pi*k/3+d*roll/36;line(m(w)-32*cos(t),-32*sin(t),m(w)+32*cos(t),32*sin(t),'8fa0aa',2.5)
        path([(m(-52),0),(m(-16),-52),(m(34),-52),(m(52),0)],q,8);path([(m(-52),0),(m(2),0),(m(-16),-52)],q,8);line(m(2),0,m(34),-52,q,8);line(m(34),-52,m(30),-74,q,7);line(m(24),-76,m(44),-74,q,7)
        line(m(-16),-52,m(-20),-64,q,7);path([(m(-20),-70),(m(10),-38),(m(4),-4)],'31556a',13);path([(m(-20),-72),(m(-2),-122)],'f2f6f8',22);path([(m(-2),-112),(m(30),-80)],'f2f6f8',10);dot(m(8),-150,21,'f0c6a4');path([(m(8)+22*cos(t),-154+22*sin(t)) for t in [pi+pi*i/12 for i in range(13)]],q,9)


def burst(x,y,r,a,q=gold):
    if a<.02:return
    poly([(x+(r if k%2 else .5*r)*cos(pi*k/9),y+(r if k%2 else .5*r)*sin(pi*k/9)) for k in range(18)],q,a=a)


def road(x,y,w,a=1):line(x,y,x+w,y,ALLOY,6,a)



def tins(v,a2,lab):
    A=spots(21,16,190,210,330,370,78);B=spots(4,5,690,220,310,350,120);n=11*v
    tank(130,150,450,480,A,lambda k:clamp(1.5*(n-k)),.5);tank(630,150,450,480,B,lambda k:clamp(1.5*(n-9.3)) if k==2 else 0,.5,max(.25,a2))
    return int(min(11,n+.3)),int(n>10)


def s01():
    v=during(2,6);p,q=tins(v,cue(5),0);txt(355,685,'装满',50,gold,b=1,a=cue(3));txt(855,685,'抽稀',50,ice,b=1,a=max(.25,cue(5)))
    tag(1290,250,'散得快',gold,340,cue(4),60);tag(1290,390,'散得慢',ice,340,cue(6),60);qmark(1290,570,170,cue(8,.4))


def s02():
    c=cue(2,1.);P=spots(33,34,190,215,500,360,64);box(130,150,620,490,'123a4d',16,a=.8);box(130,150,620,490,GLASS,16,7)
    for k,(X,Y) in enumerate(P):
        v=1 if k<17 else clamp(c*19-(k-17));dx,dy=wob(k,6)
        if v>.02:mol(mix(800,X,ease(v))+dx,mix(395,Y,ease(v))+dy,.42,.5*sin(k*2.1+.5*g.T),0,0,min(1,4*v))
    box(742,365,70,60,ALLOY,6);arr(940,395,830,395,gold,14,cue(2,.3)*(1-.6*cue(3)));txt(440,690,'添一倍',50,gold,b=1,a=cue(2))
    for k,t in enumerate(('快一倍','快一半','几乎不变')):tag(1250,220+150*k,t,ice,360,.2+.8*cue(4+k,.4),60)
    qmark(1250,660,110,cue(7,.4))


def s03():
    def right():
        v=(g.T*.4)%1;h=clamp(6*(v-.45))*(1-clamp(6*(v-.9)));X=mix(860,1068,v/.45) if v<.45 else mix(1068,900,(v-.45)/.55)
        gasball(X,420-(60*(v-.45) if v>.45 else 0),30,min(1,8*v,8*(1-v)));mol(1220+14*h,420,1.35,0,h,0,1,3*h);txt(1220,590,'推一把',56,'8a4a28',b=1,a=cue(4,.5,.2))
    signpost('§12.3','单分子反应理论','第六版下册　第 267–270 页','',right)


def s04():
    X,Y=560,430;b=cue(5,1.)*.55+cue(6,.8)*.45;h=cue(4);mol(X,Y,2.3,0,h*(1-b),b,1,4*h*(1-b))
    n=Y-96*2.3*b;txt(X-41,n,'氮',38,'ffffff',b=1,a=cue(2));txt(X+41,n,'氮',38,'ffffff',b=1,a=cue(2))
    txt(X-124,Y+125,'一小块',44,ice,b=1,a=cue(3)*(1-cue(5)));txt(X+124,Y+125,'一小块',44,ice,b=1,a=cue(3)*(1-cue(5)));txt(X,Y+110,'接到一起',48,mint,b=1,a=cue(6))
    for k in range(7):H=(30+16*sin(9*g.T+2*k))*h;poly([(X-180+60*k-18,690),(X-180+60*k,690-H),(X-180+60*k+18,690)],'ff9d4d') if h>.05 else None
    txt(1270,290,'偶氮甲烷',64,gold,b=1,a=cue(1));tag(1270,450,'330 °C',coral,360,cue(4),70)


def meter(x,v,a=1,q=gold):
    box(x,180,90,440,'0c2733',10,a=a);box(x+6,614-428*v,78,428*v,q,6,a=a);box(x,180,90,440,'c9d3d8',10,6,a=a);dash(x-40,290,x+130,290,coral,7,a)


def s05():
    w=.34+.07*sin(3.1*g.T)+.05*sin(5.3*g.T);mol(470,410,2.3,0,0,0,1,5);txt(470,560,'还是老样子',48,ice,b=1,a=cue(5));c=cue(2)
    if c>.02:
        for s_ in(-1,1):dashed_box(470+s_*83-34,370,68,80,coral,5,c*(1-.5*cue(4)),8)
    meter(870,w,max(.25,cue(3)));txt(915,665,'劲',48,gold,b=1,a=cue(3));txt(1030,290,'够断键了',48,coral,-1,b=1,a=cue(3));txt(1030,614-428*.34,'平时就这么点',44,ice,-1,b=1,a=cue(4))


def s06():
    line(110,640,760,640,ALLOY,7);path([(760,640),(760,520),(1060,520)],ALLOY,7);poly([(760,640),(760,520),(1060,520),(1060,690),(110,690),(110,640)],'1d3a48')
    c=max(.3,cue(3));p=ease(cue(5,.9));sq=cue(4)
    for k in range(7):
        q=('6fa8c9','c98a8a','8fb58a','b79ad0','c9b27a','7fb8b0','a0a8c8')[k];x=mix(150+92*k,210+76*k,sq)+(5+8*sq)*sin(4*g.T+1.7*k);person(x,640,q,.95,c,.05*sin(4*g.T+k)*sq)
    x,y=hopto(p,(730,640),(900,520),70);person(x,y,gold,.95,c)
    arr(560,390,710,390,coral,16,cue(5,.3)*(1-.5*p));qmark(600,230,120,cue(1)*(1-cue(2)));txt(900,590,'台阶',46,ice,b=1,a=cue(6))
    tag(1290,300,'靠别人撞',gold,380,cue(2),60);tag(1290,460,'挤上去了',mint,380,cue(6),60)


def s07():
    stage();c=ease(cue(1,.7));u=cue(3,1.2);d=cue(5,1.1);x,y=hopto(c,(300,585),(640,395),60);L=(200,585)
    if u<.02:mol(x,y,.75,0,c,0,1,3)
    else:X,Y=hopto(u,(640,395),(890,618),70);mol(X,Y,.75,0,1-u,clamp(1.5*u))
    x2,y2=hopto(c,L,(510,395),70)
    if d<.02:mol(x2,y2,.75,0,c,0,1,3)
    else:X,Y=hopto(ease(d),(510,395),L,60);mol(X,Y,.75,0,1-d);gasball(mix(590,760,d),mix(370,180,d),26,1-d)
    if cue(2)>.02:arr(760,360,880,470,mint,11,cue(2)*.9);arr(420,360,320,470,coral,11,cue(2)*.9)
    txt(890,310,'跳下去，散了',48,mint,b=1,a=cue(4));txt(300,310,'又挤回去',48,coral,b=1,a=cue(5));tag(1310,400,'两条路',gold,300,cue(2),62)


FLOOR=[(150+66*(k%4)+(18 if k//4%2 else 0),590-88*(k//4)) for k in range(11)]
DROP=[(790+78*(k%4),640-66*(k//4)) for k in range(11)]


def crowd(n,a=1):
    for k,(X,Y) in enumerate(spots(8,44,130,180,900,430,58)):
        if k<n and not(430<X<720 and Y>430) and not(X<440 and Y>600):dx,dy=wob(k,9);gasball(X+dx,Y+dy,14,a*.5)


def race(v,ups,order=3.):
    """Eleven molecules take their turns; ups says who goes over the edge."""
    won=lost=0
    for k in range(11):
        p=clamp((v*(10+order)-k)/order);trip(p,FLOOR[k],(480+46*(k%5),405-4*(k%2)),DROP[won if k in ups else 10],k in ups,.42)
        if k in ups:won+=p>.85
        else:lost+=p>.85
    return won,lost


def tally(won,lost,a=1):
    for k in range(11):box(1150+30*k,500,24,60,gold if k<won else coral if k>=11-lost else '24404d',4,a=a)
    txt(1230,360,str(won),130,gold,b=1,a=a);txt(1400,360,str(lost),130,coral,b=1,a=a);txt(1230,250,'散了',46,gold,b=1,a=a);txt(1400,250,'挤回去',46,coral,b=1,a=a)


def s08():
    stage();crowd(3);w,l=race(during(2,6) if cue(2,.1)>.02 else 0,{0,1,2,3,4,5,7,8,9,10});tally(w,l,max(.25,cue(3)));txt(1310,640,'11 个里',46,ice,b=1,a=cue(5))


def s09():
    for j,(y,n) in enumerate(((20,1),(330,2))):
        a=1 if j==0 else max(.25,cue(3))
        with layer(60,y+50,.52,opacity=a):
            stage()
            for k in range(3-n//2):mol(170+100*k,585 if k<3 else 500,.6)
            for k in range(n):
                p=(g.T*.3+k/n)%1;trip(p,(390,585),(560+70*k,395),(880,620),True,.7)
        for k in range(n*3):gasball(700+52*k,y+200,20,a)
        txt(700+26*(3*n-1),y+265,'推的人',42,ice,b=1,a=a)
    B=620
    line(1120,B,1500,B,ALLOY,6)
    for X,h,i in((1170,9.1,2),(1340,16.7,5)):c=cue(i,.8);H=22*h*c;box(X,B-H,110,H+.1,gold,5);txt(X+55,B-H-38,f'{h*c:.0f}',60,gold,b=1,a=c)
    txt(1225,B+44,'原来',42,ice,b=1);txt(1395,B+44,'添一倍',42,ice,b=1,a=max(.2,cue(3)));txt(1310,150,'散得多快',48,ice,b=1)


def s10():
    stage();crowd(44);w,l=race(during(2,6),{6},3.);tally(w,l,max(.25,cue(2)));txt(1310,640,'11 个里',46,ice,b=1,a=cue(4))


def s11():
    stage();c=cue(1,1.);crowd(int(18+26*c))
    for k in range(7):mol(160+70*(k%4),592-58*(k//4),.45)
    for k in range(5):mol(470+52*k,392+3*sin(9*g.T+k),.4,pi/2,1)
    for d,x,i,q in((-1,390,2,gold),(1,300,3,coral)):
        w=12+12*cue(i);arr(x,400 if d<0 else 290,x,270 if d<0 else 420,q,w)
    txt(390,225,'上',46,gold,b=1);txt(300,225,'下',46,coral,b=1)
    u=(g.T*.35)%1;X,Y=hopto(u,(700,392),(900,625),60);mol(X,Y,.5,0,1-u,clamp(1.5*u),cue(5)*min(1,6*(1-u)))
    txt(575,310,'还是 5 个',54,gold,b=1,a=cue(4));tag(1310,330,'上下都加倍',ice,400,cue(3),54);tag(1310,490,'等它自己跳',mint,400,cue(5),54)


def s12():
    B=620;line(130,B,1030,B,ALLOY,6);dash(130,B-430,1030,B-430,'b4c4cc',4);txt(140,B-462,'最快也就这么快',40,g.sub,-1)
    for X,h,i,q in((190,9.1,2,gold),(340,16.7,3,gold),(640,90.9,2,coral),(790,95.2,5,coral)):
        c=cue(i,.8);H=4.3*h*c;box(X,B-H,120,H+.1,q,5);txt(X+60,B-H-36 if h<50 else B-H+50,f'{h*c:.0f}',60,q if h<50 else '3a1410',b=1,a=c)
    txt(325,B+48,'稀的',50,gold,b=1);txt(775,B+48,'满的',50,coral,b=1)
    tag(1290,260,'快八成多',gold,380,cue(4),58);tag(1290,420,'快 5%',coral,380,cue(6),84);txt(1290,560,'几乎不变',60,ice,b=1,a=cue(2))


def rate(p):return (1+1.93*(1-2.718281828**(-p/6.3)))*p/(p+.05)


def plotxy(p):return 220+19*p,620-140*rate(p)


PTS=((.5,1.2),(1.,1.4),(3.,1.85),(5.5,2.2),(14.,2.7),(23.,2.9),(39.,2.9))


def s13():
    line(220,620,1020,620,ALLOY,6);line(220,620,220,170,ALLOY,6);txt(240,150,'散得多快',46,ice,-1,b=1);txt(1020,700,'气多少 / kPa',42,ice,1,b=1)
    for p in(0,10,20,30,40):line(220+19*p,620,220+19*p,632,ALLOY,4);txt(220+19*p,656,str(p),34,g.sub)
    v=during(1,4);n=int(160*v);path([plotxy(40*(i/160)**1.6+.02) for i in range(n+1)],gold,9) if n else None
    X=40*(n/160)**1.6
    for p,y in PTS:
        if p<=X+.3:dot(220+19*p,620-140*y,12,'ffffff')
    c=cue(5)
    if c>.02:box(220+19*26.7,180,19*13.3,436,mint,2,a=.16*c);txt(220+19*33.3,520,'不长了',50,mint,b=1,a=cue(6))
    txt(1290,300,'真测的',62,gold,b=1,a=cue(1));txt(1290,400,'偶氮甲烷，330 °C',40,ice,b=1,a=cue(1));txt(1290,640,'重绘自图 12.10',32,g.sub)


def s14():
    f=lambda u:(620-400*(u/(u+.16))*1.16);X=lambda u:200+820*u
    line(200,620,1030,620,ALLOY,6);line(200,620,200,150,ALLOY,6);txt(1030,668,'气越来越多',42,ice,1,b=1)
    for a,b,q,i in((0,.13,coral,1),(.13,.62,gold,5),(.62,1,mint,3)):path([(X(mix(a,b,k/40)),f(mix(a,b,k/40))) for k in range(41)],q,12,max(.3,cue(i)))
    c=cue(2);d=36+26*abs(sin(3*g.T));
    for s_ in(-1,1):gasball(420+s_*d,540,26,c)
    txt(420,470,'看碰不碰',46,coral,b=1,a=c)
    v=(g.T*.4)%1;mol(900,330,.9,0,1-v,clamp(3*v-1.5),cue(4)*min(1,6*(1-v)));txt(900,420,'看它自己',46,mint,b=1,a=cue(4))
    for t,y,q,i in(('左：二级',260,coral,2),('中：过渡',400,gold,6),('右：一级',540,mint,4)):tag(1290,y,t,q,380,cue(i),54)


def s15():
    c=max(.35,cue(3));v=clamp(during(3,6)) if cue(3,.1)>.02 else 0;h=clamp((v-.42)*12);X=mix(150,478,v/.42) if v<.42 else mix(478,210,(v-.42)/.58);Y=400-(150*(v-.42)/.58 if v>.42 else 0);gasball(X,Y,46,1);mol(650+20*h,400,1.9,0,h,0,1,4*h)
    txt(X,Y-78,'别的气',46,ice,b=1,a=c);txt(650,540,'得了劲',48,gold,b=1,a=h);burstlines(530,400,h*(1-clamp((v-.42)*4)))
    tag(1280,290,'不反应也能推',gold,440,cue(5),54);tag(1280,450,'自己没变',ice,440,cue(7),54)


def burstlines(x,y,a):
    for k in range(9):t=2*pi*k/9;line(x+24*cos(t),y+24*sin(t),x+58*cos(t),y+58*sin(t),gold,7,a)


def spark(x,y,a=1,r=24):
    if a>.02:glow(x,y,r*3,gold,.5*a);dot(x,y,r*.6,'fff3c4',a=a)


def s16():
    X,Y,s=560,420,2.3;b=cue(6,1.);mol(X,Y,s,0,.35+.25*sin(7*g.T)*(1-cue(5)),b,1,6*cue(3)*(1-cue(5)));S=(-83,0,83)
    if b<.3:
        k=g.T*2.6;R=Random(5);O=[R.randrange(3) for _ in range(90)];i=int(k);u=ease(clamp((k-i)*2));c=cue(5,.5)
        for j in range(3):
            A,B=S[O[i+7*j]],S[O[i+1+7*j]];x=mix(mix(A,B,u),-83,c);yy=mix((j-1)*26,0,c);spark(X+x,Y+yy-30*sin(pi*u)*(1-c),cue(1),20+10*c)
    txt(X,620,'到处乱窜',50,gold,b=1,a=cue(3)*(1-cue(5)));txt(X-83,Y+135,'凑到这根上',48,coral,b=1,a=cue(5)*(1-b));tag(1290,300,'不马上散',ice,400,cue(2),58);tag(1290,460,'凑齐才断',coral,400,cue(6),58)


def s17():
    for j,(y,e,i,t,q) in enumerate(((270,.62,1,'刚刚够',ice),(540,.95,3,'富余多',gold))):
        a=max(.25,cue(i));b=cue(4,.9) if j else 0;mol(330,y+(25 if j else 0),1.5,0,.8,b,a,4*(1-b))
        box(560,y-34,420,68,'0c2733',8,a=a);box(566,y-28,408*e*cue(i,.7)+.1,56,q,6,a=a);box(560,y-34,420,68,'c9d3d8',8,6,a=a);X=566+408*.58;line(X,y-54,X,y+54,coral,7,a);txt(910,y-76,t,48,q,b=1,a=a)
        v=clamp(during(1,6)) if j==0 else clamp(during(3,4));dot(1180,y,62,'12303d',a=a);poly([(1180,y)]+[(1180+56*sin(2*pi*v*k/40),y-56*cos(2*pi*v*k/40)) for k in range(41)],q,a=.75*a) if v>.02 else None;dot(1180,y,62,'c9d3d8',7,a=a)
    txt(1380,270,'还在凑',54,ice,b=1,a=cue(2));txt(1380,540,'断了',62,gold,b=1,a=cue(4));txt(X,405,'够断键',42,coral,b=1,a=cue(1))


def s18():
    u=(g.T*.45)%1;h=clamp(8*(u-.5))
    if cue(2,.2)>.02:
        x=mix(150,500,min(1,2*u))
        if u<.5:path([(x-50+2*i,260+18*sin(pi*i/50)*sin(i*.75)) for i in range(51)],gold,8,cue(2))
    mol(620,260,1.4,0,h*cue(2),0,1,4*h*cue(2));txt(250,160,'一束光',48,gold,b=1,a=cue(2));txt(900,260,'有劲了',48,gold,b=1,a=cue(3))
    a=max(.25,cue(4));X=mix(150,505,2*u) if u<.5 else mix(505,250,2*u-1);gasball(X,540-(80*(2*u-1) if u>.5 else 0),36,a*min(1,8*u,8*(1-u)));mol(620,540,1.4,0,h*cue(4),0,a,4*h*cue(4));txt(250,660,'别的分子',48,ice,b=1,a=a)
    c=cue(5)
    if c>.02:box(1205,290,170,170,coral,14,8,a=c);txt(1290,374,'准',120,coral,b=1,a=c);txt(1290,520,'单分子反应',58,ice,b=1,a=cue(6))


def s19():
    p,q=tins(during(1,6),1,0);txt(355,685,'推的人够了',48,gold,b=1,a=cue(7));txt(855,685,'没人推',48,ice,b=1,a=cue(5));tag(1310,250,'散：自己的事',mint,420,cue(2),50);tag(1310,390,'攒劲：靠别人',gold,420,cue(3),50);tag(1310,530,'满了再添没用',coral,420,cue(8),50)


def s20():
    road(110,330,900);road(110,640,900,max(.3,cue(5)));t=ease(cue(3,1.5));x1=mix(200,500,t);x2=mix(560,660,t)+20*cue(4);bike(x1,290,BLUE,1,x1);bike(x2,290,TEAL,1,x2);burst(580,262,44,cue(4,.25)*(1-cue(5,.6)))
    v=ease(cue(5,.8));a=.3+.7*cue(5,.3);X1=mix(190,478,v);X2=mix(940,640,v);h=cue(6,.5);bike(X1-50*h,600,BLUE,1,X1,1,a);bike(X2+50*h,600,TEAL,-1,-X2,1,a);burst(560,560,110,clamp(v*12-11)*(1-.5*h),coral)
    tag(1230,250,'蹭一下',ice,360,cue(4),56);tag(1230,560,'惨了',coral,300,cue(6),72);qmark(1440,400,150,cue(8,.4))


def poster():
    g.T=1.
    with layer(330,60,.95):stage();mol(560,380,1.2,0,1);gasball(330,470,40);mol(890,600,1.2,0,0,1)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
