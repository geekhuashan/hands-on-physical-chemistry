"""第 116 集（§11.8 关于活化能）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


def lean(c):return mix(104.2,105.5,c)


def pair_view(hot,c,show):
    climb(g.T,hot>.5);dash(80,310,545,310,GLASS,5,1);h=mix(300,335,c);a=max(.3,show);barrier(620,640,440,300,GLASS,.35*c)
    barrier(620,640,440,h,gold,a);u=(g.T*.35)%1;bead(620,640,440,h,u,mint,a*min(1,8*u,8*(1-u)));return a,h


def s01():
    hot=cue(3,.3)*(1-cue(7,.3))+cue(8,.3);c=cue(8,.8);a,h=pair_view(hot,c,cue(5));txt(310,715,'冷天' if hot<.5 else '热天',50,ice if hot<.5 else coral,b=1);txt(840,640-h-68,f'{lean(c):.1f}',64,gold,b=1,a=cue(7));txt(840,705,'分子的坎',50,gold,b=1,a=a)
    tag(1310,230,'墙一样高',ice,400,cue(4),58);tag(1310,400,'坎高了一点',gold,400,cue(9),54);qmark(1310,590,160,cue(10,.4))


def column(x,base,w,total,part,H=430,q=coral,a=1):
    """A bar for the whole cost, with only a part of it lit."""
    box(x,base-H,w,H,'123a4d',8,a=a);box(x,base-H,w,H,GLASS,8,5,a=a);h=H*part/total
    if h>1:box(x,base-h,w,h,q,4,a=a)


def s02():
    s=during(1,2);back=cue(3,.3);d=29+70*s*(1-back);j=5*sin(30*g.T)*s*(1-back)
    for k in(-1,1):ball(400+k*(d*1.7)+j*k,340,58,CHL,CHLD)
    if s>.3 and back<.5:
        for k in(-1,1):arr(400+k*(d*1.7+75),340,400+k*(d*1.7+145),340,coral,9)
    column(800,650,110,242,242*during(1,2)*(1-back)+.1);txt(855,180,'242',66,coral,b=1,a=cue(2));txt(400,500,'氯分子',50,CHL,b=1)
    u=during(3,4);hat(120+110*u,340,1.6,0,cue(3));txt(200,230,'氢原子',48,b=1,a=cue(3))
    for i,(t,y) in enumerate((('242',230),('100 多',370),('十来份',510))):tag(1310,y,t,'ffffff',340,cue(6+i),60)
    qmark(1310,645,110,cue(9,.4))


def s03():
    def right():
        X,Y,W=870,640,620;h=210+22*sin(1.3*g.T);barrier(X,Y,W,h,gold);z=.37*abs(sin(1.1*g.T));bead(X,Y,W,h,z,mint)
        txt(X+W/2,690,'坎多高，能先估吗',46,'8a4a28',b=1,a=cue(4))
    signpost('§11.8','关于活化能','第六版下册　第 213–217 页','',right)


def s04():
    X,Y,W,h=110,640,900,420;barrier(X,Y,W,h,gold);txt(X+W/2,695,'坎',56,gold,b=1)
    if cue(5,.1)<.02:
        z=during(2,4);u=.04+.33*sin(pi*clamp(z));bead(X,Y,W,h,u,ice,r=34)
    else:
        bead(X,Y,W,h,.04,ice,.5,r=34);z=ease(during(5,6));bead(X,Y,W,h,.05+.9*z,mint,r=34);glow(X+W*(.05+.9*z),Y-bump(.05+.9*z,h)-35,70,mint,.3)
    tag(1310,280,'劲不够，滚回来',ice,420,cue(4),52);tag(1310,450,'攒够了，翻过去',mint,420,cue(6),52)


def full(e,T):return e*E(-e/T)
def done_(e,T):return 0 if e<4.5 else e*E(-e/T)*(e-4.5)**1.5
SUMS={}
def average(f,T):
    key=(f.__name__,round(T,3))
    if key not in SUMS:e=[.03*k for k in range(1,900)];v=[f(x,T) for x in e];SUMS[key]=(sum(x*y for x,y in zip(e,v))/sum(v),max(v),sum(v)*.03)
    return SUMS[key]


def spread(T,a=1,a2=1,fillq=ice,X=110,Y=610,W=940,low=.55):
    """Energies of everybody and, magnified, of those that reacted; returns both mean positions."""
    px=lambda e:X+W*e/13.;m1,t1,n1=average(full,T);m2,t2,n2=average(done_,T);k1=380/.368*1.0;k2=300*.30
    A=[(px(.1*i),Y-k1*full(.1*i,T)/n1) for i in range(131)];poly(A+[(px(13),Y)],ice,a=.18*a);path(A,ice,8,a)
    B=[(px(.1*i),Y-1000*done_(.1*i,T)/n2) for i in range(45,131)];poly(B+[(px(13),Y),(px(4.5),Y)],gold,a=.3*a2);path(B,gold,8,a2);line(X,Y,X+W,Y,GLASS,7);return px(m1),px(m2)


def s05():
    a2=max(.15,cue(3));x1,x2=spread(1.,1,a2);b1,b2=cue(6),cue(4)
    line(x2,610,x2,290,gold,8,b2);line(x1,610,x1,180,ice,8,b1);txt(x1+70,160,'全体',50,ice,-1,b=1);txt(x2+60,250,'反应成了的',50,gold,-1,b=1,a=a2);txt(1050,660,'劲多大',42,g.sub,1)
    c=cue(6,.9,.3)
    if c>.02:arr(x1,665,mix(x1,x2,c),665,coral,9);txt((x1+x2)/2,712,'坎 = 两个平均数一减',46,coral,b=1,a=c)
    tag(1310,280,'两个平均数',ice,380,cue(2),56);tag(1310,450,'一减，就是坎',coral,380,c,54);txt(1310,600,'金色的放大了看',36,g.sub,a=a2)


HARDS,EASYS=(35,45,52,58,62,66,70,82,88,92),(55,62,66,70,74,76,78,84,90,95)


def scores(v,c1,c2,both=False):
    X,Y,S=130,640,4.9;s=[mix(a,b,v) for a,b in zip(HARDS,EASYS)];grow=cue(1,1.)if not both else 1
    for k,p in enumerate(s):
        x=X+88*k;h=p*S*grow;box(x,Y-h,58,h,gold if p>=80 and c1>.3 else '5f8fa8',6);dot(x+29,Y-h-26,20,'f0c6a4')
    line(X-20,Y,1010,Y,GLASS,7);m1=sum(s)/10;m2=sum(s[7:])/3
    line(X-20,Y-m1*S,1010,Y-m1*S,ice,7,c2);line(X-20,Y-m2*S,1010,Y-m2*S,gold,7,c1);return m1,m2,Y-m1*S,Y-m2*S


def s06():
    c1,c2=cue(3),cue(5);m1,m2,y1,y2=scores(0,c1,c2);txt(1060,y2,'87',62,gold,b=1,a=c1);txt(1060,y1,'65',62,ice,b=1,a=c2)
    txt(240,160,'考上的平均',48,gold,b=1,a=c1);txt(240,270,'全班平均',48,ice,b=1,a=c2)
    tag(1310,280,'像考试',ice,360,1,58);txt(1310,430,'87 − 65',62,b=1,a=cue(6));txt(1310,550,'差 22',82,coral,b=1,a=cue(7))


def s07():
    v=ease(during(1,2));m1,m2,y1,y2=scores(v,1,1,True);txt(1060,y2,f'{m2:.0f}',62,gold,b=1);txt(1060,y1,f'{m1:.0f}',62,ice,b=1)
    dash(110,640-65*4.9,1010,640-65*4.9,ice,4,.45);dash(110,640-87.33*4.9,1010,640-87.33*4.9,gold,4,.45)
    tag(1310,260,'卷子换容易的',ice,400,1,52);txt(1310,400,'两个数都动',54,gold,b=1,a=cue(5));txt(1310,545,f'差 {m2-m1:.0f}',82,coral,b=1,a=max(.4,cue(6)));txt(1310,640,'原来差 22',42,g.sub,a=cue(6))


def s08():
    v=ease(during(1,4));T=mix(1.,1.3,round(v,2));x1,x2=spread(T);p1,p2=110+940*average(full,1.)[0]/13,110+940*average(done_,1.)[0]/13
    dash(p1,610,p1,200,ice,5,.5);dash(p2,610,p2,290,gold,5,.5);line(x1,610,x1,200,ice,8);line(x2,610,x2,290,gold,8);txt(x1+60,165,'全体',50,ice,-1,b=1);txt(x2+70,250,'反应成了的',50,gold,-1,b=1)
    if x1-p1>12:arr(p1,655,x1,655,ice,7,cue(3))
    if x2-p2>12:arr(p2,655,x2,655,gold,7,cue(4))
    txt((p1+x1)/2,708,'添一点',44,ice,b=1,a=cue(3));txt((p2+x2)/2,708,'添得多一点',44,gold,b=1,a=cue(4))
    thermo(1310,150,290,v);tag(1310,600,'坎高一点点',coral,380,cue(6),56)


def thermo(x,y,h,v,a=1):
    box(x-22,y,44,h,'0c2533',22,a=a);box(x-22,y,44,h,GLASS,22,6,a=a);H=(h-30)*mix(.25,.9,v);box(x-10,y+h-H,20,H,coral,8,a=a);dot(x,y+h+22,40,coral,a=a);dot(x,y+h+22,40,GLASS,5,a=a)


def s09():
    Y,S=650,4.;c1,c2=cue(3,1.),cue(5,.9)
    for x,h,c,q,t in((190,104.2,c1,ice,'27 ℃'),(480,105.5,c2,coral,'327 ℃')):
        box(x,Y-h*S*c-.1,170,h*S*c+.1,q,6);txt(x+85,Y+45,t,50,q,b=1);txt(x+85,Y-h*S*c-42,f'{h*c:.1f}',62,q,b=1,a=clamp(c*3))
    line(140,Y,710,Y,GLASS,7);c=cue(6)
    if c>.02:
        y=Y-105.5*S;dash(190,Y-104.2*S,650,Y-104.2*S,GLASS,5,c);line(655,y+3,760,300,GLASS,4,c);dot(880,360,140,'123a4d',a=c);dot(880,360,140,GLASS,8,a=c)
        box(800,370-70*c,160,70*c+.1,gold,4,a=c);line(765,370,995,370,GLASS,7,c);txt(880,420,'多 1.3',52,gold,b=1,a=c)
    txt(1310,230,'能高多少？',62,b=1);tag(1310,390,'亚硝酰氯',ice,360,cue(2),56);txt(1310,540,'只多一份多',58,gold,b=1,a=c);txt(1310,620,'单位 kJ/mol',34,g.sub)


PX,PY,PW,PH=170,620,830,440
def plot(a=1):line(PX,150,PX,PY,GLASS,7,a);line(PX,PY,PX+PW+30,PY,GLASS,7,a);txt(PX+20,665,'热',48,coral,b=1);txt(PX+PW,665,'冷',48,ice,b=1);txt(PX+24,140,'快',48,'ffffff',-1,b=1)
def straight(u):return PX+PW*u,PY-PH*(.95-.85*u)
def bent(u):x,y=straight(u);return x,y+PH*.18*4*u*(1-u)


def s10():
    plot();n=cue(1,1.4);path([straight(k/60) for k in range(int(60*n)+1)],ice,9) if n>.03 else None
    s=.4+.24*sin(.9*g.T);
    x0,y0=straight(s-.1);x1,y1=straight(s+.1);poly([(x0,y0),(x1,y0),(x1,y1)],gold,a=.3*cue(2));line(x0,y0,x1,y0,gold,6,cue(2));line(x1,y0,x1,y1,gold,6,cue(2));txt(x1+55,y0-10,'陡不陡',44,gold,-1,b=1,a=cue(2))
    b=cue(5,1.3)
    if b>.03:path([bent(k/60) for k in range(int(60*b)+1)],coral,10)
    tag(1310,240,'陡 = 坎高',gold,360,cue(3),58);tag(1310,390,'书上：直的',ice,360,cue(4),54);tag(1310,540,'真量：带点弯',coral,380,cue(6),52);txt(1310,650,'弯得放大了看',36,g.sub,a=cue(6))


def s11():
    plot();path([bent(k/60) for k in range(61)],coral,10);v=ease(during(2,5));u=mix(.86,.12,v);x,y=bent(u);A,B=bent(u-.01),bent(u+.01);t=atan((B[1]-A[1])/(B[0]-A[0]))
    with layer(x,y,1,t):box(-170,-58,340,46,'f3dfae',5);[line(-150+30*k,-14,-150+30*k,-14-(22 if k%5==0 else 13),'6d5630',4) for k in range(11)]
    dot(x,y,15,'ffffff');txt(1310,330,f'{mix(104.2,105.5,v):.1f}',110,gold,b=1);txt(1310,215,'这儿的坎',50,b=1);tag(1310,480,'冷处' if v<.5 else '热处',ice if v<.5 else coral,300,1,58);txt(1310,620,'陡得不一样',52,coral,b=1,a=cue(5))


def s12():
    plot();lo=lambda u:.34-.20*u;hi=lambda u:.98-1.25*u;tot=lambda u:log(E(16*lo(u))+E(16*hi(u)))/16
    P=lambda f,u:(PX+PW*u,PY-PH*f(u));a=max(.25,cue(3));path([P(lo,k/40) for k in range(41)],ice,7,a);path([P(hi,k/40) for k in range(31)],coral,7,a)
    c=cue(1,1.3)
    if c>.03:path([P(tot,1-k/60) for k in range(int(60*c)+1)],gold,13)
    v=ease(during(5,7));x,y=P(tot,1-.97*v);ball(x,y-26,22,mint,'0c3a34',cue(4));txt(PX+660,PY-175,'坎低的路',48,ice,b=1,a=a);txt(PX+300,PY-370,'坎高的路',48,coral,-1,b=1,a=a)
    tag(1310,250,'像折了一下',gold,380,cue(2),56);tag(1310,410,'冷：走坎低的',ice,380,cue(5),52);tag(1310,560,'热：坎高的追上',coral,410,cue(7),50)


def s13():
    X,Y,W,h,d=110,480,860,300,150;barrier(X,Y,W,h,gold,1,d);L=Y-bump(0,h,d);R=Y-bump(1,h,d);top=Y-bump(.49,h,d)
    a,b,c=cue(2),cue(3),cue(5);z=ease(during(2,2));u=.03+.44*z
    dash(X,top,X+W,top,GLASS,5,max(a,b))
    if a>.02:arr(X+130,L-8,X+130,mix(L-9,top+6,a),mint,9);txt(X+165,(L+top)/2,'近',52,mint,-1,b=1,a=a)
    if b>.02:arr(X+730,R-8,X+730,mix(R-9,top+6,b),coral,9);txt(X+695,(R+top)/2-20,'远',52,coral,1,b=1,a=b)
    if b<.3:bead(X,Y,W,h,u,mint,d=d,r=26)
    else:bead(X,Y,W,h,mix(.97,.53,ease(during(3,4))),coral,d=d,r=26)
    dash(X,L,X+W+70,L,mint,5,c);line(X+W+40,L,X+W+40,R,gold,9,c);txt(X+W+40,R+50,'差的热',46,gold,b=1,a=c);txt(430,690,'重绘自图 11.8',34,g.sub)
    tag(1310,260,'两头不一样高',gold,390,cue(4),54);tag(1310,430,'差的那截是热',coral,390,cue(6),54)


def s14():
    Y=620
    for j,(x,h,q,i,t,s) in enumerate(((130,330,mint,1,'第二步','+'),(350,250,ice,1,'第一步','+'),(570,190,coral,1,'倒回去','−'))):
        barrier(x-15,Y,190,h*.95,q,max(.35,cue(1,.5,j*.25)) *(1-.65*cue(4)));txt(x+80,Y+48,t,46,q,b=1)
        c=cue(4,.6,j*.35);box(x+50,Y-h*c-.1,60,h*c+.1,q,6,a=clamp(c*4));txt(x+80,Y-h-45,s,70,q,b=1,a=cue(5))
    c=ease(during(5,6));x=850;txt(770,420,'=',90,b=1,a=cue(5));y=Y
    for h,q,k in((330,mint,0),(250,ice,1)):
        z=clamp(c*3-k);hh=h*z*.8;box(x,y-hh-.1,150,hh+.1,q,4);y-=hh
    z=clamp(c*3-2);box(x,y,150,190*.8*z+.1,'0c2533',4);dashed_box(x,y,150,190*.8*z+1,coral,5,z,4);txt(x+75,Y+48,'量出来的',46,gold,b=1);line(x-20,y+190*.8*z,x+170,y+190*.8*z,gold,9,z)
    tag(1310,260,'走好几步',ice,360,1,58);tag(1310,420,'不是哪一道坎',coral,400,cue(3),54);tag(1310,580,'加加减减凑的',gold,400,cue(6),54)


def s15():
    v=ease(during(3,4));cx,cy=390,350;w,h=mix(230,300,v),mix(300,230,v)
    P=[(cx-w/2,cy-h/2),(cx+w/2,cy-h/2),(cx-w/2,cy+h/2),(cx+w/2,cy+h/2)];j=6*sin(25*g.T)*sin(pi*v)
    for a_,b_ in((0,1),(2,3)):line(*P[a_],*P[b_],GLASS,22,max(.02,1-v))
    for a_,b_ in((0,2),(1,3)):line(*P[a_],*P[b_],gold,22,v)
    for k,(x,y) in enumerate(P):ball(x+j*(1 if k%2 else -1),y,62,(CHL,CHL,OXY,OXY)[k],(CHLD,CHLD,OXYD,OXYD)[k])
    txt(cx,640,'旧手松一半，新手就搭上',50,b=1,a=cue(3));column(820,620,120,100,100*cue(5,.8)*(1-cue(6,.9))+30*cue(6,.9)+.1,430,gold);txt(880,665,'全拆散要的劲',42,g.sub,a=cue(5));txt(1000,620-129,'30',64,gold,b=1,a=cue(6))
    txt(1310,230,'能先估吗？',60,b=1);tag(1310,390,'不用全拆散',ice,380,cue(4),56);tag(1310,550,'打个三成',gold,380,cue(6),62)


def s16():
    v=ease(during(1,3));x=mix(110,272,v);z=ease(cue(3,.9));d=mix(49,90,z)
    ball(390,350,58,CHL,CHLD);ball(390+2*d,350,58,CHL,CHLD);hat(x,350,1.7,0,1-.0*z) if z<.6 else hat(mix(x,308,z),350,1.7)
    if z>.3:hand(390+2*d,350,58,0,z,1.5)
    txt(440,510,'空着手，凑上去就行',52,gold,b=1,a=cue(2));column(840,650,110,242,242*mix(1,.055,cue(4,1.2)),470,gold);txt(895,145,'242',58,GLASS,b=1);txt(970,620,'5.5%',58,gold,-1,b=1,a=cue(4))
    tag(1310,260,'空着一只手',gold,380,cue(2),58);tag(1310,420,'更省劲',mint,380,cue(3),60);txt(1310,580,'放热那个方向',42,g.sub,a=cue(4))


def s17():
    Y,S=640,1.75;box(150,Y-242*S,150,242*S,coral,6);txt(225,Y-242*S-42,'242',66,coral,b=1);txt(225,Y+48,'硬拆开',48,coral,b=1)
    for x,h,i,q,t in((470,13.3,3,gold,'算的'),(730,13,4,mint,'量的')):c=cue(i,.7);box(x,Y-h*S*c-.1,150,h*S*c+.1,q,3);txt(x+75,Y-h*S-50,'13',86,q,b=1,a=c);txt(x+75,Y+48,t,48,q,b=1,a=max(.35,c))
    line(110,Y,960,Y,GLASS,7);u=(g.T*.5)%1;X=mix(430,560,min(1,u*2));hat(X,300,1.3,0);cl2(700,300,1.3);flash(595,300,60,1-abs(u-.55)*7) if .42<u<.69 else None
    tag(1310,330,'十来份就够',gold,400,cue(2),60);txt(1310,480,'算的和量的一样',48,mint,b=1,a=cue(5));txt(1310,580,'单位 kJ/mol',34,g.sub)


def s18():
    Y=640;line(560,150,560,690,GLASS,5,.5);v=ease(during(2,4));d=mix(34,105,v);j=5*sin(30*g.T)*(1 if 0<v<1 else 0)
    for k in(-1,1):ball(210+k*d+j*k,270,46,CHL,CHLD)
    txt(210,400,'光拆',54,coral,b=1);column(400,Y,90,242,242*v+.1,430,coral);txt(445,Y+46,'242',52,coral,b=1,a=cue(4))
    b=ease(during(5,6));d=mix(115,39,b);a=max(.35,cue(5))
    for k in(-1,1):clat(760+k*d,270,1.35,(0 if k<0 else pi) if b<.9 else None,a)
    if b>.9:flash(760,270,120,1-clamp((b-.9)*8),'fff0a8')
    txt(760,400,'光搭',54,mint,b=1,a=a);column(970,Y,90,242,.1,430,mint,a);line(970,Y-3,1060,Y-3,mint,9,cue(6));txt(1015,Y+46,'0',60,mint,b=1,a=cue(6))
    tag(1310,290,'拆：全得花',coral,380,cue(4),56);tag(1310,460,'搭：不用花',mint,380,cue(6),56)


def s19():
    hot=cue(5,.3);c=ease(during(5,7));a,h=pair_view(hot,c,1);txt(310,715,'冷天' if hot<.5 else '热天',50,ice if hot<.5 else coral,b=1);txt(840,640-h-68,f'{lean(c):.1f}',64,gold,b=1);txt(840,705,'分子的坎',50,gold,b=1)
    tag(1310,230,'墙是死的',ice,400,cue(2),58);tag(1310,390,'坎是减出来的',gold,400,cue(4),54);tag(1310,550,'一热，跟着动',coral,400,cue(7),54)


def s20():
    f=cue(5,.2);v=clamp(during(5,6)*1.1) if f>.02 else 0;jar(v)
    if 0<f and v<.6:poly([(70,160),(330,360),(330,440)],'fff4b0',a=.5*f*(1-v));ray(70,170,330,400,clamp(cue(5,.7)))
    box(30,135,80,50,'c9d3d8',8,a=max(.35,f));tag(1310,230,'几天都没事' if v<=0 else '一下全变了',ice if v<=0 else coral,400,cue(4) if v<=0 else cue(6),56);tag(1310,400,'一份光拆一个',gold,400,cue(8),54);qmark(1310,590,160,cue(10,.4))


def poster():
    g.T=1.;climb(.9,True);barrier(620,640,440,300,GLASS,.35);barrier(620,640,440,335,gold);bead(620,640,440,335,.3,mint);txt(840,250,'105.5',64,gold,b=1);qmark(1310,420,240,1)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
