"""第 117 集（§11.9 链反应）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


def s01():
    f=cue(4,.2);v=clamp(during(5,6)*1.1) if cue(5,.05)>.02 else 0;jar(v)
    if 0<f and v<.6:
        u=clamp(cue(4,.7));poly([(70,130),(330,360),(330,440)],'fff4b0',a=.5*f*(1-v));
        if u<1:ray(70,140,330,400,u)
    box(40,105,80,50,'c9d3d8',8,a=max(.35,f));tag(1310,230,'暗处：没事' if v<=0 else '砰！全变了',ice if v<=0 else coral,400,cue(3) if v<=0 else cue(5),58);tag(1310,400,'一份光拆一个',gold,400,cue(8),54);qmark(1310,590,160,cue(10,.4))


def tree(x,y,W,n,v,a=1,r=13,dy=72):
    """A branching chain of n rows; v rows have grown."""
    for k in range(n):
        for i in range(2**k):
            X=x+W*((i+.5)/2**k-.5);Y=y+dy*k;c=clamp(v-k)
            if c<.02:continue
            if k:
                px,py=x+W*((i//2+.5)/2**(k-1)-.5),y+dy*(k-1);line(px,py,mix(px,X,c),mix(py,Y,c),ALLOY,5,a)
            if c>.6 or not k:ball(X,Y,r if k<5 else r*.7,gold,'7a4f12',a)


def s02():
    v=1+4.3*(during(2,5) if cue(2,.05)>.02 else 0);tree(540,190,840,6,v,1,15,84);txt(540,690,'传 30 回',54,gold,b=1,a=cue(4))
    for k,t in enumerate(('30 个','几千个','10 亿个')):tag(1270,220+150*k,t,ice,400,.2+.8*cue(6+k,.4),60)
    qmark(1270,660,110,cue(9,.4))


def s03():
    def right():
        n=int((g.T*2.4)%8)
        for k in range(6):
            x=900+104*k;y=430-22*k;t=-.2;q='c98a2b' if k<=n else 'b8a982'
            path([(x+66*cos(u)*cos(t)-(34 if k%2 else 15)*sin(u)*sin(t),y+66*cos(u)*sin(t)+(34 if k%2 else 15)*sin(u)*cos(t)) for u in [2*pi*i/40 for i in range(41)]],q,13)
        txt(1160,590,'一环扣一环',56,'8a4a28',b=1,a=cue(5,.5,.2))
    signpost('§11.9','链反应','第六版下册　第 217–223 页','',right)


def stair(X,Y,w,h,t,q,a=1,u=1.):
    box(X,Y-h-4,w,h+4,q,5,a=a);txt(X+w/2,Y-h-42,t,58,q,b=1,a=a)


def s04():
    X,Y=430,360;u=cue(2,.9);v=ease(cue(3,1.));d=29*1.7+120*v
    if u<1:ray(120,130,X-60,Y-50,u,min(1,6*u))
    flash(X,Y,150,clamp(cue(3,.2)-cue(4,.5)))
    for s_ in(-1,1):clat(X+s_*d,Y,1.7,(0 if s_<0 else pi) if v>.5 else None)
    txt(X,Y+150,'手空着',54,gold,b=1,a=cue(7));line(800,620,1030,620,ALLOY,6);c=cue(4,1.);stair(845,620,140,1.35*242*c,f'{242*c:.0f}',coral,c);tag(1310,300,'起头最难',coral,400,cue(4),60);txt(1310,400,'242 kJ/mol',46,ice,b=1,a=cue(5));txt(1310,560,'氯分子',46,CHL,b=1,a=1-cue(6)) if cue(6)<1 else txt(1310,560,'两个空手的氯',46,CHL,b=1)


def grab(kind,p,X=520,Y=350,s=1.6):
    """One step of the relay: p runs from approach (0) through the swap (.5) to parting (1)."""
    a_=ease(clamp(2*p));b_=ease(clamp(2*p-1))
    if kind:
        x=mix(X-330,X-62*s,a_)-130*b_
        if b_<=0:clat(x,Y,s,0);h2(X,Y,s)
        else:hcl(x,Y,s);hat(X+17*s+190*b_,Y,s,0 if b_>.15 else None)
    else:
        x=mix(X-330,X-82*s,a_)-130*b_
        if b_<=0:hat(x,Y,s,0);cl2(X,Y,s)
        else:hcl(x-10,Y,s,pi);clat(X+29*s+190*b_,Y,s,0 if b_>.15 else None)
    flash(X-45*s,Y,110,clamp(1-abs(p-.52)*12))


def s05():
    p=during(1,5);grab(1,clamp(p*1.15));txt(270,560,'氯化氢',54,mint,b=1,a=cue(4));txt(760,560,'手又空了',54,gold,b=1,a=cue(6));txt(520,190,'氢分子',46,ice,b=1,a=cue(2)*(1-cue(5)));tag(1310,330,'拽走一个氢',coral,400,cue(3),58);txt(1310,450,'只要 24',54,ice,b=1,a=cue(4))


def s06():
    p=during(1,5);grab(0,clamp(p*1.15));txt(270,560,'又一个氯化氢',54,mint,b=1,a=cue(4));txt(790,560,'手又空了',54,gold,b=1,a=cue(6));txt(520,190,'氯分子',46,CHL,b=1,a=cue(2)*(1-cue(5)));tag(1310,330,'拽走一个氯',coral,400,cue(3),58);txt(1310,450,'只要 13',54,ice,b=1,a=cue(4));tag(1310,600,'转回来了',gold,400,cue(7),58)


def s07():
    X,Y,R=520,400,165;w=g.T*.42;u=w%1;path([(X+R*cos(2*pi*k/60),Y+R*sin(2*pi*k/60)) for k in range(61)],'2c5566',8);t=2*pi*u-pi/2;x,y=X+R*cos(t),Y+R*sin(t)
    (clat if u<.5 else hat)(x,y,1.05 if u<.5 else 1.4,t+pi/2)
    z=(u*2)%1;s_=1 if u<.5 else -1;hcl(X-s_*(R+20+170*z),Y-s_*(130+40*z),.95,.4,min(1,8*z,5*(1-z)))
    q=clamp((z-.45)/.5)
    if q>0:(h2 if u<.5 else cl2)(mix(X+s_*330,X+s_*(R+30),q),Y+s_*mix(200,70,q),.95,1.,min(1,6*q,8*(1-q)))
    n=2*int(w)+(2 if u>.5 else 1);txt(1310,300,str(min(n,99)),170,mint,b=1);txt(1310,420,'个氯化氢',50,mint,b=1);tag(1310,580,'链反应',gold,380,cue(6),70);txt(X,Y-20,'手还空着',48,gold,b=1,a=cue(3));txt(X,Y+44,'再来一圈',48,gold,b=1,a=cue(4))


def s08():
    Y=620;line(120,Y,1030,Y,ALLOY,6)
    for k,(h,t,q,i) in enumerate(((242,'起头',coral,1),(24,'传',mint,3),(13,'传',mint,4),(0,'停',ice,5))):
        c=cue(i,.8);stair(170+215*k,Y,140,1.65*h*c,f'{h*c:.0f}',q,max(.15,c));txt(240+215*k,Y+46,t,48,q,b=1,a=max(.3,c))
    u=(g.T*.8)%1;a=cue(5)
    for k in range(3):v=(u+k/3)%1;x=mix(400,750,v);ball(x,520-60*abs(sin(2*pi*v)),17,gold,'7a4f12',a*min(1,6*v,6*(1-v)))
    tag(1310,330,'一步才二十来',mint,410,cue(5),56);tag(1310,490,'拦不住',coral,410,cue(7),66)


def s09():
    v=ease(cue(3,.7));u=ease(cue(2,1.));d=mix(300,82,u) if v<=0 else mix(82,29*1.5,v);X,Y=450,265
    for s_ in(-1,1):clat(X+s_*d,Y,1.5,(0 if s_<0 else pi) if v<.7 else None)
    flash(X,Y,140,clamp(1-abs(v-.8)*5) if v<1 else 0);txt(X,Y+120,'手拉上了',50,mint,b=1,a=cue(3))
    a=max(.25,cue(4));box(860,430,34,250,GLASS,4,a=a);w=ease(cue(4,1.));x=mix(250,808,w);clat(x,560,1.5,0 if w<.97 else None,a*(1-.5*cue(5)));flash(850,560,90,clamp(1-abs(w-.97)*14)*(1-cue(5,.5)));txt(880,400,'瓶壁',46,ice,b=1,a=a);txt(480,680,'撞上也完了',50,coral,b=1,a=cue(5))
    tag(1310,290,'碰到一块儿',mint,380,cue(2),58);tag(1310,560,'撞到壁上',coral,380,cue(4),58)


def s10():
    for j,(X,W,n,q,t) in enumerate(((140,420,1,mint,'粗瓶'),(720,130,3,coral,'细瓶'))):
        a=1 if j==0 else max(.3,cue(1));box(X,160,W,440,'123a4d',16,a=.8*a);box(X,160,W,440,GLASS,16,8,a=a)
        for k in range(5 if j==0 else 4):
            sp=.9+.13*k;A=W/2-34;ph=(g.T*sp*190/max(A,1)/2+k*.37)%2;x=X+W/2+A*(2*abs(ph-1)-1);y=215+(85 if j==0 else 105)*k+14*sin(2*g.T+k);ball(x,y,20,gold,'7a4f12',a)
            if abs(abs(x-X-W/2)-A)<14:flash(X+(W if x>X+W/2 else 0),y,36,a,'ff9a85',8)
        txt(X+W/2,655,t,52,q,b=1,a=a)
    tag(1310,280,'壁近，撞得多',coral,400,cue(2),56)
    for y,h,q,i,t in((430,330,mint,1,'粗'),(520,120,coral,4,'细')):c=cue(i,.8);box(1150,y,h*c+.1,54,q,5);txt(1135,y+27,t,42,q,1,b=1,a=max(.3,c))
    txt(1310,630,'反应快慢',46,ice,b=1,a=cue(4))


def hillp(k,X,W,Y,h):return X+W*k,Y-h*E(-((k-.5)/.17)**2)


def s11():
    X,Y,W=150,600,420
    for j,(x,h,q,i,t) in enumerate(((120,203,coral,2,'硬换'),(580,145,mint,4,'走接力'))):
        a=max(.25,cue(i));H=1.85*h;path([hillp(k/60,x,W,Y,H) for k in range(61)],q,11,a);txt(x+W/2,Y-H-48,str(h),78,q,b=1,a=cue(3 if j==0 else 5));txt(x+W/2,Y+54,t,52,q,b=1,a=a);u=(g.T*.42)%1
        if j==0:z=.34*abs(sin(pi*((g.T*.5)%1)));p=hillp(z,x,W,Y,H);ball(p[0]-12,p[1]-24,18,gold,'7a4f12',a)
        else:p=hillp(u,x,W,Y,H);ball(p[0],p[1]-22,18,gold,'7a4f12',a*min(1,8*u,8*(1-u)))
    tag(1310,330,'走省劲的',gold,400,cue(6),62);txt(1310,450,'单位 kJ/mol',34,g.sub)


def o2(x,y,s=1.,a=1):
    for k in(-1,1):ball(x+26*k*s,y,31*s,OXY,OXYD,a)


def s12():
    X,Y=520,370;v=ease(cue(4,.9)) if cue(5,.05)<.02 else 1;b=ease(cue(6,1.));x=mix(190,X-130,v)
    if b<=.02:hat(x,Y,1.8,0);o2(X+20,Y,1.6)
    else:
        x1=X-60-130*b;hat(x1-58,Y,1.8);hand(x1,Y,50,-pi/2,b,1.2);ball(x1,Y,50,OXY,OXYD);x2=X+62+150*b;hand(x2,Y,50,-.9,b,1.2);hand(x2,Y,50,.9,b,1.2);ball(x2,Y,50,OXY,OXYD)
    flash(X-70,Y,150,clamp(1-abs(b-.12)*9) if b>0 else 0);txt(260,Y+150,'1 只空手',54,gold,b=1,a=cue(5)*(1-cue(6)));txt(X+20,Y+190,'3 只空手',66,gold,b=1,a=cue(6));txt(X+20,Y-160,'氧分子',46,'ff8f86',b=1,a=cue(4)*(1-cue(6)));tag(1310,300,'更厉害',coral,380,cue(2),62);tag(1310,480,'1 变 3',gold,380,cue(6),80)


def s13():
    v=1+5*(during(2,4) if cue(2,.05)>.02 else 0);tree(560,160,860,6,v,1,15,92);c=during(3,5) if cue(3,.05)>.02 else 0;n=int(30*clamp(c*1.05));txt(1300,250,f'第 {n} 回',54,ice,b=1,a=max(.3,cue(2)));txt(1300,360,f'{2**n:,}',58 if n>20 else 76,gold,b=1);txt(560,690,'重绘自图 11.9',32,g.sub);tag(1300,540,'10 亿个',coral,400,cue(7),78)


def s14():
    X,Y=170,610;line(X,Y,X+830,Y,ALLOY,6);line(X,Y,X,170,ALLOY,6);txt(X+830,660,'传了几回',42,ice,1,b=1);txt(X+14,150,'空着的手有多少',42,ice,-1,b=1);a=cue(1,1.2);line(X,Y-50,X+830*a,Y-50,mint,11) if a>.02 else None;txt(X+640,Y-92,'直着传',48,mint,b=1,a=cue(2))
    v=during(3,6) if cue(3,.05)>.02 else 0;n=int(70*v);P=[(X+8.4*k,Y-50*E(.0365*k)  ) for k in range(n+1)];P=[p for p in P if p[1]>150]
    if len(P)>1:path(P,coral,12);dot(*P[-1],15,'ffffff')
    txt(X+200,Y-290,'会分叉',50,coral,b=1,a=cue(3));b=cue(7,.3)
    if b>.02:
        x,y=P[-1]
        for k,q in((1.,'ff7a3a'),(.62,'ffd35a')):poly([(x+(95*k if i%2 else 52*k)*b*cos(pi*i/10+.05*sin(9*g.T)),y+20+(95*k if i%2 else 52*k)*b*sin(pi*i/10)) for i in range(20)],q)
    tag(1310,330,'越来越快',coral,380,cue(5),60);tag(1310,490,'收不住，炸',gold,380,cue(7),60)


def s15():
    X,Y,R=480,400,170;k=1+2.2*during(4,7);w=g.T*(.5+.35*k);
    for j,(t0,q) in enumerate(((-2.7,coral),(.45,gold))):
        P=[(X+R*cos(t0+2.25*i/24),Y+R*sin(t0+2.25*i/24)) for i in range(25)];path(P[:-2],q,10+6*k);arr(*P[-3],*P[-1],q,16+7*k)
        for m in range(3):t=t0+2.1*((w*.6+m/3)%1);dot(X+R*cos(t),Y+R*sin(t),9+2*k,'fff4cf')
    for x,t,q,i in((X-R,'热',coral,4),(X+R,'快',gold,5)):dot(x,Y,58+5*k,'12303d');dot(x,Y,58+5*k,q,8);txt(x,Y,t,68,q,b=1)
    h=70+300*clamp(during(4,7)) if cue(4,.05)>.02 else 70;box(880,190,56,420,'0c2733',28);box(880,190,56,420,'c9d3d8',28,6);box(893,595-h,30,h,coral,12);dot(908,625,46,coral);dot(908,625,46,'c9d3d8',6);tag(1310,300,'热跑不掉',coral,380,cue(3),60);tag(1310,450,'越快越热',gold,380,cue(6),60);tag(1310,600,'也收不住',coral,380,cue(7),60)


def s16():
    X,Y=200,620;line(X,Y,X+800,Y,ALLOY,6);line(X,Y,X,150,ALLOY,6);txt(X+800,668,'温度',44,ice,1,b=1);txt(X+14,145,'气压',44,ice,-1,b=1)
    B=[(930,596),(700,594),(480,590),(345,578),(312,560),(325,538),(430,480),(560,418),(700,358),(758,325),(765,300),(735,270),(620,212),(520,160)]
    P=[]
    for i in range(len(B)-1):
        p0,p1,p2,p3=B[max(0,i-1)],B[i],B[i+1],B[min(len(B)-1,i+2)]
        for k in range(8):
            t=k/8;P.append(tuple(.5*(2*p1[n]+(p2[n]-p0[n])*t+(2*p0[n]-5*p1[n]+4*p2[n]-p3[n])*t*t+(3*p1[n]-p0[n]-3*p2[n]+p3[n])*t**3) for n in(0,1)))
    poly(P+[(520,155),(995,155),(995,596)],coral,a=.28);path(P,coral,9);x=600;v=during(3,7)
    y=mix(612,330,ease(clamp(v*1.04))) if cue(3,.05)>.02 else 612;dash(x,612,x,300,'ffffff',4,.5);on=397<y<590;ball(x,y,19,coral if on else mint,'ffffff')
    if on:flash(x,y,64,.6+.4*sin(18*g.T),'ffb39f',10)
    txt(860,470,'会炸',56,coral,b=1,a=cue(5));txt(360,340,'不炸',56,mint,b=1,a=cue(7));txt(860,230,'热炸',40,coral,b=1,a=.7);txt(520,700,'重绘自图 11.10',32,g.sub);tag(1310,290,'低：不炸',mint,380,cue(4),58);tag(1310,430,'中间：炸',coral,380,cue(5),58);tag(1310,570,'再高：不炸',mint,380,cue(7),58)


def s17():
    for j,(X,t,i,q,n,bg) in enumerate(((120,'太稀',1,ice,3,0),(430,'正好',6,coral,0,8),(740,'太挤',3,ice,3,30))):
        a=max(.3,cue(i));box(X,190,270,380,'123a4d',14,a=.8*a);box(X,190,270,380,GLASS,14,7,a=a)
        for k,(x,y) in enumerate(spots(90+j,bg,X+28,216,214,328,34 if bg>9 else 60) if bg else ()):dx,dy=wob(k,3);ball(x+dx,y+dy,13 if bg>9 else 15,'6f8c99','33505c',.8*a)
        if j==0:
            for k in range(3):
                u=(g.T*.5+k/3)%1;s_=1 if k%2 else -1;x=X+135+s_*min(1,1.5*u)*112;y=270+105*k;ball(x,y,17,gold,'7a4f12',a*(1 if u<.67 else clamp(3*(1-u))))
                if .64<u<.8:flash(X+135+s_*135,y,38,a*(1-(u-.64)/.16),'ff9a85',8)
        elif j==1:
            m=2**int(1+4.2*cue(6,1.6)) if cue(6,.05)>.02 else 2
            for k,(x,y) in enumerate(spots(77,28,X+28,216,214,328,40)[:m]):dx,dy=wob(k,8);ball(x+dx,y+dy,16,gold,'7a4f12',a)
        else:
            u=(g.T*.45)%1;d=mix(80,24,clamp(u*2));
            for k in range(3):t_=2*pi*k/3+.4;ball(X+135+d*cos(t_),380+d*sin(t_),18,gold if k<2 else '9fb6c0','7a4f12' if k<2 else '33505c',a*min(1,6*u,5*(1-u)))
            flash(X+135,380,70,a*clamp(1-abs(u-.55)*7))
        txt(X+135,625,t,54,q,b=1,a=a)
    tag(1310,270,'稀：撞壁没了',ice,410,cue(2),52);tag(1310,410,'挤：又拉上手',ice,410,cue(5),52);tag(1310,550,'中间：刹不住',coral,410,cue(7),52)


def s18():
    X,Y,W=150,560,860;box(X,Y,W,54,'24404d',8);c=cue(2,.5);d=cue(3,.9);x1,x2=X+W*5/30,X+W*15/30;box(x1,Y,(x2-x1)*max(.02,d),54,coral,3,a=c)
    for p in range(0,31,5):x=X+W*p/30;line(x,Y+54,x,Y+68,ALLOY,4);txt(x,Y+96,f'{p}%',42,coral if p in(5,15) else g.sub,b=1 if p in(5,15) else 0)
    v=(g.T*.12)%1;x=mix(X+20,X+W-20,v);on=x1<x<x2;path([(x-34,Y-20),(x-34,Y-36),(x+34,Y-36),(x+34,Y-20)],'8fa0aa',9);h=(95 if on else 34)+8*sin(11*g.T);poly([(x-h*.35,Y-44),(x,Y-44-h),(x+h*.35,Y-44)],'ff8a2e' if on else '5aa7ff')
    flash(x,Y-100,110,.8*on*cue(4),'ffb39f',12);o=cue(6,1.);box(640,160,300,230,'0b2431',6);box(640,160,300,230,'c9d3d8',6,10);box(652,172,276,206,'7fc4e8',2,a=.3+.4*o)
    for s_ in(0,1):w=132*(1-.72*o);xx=652 if s_==0 else 928-w;box(xx,172,w,206,'bfe3f4',2,a=.5);box(xx,172,w,206,'c9d3d8',2,7)
    for k in range(3):u=(g.T*.5+k/3)%1;path([(mix(470,760,u)+3*i,mix(300,250,u)+10*sin(i*.5+4*g.T)) for i in range(18)],gold,6,o*min(1,6*u,6*(1-u)))
    tag(1310,250,'5% 到 15%',coral,400,cue(3),66);tag(1310,410,'先开窗',mint,400,cue(6),62);tag(1310,550,'别开灯',gold,400,cue(7),62);txt(1310,660,'天然气主要是甲烷',34,g.sub);txt(300,250,'天然气',52,gold,b=1,a=cue(1))


def s19():
    f=cue(2,.3);v=.999*during(3,7) if cue(3,.05)>.02 else 0;jar(v);box(40,105,80,50,'c9d3d8',8)
    if f>.02 and v<.3:ray(70,140,330,400,clamp(cue(2,.8)),1-3*v)
    R=sorted(range(26),key=lambda k:hypot(SITES[k][0]-330,SITES[k][1]-400));n=int(v*27)
    path([SITES[k] for k in R[:max(1,min(26,n))]],gold,5,.45) if n>1 else None
    tag(1310,300,'光只拆一个',gold,400,cue(3),58);tag(1310,460,'手传手',mint,400,cue(6),66);tag(1310,610,'传下去的',coral,400,cue(7),58)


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


def s20():
    if cue(5,.05)<.3:
        flask(210,150,620,540);P=spots(44,5,290,320,460,300,120)
        for k,(x,y) in enumerate(P):
            u=(g.T*.45+k/5)%1;dx,dy=wob(k,10);(clat if k%2 else hat)(x+dx,y+dy,1.1 if k%2 else 1.4,k+g.T,min(1,8*u,8*(1-u)))
        tag(1310,300,'来一个',gold,380,cue(3),60);tag(1310,450,'走一个',ice,380,cue(4),60);return
    pair_of_sinks(.15+3.6*during(5,9));txt(330,705,'不动',50,mint,b=1,a=cue(7));txt(820,705,'还在涨',50,coral,b=1,a=cue(8));qmark(1310,400,220,cue(9,.4))


def poster():
    g.T=1.
    with layer(180,20,1.1):jar(.55)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
