"""第 118 集（§11.10 拟定反应历程）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


CAR, CARD, HYD, HYDD = '5d6b75', '262f36', 'f1f5f7', '8b979f'
E = lambda x:2.718281828**x


def ball(x,y,r,q,e,a=1):
    if a>.02:dot(x,y,r,q,a=a);dot(x,y,r,e,4,a=a)


def frag(x,y,C,H,B,s=1.,t=0.,a=1,hot=False,double=()):
    """Atoms drawn from lists: C and H are positions, B the bonded pairs (C first, then H)."""
    if a<.02:return
    with layer(x,y,s,t,opacity=a):
        if hot:dot(0,0,62,coral,a=.22+.1*sin(7*g.T+x))
        P=list(C)+list(H)
        for i,j in B:
            if (i,j) in double:
                for d in(-8,8):line(P[i][0],P[i][1]+d,P[j][0],P[j][1]+d,'dfe7ea',7)
            else:line(*P[i],*P[j],'dfe7ea',9)
        for p in C:ball(*p,24,CAR,CARD)
        for p in H:ball(*p,15,HYD,HYDD)


L3=[(-30,-46),(-30,46),(-76,0)]; R3=[(30,-46),(30,46),(76,0)]
def ethane(x,y,s=1.,t=0.,a=1):frag(x,y,[(-30,0),(30,0)],L3+R3,[(0,1),(0,2),(0,3),(0,4),(1,5),(1,6),(1,7)],s,t,a)
def ethyl(x,y,s=1.,t=0.,a=1):frag(x,y,[(-30,0),(30,0)],L3+R3[:2],[(0,1),(0,2),(0,3),(0,4),(1,5),(1,6)],s,t,a,True)
def methyl(x,y,s=1.,t=0.,a=1):frag(x,y,[(0,0)],[(0,-46),(0,46),(-46,0)],[(0,1),(0,2),(0,3)],s,t,a,True)
def methane(x,y,s=1.,t=0.,a=1):frag(x,y,[(0,0)],[(0,-46),(0,46),(-46,0),(46,0)],[(0,1),(0,2),(0,3),(0,4)],s,t,a)
def ethene(x,y,s=1.,t=0.,a=1):frag(x,y,[(-30,0),(30,0)],[(-62,-36),(-62,36),(62,-36),(62,36)],[(0,1),(0,2),(0,3),(1,4),(1,5)],s,t,a,False,((0,1),))
def h2(x,y,s=1.,t=0.,a=1):frag(x,y,[],[(-14,0),(14,0)],[],s,t,a)
def hatom(x,y,s=1.,a=1):dot(x,y,30*s,coral,a=(.25+.1*sin(7*g.T))*a);ball(x,y,15*s,HYD,HYDD,a)


def sink(x,y,w,h,lev,out,clog=0.,a=1,flow=1.):
    """A basin; lev 0..1 is how full, out the strength of the stream leaving it."""
    if a<.02:return
    with layer(opacity=a):
        c=x+w/2;top=y+h-h*.94*lev
        path([(x+34,y-130),(x+34,y-160),(x+150,y-160),(x+150,y-118)],'b9c4ca',24);box(x+18,y-130,32,130,'b9c4ca',4);dot(x+34,y-172,20,'8fa0aa')
        if flow>.02:
            box(x+141,y-108,18*flow,top-y+110,WAT2,3)
            for k in range(4):v=(g.T*2.4+k/4)%1;line(x+146,mix(y-100,top-14,v),x+146,mix(y-100,top-14,v)+16,'d7efff',4,.8)
        box(x,y,w,h,'0f2c3b',14)
        if lev>.01:
            S=[(x+6+(w-12)*i/24,top+3*sin(5*g.T+i*.9)) for i in range(25)];poly(S+[(x+w-6,y+h-4),(x+6,y+h-4)],WAT2,a=.85);path(S,'d7efff',4)
        path([(x,y-10),(x,y+h),(c-22,y+h)],'c9d3d8',11);path([(c+22,y+h),(x+w,y+h),(x+w,y-10)],'c9d3d8',11);line(c-22,y+h,c-22,y+h+46,'c9d3d8',9);line(c+22,y+h,c+22,y+h+46,'c9d3d8',9)
        if clog:box(c-20,y+h+2,40,22,'8a5a34',4)
        if out>.02:
            b=32*min(1,out);box(c-b/2,y+h+(22 if clog else 0),b,120-(22 if clog else 0),WAT2,3)
            for k in range(3):v=(g.T*2.2+k/3)%1;line(c,y+h+30+70*v,c,y+h+44+70*v,'d7efff',4,.8*min(1,2*out))


def pair_of_sinks(t,a2=1,labels=True):
    """Same tap, k = 3 and 0.3 per minute; levels are litres over 20 for the slow basin."""
    f=.17*(1-E(-3*t));s=.17*10*(1-E(-.3*t));s=min(.97,s*.62);sink(130,322,400,222,f,f/.17);sink(620,322,400,222,s,.1+.25*s,1,a2);return f,s


def s01():
    t=.15+3.6*during(1,9);pair_of_sinks(t,max(.3,cue(6)));dash(120,322+222-222*.94*.17,540,322+222-222*.94*.17,gold,4,cue(5))
    txt(330,705,'下水通畅',48,mint,b=1,a=cue(3));txt(820,705,'堵了一半',48,coral,b=1,a=max(.2,cue(6)));tag(1310,290,'不动了',mint,340,cue(5),62);tag(1310,430,'还在涨',coral,340,cue(7),62);qmark(1310,610,160,cue(9,.4))


STEPS=((351.5,'断开'),(33.5,'抢氢'),(167,'掉氢'),(29.3,'再抢'),(0,'合上'))


def s02():
    c=cue(1);ethane(180,230,.8);arr(270,230,360,230,ice,10,c);ethene(460,230,.8,0,c);txt(460,310,'乙烯',44,mint,b=1,a=c);h2(590,230,.9,0,c);line(110,620,1010,620,ALLOY,6)
    v=during(3,5) if cue(3,.05)>.02 else 0
    for k,(h,t) in enumerate(STEPS):
        w=clamp(v*6-k);H=.78*h*w;X=150+170*k;box(X,620-H-4,120,H+4,coral if k==0 else '5b7c8c',4,a=max(.2,w));txt(X+60,662,str(k+1),44,ice,b=1,a=max(.2,w))
    txt(210,620-.78*351.5+44,'350',50,'3a1410',b=1,a=cue(5))
    for k,t in enumerate(('更多','350','不到 300')):tag(1280,220+150*k,t,ice,380,.2+.8*cue(7+k,.4),60)
    qmark(1280,660,110,cue(10,.4))


def s03():
    def right():
        P=[(880,540),(1010,450),(1150,500),(1290,390),(1430,320)]
        path(P,'b8a982',9);v=(g.T*.3)%1*4;i=min(3,int(v));x,y=mix(P[i][0],P[i+1][0],v-i),mix(P[i][1],P[i+1][1],v-i)
        for k,(a_,b_) in enumerate(P):
            dot(a_,b_,40,'c0392b' if k in(0,4) else 'fffdf5');dot(a_,b_,40,'7a5a3a',5)
            if 0<k<4:txt(a_,b_,'？',50,'8a4a28',b=1)
        dot(x,y,13,'2f6f92');txt(1160,620,'猜，再验',56,'8a4a28',b=1,a=cue(5,.5,.2))
    signpost('§11.10 *','拟定反应历程的一般方法','第六版下册　第 223–228 页','',right)


def s04():
    X,Y=520,370;v=ease(cue(3,1.1));d=cue(4);s=1.9
    for s_ in(-1,1):
        for u,w in((30,-46),(30,46),(76,0)):
            gone=(u,w)==(30,-46);px,py=(s_*mix(u,14,v),mix(w,-112,v)) if gone else (s_*mix(u,62,v),mix(w,(36 if w else -36),v))
            line(X+s_*30*s,Y,X+px*s,Y+py*s,'dfe7ea',15,(1-3*v) if gone else 1) if not gone or v<.33 else None
            ball(X+px*s,Y+py*s,28,HYD,HYDD)
    for w in(-15,15):line(X-57,Y+w*d,X+57,Y+w*d,'dfe7ea',14)
    for s_ in(-1,1):ball(X+s_*57,Y,45,CAR,CARD)
    txt(X,Y+190,'乙烷' if v<.5 else '乙烯',60,ice if v<.5 else mint,b=1,a=cue(2));txt(X+120,Y-213,'氢气',48,ice,-1,b=1,a=cue(3) if v>.6 else 0);tag(1300,320,'掉下两个氢',gold,400,cue(3),58);tag(1300,490,'像是一步',ice,400,cue(5),58)


def s05():
    line(150,600,1000,600,ALLOY,6);line(150,600,150,170,ALLOY,6);txt(1000,650,'越来越重',42,ice,1,b=1);v=during(1,2)
    for k,(x,h,t,q,i) in enumerate(((230,110,'氢',ice,1),(430,70,'小碎片',coral,2),(640,300,'乙烯',mint,1),(760,90,'大碎片',coral,2),(890,350,'乙烷',ice,1))):
        c=clamp(v*3-k*.3) if i==1 else max(.15,cue(2));H=h*c;line(x,598,x,600-H,q,16,1 if i==1 else c);txt(x,600-H-(34 if i==1 else 84),t,42,q,b=1,a=c)
        if i==2:(methyl if k==1 else ethyl)(x,600-H-160,.62,0,c)
    txt(170,150,'有多少',42,ice,-1,b=1);tag(1310,310,'有半截的',coral,380,cue(2),58);tag(1310,470,'不是一步',gold,380,cue(5),58);txt(1310,620,'峰高是示意',34,g.sub)


def stair(X,Y,w,h,hmax,t,q,a=1):
    box(X,Y-h,w,h+.1,q,5,a=a);txt(X+w/2,Y-h-40,t,60,q,b=1,a=a)


def s06():
    v=ease(cue(3,1.1));X,Y=420,370;d=95*v;s=1.5
    if v<.05:ethane(X,Y,s,0)
    else:methyl(X-45-d,Y,s,0);methyl(X+45+d,Y,s,pi)
    txt(X,Y+170,'成了两半',52,coral,b=1,a=cue(4));txt(X,Y-170,'第一步',48,ice,b=1,a=cue(2));line(800,620,1030,620,ALLOY,6);c=cue(5,1.);H=.98*351.5*c;box(845,620-H,140,H+.1,coral,5);txt(915,620-H-40,f'{351.5*c:.1f}',66,coral,b=1,a=c);tag(1310,330,'最难的一步',coral,400,cue(5),58);txt(1310,440,'351.5 kJ/mol',46,ice,b=1,a=cue(6))


def s07():
    X,Y,R=520,400,170;u=(g.T*.28)%1;path([(X+R*cos(2*pi*k/60),Y+R*sin(2*pi*k/60)) for k in range(61)],'2c5566',8)
    t=2*pi*u-pi/2;arr(X+R*cos(-.25),Y+R*sin(-.25),X+R*cos(.05),Y+R*sin(.05),'5f93a8',10);arr(X+R*cos(pi-.25),Y+R*sin(pi-.25),X+R*cos(pi+.05),Y+R*sin(pi+.05),'5f93a8',10);x,y=X+R*cos(t),Y+R*sin(t)
    if u<.5:ethyl(x,y,.95)
    else:hatom(x,y,1.5)
    if u>=.5:z=(u-.5)*2;ethene(X+120+330*z,Y+190+60*z,.85,0,min(1,8*z,5*(1-z)))
    z=u*2
    if u<.5:h2(X-120-270*z,Y-190-40*z,1.3,0,min(1,8*z,5*(1-z)))
    q=clamp((u-.55)/.42);ethane(mix(200,X-125,q),mix(560,Y-75,q),.85,0,min(1,8*q,6*(1-q))*(u>.5))
    txt(X,Y+20,'一圈一圈',46,gold,b=1,a=cue(5));txt(X,Y+80,'往下传',46,gold,b=1,a=cue(5));txt(920,705,'乙烯',46,mint,b=1,a=max(.3,cue(6)));txt(180,275,'氢气',46,ice,b=1,a=max(.3,cue(6)));txt(210,690,'新的乙烷',46,ice,b=1,a=cue(2))
    tag(1310,300,'抢一个氢',coral,380,cue(2),56);tag(1310,440,'换它半截',ice,380,cue(4),56);tag(1310,580,'一直往外冒',mint,380,cue(6),56)


def s08():
    v=ease(cue(2,1.));X,Y=470,370;d=mix(300,45,v)
    if v<.98:hatom(X+d+55,Y,2.4);ethyl(X-d*.6,Y,1.5)
    else:ethane(X,Y,1.5)
    flash=(1-cue(3,.5)) if v>.97 else 0
    for k in range(10):t=2*pi*k/10;line(X+120*cos(t),Y+120*sin(t),X+175*cos(t),Y+175*sin(t),gold,7,flash) if flash>.02 else None
    txt(X,Y+190,'又成了乙烷',52,mint,b=1,a=cue(3));line(800,620,1030,620,ALLOY,6);box(845,612,140,8,mint,2,a=cue(6));txt(915,560,'0',80,mint,b=1,a=cue(6));tag(1310,330,'这条就断了',ice,400,cue(5),58);tag(1310,490,'不费劲',mint,400,cue(6),58)


def s09():
    box(130,160,880,500,'123a4d',16,a=.8);box(130,160,880,500,GLASS,16,7)
    for k,(x,y) in enumerate(spots(15,22,190,215,760,390,112)):
        dx,dy=wob(k,8);w=(g.T*.55+k*.31)%1;b=k%7==3 and w<.42
        if b:(ethyl if k%2 else methyl)(x+dx,y+dy,.62,.5*k+.4*g.T,min(1,12*w,12*(.42-w)))
        else:ethane(x+dx,y+dy,.56,.5*k+.3*g.T,.75)
    tag(1310,270,'又少又短命',coral,400,cue(3),58);tag(1310,410,'量不着',ice,400,cue(5),58);qmark(1310,590,150,cue(6,.4))


def s10():
    with layer(-60,0,1):sink(330,330,480,270,.3,1)
    a=cue(2);b=cue(3);arr(560,190,560,330,gold,22,a);arr(660,620,660,720,gold,22,b) if b>.02 else None;txt(600,240,'进 6',60,gold,-1,b=1,a=a);txt(700,668,'出 6',60,gold,-1,b=1,a=b);dash(260,330+270-270*.94*.3,760,330+270-270*.94*.3,mint,5,cue(5))
    tag(1290,330,'进出一样',gold,380,cue(4),60);tag(1290,490,'水面不动',mint,380,cue(5),60)


def s11():
    p=cue(1,.2);q=cue(3,.2);d=(.34*E(-2.2*during(1,2)) if q<.5 else -.2*E(-2.4*during(3,4)))*(1 if p>.02 else 0);lev=.38+d*(1-cue(5))
    with layer(-60,0,1):sink(330,330,480,270,lev,lev/.38*.75)
    y0=330+270-270*.94*.38;dash(230,y0,790,y0,gold,5,1);txt(880,y0,'老地方',46,gold,b=1);y=330+270-270*.94*lev
    if abs(d)>.02:arr(480,y,480,y0,coral if d>0 else mint,14)
    txt(600,690,('流得快' if lev>.42 else '流得慢' if lev<.35 else '不快不慢'),50,coral if lev>.42 else mint if lev<.35 else ice,-1,b=1);tag(1310,300,'多了就快',coral,380,cue(2),58);tag(1310,430,'少了就慢',mint,380,cue(4),58);tag(1310,570,'自己稳住',gold,380,cue(6),58)


def s12():
    Y=380;e=cue(4);ethyl(560,Y,1.35,0);txt(560,Y+130,'碎片',50,coral,b=1)
    a=max(.25,cue(2));b=max(.25,cue(3))
    for k in range(3):
        v=(g.T*.55+k/3)%1;y=Y+(k-1)*120;arr(190,y,400,y+(Y-y)*.3,gold,12,a);ball(mix(190,390,v),y+(Y-y)*.3*v-26,13,coral,'7a2b20',a*min(1,6*v,6*(1-v)));arr(720,Y+(y-Y)*.7,930,y,ice,12,b);ball(mix(720,920,v),mix(Y+(y-Y)*.7,y,v)-26,13,coral,'7a2b20',b*min(1,6*v,6*(1-v)))
    txt(290,Y-190,'冒出来',50,gold,b=1,a=a);txt(830,Y-190,'用掉',50,ice,b=1,a=b);txt(560,650,'=',130,mint,b=1,a=e);txt(330,650,'冒出来',52,gold,b=1,a=e);txt(790,650,'用掉',52,ice,b=1,a=e);tag(1310,340,'就算出来了',gold,380,cue(6),56);tag(1310,500,'稳态近似',mint,380,cue(7),62)


def s13():
    X,Y=170,610;line(X,Y,X+830,Y,ALLOY,6);line(X,Y,X,170,ALLOY,6);txt(X+830,660,'过了多久',42,ice,1,b=1);txt(X+14,150,'到了停住的几成',42,ice,-1,b=1);dash(X,Y-380,X+830,Y-380,'b4c4cc',4);txt(X+820,Y-412,'停住的样子',38,g.sub,1)
    for k,i,q,t in((3,2,mint,'通畅'),(.3,4,coral,'堵着')):
        v=clamp(during(i,i+2)) if cue(i,.05)>.02 else 0;n=int(80*v)
        if n>0:
            P=[(X+830*j/80,Y-380*(1-E(-k*3*j/80))) for j in range(n+1)];path(P,q,11);dot(*P[-1],14,'ffffff');
    txt(X+480,Y-330,'通畅：一下就平',46,mint,b=1,a=cue(3));txt(X+600,Y-62,'堵着：3 分钟才到 59%',42,coral,b=1,a=cue(5));tag(1320,330,'一来就走：灵',mint,410,cue(3),52);tag(1320,490,'越积越多：不灵',coral,410,cue(6),52);txt(1320,620,'水池的示意数',34,g.sub)


def s14():
    x0,y=130,230;S=1.55;c1,c2=cue(2,.7),cue(3,.8);f=ease(cue(4,.9));tot=547.8
    for s0,w,q,c,t in((0,351.5,coral,c1,'351.5'),(351.5,196.3,gold,c2,'167 + 29.3')):box(x0+S*s0,y,S*w*c+.1,90,q,4,a=1-.55*f);txt(x0+S*(s0+w/2),y+46,t,44,'2a1a10',b=1,a=c*(1-.5*f))
    if f>.02:box(x0,y+150*f,S*tot/2,90,mint,4,a=f);dash(x0+S*tot/2,y-20,x0+S*tot/2,y+270,'ffffff',5,f)
    c=cue(6);txt(x0+S*137,y+196,'算的 274',52,'12303d',b=1,a=c);d=cue(8,.8);box(x0,y+290,S*284.5*d+.1,90,ice,4);txt(x0+S*142,y+336,'测的 284.5',52,'12303d',b=1,a=d);txt(560,690,'单位 kJ/mol',34,g.sub);tag(1310,300,'÷ 2',mint,320,f,90);tag(1310,490,'不到 300',gold,380,cue(6),64)


def s15():
    for j,(X,n,i,t) in enumerate(((130,8,1,'碎片 8 个'),(600,4,5,'少一半，4 个'))):
        a=1 if j==0 else max(.25,cue(i));box(X,170,420,400,'123a4d',16,a=.8*a);box(X,170,420,400,GLASS,16,7,a=a);P=spots(40+j,n,X+60,230,300,280,90);Q=[(x+wob(k,14)[0],y+wob(k,14)[1]) for k,(x,y) in enumerate(P)]
        for k in range(n):
            for m in range(k):line(*Q[k],*Q[m],gold,4,.55*a*cue(2 if j==0 else 6))
        for k,(x,y) in enumerate(Q):dot(x,y,34,coral,a=.25*a);ball(x,y,19,CAR,CARD,a)
        txt(X+210,620,t,46,ice,b=1,a=a);txt(X+210,685,f'能碰头 {n*(n-1)//2} 种' if j==0 else f'只剩 {n*(n-1)//2} 种',46,gold,b=1,a=a*cue(2 if j==0 else 6))
    tag(1310,300,'两个才合得上',gold,400,cue(3),54);tag(1310,460,'少得没那么狠',ice,400,cue(6),54);tag(1310,610,'只算一半',mint,400,cue(7),58)


def person(x,y,q,a=1,walk=0.,s=.8):
    if a<.02:return
    with layer(x,y,s,opacity=a):
        k=sin(9*g.T+x*.05)*walk
        for d in(-1,1):line(0,-62,d*(12+14*k),0,'31556a',15)
        line(0,-66,0,-124,q,34);dot(0,-164,24,'f0c6a4');path([(24*cos(t),-168+24*sin(t)) for t in [pi+pi*i/10 for i in range(11)]],'3a2a24',9)


def s16():
    line(110,600,1040,600,ALLOY,7);Q=('6fa8c9','c98a8a','8fb58a','b79ad0','c9b27a','7fb8b0');c=max(.3,cue(4))
    path([(590,600),(590,330),(720,330),(720,600)],'c9d3d8',16,c);box(590,300,130,40,coral,6,a=c);txt(655,262,'安检',48,coral,b=1,a=c)
    u=(g.T*.5)%1
    for k in range(6):person(540-74*k+74*ease(clamp(u*3-2)),600,Q[(k-int(g.T*.5))%6],c if k<5 else c*clamp(u*3-2),.0)
    v=ease(clamp(u*1.6));person(mix(600,1010,v),600,Q[(-int(g.T*.5)-1)%6],c*min(1,8*(1-v)),1)
    txt(340,670,'堵着',50,coral,b=1,a=cue(5));txt(880,670,'走得飞快',50,mint,b=1,a=cue(6));tag(1310,330,'有一步特别慢',coral,400,cue(2),54);tag(1310,490,'整个就看它',gold,400,cue(3),56)


def s17():
    a=max(.3,cue(2))
    for X,n in((130,7),(470,5)):
        box(X,230,230,330,'0f2c3b',12);box(X,230,230,330,GLASS,12,7)
        for k,(x,y) in enumerate(spots(X,n,X+40,290,150,230,50)):dx,dy=wob(k,8);ball(x+dx,y+dy,17,coral if X>300 else gold,'5a3a10')
    for k in range(3):
        for d in(0,1):v=(g.T*1.7+k/3)%1;x=mix(365,465,v if d==0 else 1-v);ball(x,350+80*d,12,gold if d==0 else coral,'5a3a10',a*min(1,6*v,6*(1-v)))
    arr(362,310,468,310,gold,12,a);arr(468,480,362,480,coral,12,a);box(830,230,190,330,'0f2c3b',12);box(830,230,190,330,GLASS,12,7);u=(g.T*.22)%1;line(705,395,825,395,ALLOY,6,.6);ball(mix(705,825,u),395,12,coral,'5a3a10',min(1,8*u,8*(1-u)));
    n=int(g.T*.22)%3+1
    for k in range(n):ball(880+45*k,520,17,mint,'14604f')
    txt(415,625,'来回飞快',50,gold,b=1,a=cue(2));txt(770,625,'慢',56,coral,b=1,a=max(.3,cue(1)));tag(1310,330,'当它已经平了',mint,410,cue(3),54);tag(1310,490,'那步够慢才行',coral,410,cue(6),54)


def s18():
    box(170,150,820,530,'f7f3e6',10)
    for k,(t,i) in enumerate((('猜出五步',2),('算出来 274，测出来 284.5',4),('慢的那步、快的那步都说得通',5),('再换别的法子测',6))):
        y=220+112*k;box(215,y-28,56,56,'f7f3e6',6);box(215,y-28,56,56,'7a5a3a',6,6);txt(310,y,t,44,'3a2a1a',-1,b=1,a=max(.35,cue(i)));c=cue(i,.5)
        if k<3:
            if c>.02:P=[(224,y),(240,y+18),(268,y-26)];path([P[0],(mix(P[0][0],P[1][0],min(1,2*c)),mix(P[0][1],P[1][1],min(1,2*c)))]+([(mix(P[1][0],P[2][0],2*c-1),mix(P[1][1],P[2][1],2*c-1))] if c>.5 else []),'1f9d55',10)
        else:txt(243,y,'？',46,'c0392b',b=1,a=c)
    x=900+14*sin(2*g.T);line(x,640,x+60,560,'c98a2b',14);poly([(x-8,652),(x-4,632),(x+10,642)],'3a2a1a');tag(1310,320,'对上了才敢说',mint,410,cue(5),54);tag(1310,480,'对不上就改',coral,410,cue(7),54)


def s19():
    t=1.2+8*during(1,8);f,s=pair_of_sinks(t);txt(330,705,'流得走',50,mint,b=1,a=cue(3));txt(820,705,'流不走',50,coral,b=1,a=cue(5));tag(1310,260,'不是少才不动',ice,410,cue(2),52);tag(1310,390,'流得走才不动',mint,410,cue(4),54);tag(1310,520,'停是会停，太晚',coral,410,cue(6),50);txt(1310,640,'料早就变了',50,ice,b=1,a=cue(8))


GAS, GASD, OXY, OXYD = 'f0a84a', '7d4c12', 'f0625a', '7a231e'


def o2(x,y,s=1.,t=0.,a=1):
    for k in(-1,1):ball(x+k*13*s*cos(t),y+k*13*s*sin(t),15*s,OXY,OXYD,a)


def fuel(x,y,s=1.,t=0.,a=1):
    """Butane drawn as a short four-bead chain."""
    for k in range(4):u=(k-1.5)*19*s;v=7*s*(-1)**k;ball(x+u*cos(t)-v*sin(t),y+u*sin(t)+v*cos(t),13*s,GAS,GASD,a)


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


def s20():
    c=cue(3,.3)
    if cue(3,.05)<.3:
        u=(g.T*.55)%1;d=mix(260,95,min(1,2*u)) if u<.5 else mix(95,260,2*u-1);f=min(1,8*u,8*(1-u));ethane(560-d,390,1.3,0,f);ethyl(560+d,390,1.3,pi,f);txt(560,590,'先得撞上',54,gold,b=1,a=cue(2));return
    lighter(180,690,c,0,2*c);mist(during(3,5),cue(5));tag(1310,250,'几十亿回',gold,380,cue(5),64);txt(1310,330,'一秒，每个分子',42,ice,b=1,a=cue(5));tag(1310,450,'就是不着',coral,380,cue(7),60);qmark(1310,610,150,cue(9,.4))


def poster():
    g.T=1.
    with layer(170,90,1.15):pair_of_sinks(3.)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
