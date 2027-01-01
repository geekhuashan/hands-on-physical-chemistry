"""第 115 集（§11.7 温度对反应速率的影响）原创动画。请从本集目录运行，每镜只用镜内时间。"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from lesson import *
import model as m

PAPER_SHOTS = {3}
from math import atan,log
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


CHL, CHLD, HYD, HYDD, OXY, OXYD = '7fd36a', '2f6b22', 'f1f5f7', '8b979f', 'f0625a', '7a231e'
E = lambda x:2.718281828**x


def ball(x,y,r,q,e,a=1):
    if a>.02:dot(x,y,r,q,a=a);dot(x,y,r,e,4,a=a)


def hand(x,y,r,t,a=1,s=1.):
    """An unpaired electron drawn as an arm with an open hand."""
    if a<.02:return
    t+=.18*sin(6*g.T+x*.01);L=r+34*s;X,Y=x+L*cos(t),y+L*sin(t);line(x+r*.8*cos(t),y+r*.8*sin(t),X,Y,gold,9*s,a)
    for d in(-.7,0,.7):line(X,Y,X+17*s*cos(t+d),Y+17*s*sin(t+d),gold,6*s,a)


def clat(x,y,s=1.,t=None,a=1):
    if t is not None:hand(x,y,34*s,t,a,s)
    ball(x,y,34*s,CHL,CHLD,a)
def hat(x,y,s=1.,t=None,a=1):
    if t is not None:hand(x,y,21*s,t,a,s)
    ball(x,y,21*s,HYD,HYDD,a)
def cl2(x,y,s=1.,t=0.,a=1):
    for k in(-1,1):ball(x+29*k*s*cos(t),y+29*k*s*sin(t),34*s,CHL,CHLD,a)
def h2(x,y,s=1.,t=0.,a=1):
    for k in(-1,1):ball(x+17*k*s*cos(t),y+17*k*s*sin(t),21*s,HYD,HYDD,a)
def hcl(x,y,s=1.,t=0.,a=1):ball(x+38*s*cos(t),y+38*s*sin(t),21*s,HYD,HYDD,a);ball(x,y,34*s,CHL,CHLD,a)


def ray(x,y,X,Y,u,a=1):
    """A light packet travelling from one point to another."""
    if a<.02:return
    t=(X-x,Y-y);L=hypot(*t);c,s=t[0]/L,t[1]/L;p=[(mix(x,X,u)+c*(2*i-60)-s*17*sin(pi*i/60)*sin(i*.7),mix(y,Y,u)+s*(2*i-60)+c*17*sin(pi*i/60)*sin(i*.7)) for i in range(61)];path(p,gold,8,a)


def flash(x,y,r,a,q='fff0a8',n=10):
    if a<.02:return
    for k in range(n):t=2*pi*k/n+.2;line(x+.45*r*cos(t),y+.45*r*sin(t),x+r*cos(t),y+r*sin(t),q,7,a)


def flask(x,y,w,h,a=1,q=GLASS):
    """A stoppered bottle."""
    if a<.02:return
    P=[(x+w/2-50,y),(x+w/2-50,y+46),(x,y+110),(x,y+h),(x+w,y+h),(x+w,y+110),(x+w/2+50,y+46),(x+w/2+50,y)]
    poly(P,'123a4d',a=.8*a);path(P+[P[0]],q,7,a);box(x+w/2-44,y-36,88,52,'b9855a',8,a=a)


SITES=spots(18,26,205,300,630,340,88)


def jar(v,a=1,lit=True):
    """Hydrogen and chlorine; v is how far the change has spread from the spot hit by light."""
    flask(150,150,740,560,a);R=sorted(range(26),key=lambda k:hypot(SITES[k][0]-330,SITES[k][1]-400))
    for n,k in enumerate(R):
        x,y=SITES[k];dx,dy=wob(k,6);c=clamp(v*27-n);t=.5*g.T*(1 if k%2 else -1)+k
        if c<.5:(cl2 if k%2 else h2)(x+dx,y+dy,.78,t,a)
        else:hcl(x+dx,y+dy,.78,t,a)
        if 0<c<1:flash(x+dx,y+dy,62,a*(1-abs(2*c-1)))


def person(x,y,q,a=1,walk=0.,s=.8):
    if a<.02:return
    with layer(x,y,s,opacity=a):
        k=sin(9*g.T+x*.05)*walk
        for d in(-1,1):line(0,-62,d*(12+14*k),0,'31556a',15)
        line(0,-66,0,-124,q,34);dot(0,-164,24,'f0c6a4');path([(24*cos(t),-168+24*sin(t)) for t in [pi+pi*i/10 for i in range(11)]],'3a2a24',9)


def bump(u,h=300.,d=0.):
    """Side view of the barrier: u 0..1, height in pixels; the far side ends d lower."""
    return h*E(-((u-.5)/.15)**2)-d*(1/(1+E(-22*(u-.55))))


def barrier(X,Y,W,h,q=gold,a=1,d=0.,w=11,upto=1.):path([(X+W*k/80,Y-bump(k/80,h,d)) for k in range(int(80*upto)+1)],q,w,a)


def bead(X,Y,W,h,u,q=mint,a=1,d=0.,r=22):
    e=.004;dx=2*e*W;dy=-(bump(u+e,h,d)-bump(u-e,h,d));L=hypot(dx,dy);ball(X+W*u+r*1.2*dy/L,Y-bump(u,h,d)-r*1.2*dx/L,r,q,'0c3a34',a)


def wall(x,y,w,h,a=1):
    if a<.02:return
    with layer(opacity=a):
        box(x,y-h,w,h,'a9694a',4)
        for r in range(int(h/38)+1):
            Y=y-r*38;line(x,Y,x+w,Y,'6d3f2a',4)
            if r<int(h/38):
                X=x+(w*.33 if r%2 else w*.66);line(X,Y,X,Y-38,'6d3f2a',4)


def climb(t,hot,a=1):
    """A wall, and somebody getting over it."""
    X,Y=120,640;box(60,120,500,560,'6b3b1f' if hot else '17405f',18,a=.45*a);wall(X+165,Y,90,330,a);line(70,Y,550,Y,'8ea2ac',7,a)
    u=(t/3.2)%1
    if u<.3:x,y=mix(100,X+130,u/.3),Y
    elif u<.5:x,y=X+130,mix(Y,Y-330,(u-.3)/.2)
    elif u<.66:x,y=mix(X+130,X+300,(u-.5)/.16),Y-330-30*sin(pi*(u-.5)/.16)
    elif u<.8:x,y=X+300,mix(Y-330,Y,(u-.66)/.14)
    else:x,y=mix(X+300,530,(u-.8)/.2),Y
    person(x,y,coral if hot else ice,a*min(1,10*u,10*(1-u)),1,.72)
    if hot:
        for k in range(8):z=2*pi*k/8+.3*g.T;line(480+50*cos(z),185+50*sin(z),480+68*cos(z),185+68*sin(z),gold,7,a)
        dot(480,185,38,gold,a=a)
    else:
        for k in range(9):x=80+53*k+12*sin(g.T+k);y=140+(k*71+70*g.T)%480;dot(x,y,7,'eaf6ff',a=a*.9)


def thermo(x,y,h,v,a=1):
    box(x-22,y,44,h,'0c2533',22,a=a);box(x-22,y,44,h,GLASS,22,6,a=a);H=(h-30)*mix(.25,.9,v);box(x-10,y+h-H,20,H,coral,8,a=a);dot(x,y+h+22,40,coral,a=a);dot(x,y+h+22,40,GLASS,5,a=a)


def o2(x,y,s=1.,a=1):
    for k in(-1,1):ball(x+26*k*s,y,31*s,OXY,OXYD,a)


JUICE,PALE='b5215f','f3c9d3'


def blend(p,q,k):return ''.join(f'{int(mix(int(p[i:i+2],16),int(q[i:i+2],16),clamp(k))):02x}' for i in(0,2,4))
def left(day,c):return E(-log(1/.8)/5*day*{8:1.,6:5/6.389,4:5/8.194}[c])


def bottle(x,y,w,h,share,a=1):
    """A juice bottle whose colour follows the share of pigment left."""
    if a<.02:return
    q=blend(PALE,JUICE,(share-.55)/.45)
    with layer(opacity=a):
        box(x+w*.3,y-46,w*.4,44,'d8dee2',8);n=x+w*.34;m=x+w*.66
        P=[(n,y),(n,y+50),(x+10,y+110),(x,y+150),(x,y+h-14),(x+16,y+h),(x+w-16,y+h),(x+w,y+h-14),(x+w,y+150),(x+w-10,y+110),(m,y+50),(m,y)]
        poly(P,'14384a');S=[(x+6+(w-12)*i/20,y+125+4*sin(2.4*g.T+i*.6)) for i in range(21)];poly(S+[(x+w-6,y+h-16),(x+w-18,y+h-5),(x+18,y+h-5),(x+6,y+h-16)],q);path(P+[P[0]],GLASS,7);line(x+24,y+170,x+24,y+h-50,'ffffff',7,.35)


def gauge(x,y,h,share,a=1,mark=True):
    """Pigment left; full scale is the starting amount."""
    box(x,y,58,h,'0c2533',6,a=a);box(x,y+h*(1-share),58,h*share,JUICE,4,a=a);box(x,y,58,h,GLASS,6,5,a=a)
    if mark:dash(x-16,y+h*.2,x+74,y+h*.2,gold,6,a)


def two(day,ends=False):
    d8=min(day,5) if ends else day
    for x,c,d,q in((110,8,d8,coral),(590,4,day,ice)):
        s=left(d,c);bottle(x,190,210,440,s);gauge(x+255,220,410,s);txt(x+130,690,f'{c} ℃',56,q,b=1)
    txt(365+36,180,'八成',40,gold,-1,b=1)


def s01():
    d=5*during(3,5);two(d);tag(1310,210,f'第 {int(d+.02)} 天','ffffff',340,1,64);tag(1310,360,'掉了两成',coral,360,cue(6),58);tag(1310,490,'还没掉到',ice,360,cue(8),58);qmark(1310,640,130,cue(10,.4))


def clock(x,y,r,t,a=1):
    dot(x,y,r,'f4efe0',a=a);dot(x,y,r,'6d5630',7,a=a)
    for k in range(12):z=pi*k/6;line(x+.82*r*cos(z),y+.82*r*sin(z),x+.92*r*cos(z),y+.92*r*sin(z),'6d5630',4,a)
    z=2*pi*t-pi/2;line(x,y,x+.72*r*cos(z),y+.72*r*sin(z),'b5402a',7,a);z=2*pi*t/12-pi/2;line(x,y,x+.45*r*cos(z),y+.45*r*sin(z),'3a2a24',9,a)


def pot(x,y,a=1):
    for k in range(3):path([(x+60+90*k+14*sin(i*.5+3*g.T+k),y-60-i*7) for i in range(13)],'ffffff',7,.35*a)
    box(x,y,300,190,'8fa0aa',18,a=a);box(x-12,y-16,324,26,'c9d3d8',10,a=a);box(x+128,y-42,44,28,'4b5a63',8,a=a);line(x-46,y+50,x,y+50,'4b5a63',20,a);line(x+300,y+50,x+346,y+50,'4b5a63',20,a)
    for k in range(7):X=x+30+40*k;h=30+12*sin(7*g.T+k*2);poly([(X-13,y+246),(X,y+246-h),(X+13,y+246)],coral,a=a)
    line(x-20,y+248,x+320,y+248,'4b5a63',10,a)


def s02():
    pot(130,280,1);txt(280,600,'锅里 117 ℃',50,coral,b=1);clock(280,375,62,.17*min(1,during(1,3)*1.01));txt(280,670,'10 分钟',54,gold,b=1,a=cue(3))
    a=max(.25,cue(4));bottle(720,210,190,318,1,a);txt(815,600,'屋里 17 ℃',50,ice,b=1,a=a);clock(985,375,62,g.T*.9,a);txt(815,670,'?',62,gold,b=1,a=cue(6))
    for i,(t,y) in enumerate((('100 分钟',230),('1 整天',370),('7 天',510))):tag(1310,y,t,'ffffff',360,cue(7+i),60)
    qmark(1310,645,110,cue(10,.4))


def wheel(x,y,r,t,q=gold,a=1,ink='0c2533'):
    if a<.02:return
    P=[]
    for k in range(40):
        for f,R in((0,r),(.25,r*1.16),(.5,r*1.16),(.75,r)):
            if k<10:z=t+2*pi*(k+f)/10;P.append((x+R*cos(z),y+R*sin(z)))
    poly(P,q,a=a);dot(x,y,r*.5,ink,a=.5*a);line(x,y,x+r*.9*cos(t),y+r*.9*sin(t),ink,7,a)


def s03():
    def right():
        v=.5+.45*sin(.9*g.T);thermo(950,230,300,v);wheel(1230,400,110,2.0*g.T-1.6*cos(.9*g.T),'d8922b',1,'fdf6e6');txt(1160,650,'热一点，快多少',50,'8a4a28',b=1,a=cue(4))
    signpost('§11.7','温度对反应速率','第六版下册　第 206–213 页','',right)


def s04():
    v=ease(cue(2,1.2));thermo(210,170,400,mix(.35,.6,v));txt(300,330,'+10 ℃',56,coral,-1,b=1,a=cue(2));wheel(590,250,70,1.6*g.T,ice);txt(590,385,'原来',46,ice,b=1)
    c=cue(3)
    for k in range(4):
        a=c*(1 if k<2 else .55);wheel(480+170*k,540,62,1.6*g.T*(2 if k<2 else 4)+k,gold,a)
    txt(735,665,'2 到 4 倍',60,gold,b=1,a=c);tag(1310,260,'每热 10 ℃',coral,380,cue(2),58);tag(1310,410,'翻 2 到 4 倍',gold,380,c,58);tag(1310,560,'估一估够用',ice,380,cue(5),56)


def s05():
    Y=630;n=(1 if cue(2)>.3 else 0)+(1 if cue(4)>.3 else 0);n=n+8*during(6,8) if cue(6,.1)>.05 else n
    for k in range(11):
        a=clamp(n-k+1);x=80+88*k;h=440*.5**k
        if a>.02:box(x,Y-h,66,h,gold if k==0 else mint,3,a=a)
        if k in(0,1,2,10):txt(x+33,Y+42,f'{117-10*k}',38,coral if k==0 else ice,b=1,a=a)
        if n<9.9 and (0<a<1 or k==int(n+.001)):arr(x-45,Y-h*1.9-25,x+12,Y-h-22,coral,6,.9*a if k else 0)
    line(70,Y,1040,Y,GLASS,7);txt(1085,Y,'℃',38,g.sub);txt(700,240,'每级砍一半',54,gold,b=1,a=cue(3));tag(1310,280,'慢一半','ffffff',360,cue(3),60);tag(1310,420,'再慢一半','ffffff',360,cue(5),60);tag(1310,570,f'砍 {max(2,int(n+.02))} 回',coral,360,cue(7),66)


def s06():
    k=10*during(1,2);n=2**int(k+.02);txt(560,210,f'2 × 2 × … × 2',60,ice,b=1,a=1-.6*cue(3));txt(560,330,f'{n}',130,gold,b=1);txt(560,425,'慢这么多倍',44,g.sub,a=cue(2))
    w=900*(1-cue(5,.5));v=during(3,6)
    for i in range(7):
        a=clamp(v*7.5-i);x=110+132*i
        if a>.02:box(x,500,112,130,'f4efe0',10,a=a);box(x,500,112,34,coral,8,a=a);txt(x+56,588,str(i+1),56,'3a2a24',b=1,a=a)
    tag(1310,260,'10 分钟',ice,360,cue(3),62);txt(1310,345,'× 1024',48,g.sub,b=1,a=cue(4));tag(1310,440,'10240 分钟',gold,390,cue(4),56);tag(1310,590,'7 天',coral,360,cue(6),84)


def bounce(k,x,y,w,h,v):
    R=Random(k*7+3);t=(g.T+8)*v;a,b=R.uniform(150,240),R.uniform(120,210);p=abs((R.random()*2+a*t/w)%2-1);q=abs((R.random()*2+b*t/h)%2-1);return x+30+(w-60)*p,y+30+(h-60)*q


def s07():
    for j,(x,c,q,t,v) in enumerate(((90,ice,'7cc4ea','20 ℃',1.),(580,coral,'ff9a85','30 ℃',1.017))):
        box(x,150,430,350,'123a4d',14,a=.8);box(x,150,430,350,GLASS,14,7)
        for k in range(11):X,Y=bounce(k,x,150,430,350,v);ball(X,Y,20,q,'1c3a48')
        txt(x+215,545,t,50,c,b=1);L=280*v*cue(4,.8);box(x+140,605,L+.1,38,c,4);txt(x+5,624,'跑多快',40,g.sub,-1,a=cue(4))
    tag(1310,250,'跑快了？','ffffff',360,cue(3),62);tag(1310,400,'才快 1.7%',gold,380,cue(4),62);tag(1310,560,'哪够翻倍',coral,380,cue(5),60)


HOP=[.16,.3,.22,.97,.4,.13,.34,.6,.24,.18,.66,.28,1.02,.37,.2,.45,.15,.31]
def s08():
    v=ease(cue(4,1.2));Y,T=630,300;dash(70,T,1040,T,gold,8,max(.3,cue(1)));txt(75,T-42,'坎',58,gold,-1,b=1);line(70,Y,1040,Y,GLASS,7);up=0
    for k,h in enumerate(HOP):
        H=h*(1+.1*v)+( .47*v if k in(7,10) else 0);top=Y-26-(Y-T+22)*H;over=H>.95;up+=over;j=8*sin(3*g.T+k*1.7);x=105+53*k;line(x,Y,x,top+j+20,'5f8fa8',5,.6);ball(x,top+j-(12 if over else 0),21,gold if over else '7cc4ea','1c3a48')
        if over:glow(x,top+j-12,48,gold,.35)
    thermo(1130,210,300,mix(.4,.62,v));txt(1130,610,f'{20+10*v:.0f} ℃',46,coral,b=1);txt(1360,250,'够得着的',50,gold,b=1,a=cue(2));txt(1360,390,f'{2 if v<.6 else 4}',150,gold,b=1,a=cue(3));tag(1360,570,'翻成 2 倍',coral,330,cue(6),58)


def frame_(x,y,w,h,a,b,A=1):line(x,y,x+w,y,GLASS,7,A);line(x,y,x,y-h,GLASS,7,A);txt(x+w,y+44,a,42,g.sub,1,b=1,a=A);txt(x+18,y-h-10,b,42,g.sub,-1,b=1,a=A)
def grow(u):return E(-3.6*(1/(.45+.55*u)-1))


def s09():
    frame_(90,600,390,410,'温度','快慢');c=cue(1,1.2);path([(90+390*k/50,600-380*grow(k/50)) for k in range(int(50*c)+1)],coral,10) if c>.03 else None
    U=(.3,.5,.7,.85,1.)
    for u in U:dot(90+390*u,600-380*grow(u),14,'ffffff',a=clamp(c*6-5))
    a=max(.2,cue(3));frame_(620,600,410,410,'温度倒过来','快慢取对数',a);f=ease(cue(4,1.3));z=lambda u:(1/(.45+.55*u)-1)/.66;q=lambda u:(620+400*min(1,z(u)),600-380+330*min(1,z(u)))
    if f>.02:arr(500,400,595,400,gold,10,cue(3));[dot(mix(90+390*u,q(u)[0],f),mix(600-380*grow(u),q(u)[1],f),14,gold) for u in U]
    b=cue(5,1.)
    if b>.02:line(*q(1.),mix(q(1.)[0],q(.3)[0],b),mix(q(1.)[1],q(.3)[1],b),gold,9)
    tag(1310,290,'阿伦尼乌斯公式',ice,410,cue(2),50);tag(1310,450,'换个画法','ffffff',360,cue(3),58);tag(1310,600,'成了直线',gold,360,cue(5),60)


def s10():
    frame_(90,600,520,420,'冷','快慢');txt(110,644,'热',42,coral,-1,b=1);a=ease(cue(4,1.3));b=ease(cue(7,1.3));u=.85-.7*(b if cue(7)>.01 else a)
    hi=lambda u:600-(380-330*u);lo=lambda u:600-(215-60*u)
    path([(90,hi(0)),(610,hi(1))],coral,11);path([(90,lo(0)),(610,lo(1))],ice,11,max(.35,cue(6)));txt(330,250,'坎高',50,coral,-1,b=1,a=cue(2));txt(470,390,'坎低',50,ice,-1,b=1,a=max(.35,cue(6)));x=90+520*u;dash(x,600,x,180,gold,6,.8);dot(x,hi(u),16,'ffffff');dot(x,lo(u),16,'ffffff',a=max(.35,cue(6)))
    for X,f,q,t,A in((740,hi,coral,'坎高',1),(900,lo,ice,'坎低',max(.3,cue(6)))):h=(600-f(u))*1.05;box(X,600-h,110,h,q,6,a=A);txt(X+55,644,t,44,q,b=1,a=A)
    line(715,600,1035,600,GLASS,7);tag(1310,290,'越陡坎越高',gold,380,cue(2),58);tag(1310,440,'坎高：窜得凶',coral,390,cue(5),54);tag(1310,590,'坎低：差不多',ice,390,cue(8),54)


def s11():
    frame_(110,600,880,420,'更冷','快慢');X=lambda c:330+(8-c)*125;Yy=lambda c:290+(8-c)*52;c=cue(5,1.)
    for v,i,q in((8,3,coral),(4,4,ice)):a=max(.25,cue(i));line(X(v),600,X(v),Yy(v),q,5,.5*a);ball(X(v),Yy(v),20,q,'0c2533',cue(i));txt(X(v),644,f'{v} ℃',46,q,b=1,a=a)
    if c>.02:
        d=lambda k:(X(9.2)+(X(3.)-X(9.2))*k,Yy(9.2)+(Yy(3.)-Yy(9.2))*k);line(*d(0),*d(c),gold,10)
    r=cue(6)
    if r>.02:dash(X(6),600,X(6),mix(600,Yy(6),r),mint,7);txt(X(6),644,'6 ℃',50,mint,b=1,a=r);e=cue(7);dash(X(6),Yy(6),mix(X(6),115,e),Yy(6),mint,7,e);dot(X(6),Yy(6),20,mint,a=r);txt(180,Yy(6)-42,'读出来',48,mint,-1,b=1,a=e)
    tag(1310,290,'量 2 回',gold,340,cue(4),62);tag(1310,440,'中间的读出来',mint,400,cue(7),54);glow(X(8)+((g.T*.3)%1)*(X(4)-X(8)),Yy(8)+((g.T*.3)%1)*208,36,gold,.6*c)


def decay(x0,y0,w,h,d,c,q,wd=9,a=1):path([(x0+w*(d*k/40)/10,y0-h*(left(d*k/40,c)-.65)/.35) for k in range(41)],q,wd,a)


def s12():
    X,Y,W,H=120,600,880,410;frame_(X,Y,W,H,'天数','颜色还剩');y8=Y-H*.15/.35;dash(X,y8,X+W,y8,gold,7);txt(X+W-10,y8-38,'八成',46,gold,1,b=1);R=[(8,5.,coral,1),(6,6.39,mint,cue(2,1.4)),(4,8.19,ice,cue(4,1.6))]
    for c,d,q,k in R:
        if k>.02:
            e=9.6*k;decay(X,Y,W,H,e,c,q);a=clamp((e-d)*3);x=X+W*d/10;dot(x,y8,17,'ffffff',a=a);line(x,y8,x,Y,q,5,.7*a);txt(x-(8 if c==8 else 0),Y+44,f'{d:.1f}' if c<8 else '5',50,q,b=1,a=a)
    glow(X+W*((g.T*1.1)%5)/10,Y-H*(left((g.T*1.1)%5,8)-.65)/.35,34,coral,.6)
    for y,t,q,a in((240,'8 ℃：5 天',coral,1),(390,'6 ℃：6 天多',mint,cue(3)),(540,'4 ℃：8 天多',ice,cue(5))):tag(1310,y,t,q,400,a,56)
    txt(1310,640,'设坎高 80 kJ/mol',36,g.sub,a=cue(3))


def s13():
    X,Y=170,610;px=lambda T:X+40+780*(1000/T-.35)/2.5;py=lambda T:150+105*(1000/T-.35)/.75*.0+ (Y-150-70)*(1000/T-.35)/2.5+20+0*T
    line(X,Y,X+880,Y,GLASS,7);line(X,Y,X,140,GLASS,7);txt(X+18,140,'快慢',42,g.sub,-1,b=1);path([(px(2400),py(2400)),(px(352),py(352))],gold,11);txt(X+30,Y+48,'热',46,coral,b=1);txt(X+870,Y+48,'冷',46,ice,b=1)
    for a_,b_,q,i,t in((376,463,ice,4,'+87 度'),(1000,2000,coral,6,'+1000 度')):
        c=cue(i,.9);m=max(.25,cue(i-1))
        for T in(a_,b_):dash(px(T),Y,px(T),py(T),q,5,m);dash(X,py(T),px(T),py(T),q,4,.6*m);dot(px(T),py(T),14,'ffffff',a=m)
        y1,y2=py(a_),py(b_);box(X-46,y2,26,y1-y2,q,4,a=m);txt(X-82,(y1+y2)/2,'×2',44,q,b=1,a=m)
        if c>.02:arr(px(a_),Y-26,mix(px(a_),px(b_),c),Y-26,q,8);txt((px(a_)+px(b_))/2+(0 if i==4 else 210),Y+48 if i==4 else 250,t,50,q,b=1,a=c)
        u=(g.T*.6)%1;dot(mix(px(a_),px(b_),u),mix(py(a_),py(b_),u),10,q,a=m)
    tag(1310,280,'冷的：87 度',ice,400,cue(4),58);tag(1310,430,'热的：1000 度',coral,400,cue(6),56);txt(1310,560,'都是快一倍',52,gold,b=1,a=cue(2));txt(1310,650,'重绘自图 11.7',34,g.sub)


def s14():
    hot=ease(cue(2,.9))*(1-ease(cue(4,.9)));cold=ease(cue(4,.9));s=.5+.3*hot-.3*cold;L=14*s
    for x,t,q in((90,'坎高的',coral),(770,'坎低的',ice)):path([(x,470),(x,650),(x+260,650),(x+260,470)],GLASS,9);txt(x+130,705,t,50,q,b=1)
    for k in range(14):
        a=clamp(L-k);b=clamp(14-L-(13-k))
        for A,x0,q,i in((a,90,coral,k),(b,770,ice,13-k)):
            if A>.02:ball(x0+38+46*(i%5),622-46*(i//5)-70*(1-A),20,q,'1c3a48',A)
    box(455,160,210,130,'f0b84a',14);txt(560,225,'原料',54,'3a2a24',b=1)
    for x,y,q,w in((280,440,coral,s),(840,440,ice,1-s)):arr(560+(-70 if x<500 else 70),310,x,y,q,8+26*w)
    for k in range(5):u=(g.T*.6+k/5)%1;R=(k*.37)%1<s;dot(mix(520 if R else 600,280 if R else 840,u),mix(310,440,u),11,'ffffff',a=min(1,6*u,6*(1-u)))
    thermo(560,370,200,.5+.38*hot-.38*cold);tag(1310,260,'热：坎高占便宜',coral,420,cue(3),50);tag(1310,410,'冷：坎低占便宜',ice,420,cue(5),50);tag(1310,570,'火候挑产物',gold,400,cue(6),58)


SIX=[lambda u:.03+.9*(1/(1+E(-16*(u-.45)))),lambda u:.25+.68*u**2.2,lambda u:.14+.03*u+.8*clamp((u-.55)/.14)**4,lambda u:.25+.68*(1-((u-.52)/.52)**2),lambda u:.25+28*(u**3/3-.47*u*u+.1584*u),lambda u:.92-.7*u]
def mini(i,x,y,w,h,c,q,wd=7,a=1):
    line(x,y,x+w,y,GLASS,5,a);line(x,y,x,y-h,GLASS,5,a);m=.69 if i==2 else 1.
    if c>.03:path([(x+w*m*k/50,y-h*min(.96,SIX[i](m*k/50))) for k in range(int(50*c)+1)],q,wd,a)


def s15():
    v=during(1,2);f=cue(4)
    for i in range(6):
        x=95+325*(i%3);y=375 if i<3 else 660;c=clamp(v*7-i);hi=i==1
        if hi and f>.02:box(x-22,y-235,296,258,gold,12,6,a=f)
        mini(i,x,y,250,205,c,gold if hi and f>.3 else ice,10 if hi and f>.3 else 7,1 if hi else 1-.5*f)
        if c>.9 and (not hi or f<2):u=(g.T*.35+i*.2)%1;m=.69 if i==2 else 1;dot(x+250*m*u,y-205*min(.96,SIX[i](m*u)),10,'ffffff',a=1 if hi else 1-.5*f)
    tag(1310,290,'书上 6 种',ice,360,cue(2),62);tag(1310,450,'这种最常见',gold,380,cue(3),58);txt(1310,580,'一路往上弯',50,gold,b=1,a=f);txt(1310,650,'重绘自图 11.6',34,g.sub)


def enzyme(x,y,r,melt,a=1):
    P=[];
    for k in range(61):z=.5*(1-melt)+(2*pi-1.0*(1-melt))*k/60;R=r*(1+.28*melt*sin(5*z+g.T*2));P.append((x+R*cos(z),y+R*sin(z)))
    poly(P+[(x+r*.1,y)],'7c6cc9',a=a);path(P+[(x+r*.1,y),P[0]],'2e2560',6,a)


def s16():
    c=during(1,2);mini(2,100,620,400,420,c,coral,12);b=cue(2,.4)
    if b>.02:
        X,Y=376,215;poly([(X+(74 if k%2 else 38)*b*cos(pi*k/9+.1*sin(5*g.T)),Y+(74 if k%2 else 38)*b*sin(pi*k/9)) for k in range(18)],coral);poly([(X+(44 if k%2 else 22)*b*cos(pi*k/9),Y+(44 if k%2 else 22)*b*sin(pi*k/9)) for k in range(18)],gold)
    txt(300,670,'炸了',54,coral,b=1,a=cue(2));a=max(.25,cue(3));v=during(3,6);mini(3,620,620,400,420,v,mint,12,a);enzyme(880,500,58,clamp((v-.5)*2.2),a)
    u=v;dot(620+400*u,620-420*min(.96,SIX[3](u)),16,'ffffff',a=cue(3));txt(820,670,'酶：热过头就坏',48,mint,b=1,a=a)
    tag(1310,270,'突然炸',coral,340,cue(2),64);tag(1310,430,'先快后慢',mint,360,cue(6),62);thermo(1310,530,100,.5+.4*sin(.9*g.T))


def s17():
    k1,k2=clamp(during(2,5)*1.35),clamp(during(2,5)*1.35)*.38;k2=min(k2,.5)
    for x,k,t,q,hot in((120,k1,'冷',ice,0),(590,k2,'热',coral,1)):
        flask(x,210,400,420);box(x+12,330,376,290,'a8501e',6,a=.8*k)
        for i,(X,Y) in enumerate(spots(51+hot,9,x+50,350,300,230,80)):
            dx,dy=wob(i,8+8*hot)
            if i%3==0:o2(X+dx,Y+dy,.75,1)
            else:ball(X+dx-14,Y+dy,20,'6aa5e8','1c3a6a');ball(X+dx+14,Y+dy,20,OXY,OXYD)
        txt(x+200,690,t,60,q,b=1)
    tag(1310,250,'变棕色','d98a4a',340,cue(3),62);tag(1310,400,'越热越慢',coral,380,cue(5),66);txt(1310,530,'冷瓶先棕',50,ice,b=1,a=cue(5))


def s18():
    X,Y,W,H=110,610,880,430;line(X,Y,X+W,Y,GLASS,7);line(X,Y,X,Y-H,GLASS,7);txt(X+30,Y+46,'冷',46,ice,b=1);txt(X+W-20,Y+46,'热',46,coral,b=1);f1=lambda u:.93-.8*u**1.1;f2=lambda u:.06+.84*u**1.8;P=lambda f,u:(X+W*u,Y-H*f(u))
    c,d=cue(2,1.3),cue(5,1.3)
    if c>.03:path([P(f1,k/50) for k in range(int(50*c)+1)],ice,11);txt(X+230,Y-H*.93,'最后得多少',48,ice,-1,b=1,a=cue(3))
    if d>.03:path([P(f2,k/50) for k in range(int(50*d)+1)],coral,11);txt(X+W-165,Y-H*.93,'来得多快',48,coral,1,b=1,a=cue(6))
    u=mix(.08,.9,ease(during(2,7)));u=mix(u,.58,ease(cue(8,.8)));x=X+W*u;dash(x,Y,x,Y-H+20,gold,8);dot(x,P(f1,u)[1],17,ice,a=c);dot(x,P(f2,u)[1],17,coral,a=d);txt(x,Y+46,'500 ℃',52,gold,b=1,a=cue(8))
    tag(1310,260,'冷：多，等不起',ice,420,cue(4),50);tag(1310,410,'热：快，得的少',coral,420,cue(7),50);tag(1310,570,'折中挑一个',gold,390,cue(8),58)


def s19():
    d=8.19*during(1,3);two(d,True);txt(505,410,'5 天',60,coral,b=1,a=clamp((d-5)*3));txt(985,410,'8 天',60,ice,b=1,a=cue(3))
    txt(1310,215,'够得着坎的',50,gold,b=1,a=cue(5));n=mix(5,3,cue(6));line(1150,420,1470,420,GLASS,6,cue(5));dash(1150,300,1470,300,gold,6,cue(5))
    for k in range(5):a=clamp(n-k)*cue(5);ball(1190+60*k,mix(385,275,a)+5*sin(3*g.T+k),19,gold if a>.5 else '7cc4ea','1c3a48',cue(5))
    tag(1310,520,'少了一小撮',ice,380,cue(6),58);txt(1310,640,'坏的只走一条路',46,g.sub,b=1,a=cue(8))


def s20():
    hot=cue(7,.3) if cue(4)>.9 else .5-.5*cos(pi*clamp(during(3,4)*2));climb(g.T,hot>.5);dash(80,310,545,310,GLASS,5,1);a=max(.3,cue(5));barrier(620,640,440,300,gold,a);u=(g.T*.35)%1;bead(620,640,440,300,u,mint,a*min(1,8*u,8*(1-u)));txt(310,715,'冷天' if hot<.5 else '热天',50,ice if hot<.5 else coral,b=1);txt(840,705,'分子的坎',50,gold,b=1,a=a);txt(840,270,'?',90,coral,b=1,a=cue(8))
    tag(1310,230,'墙一样高',ice,400,cue(4),58);tag(1310,400,'分子的坎呢',gold,400,cue(5),58);qmark(1310,590,160,cue(8,.4))


def poster():
    g.T=1.
    for x,c,d,q in((150,8,5,coral),(640,4,5,ice)):bottle(x,180,250,470,left(d,c)*(.85 if c==8 else 1));txt(x+125,710,f'{c} ℃',64,q,b=1)
    qmark(1290,420,260,1)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
