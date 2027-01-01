"""第 123 集（§12.5 溶液里的反应）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


IOD, IODD, SOL, SOLD = 'b06fe0', '5a2d80', '3f7fa6', '1b4a63'
INK, CLEAR = '2f6fe0', 'cfe6f2'


def pick(a,b,k):
    """Blend two hex colours."""
    k=clamp(k);return ''.join(f'{int(mix(int(a[i:i+2],16),int(b[i:i+2],16),k)):02x}' for i in(0,2,4))


def atom(x,y,r=26,q=IOD,e=IODD,a=1):
    if a<.02:return
    dot(x,y,r,q,a=a);dot(x,y,r,e,4,a=a)


def cage(x,y,R=130,n=9,r=40,a=1,seed=0,gap=0.,turn=0.,q=SOL):
    """A ring of solvent molecules; gap opens a door on the right side."""
    for k in range(n):
        t=2*pi*k/n+turn;dx,dy=wob(k+seed,6);push=gap*max(0,cos(t))**3*70
        dot(x+(R+push)*cos(t)+dx,y+(R+push)*sin(t)+dy,r,q,a=a);dot(x+(R+push)*cos(t)+dx,y+(R+push)*sin(t)+dy,r,SOLD,5,a=a)


def crowd(x,y,w,h,n,hole,a=.6,seed=5,r=30,hx=None,hy=None):
    """Solvent molecules filling a box, except a round hole."""
    hx=x+w/2 if hx is None else hx;hy=y+h/2 if hy is None else hy
    for k,(X,Y) in enumerate(spots(seed,n,x+r,y+r,w-2*r,h-2*r,2*r+6)):
        if hypot(X-hx,Y-hy)>hole:dx,dy=wob(k,5);dot(X+dx,Y+dy,r,SOL,a=a);dot(X+dx,Y+dy,r,SOLD,4,a=a)


def bounce(t,amp=34):
    """Two halves rattling in a cage: signed offsets that keep meeting."""
    return amp*abs(sin(t*2.4))+20,.9*sin(t*.9)


def pair(x,y,d,turn,a=1,r=26):
    for s in(-1,1):atom(x+s*d*cos(turn),y+s*d*sin(turn),r,a=a)


def ray(x,y,X,Y,k,q='9dffb0',a=1):
    """A short light pulse travelling from (x, y) to (X, Y)."""
    if 0<k<1:path([(mix(x,X,k)-40+2*i,mix(y,Y,k)+12*sin(pi*i/40)*sin(i*.9)) for i in range(41)],q,7,a)


def s01():
    for x,t,i in((130,'空气里',3),(700,'油里',5)):
        box(x,190,470,420,'123a4d',16,a=.75);box(x,190,470,420,GLASS,16,6);txt(x+235,665,t,52,ice,b=1,a=max(.35,cue(i)))
    crowd(700,190,470,420,40,120)
    f=cue(1,.8);c=cue(2,.4)
    for x in(365,935):ray(x-230,230,x-20,390,f) if c<.05 else None
    u=cue(4,1.1);d=20+14*c+190*u;X=365
    for s in(-1,1):atom(X+s*d*.9,400-s*d*.72,28,a=1-.6*clamp(3*u-2))
    w=(20 if c<.3 else 20+36*abs(sin(3*g.T)))*(1-cue(6))+20*cue(6);pair(935,400,w,.6*sin(.9*g.T),1,28)
    if cue(7)>.02:
        for k in range(6):t=2*pi*k/6+.3;arr(935+128*cos(t),400+128*sin(t),935+78*cos(t),400+78*sin(t),coral,9,cue(7))
    tag(1360,300,'又合上了',IOD,330,cue(6),54);qmark(1360,490,190,cue(7,.4))


def bottle(x,y,w,h,thick,a=1):
    with layer(opacity=a):
        box(x+w/2-46,y-60,92,70,'2a4a55',6);box(x,y,w,h,'e0a63a' if thick else 'f3d37a',26,a=.55+.25*thick);box(x,y,w,h,GLASS,26,7);box(x+w/2-52,y-76,104,26,'9a6a2c',6)
        for k in range(5):
            u=(g.T*(.05 if thick else .1)+k*.21)%1;dot(x+40+(w-80)*((k*.37+.1)%1),y+h-30-(h-60)*u,9,'ffffff',3,.7)


def s02():
    bottle(180,280,250,330,0);bottle(620,280,250,330,1,.25+.75*cue(3));txt(305,665,'油',50,ice,b=1);txt(745,665,'稠一倍',50,gold,b=1,a=.25+.75*cue(3))
    txt(305,440,'40',120,'5a3a08',b=1,a=cue(2));txt(745,440,'?',130,'3a2404',b=1,a=cue(5))
    for k,(t,i) in enumerate((('四十',6),('二十五',7),('二十',8))):tag(1200,230+150*k,t,ice,360,.2+.8*cue(i,.4),62)
    qmark(1450,380,150,cue(9,.4))


def s03():
    def right():
        path([(1150,250),(1150,350),(1030,590),(1350,590),(1230,350),(1230,250)],'7c6a46',9);poly([(1091,475),(1289,475),(1342,584),(1038,584)],'5aa9d6')
        for k in range(7):u=(g.T*.3+k*.37)%1;dot(1095+190*((k*.618)%1),575-85*u,8,'ffffff',3,.9*(1-u))
        txt(1190,665,'九成以上',56,'2f6f92',b=1,a=cue(4,.5,.2));txt(1420,420,'90%',76,'c0392b',b=1,a=cue(5,.5,.2))
    signpost('§12.5','在溶液中进行的反应','第六版下册　第 276–283 页','',right)


def s04():
    crowd(110,140,900,560,90,188,.25+.25*cue(1),7,30,560,420);a=cue(3,.8);cage(560,420,140,9,42,max(.3,a));dx,dy=wob(2,16);atom(560+dx,420+dy,46)
    if cue(6)>.02:dashed_box(360,220,400,400,gold,6,cue(6),200)
    tag(1290,300,'早高峰的车厢',ice,460,cue(4),54);tag(1290,470,'笼子',gold,340,cue(6),84)


def s05():
    u=(g.T*.42)%1;txt(330,175,'气体里',50,ice,b=1);box(110,220,440,400,'123a4d',16,a=.6);box(110,220,440,400,GLASS,16,5)
    for s in(-1,1):
        z=u*2-1;atom(330+s*(20+185*abs(z)),420+(z*130*(1 if s>0 else -1)),30)
    txt(330,680,'碰一下就走',46,ice,b=1,a=cue(2))
    a=.3+.7*cue(3,.5);crowd(640,220,440,400,40,150,.45*a);cage(860,420,128,9,36,a);d=18+24*abs(sin(7*g.T));pair(860+8*sin(3*g.T),420,d,1.3*sin(1.1*g.T),a,30);txt(860,175,'笼子里',50,gold,b=1,a=a)
    n=int(300*during(3,5)) if cue(3,.1)>.02 else 0;txt(1310,350,str(n),150,gold,b=1,a=cue(3));txt(1310,470,'回',56,ice,b=1,a=cue(3));txt(1310,560,'水里 100–1000 回',40,g.sub,a=cue(5));txt(1310,640,'课本第 277 页',32,g.sub)


def s06():
    v=max(.05,during(1,6));x,w=300,820;n=24
    for y,t,q in((270,'气体',ice),(470,'液体',gold)):
        txt(x-30,y,t,54,q,1,b=1);line(x,y+48,x+w,y+48,ALLOY,6)
        for k in range(n):
            p=(k+.5)/n if t=='气体' else (k//8)/3+.06+(k%8)*.018
            if p<v:line(x+w*p,y-38,x+w*p,y+40,q,8)
    for k in range(3):
        c=x+w*(k/3+.06+.063);txt(c,575,'猛碰',42,gold,b=1,a=cue(3)*(v>k/3+.1));txt(c+w*.17,575,'碰不上',38,g.sub,a=cue(4)*(v>k/3+.25))
    txt(1330,270,f'{sum((k+.5)/n<v for k in range(n))}',90,ice,b=1);txt(1330,470,f'{sum((k//8)/3+.06+(k%8)*.018<v for k in range(n))}',90,gold,b=1);tag(1330,640,'差不多',mint,320,cue(6),60)


def s07():
    X,Y=640,380;cage(X,Y,135,9,40,1,0,cue(3)*(1-cue(5)));o=cue(3,.9)*(1-cue(5,.4));c=cue(6,.5)
    d=20+26*abs(sin(3*g.T))*(1-c)*(1-o);atom(X-d,Y,30);atom(X+d+(330*o),Y,30)
    a=.25+.75*cue(3);arr(860,Y-120,1060,Y-120,mint,15,a);tag(960,Y-190,'挤出去',mint,300,a,56);txt(1270,Y,'各走各的',50,ice,b=1,a=cue(4))
    a=.25+.75*cue(5);tag(640,640,'又合成一个',coral,420,a,56)
    for s in(-1,1):arr(X+s*95,Y+185,X+s*40,Y+185,coral,13,cue(5))
    txt(190,Y,'刚拆开的',50,IOD,b=1,a=cue(1))


def grid(x,y,gold_,total=100,a=1,s=44):
    for k in range(total):
        out=(k%20)<gold_/5;atom(x+s*(k%20),y+s*(k//20)*1.25,17,gold if out else SOL,'6b4a0c' if out else SOLD,a)


def s08():
    for k in range(5):
        X=230+175*k;out=k<2;a=max(.35,cue(3));u=cue(4 if out else 5,.8);Y=240;cage(X,Y,58,8,17,a*(1-.6*(out*u)));q=gold if out else SOL
        if out:atom(X-16,Y-90*u,20,pick(IOD,gold,u),a=a);atom(X+16,Y+90*u,20,pick(IOD,gold,u),a=a)
        else:d=16+14*abs(sin(3*g.T+k))*(1-u);atom(X-d,Y,20,a=a);atom(X+d,Y,20,a=a)
    txt(315,385,'两对出去',46,gold,b=1,a=cue(4));txt(755,385,'三对合上',46,'8cc6e6',b=1,a=cue(5));b=cue(6,.6)
    if b>.02:grid(160,460,40*cue(7,.8) if cue(7)>.02 else 0,100,b)
    txt(1300,440,'40',200,gold,b=1,a=cue(7));txt(1300,570,'对出去',54,ice,b=1,a=cue(7));txt(1300,240,'2 : 3',100,ice,b=1,a=cue(3))


def s09():
    for k,(t,v1,v2) in enumerate((('挤出去',2,1),('合上',3,3))):
        y=230+120*k;e=ease(cue(2,.8)) if k==0 else 0;L=130*mix(v1,v2,e);txt(270,y,t,52,(gold,'8cc6e6')[k],1,b=1);box(300,y-36,L,72,(gold,SOL)[k],8)
        if k==0:dashed_box(300,y-36,260,72,ALLOY,4,e,8)
    txt(900,230,'慢一半',48,coral,b=1,a=cue(2));txt(900,350,'照旧',48,ice,b=1,a=cue(3));grid(160,450,mix(40,25,ease(cue(4,1.2))),100,1);txt(1300,230,'1 : 3',100,ice,b=1,a=cue(4))
    txt(1300,440,'25',200,gold,b=1,a=cue(8,.5));txt(1300,570,'对出去',54,ice,b=1,a=cue(8))


def s10():
    X0,Y0=200,620;line(X0,Y0,X0+800,Y0,ALLOY,6);line(X0,Y0,X0,Y0-430,ALLOY,6);txt(X0+760,Y0+46,'时间',44,ice,1,b=1);txt(X0+14,160,'逃出去几对',44,ice,-1,b=1);U=9.;v=max(.08,during(2,4)) if cue(2,.05)>.02 else .0;e=2.718281828
    for o,q,t,S in((2,'f3d37a','稀的',40),(1,gold,'稠的',25)):
        F=lambda s:S*(1-e**(-(o+3)*s*.13));n=60 if o==2 else int(60*v);P=[(X0+4+780*i/60,Y0-U*F(20*i/60)) for i in range(n+1)];path(P,q,11,.6 if o==2 else 1)
        if o==1 and v>.01:dot(P[-1][0],P[-1][1],15,'ffffff')
        txt(X0+770,Y0-U*S-34,t+f' {S}',46,q,1,b=1,a=.7 if o==2 else cue(3))
    dash(X0,Y0-U*20,X0+800,Y0-U*20,coral,5);txt(X0+770,Y0-U*20+36,'减半才是 20',42,coral,1,b=1)
    a=cue(5);arr(X0+470,Y0-U*20,X0+470,Y0-U*25+6,mint,11,a)
    txt(1290,240,'在笼子里待多久',46,ice,b=1,a=cue(3));box(1120,290,mix(.001,272,cue(3)),54,'f3d37a',6);box(1120,360,mix(.001,340,cue(3,1.3)),54,gold,6);txt(1140,318,'稀',38,'3a2404',-1,b=1,a=cue(3));txt(1140,388,'稠',38,'3a2404',-1,b=1,a=cue(3));tag(1290,540,'补回 5 对',mint,400,a,64)


def s11():
    crowd(110,150,940,540,90,150,.55,7,30,580,420);u=ease(clamp(during(2,3))) if cue(2,.1)>.02 else 0;A=(mix(190,545,u)+14*sin(3*g.T)*(1-u),mix(560,420,u)+40*sin(5*u*pi)*(1-u));B=(mix(980,615,u)+14*sin(2.6*g.T)*(1-u),mix(230,420,u)-40*sin(4*u*pi)*(1-u))
    atom(*A,34,coral,'7a2b20');atom(*B,34,gold,'6b4a0c');cage(580,420,140,9,38,cue(4,.6))
    if u<.98:arr(A[0]+46,A[1]-16,A[0]+110,A[1]-44,coral,9,cue(2));arr(B[0]-46,B[1]+16,B[0]-110,B[1]+44,gold,9,cue(2))
    tag(1310,320,'挤进同一圈',ice,420,cue(3),54);tag(1310,480,'遭遇',gold,340,cue(5),84)


def trail(x,y,X,Y,u,seed):
    """A wandering point on its way from (x, y) to (X, Y)."""
    return mix(x,X,u)+46*sin(9*u+seed)*(1-u),mix(y,Y,u)+46*cos(11*u+seed*2)*(1-u)


def s12():
    v=cue(4,2.4) if cue(4)>.02 else .25*abs(sin(.8*g.T));X,Y=860,380
    for k in range(50):
        u=k/50
        if u<v:p=trail(190,560,X-34,Y,u,1);dot(p[0],p[1],5,coral,a=.6)
    done=v>.985;p=trail(190,560,X-34,Y,v,1);cage(X,Y,120,9,34,1)
    atom(p[0],p[1],32,mint if done else coral,'14604f' if done else '7a2b20');atom(X+34,Y,32,mint if done else gold,'14604f' if done else '6b4a0c')
    txt(430,300,'挤过来，慢',54,coral,b=1,a=cue(4));txt(X,590,'一碰就成',54,mint,b=1,a=cue(2));tag(1310,280,'坎很低',ice,360,cue(1),60);poly([(1180,470),(1270,470),(1310,440),(1350,470),(1440,470),(1440,490),(1180,490)],'2f6f8f',a=cue(1));tag(1310,600,'酸碰上碱',gold,400,cue(5),58)


def s13():
    X,Y=420,390;cage(X,Y,130,9,36,1,0,.5+.5*sin(1.3*g.T));p=(g.T*.3)%1;o=clamp((p-.72)*3.6);d=32+22*abs(sin(6*g.T))*(1-o)+250*o
    atom(X-32,Y,32,coral,'7a2b20');atom(X+d,Y-70*o,32,gold,'6b4a0c',1-clamp(3*o-2));txt(X,620,'多半又散了',52,coral,b=1,a=cue(4))
    H=lambda u:270*(1-cos(2*pi*u))/2;x,y,w=820,600,640;path([(x+w*i/50,y-H(i/50)) for i in range(51)],ice,10,max(.3,cue(1)))
    for k in range(4):u=.34*abs(sin(1.3*g.T+k*1.1));dot(x+w*u,y-H(u)-22,18,(coral,gold)[k%2],a=max(.3,cue(3)))
    txt(x+w/2,y-310,'坎高',54,ice,b=1,a=cue(1));tag(x+w/2,y+70,'快慢看坎，不看稠稀',mint,620,cue(6),50)


def s14():
    X,Y=480,300;v=cue(3,1.);R=Random(11);eat=int(g.T*.8)
    txt(1290,650,'图 12.16',32,g.sub)
    for k,(x0,y0) in enumerate(spots(11,74,130,150,720,330,50)):
        L=hypot(x0-X,y0-Y);dx,dy=wob(k,7);keep=1-v*clamp(1.2-(L-50)/210)
        if L>56:atom(x0+dx,y0+dy,13,gold,'6b4a0c',keep)
    atom(X,Y,34,coral,'7a2b20');z=(g.T*.7)%1;t=int(g.T*.7)*2.4;atom(X+(190-150*z)*cos(t),Y+(190-150*z)*sin(t)*.62,15,gold,'6b4a0c',cue(3)*(1-clamp(5*z-4)))
    dashed_box(X-105,Y-70,210,140,ALLOY,4,cue(5),70)
    Y0=670;line(X,Y0,X+430,Y0,ALLOY,5);line(X,Y0,X,Y0-150,ALLOY,5);w=cue(5,1.6);path([(X+40+390*i/50,Y0-130*(1-1/(1+4.2*i/50))*1.23) for i in range(int(50*w)+1)],gold,10) if w>.02 else None;txt(X-20,Y0-120,'有多少',40,gold,1,b=1,a=w);txt(X+445,Y0,'离多远',40,ice,-1,b=1,a=w)
    tag(1290,260,'来一个，吃一个',coral,460,cue(3),52);tag(1290,390,'跟前空了',gold,400,cue(5),58)
    for k in range(3):s=cue(7);arr(X+390,Y-90+90*k,X+280,Y-62+62*k,mint,9,s)
    tag(1290,520,'远处往这儿补',mint,460,cue(7),52)


def s15():
    for k,(x,q,t,sp) in enumerate(((170,'5aa9d6','水',1.),(590,'e0a02a','蜂蜜',.02))):
        box(x,230,290,370,q,18,a=.5 if k==0 else .8);path([(x,210),(x,600),(x+290,600),(x+290,210)],GLASS,8);txt(x+145,690,t,54,q if k else '8fd0f0',b=1)
        for j in range(3):
            if k==0:u=(g.T*.55+j/3)%1;Y=mix(250,575,u)
            else:Y=300+70*j+60*cue(6,3.)+4*g.T
            atom(x+75+70*j,min(575,Y),19,coral,'7a2b20')
    if cue(6)>.02:
        for k in range(5):X=625+55*k;H=(44+16*sin(9*g.T+2*k))*cue(6);poly([(X-18,660),(X,660-.8*H),(X+18,660)],'ff9d4d')
    txt(1240,210,'稠一倍，慢一半',50,ice,b=1,a=cue(1));v=during(4,5) if cue(4,.1)>.02 else 0;txt(1240,370,f'{10**(4*clamp(v*1.1)):,.0f}',130,gold,b=1,a=max(.25,cue(4)));txt(1240,480,'倍，蜂蜜里要慢这么多',44,ice,b=1,a=cue(5));tag(1240,610,'热一热，又快起来',coral,500,cue(6),50)


def water(x,y,turn=0.,a=1,s=1.):
    if a<.02:return
    with layer(x,y,s,turn,opacity=a):dot(-17,14,12,'f3f6f8');dot(17,14,12,'f3f6f8');dot(0,0,20,'ff6f5e');dot(0,0,20,'8c351d',3)


def charge(x,y,plus,r=52,a=1):
    dot(x,y,r,coral if plus else '5db2ff',a=a);dot(x,y,r,'7a2b20' if plus else '1b4a80',5,a=a);txt(x,y,'+' if plus else '−',r*1.4,'ffffff',b=1,a=a)


def s16():
    w=cue(5,1.2);d=170+14*sin(1.6*g.T)*(1-w);charge(520-d,350,1);charge(520+d,350,0);L=mix(90,26,w);W=mix(24,4,w)
    arr(520-d+66,350,520-d+66+L,350,gold,W,cue(4));arr(520+d-66,350,520+d-66-L,350,gold,W,cue(4))
    for s in(-1,1):
        for k in range(7):t=2*pi*k/7+.3;R=112;dx,dy=wob(k,4);water(520+s*d+R*cos(t)+dx,350+R*sin(t)+dy,t+(pi/2 if s>0 else -pi/2),w,.95)
    txt(520,600,'拉得紧' if w<.4 else '水隔在中间',54,gold if w<.4 else '8fd0f0',b=1,a=cue(4));txt(1280,330,'1/80',150,gold,b=1,a=cue(6));txt(1280,450,'就剩这点劲',48,ice,b=1,a=cue(6));txt(1280,620,'水的介电常数约 78',36,g.sub,a=cue(6))


def s17():
    for k,(t,f,q) in enumerate((('不会拉电',.14,'9fb0b9'),('会一点',.42,'8fd0f0'),('很会拉电',1.,gold))):
        y=230+120*k;v=cue(2,.9)*clamp(cue(3,1.6)*2-.4*k) if cue(3)>.02 else .04;txt(330,y,t,50,q,1,b=1,a=max(.35,cue(2)));box(365,y-38,560*f*v+.1,76,q,8)
    txt(640,160,'做得多快',44,ice,b=1,a=cue(3));p=.5+.5*sin(1.8*g.T)
    charge(1180,330,1,44,cue(1));charge(1290,330,0,44,cue(1));txt(1235,165,'产物带电',46,ice,b=1,a=cue(1));a=cue(4)
    for k in range(6):t=2*pi*k/6;water(1235+150*cos(t),330+105*sin(t),t-pi/2,a,.9)
    arr(1060,540,1060+340*cue(5),540,mint,16,cue(5));tag(1235,620,'往前带',mint,360,cue(5),58);txt(560,640,'课本第 278 页',32,g.sub)


def s18():
    X0,Y0=250,400;line(X0,Y0,X0+720,Y0,ALLOY,5);line(X0,Y0+260,X0,Y0-250,ALLOY,5);txt(X0+14,150,'快了还是慢了',44,ice,-1,b=1);txt(X0+712,Y0+300,'盐越来越多',44,ice,1,b=1)
    R=Random(5)
    for m,q,i,i2,t in((-205,mint,2,5,'快了'),(205,coral,6,7,'慢了'),(0,gold,8,9,'一样')):
        v=cue(i2,1.)
        if v>.01:
            line(X0,Y0,X0+600*v,Y0+m*v,q,10)
            for k in range(1,8):
                if k/8<v:dot(X0+600*k/8,Y0+m*k/8+R.uniform(-9,9),9,'ffffff',3)
        txt(X0+620,Y0+m-(0 if m else 34),t,50,q,-1,b=1,a=v)
    for y,i,A,B in((230,2,0,0),(400,8,0,2),(570,6,1,0)):
        a=.2+.8*cue(i)
        for s,c in((-1,A),(1,B)):
            if c==2:atom(1290+s*62,y,42,'9fb0b9','4a5a62',a)
            else:charge(1290+s*62,y,c,42,a)
    txt(1290,690,'图 12.15',32,g.sub)


def s19():
    for x,t,i in((130,'空气里',2),(700,'油里',4)):
        box(x,190,470,420,'123a4d',16,a=.75);box(x,190,470,420,GLASS,16,6);txt(x+235,665,t,52,ice,b=1,a=max(.35,cue(i)))
    crowd(700,190,470,420,40,160,.5);cage(935,400,118,9,34,1);u=cue(3,1.1);d=20+190*u
    for s in(-1,1):atom(365+s*d*.9,400-s*d*.72,28,a=1-.5*clamp(3*u-2))
    c=cue(6);pair(935,400,(20+30*abs(sin(3*g.T)))*(1-c)+20*c,.6*sin(.9*g.T),1,28)
    for k in range(6):t=2*pi*k/6+.3;arr(935+76*cos(t),400+76*sin(t),935+46*cos(t),400+46*sin(t),coral,8,cue(5)*(1-c))
    a=cue(7);txt(1360,230,'逃出去几对',44,ice,b=1,a=a);txt(1290,340,'40',100,'f3d37a',b=1,a=a);arr(1360,410,1360,470,coral,11,cue(8));txt(1330,545,'25',120,gold,b=1,a=cue(8));txt(1420,340,'稀',40,g.sub,a=a);txt(1465,545,'稠',40,g.sub,a=cue(8))


def glass_(x,y,w,h,left,a=1,level=.72):
    """A tumbler of ink water; left is the share of colour that remains."""
    with layer(opacity=a):
        t=y+h*(1-level);s=10*(1-level);poly([(x+s,t+3*sin(2*g.T)),(x+w-s,t-3*sin(2*g.T)),(x+w-14,y+h-6),(x+14,y+h-6)],pick(CLEAR,INK,left),a=.45+.5*left);path([(x-6,y),(x+12,y+h),(x+w-12,y+h),(x+w+6,y)],GLASS,8)


def s20():
    b=cue(3,.5)
    if b<.98:
        with layer(opacity=1-b):
            crowd(160,190,840,430,70,90,.5,7,30);u=cue(1,1.6);p=trail(230,540,548,405,u,1);atom(p[0],p[1],32,coral,'7a2b20');atom(612,405,32,gold,'6b4a0c');tag(1260,400,'可有的还是很快',gold,480,cue(2),54)
    if b>.02:
        t=max(0,during(4,7))*3. if cue(4,.1)>.02 else 0;glass_(240,230,340,420,2.718281828**(-.8*t),b);p=cue(6,.8);x=mix(1100,900,p)
        with layer(x,430,1.25,opacity=p):
            box(-105,-190,210,380,'20282d',26);box(-105,-190,210,380,'c9d3d8',26,6);box(-90,-165,180,300,'050b10',8)
            for k in range(8):t=2*pi*k/8;dot(28*cos(t),-15+28*sin(t),5,'ffffff',a=((k/8-g.T)%1))
            dot(0,160,16,'ff5a4d',3)
        qmark(1290,420,210,cue(7,.4))


def poster():
    g.T=1.
    crowd(260,140,1080,620,110,200,.6,7,34,800,450);cage(800,450,165,9,50,1);pair(800,450,44,.3,1,50)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
