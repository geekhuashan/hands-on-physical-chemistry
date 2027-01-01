"""第 124 集（§12.6 快速反应）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


LOWC = '5db2ff'
INK, CLEAR, GEN = '2f6fe0', 'cfe6f2', lambda t:2.718281828**(-.8*t)
RED, BLUE, CLOTH, PALE = 'ff5a4d', '4d8dff', 'c62f35', 'f0c9c4'


def pick(a,b,k):
    """Blend two hex colours."""
    k=clamp(k);return ''.join(f'{int(mix(int(a[i:i+2],16),int(b[i:i+2],16),k)):02x}' for i in(0,2,4))


def glass(x,y,w,h,left,a=1,level=.72):
    """A tumbler of ink water; left is the share of colour that remains."""
    with layer(opacity=a):
        t=y+h*(1-level);s=10*(1-level);q=pick(CLEAR,INK,left);poly([(x+s,t+3*sin(2*g.T)),(x+w-s,t-3*sin(2*g.T)),(x+w-14,y+h-6),(x+14,y+h-6)],q,a=.45+.5*left);path([(x-6,y),(x+12,y+h),(x+w-12,y+h),(x+w+6,y)],GLASS,8)


def phone(x,y,s=1.,a=1,left=None,tag_='',dark=False):
    """A phone filming the glass; left None shows a black screen."""
    if a<.02:return
    with layer(x,y,s,opacity=a):
        box(-105,-190,210,380,'20282d',26);box(-105,-190,210,380,'c9d3d8',26,6);box(-90,-165,180,300,'050b10' if left is None else '12303d',8)
        if left is not None:glass(-50,-80,100,150,left);dot(-66,-142,9,RED)
        elif not dark:
            for k in range(8):t=2*pi*k/8;dot(28*cos(t),-15+28*sin(t),5,'ffffff',a=((k/8-g.T)%1))
        dot(0,160,16,RED,3);txt(0,112,tag_,34,'ffffff',b=1)


def s01():
    p=cue(2,.8);t=max(0,during(3,7))*3.2 if cue(3,.1)>.02 else 0;left=GEN(t)
    glass(200,250,330,410,left);d=p*(1-cue(3,.5))
    if d>.02:
        with layer(560,250,1.,.9,opacity=d):glass(-70,-150,140,170,0,1,.6)
        path([(440,250),(420,300),(405,390)],CLEAR,14,d)
    a=cue(4,.7);on=cue(6,.4)>.5;phone(mix(1100,860,a),420,1.25,a,left if on else None)
    if on:txt(860,705,'头一帧',46,ice,b=1,a=cue(6))
    txt(365,705,'蓝水',46,INK if left>.5 else CLEAR,b=1);qmark(1290,420,210,cue(7,.4))


def s02():
    phone(330,390,1.25,1,GEN(.5));txt(330,670,'晚半秒',50,ice,b=1);txt(560,390,'2/3',90,INK,b=1,a=cue(2));a=cue(3)
    phone(840,390,1.25,.3+.7*a,None,'',True);txt(840,390,'?',150,gold,b=1,a=a);txt(840,670,'晚一秒',50,gold,b=1,a=a)
    for k,t in enumerate(('三成多','四成多','五成多')):tag(1240,230+150*k,t,ice,360,.2+.8*cue(4+k,.4),62)
    qmark(1470,380,150,cue(7,.4))


def watch(x,y,r,turn,q='3f2b14',f='fffdf5',hand_='c0392b'):
    box(x-16,y-r-38,32,34,q,6);dot(x,y,r,f);dot(x,y,r,q,9)
    for k in range(12):t=pi*k/6;line(x+(r-24)*sin(t),y-(r-24)*cos(t),x+(r-12)*sin(t),y-(r-12)*cos(t),q,5)
    line(x,y,x+(r-34)*sin(turn),y-(r-34)*cos(turn),hand_,9);dot(x,y,10,q)


def s03():
    def right():
        watch(1190,450,130,g.T*5);txt(1190,660,'手跟不上',54,'8a4a28',b=1,a=cue(5,.5,.2))
        for k in range(3):line(960-30*k,400+50*k,1030-30*k,400+50*k,'b8a982',8,.5+.5*sin(6*g.T+k))
    signpost('§12.6 *','快速反应的几种测试手段','第六版下册　第 283–287 页','',right)


def s04():
    W=900;x=180;L=[1.];n=5;cu=(cue(3,.8),cue(5,.8),cue(6,.5),cue(6,1.),cue(7,.7))
    for k in range(5):L.append(L[-1]*2/3)
    for k in range(5):
        y=190+104*k;a=1 if k==0 else cu[k-1];
        if a<.02:continue
        box(x,y-36,W*L[k],72,INK,6,a=a);c=cu[k] if k<4 else cu[4]
        if c>.02:w=W*(L[k]-L[k+1]);box(x+W*L[k+1],y-36,w,72,'0b2431',0,a=.85*c);box(x+W*L[k+1],y-36,w,72,coral,0,5,a=c)
        txt(x-20,y,f'{.5*k:g} s',42,ice,1,b=1,a=a)
    txt(x+W*5/6,190,'去掉 1/3',46,coral,b=1,a=cue(3));txt(x+W*5/9+8,294,'又去 1/3',42,coral,b=1,a=cue(5))
    tag(1310,420,'越去越少',coral,380,cue(7),58);txt(x+W/3,190,'剩下的',46,'ffffff',b=1,a=cue(3))


def s05():
    X0,Y0=200,620;S=330;H=400;line(X0,Y0,X0+760,Y0,ALLOY,6);line(X0,Y0,X0,Y0-430,ALLOY,6);txt(X0+380,Y0+92,'晚了多久',44,ice,b=1);txt(X0+14,165,'还剩多少',44,ice,-1,b=1)
    v=max(cue(1,1.6),.15);n=int(60*v);path([(X0+2.2*S*i/60,Y0-H*GEN(2.2*i/60)) for i in range(n+1)],INK,11);dash(X0,Y0-H/2,X0+760,Y0-H/2,coral,4,cue(5));txt(X0+750,Y0-H/2-34,'一半',44,coral,1,b=1,a=cue(5))
    for t,i,s in((.5,1,'67%'),(1.,2,'45%')):
        a=cue(i,.6);X=X0+S*t;Y=Y0-H*GEN(t);line(X,Y0,X,Y,gold,6,a);dot(X,Y,17,gold,a=a);txt(X+26 if t<1 else X-16,Y-36 if t<1 else Y+62,s,54,gold,-1 if t<1 else 1,b=1,a=a);txt(X,Y0+38,('0.5 s' if t<1 else '1 s'),40,ice,b=1,a=a)
    txt(1290,250,'2/3 × 2/3',70,ice,b=1,a=cue(1));tag(1290,390,'四成多',gold,400,cue(4),84);tag(1290,560,'一半早没了',coral,420,cue(6),58)


def s06():
    a=cue(2,.6);x=170
    for k in range(7):
        u=clamp(cue(2,.8)*1.6-.08*k);bx=300+90*k;up=1-clamp(cue(3,.4)*2);d=46*(1-ease(u))+12;dot(bx-d,250,20,coral);txt(bx-d,250,'+',30,'ffffff',b=1,a=up);dot(bx+d,250,22,BLUE);txt(bx+d,250,'−',30,'ffffff',b=1,a=up)
    txt(1180,250,'碰上就成',50,mint,b=1,a=cue(3))
    v=cue(4,2.2);txt(x,400,'搅匀',48,ice,-1,b=1,a=max(.3,cue(4)));box(x+150,370,1000*v+.1,62,'3f83a8',6);txt(x+1180,401,'半秒',48,ice,-1,b=1,a=cue(4))
    with layer(1400,620,1,.35*sin(5*g.T)*cue(4)):line(0,-120,0,50,'c9d3d8',12)
    txt(x,530,'反应',48,mint,-1,b=1,a=max(.3,cue(5)));box(x+150,500,5,62,mint,0,a=cue(5));txt(x+180,531,'不到千分之一秒',46,mint,-1,b=1,a=cue(5));tag(620,660,'还没搅匀，就完事了',coral,640,cue(6),54)


def tube(x0,x1,y,h,a=1,flow=1.):
    """Two jets meet at x0; the colour fades along the tube."""
    with layer(opacity=a):
        n=40
        for k in range(n):X=x0+(x1-x0)*k/n;box(X,y-h/2,(x1-x0)/n+1,h,pick(CLEAR,INK,2.718281828**(-3.2*k/n)),0,a=.85)
        poly([(x0-190,y-150),(x0-130,y-170),(x0+26,y-h/2),(x0,y)],INK,a=.85);poly([(x0-190,y+150),(x0-130,y+170),(x0+26,y+h/2),(x0,y)],CLEAR,a=.8)
        line(x0+26,y-h/2,x1,y-h/2,GLASS,6);line(x0+26,y+h/2,x1,y+h/2,GLASS,6);path([(x0-130,y-170),(x0+26,y-h/2)],GLASS,6);path([(x0-130,y+170),(x0+26,y+h/2)],GLASS,6);path([(x0-190,y-150),(x0-8,y),(x0-190,y+150)],GLASS,6)
        for k in range(12):u=(g.T*.5*flow+k/12)%1;dot(x0+20+(x1-x0-30)*u,y+(h/2-16)*sin(k*2.4),5,'ffffff',a=.7)
        for k in range(4):
            u=(g.T*.9+k/4)%1;dot(x0-155+150*u,y-155+150*u,6,'ffffff',a=.8);dot(x0-155+150*u,y+155-150*u,6,'ffffff',a=.8)


def ruler(x,y,w,n,a=1,unit='cm'):
    with layer(opacity=a):
        box(x,y,w,58,'f0d9a0',4);box(x,y,w,58,'8a6a2c',4,4)
        for k in range(n*5+1):X=x+10+(w-20)*k/(n*5);line(X,y,X,y+(26 if k%5==0 else 14),'5a4210',4 if k%5==0 else 2)


def s07():
    tube(330,1180,340,90,max(cue(2,.6),.25));ruler(356,440,824,8,cue(6))
    a=cue(4);arr(370,250,1150,250,ice,10,a);txt(760,205,'越远，越晚',50,ice,b=1,a=cue(5))
    txt(160,560,'两股水',46,ice,b=1,a=cue(2));b=cue(7)
    if b>.02:
        with layer(0,0,opacity=b):watch(1380,370,92,g.T*3,'c9d3d8','12303d',gold)
        txt(1380,530,'就是一只表',48,gold,b=1,a=b)
    tag(760,620,'尺子量远近',gold,440,cue(6),54)


def s08():
    tube(250,1230,300,90);ruler(276,400,954,8,1);v=during(2,5)*7.9 if cue(2,.1)>.02 else 0;k=min(7,int(v));X=286+934/8*(k+ease(clamp((v-k)*2)))
    poly([(X-22,215),(X+22,215),(X,252)],gold);line(X,252,X,400,gold,5)
    for j in range(9):txt(286+934*j/8,486,str(j),40,ice,b=1)
    txt(1290,486,'cm',40,ice,b=1)
    for j in range(9):txt(286+934*j/8,550,str(j),40,gold,b=1,a=cue(3) if j<2 else clamp(cue(3)*2-.1*j))
    txt(1290,550,'ms',40,gold,b=1,a=cue(3));txt(470,660,'一秒流十米',50,ice,b=1,a=cue(1));tag(1010,660,'1 cm 就是 1 ms',gold,500,cue(3),54)


def pool(x,y,w,h,right,a=1,rate=.35,n=24,seed=9):
    """A pool of two forms that keep changing into each other; right is the share of the gold form."""
    with layer(opacity=a):
        box(x,y,w,h,'123a4d',14,a=.8);box(x,y,w,h,GLASS,14,6)
        for k,(X,Y) in enumerate(spots(seed,n,x+44,y+44,w-88,h-88,64)):
            dx,dy=wob(k,7);ph=int(g.T*rate+k*.618);on=((k*7+ph*5)%n)<right*n-.01;dot(X+dx,Y+dy,20,gold if on else BLUE);dot(X+dx,Y+dy,20,'173043',3)


def s09():
    a=cue(3,.7);tube(210,620,360,70,1-a) if a<.98 else None
    if a<.5:line(260,230,560,490,coral,14,cue(2));line(560,230,260,490,coral,14,cue(2))
    if a>.02:
        pool(140,190,640,420,.5,a);b=cue(5)
        arr(900,340,1120,340,mint,14,b);arr(1120,420,900,420,coral,14,b);txt(1010,285,'12 个来',46,mint,b=1,a=b);txt(1010,480,'12 个回',46,coral,b=1,a=b)
    txt(460,670,'先站稳',52,ice,b=1,a=cue(4));tag(1330,250,'不混了',gold,320,a,60);txt(1330,420,'再动手',52,ice,b=1,a=cue(6))


def s10():
    t=during(1,6) if cue(1,.05)>.02 else 0;J=.16;F=lambda s:.3 if s<J else .7-.4*2.718281828**(-(s-J)*6.)
    now=F(t);pool(110,200,470,400,now,1);h=1 if t>J else 0
    box(600,250,34,300,'c9d3d8',17);box(608,258,18,284,'0b2431',9);box(608,542-(90+130*h),18,90+130*h,coral if h else LOWC,9);dot(617,566,30,coral if h else LOWC)
    X0,W=720,760
    for Y,H,tt,q in((320,110,'温度',coral),(640,230,'金色的占多少',gold)):
        line(X0,Y,X0+W,Y,ALLOY,5);line(X0,Y,X0,Y-H-20,ALLOY,5);txt(X0+12,Y-H-40,tt,42,q,-1,b=1)
    m=int(100*t)+1;path([(X0+4+W*i/100,320-(30 if i/100<J else 95)) for i in range(m)],coral,9);path([(X0+4+W*i/100,640-230*F(i/100)) for i in range(m)],gold,10);dot(X0+4+W*(m-1)/100,640-230*F((m-1)/100),14,'ffffff')
    dash(X0,640-230*.7,X0+W,640-230*.7,mint,4,cue(4));txt(X0+W-6,640-230*.7-30,'新位置',42,mint,1,b=1,a=cue(4));txt(X0+W*.45,600,'这一挪，看得见',44,ice,b=1,a=cue(5))


def s11():
    v=cue(1,2.6);X0,Y0=190,610;f=lambda s:2.718281828**(-s);line(X0,Y0,X0+800,Y0,ALLOY,6);line(X0,Y0,X0,Y0-420,ALLOY,6);txt(X0+14,165,'离新位置还有多远',44,ice,-1,b=1);txt(X0+760,Y0+46,'时间',44,ice,1,b=1)
    H=370;S=250;n=int(60*v)+1;path([(X0+S*3*i/60,Y0-H*f(3*i/60)) for i in range(min(61,n+1))],gold,11)
    for k in range(5):
        s=.5*k
        if v*3>s:line(X0+S*s,Y0-8,X0+S*s,Y0-H*f(s),ALLOY,5,.45)
    a=cue(2,.7);Y=Y0-H*.368;line(X0+S,Y0,X0+S,Y,mint,7,a);dash(X0,Y,X0+S,Y,mint,5,a);dot(X0+S,Y,17,mint,a=a);dash(X0,Y0-H,X0+640,Y0-H,coral,4,a);dash(X0+S,Y,X0+640,Y,coral,4,a);arr(X0+600,Y0-H+4,X0+600,Y-4,coral,12,a);txt(X0+580,(Y0-H+Y)/2,'走掉 63%',50,coral,1,b=1,a=a);txt(X0+S-14,Y+74,'还剩 37%',48,mint,1,b=1,a=a)
    arr(X0+6,Y0+34,X0+S,Y0+34,gold,9,cue(3)) if cue(3)>.02 else None;tag(1300,330,'弛豫时间',gold,420,cue(6),72);txt(1300,440,'τ',100,gold,b=1,a=cue(6))


def s12():
    f=1+1.6*cue(2,.8)*(1-cue(3,.4))+1.6*cue(5,.8);b=1+1.6*cue(3,.8)*(1-cue(4,.4));q=cue(5,.6)
    dot(250,330,62,BLUE);dot(700,330,62,gold);txt(475,210,'来',54,mint,b=1);txt(475,450,'回',54,coral,b=1);arr(335,290,612,290,mint,9*f);arr(615,370,338,370,coral,9*b)
    for k in range(5):
        u=(g.T*.35*f+k/5)%1;dot(mix(330,620,u),268,9,'ffffff',a=.8);u=(g.T*.35*b+k/5)%1;dot(mix(620,330,u),392,9,'ffffff',a=.8)
    L=560/(f+b);box(220,560,L*2,70,gold,8);txt(220,520,'到新位置要多久',44,ice,-1,b=1)
    txt(1260,290,'1/τ = k₁ + k₋₁',66,ice,b=1,a=cue(4));tag(1260,450,'哪边快，都到得早',mint,520,cue(5),52);txt(1260,590,'两边只来回变一个',36,g.sub,a=cue(4))


def halves(x,y,d,a=1,s=1.):
    """One water molecule (d = 0) coming apart into H+ and OH-."""
    if a<.02:return
    with layer(x,y,s,opacity=a):
        dot(-d,0,27,'ff6f5e');dot(-d,0,27,'8c351d',3);dot(-d-24,18,14,'f3f6f8');dot(-d-24,18,14,'7d8a92',2);dot(24+d,18,14,'f3f6f8');dot(24+d,18,14,'7d8a92',2)
        if d>20:txt(-d,0,'−',36,'ffffff',b=1);txt(24+d,-16,'+',34,coral,b=1)


def s13():
    box(120,190,620,420,'15465e',14,a=.8);box(120,190,620,420,GLASS,14,6);box(140,230,22,340,'9fb0b9',4);box(698,230,22,340,'9fb0b9',4);P=spots(6,12,220,250,420,300,104);jump=cue(4,.3)
    for k,(X,Y) in enumerate(P):
        dx,dy=wob(k,7);d=0
        if k in((4,) if jump<.5 else(4,8)) and cue(2)>.02:d=50*abs(sin(1.1*g.T+k))*cue(2)
        halves(X+dx,Y+dy,d)
    txt(430,670,'15 ℃' if jump<.5 else '25 ℃',60,LOWC if jump<.5 else coral,b=1)
    X0,Y0=860,610;line(X0,Y0,X0+600,Y0,ALLOY,6);line(X0,Y0,X0,Y0-400,ALLOY,6);txt(X0+14,170,'散开的有多少',44,ice,-1,b=1);v=during(4,6) if cue(4,.05)>.02 else 0;F=lambda s:90 if s<.1 else 90+210*(1-2.718281828**(-(s-.1)*5));m=int(60*max(.1,v))+1
    path([(X0+4+580*i/60,Y0-F(i/60)) for i in range(m)],gold,11);dot(X0+4+580*(m-1)/60,Y0-F((m-1)/60),15,'ffffff')
    a=cue(5);XX=X0+4+580*.3;line(XX,Y0,XX,Y0-F(.3),mint,6,a);dash(X0,Y0-300,X0+590,Y0-300,mint,4,cue(4));txt(XX+20,Y0-60,'36 微秒',56,mint,-1,b=1,a=a);txt(X0+300,Y0+56,'课本例 12.2',34,g.sub)


def s14():
    for k in range(4):
        u=(g.T*.7+k*.25)%1;d=120*(1-ease(min(1,u*1.5)));halves(330,230+125*k,d)
    tag(330,690,'碰上就成',mint,400,cue(3),54);line(640,170,640,700,ALLOY,4,.5)
    a=cue(5,.6);t=during(6,7) if cue(6,.1)>.02 else 0;h=11*clamp(t*1.25)
    with layer(opacity=.25+.75*a):
        dot(960,360,150,'12303d');dot(960,360,150,'c9d3d8',9)
        for k in range(12):w=pi*k/6;line(960+124*sin(w),360-124*cos(w),960+138*sin(w),360-138*cos(w),'c9d3d8',6)
        w=2*pi*h/12;line(960,360,960+78*sin(w),360-78*cos(w),gold,13);w=2*pi*h;line(960,360,960+112*sin(w),360-112*cos(w),ice,7);dot(960,360,11,gold)
    halves(1320,360,64*ease(clamp((t-.8)*6)),.25+.75*a,1.5);txt(960,590,f'{h:.0f} 小时',76,gold,b=1,a=a);tag(1300,590,'才散开',coral,300,clamp((t-.8)*6),56)


def flash(x,y,r,a):
    if a<.02:return
    for k in range(12):t=2*pi*k/12+.2;line(x+r*.5*cos(t),y+r*.5*sin(t),x+r*(1+.3*(k%2))*cos(t),y+r*(1+.3*(k%2))*sin(t),'fff3c4',9,a)
    dot(x,y,r*.55,'fff3c4',a=a)


def s15():
    f=cue(2,.2)*(1-cue(3,.5));box(160,360,720,130,'15465e',65,a=.8);box(160,360,720,130,GLASS,65,7);box(200,215,640,56,pick('24404d','fff7d6',f),28);box(200,215,640,56,'c9d3d8',28,5)
    if f>.02:poly([(200,271),(840,271),(860,360),(180,360)],'fff3c4',a=.55*f)
    c=max(0,cue(3,.4))*(1-.9*clamp(during(4,6)*1.05) if cue(4,.05)>.02 else 1)
    for k,(X,Y) in enumerate(spots(8,14,225,390,590,70,40)):
        dx,dy=wob(k,4);b=clamp(c*14-k);z=17*b;dot(X+dx-9-z,Y+dy,14,coral if b>.5 else BLUE);dot(X+dx+9+z,Y+dy,14,coral if b>.5 else BLUE)
    p=cue(5,.6);line(60,425,60+1000*p,425,'9dffb0',9,.75) if p>.02 else None;box(1060,370,90,110,'24404d',10,a=p);box(1060,370,90,110,'c9d3d8',10,5,a=p)
    txt(520,175,'闪光灯',44,ice,b=1,a=cue(2));txt(520,545,'石英管',44,ice,b=1);X0,Y0=1210,610;line(X0,Y0,X0+290,Y0,ALLOY,5,p);line(X0,Y0,X0,Y0-210,ALLOY,5,p);txt(X0+145,Y0+44,'碎片还有多少',38,coral,b=1,a=p)
    t=during(5,6) if cue(5,.05)>.02 else 0
    if t>.01:path([(X0+4+270*i/40,Y0-190*2.718281828**(-2.6*i/40)) for i in range(int(40*t)+2) if i<=40],coral,10)
    tag(520,660,'碎片活不长',coral,420,cue(4),54)


def s16():
    w=mix(360,24,ease(cue(5,1.2)));X0,Y0=180,600;line(X0,Y0,X0+820,Y0,ALLOY,6);line(X0,Y0,X0,Y0-410,ALLOY,6);txt(X0+760,Y0+44,'时间',44,ice,1,b=1)
    box(X0+20,Y0-380,w,378,'fff3c4',0,a=.55);txt(X0+20+(w/2 if w>200 else 0),Y0-410,'闪光',46,'fff3c4',0 if w>200 else -1,b=1)
    D=lambda s:310*2.718281828**(-s/170);s0=20
    for i in range(0,60):
        a=X0+s0+780*i/60;b=X0+s0+780*(i+1)/60;hid=(a-X0-s0)<w-5;line(a,Y0-D(780*i/60),b,Y0-D(780*(i+1)/60),coral if not hid else '8d6a62',11 if not hid else 5,1 if not hid else .5)
    txt(X0+560,Y0-190,'碎片',50,coral,b=1);txt(X0+560,Y0-130,'被盖住了' if w>200 else '露出来了',44,coral if w>200 else mint,b=1,a=cue(2))
    a=cue(4);b=cue(6);txt(1290,250,'灯闪一下',46,ice,b=1,a=cue(3));txt(1290,330,'20 微秒',70,'fff3c4',b=1,a=a);txt(1290,470,'激光',46,ice,b=1,a=cue(5));txt(1290,550,'10⁻¹⁵ 秒',76,mint,b=1,a=b);txt(1290,660,'课本第 286 页',32,g.sub)


def s17():
    X=lambda e:1400+95*(e-1)*1.;y0=640;line(X(-11)+0,y0,X(2),y0,ALLOY,6)
    for e,t in((0,'秒'),(-3,'毫秒'),(-6,'微秒'),(-9,'纳秒')):line(X(e),y0-14,X(e),y0+14,ice,6);txt(X(e),y0+50,t,42,ice,b=1)
    for k,(t,a,b,i,q) in enumerate((('手搅',0,1.6,2,'9fb0b9'),('两股水对冲',-3,1.6,4,BLUE),('温度一跳',-7,0,6,coral),('激光',-10.6,-6,8,'c8a8ff'))):
        v=cue(i,1.);y=205+105*k;L=(X(b)-X(a))*v
        box(X(b)-L,y-34,L+.1,68,q,10);txt(X(a)-24 if k<3 else X(b)+24,y,t,48,q,1 if k<3 else -1,b=1,a=.25+.75*v)
    txt(300,585,'越来越快',46,mint,-1,b=1,a=cue(9));txt(X(-9.8),165,'课本表 12.2',34,g.sub)


def s18():
    far=cue(6,1.);X0,Y0=200,610;line(X0,Y0,X0+820,Y0,ALLOY,6);line(X0,Y0,X0,Y0-430,ALLOY,6);txt(X0+14,160,'还剩多少',44,ice,-1,b=1);f=lambda s:380*2.718281828**(-s/250);d=mix(200,620,ease(far));R=Random(4);b=cue(4,1.3)
    box(X0+4,Y0-400,d,396,'0b2431',0,a=.6);txt(X0+d/2,Y0-50,'漏掉的',46,coral,b=1)
    P=[]
    for i in range(61):
        s=d+(800-d)*i/60;P.append((X0+s,Y0-f(s)+(5+5*far)*(R.random()-.5)*2))
    path(P,INK,11)
    for i in range(int(20*b*(1-far))):s=d*(1-i/20);s2=s-d/34;line(X0+s,Y0-f(s),X0+s2,Y0-f(s2),gold,8)
    dot(X0,Y0-f(0),18,gold,a=cue(5)*(1-far));txt(X0+230,Y0-385,'开头',48,gold,-1,b=1,a=cue(5)*(1-far))
    if far>.3:
        for z in(.7,1.3):line(X0+d,Y0-f(d),X0+30,Y0-f(d)-250*z,gold,5,.5*far)
        txt(X0+300,Y0-300,'?',110,gold,b=1,a=far)
    tag(1310,300,'能，往回接',mint,420,cue(3),58);tag(1310,480,'漏太多，看不清',coral,460,cue(7),50)


def s19():
    glass(150,250,300,400,GEN(1.));phone(660,420,1.2,1,GEN(1.));X0,Y0=900,520;w=cue(2,1.3);line(X0,Y0,X0+560,Y0,ALLOY,6);line(X0,Y0,X0,Y0-320,ALLOY,6);txt(X0+12,170,'蓝色',44,ice,-1,b=1)
    path([(X0+4+520*i/50,Y0-290*GEN(3*i/50)) for i in range(51)],INK,10);box(X0+4,Y0-300,173*w+.1,298,coral,0,a=.35);line(X0+177,Y0,X0+177,Y0-300,coral,6,w);txt(X0+196,Y0-250,'漏掉的一秒',46,coral,-1,b=1,a=cue(3));dot(X0+177,Y0-290*GEN(1.),16,'ffffff',a=w)
    tag(980,650,'手快',gold,240,cue(5),58);txt(1120,650,'或者',42,ice,b=1,a=cue(6));tag(1330,650,'站稳再推',mint,340,cue(6),54);txt(300,705,'还剩四成多',46,ice,b=1)


def wave(x,y,q,a=1,size=1.3,turn=0.):
    if a<.02:return
    with layer(x,y,1,turn,opacity=a):path([(-46+2*i,size*17*sin(pi*i/46)*sin(6*pi*i/46)) for i in range(47)],q,7);poly([(66,0),(44,-12),(44,12)],q)


def s20():
    b=cue(4,.5)
    if b<.98:
        with layer(opacity=1-b):
            p=(g.T*.6)%1;f=clamp(1-abs(p-.15)*9);flash(260,400,120,.25+.75*f);z=ease(clamp((p-.2)*3))*min(1,(1-p)*4)
            for k in range(3):
                for s in(-1,1):dot(620+s*(24+70*z)+150*(k%2),260+140*k,30,coral if z>.3 else BLUE);dot(620+s*(24+70*z)+150*(k%2),260+140*k,30,'173043',4)
            txt(690,690,'拆开了',52,coral,b=1,a=cue(2));tag(1230,400,'越亮越行？',gold,460,cue(3),68)
    if b>.02:
        with layer(opacity=b):
            x,y,w,h,n=660,190,360,430,7;poly([(x+w*i/56,y) for i in range(57)]+[(x+w*i/56,y+h+10*sin(2*pi*n*i/56)) for i in range(56,-1,-1)],CLOTH)
            for k in range(n):X=x+w*(k+.72)/n;poly([(X-9,y),(X+13,y),(X+15,y+h-4),(X-11,y+h-4)],'86181f',a=.55)
            box(x-26,y-20,w+52,20,'b98a4b',8)
            pw=.5+.9*cue(5)
            for k,o in((1.5,.12),(1,.22)):poly([(290,310),(290,390),(640,350+150*k),(640,350-150*k)],RED,a=min(1,o*pw))
            poly([(180,320),(290,295),(290,405),(180,380)],'c9d3d8');poly([(282,297),(294,294),(294,406),(282,403)],RED);path([(184,350),(130,430),(130,560)],'9fb0b9',12);line(70,560,190,560,'9fb0b9',14)
            for k in range(3+int(5*cue(5))):u=(g.T*.5+k*.381)%1;wave(mix(330,620,u),270+24*k,RED,min(1,6*u,6*(1-u)))
        qmark(1290,400,210,cue(7,.4))


def poster():
    g.T=1.
    glass(240,230,380,440,.45);phone(1020,440,1.45,1,.45)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
