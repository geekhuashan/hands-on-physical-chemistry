"""第 130 集（§13.3 表面吸附）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


OILQ='f0b84a'


def mol(x,y,turn=0.,s=.62,a=1,tail=74,kind=0,sign=0):surf(x,y,turn,s,kind,a,sign,tail)


def tank(x,y,w,h,a=1,q='1b5f80'):
    with layer(opacity=a):box(x,y,w,h,q,8,a=.85);line(x,y,x+w,y,GLASS,6)


def basin(x,y,w,h):
    poly([(x+8,y+70),(x+w-8,y+70),(x+w-50,y+h-6),(x+50,y+h-6)],'1f6a8c',a=.9);line(x+20,y+70,x+w-20,y+70,GLASS,5,.8)
    path([(x,y),(x+46,y+h),(x+w-46,y+h),(x+w,y)],'dfe6ea',11)


def foam(x,y,v,a=1,mols=True):
    """A heap of bubbles; surfactant sits in every wall."""
    if v<.01:return
    with layer(x,y,opacity=a):
        for k,(u,w,r) in enumerate(((-150,-20,46),(-62,-34,58),(40,-30,54),(136,-22,48),(-104,-96,42),(-8,-112,52),(88,-98,44),(36,-176,38))):
            s=clamp(v*2.4-.18*k)
            if s>0:
                R=r*s;dot(u,w,R,'dff4fb',a=.16);dot(u,w,R,'dff4fb',4,a=.9)
                if mols:
                    for j in range(7):t=2*pi*j/7+k;dot(u+R*cos(t),w+R*sin(t),8*s,NON)


def s01():
    v=cue(3,1.2);w=cue(4,1.4);basin(160,330,760,330)
    P=spots(2,46,240,430,600,190,42)
    for k in range(46):
        x,y=P[k];dx,dy=wob(k,6)
        if k<30 and v>0:
            p=clamp(v*2-.03*k);y=mix(y,395,p);a=1-clamp(6*p-5)
        else:a=1
        mol(x+dx,y+dy,.9*sin(k*2.1+.4*g.T),.42,a)
    foam(mix(540,1250,ease(w)),mix(385,520,w)-150*sin(pi*w),v)
    if w>.02:
        with layer(mix(540,1250,ease(w)),mix(385,520,w)-150*sin(pi*w)):line(-210,34,210,34,'d8dfe3',12);line(210,34,290,-40,'d8dfe3',12)
    tag(540,240,'少了一大截',coral,440,cue(5),54);qmark(1250,180,130,cue(6,.4))


def s02():
    tank(110,360,680,290);a=cue(1)
    for k in range(17):mol(140+39*k,362,.04*sin(2*g.T+k),.7,a)
    for k,(x,y) in enumerate(((240,540),(520,590),(680,500))):dx,dy=wob(k,9);mol(x+dx,y+dy,1.5*k+.3*g.T,.6,a)
    dashed_box(120,296,660,84,gold,5,cue(2)*(.6+.4*sin(4*g.T)),8);tag(450,230,'薄薄一层',gold,380,cue(2),54)
    for k,(y,t,i) in enumerate(((240,'两倍',5),(390,'一百倍',6),(540,'十万倍',7))):tag(1120,y,t,ice,320,.2+.8*cue(i,.4),64)
    qmark(1400,390,180,cue(8,.4))


def s03():
    def right():
        v=cue(2,1.8);line(880,330,1500,330,'2f7f9c',6);box(880,333,620,300,'a9d3e0',4)
        for k,(x,y) in enumerate(spots(8,13,920,400,540,200,80)):
            p=ease(clamp(v*1.8-.06*k)) if k<11 else 0;dx,dy=wob(k,6)
            with layer(mix(x+dx,912+54*k,p),mix(y+dy,333,p),.8,(1-p)*(1.7*k+.3*g.T)):path([((5 if i%2 else -5)*(i>0),-14-10*i) for i in range(7)],'b98a2f',8);dot(0,0,16,'2f7f9c')
        if cue(3)>.02:
            for k in range(11):txt(912+54*k,385,str(k+1),34,'1a4b5e',b=1,a=clamp(cue(3,1.)*2-.1*k))
    signpost('§13.3','溶液的表面吸附','第六版下册　第 347–352 页','',right)


def dial(x,y,v,t,r=1.):
    with layer(x,y,r):
        dot(0,0,150,'12303e');dot(0,0,150,ALLOY,8)
        for k in range(9):
            a=(135+270*k/8)*pi/180;line(114*cos(a),114*sin(a),136*cos(a),136*sin(a),ice,6)
        a=(135+270*v+1.5*sin(8*g.T))*pi/180;line(0,0,104*cos(a),104*sin(a),coral,10);dot(0,0,15,'ffffff');txt(0,-192,t,46,ice,b=1)


def rise(n,N,v,x0=150,x1=1010,y=400,seed=6,s=.66,deep=230):
    """N molecules in the water; the first n climb to the surface as v goes 0 to 1."""
    P=spots(seed,N,x0+10,y+70,x1-x0-20,deep-90,62);f=(x1-x0)/max(1,n-1)
    for k in range(N):
        x,y0=P[k];dx,dy=wob(k,7);t0=1.7*k+.35*g.T
        p=ease(clamp(v*2.2-1.2*k/n)) if k<n else 0
        mol(mix(x+dx,x0+f*k,p),mix(y0+dy,y+2,p),(atan_(t0))*(1-p)+.04*sin(2*g.T+k)*p,s)


def atan_(t):return (t+pi)%(2*pi)-pi


def s04():
    tank(110,400,940,270);v=ease(during(3,4)) if cue(3,.1)>.02 else 0;rise(15,20,v)
    tag(1300,620,'水面松一点',mint,400,cue(6),54);dial(1300,370,mix(.8,.5,cue(5,1.4)),'水面多紧');tag(340,230,'怕水的尾巴',TAIL,420,cue(2)*(1-.0*v),54)


def s05():
    tank(110,400,940,270);n=13;X=lambda k:160+70*k;P=spots(16,9,150,500,860,140,90)
    for k in range(n):
        if k in(3,8):continue
        mol(X(k),402,.04*sin(2*g.T+k),.66)
    for k in range(2,9):dx,dy=wob(k,7);mol(P[k][0]+dx,P[k][1]+dy,atan_(1.7*k+.3*g.T),.66)
    u=(g.T*.45)%1;e=ease(u);a,b=cue(3),cue(4)
    for j,k in enumerate((3,8)):
        x,y=P[j];
        # one leaves the surface while its partner arrives
        q=e*a;mol(mix(X(k),x,q),mix(402,y,q)+30*sin(pi*q),2.4*q,.66);r=e*b
        mol(mix(x+40,X(k),r)if b>.02 else x+40,(mix(y,402,r) if b>.02 else y),2.4*(1-r),.66,1 if b<.02 else min(1,8*(1-u)*(1)+.0) if u>.9 else 1)
    arr(1230,300,1230,440,coral,13,a);arr(1380,440,1380,300,mint,13,b);tag(1230,510,'往下溜',coral,280,a,50);tag(1390,230,'往上跑',mint,280,b,50)
    tag(1300,620,'一样多，停住',gold,440,cue(5),54)


def conc(x):
    """Water density profile across the surface, 1 deep in the liquid, 0 in air."""
    return 1/(1+2.718281828**((x-.0)*6))


def s06():
    R=Random(9);x0,y0,w,h=110,160,560,500;box(x0,y0,w,h,'0b2431',8);a=cue(5,1.4)
    for i in range(300):
        x,y=R.random(),R.random();d=conc((.42-y)*4)
        if R.random()<d*.9+.01:dx,dy=wob(i,3+6*(y<.45));dot(x0+14+(w-28)*x+dx,y0+14+(h-28)*y+dy,10,'5db2ff',a=.95)
    b=cue(3)*(1-cue(5))
    for k in range(3):line(x0,y0+h*(.34+.08*k)+10*sin(3*g.T+k),x0+w,y0+h*(.34+.08*k)+10*sin(3*g.T+k),coral,5,b*.8)
    qmark(740,y0+h*.42,110,b)
    gx,gy=860,170;line(gx,gy,gx,660,ALLOY,6);line(gx,660,1460,660,ALLOY,6);n=int(60*a)
    if n>1:path([(gx+20+480*conc((.42-i/60)*4),gy+490*i/60) for i in range(n+1)],mint,9)
    txt(1180,700,'水有多密',44,ice,b=1,a=a)
    c=cue(6)
    if c>.02:box(gx+6,gy+490*.25,540,490*.34,gold,4,a=.16*c);tag(1290,235,'好几个分子宽',gold,420,c,48)


def s07():
    gx,gy,W,H=250,600,1060,400;f=lambda u:gy-H*conc((u-.5)*2.6)
    line(gx,gy,gx+W+40,gy,ALLOY,6);line(gx,gy,gx,160,ALLOY,6);txt(gx+W/2,660,'从水里到空气',44,ice,b=1);txt(gx+20,150,'水有多密',44,ice,-1,b=1)
    u=mix(.3,.5,ease(during(2,4))) if cue(2,.1)>.02 else .3
    u+=.05*sin(pi*clamp(during(2,3)))*0;X=gx+W*u;a=cue(1)
    k=int(60*u)
    A=[(gx+W*i/60,f(i/60)) for i in range(k+1)];B=[(gx+W*i/60,f(i/60)) for i in range(k,61)]
    L=clamp(a*2-.4)
    poly([(gx,gy-H)]+[(X,gy-H)]+[(X,f(u))]+A[::-1],coral,a=.55*L);poly([(X,f(u))]+B+[(gx+W,gy),(X,gy)],mint,a=.55*L)
    path([(gx+W*i/60,f(i/60)) for i in range(61)],'5db2ff',9);line(X,170,X,gy+14,gold,8,a)
    tag(X+110,225,'缺的',coral,200,cue(4)*(1),52);tag(X-110,550,'多的',mint,200,cue(3),52)
    tag(1230,320,'一样大，水不多不少',gold,520,cue(5),50);txt(1400,700,'图 13.11',32,g.sub)


def s08():
    tank(110,420,900,250);line(90,420,1030,420,gold,8);P=spots(26,8,150,500,820,140,110);a=cue(3,1.);b=cue(5,1.2)
    for k in range(8):dx,dy=wob(k,7);mol(P[k][0]+dx,P[k][1]+dy,atan_(1.7*k+.3*g.T),.72,clamp(a*2-.12*k))
    for k in range(17):mol(150+51*k,422,.04*sin(2*g.T+k),.72,clamp(b*2.2-.07*k))
    dashed_box(124,346,872,92,mint,5,cue(6),8)
    txt(560,305,'画好的线',44,gold,b=1,a=cue(1)*(1-b));tag(1270,560,'该有 8 个',ice,360,cue(4),56);tag(1270,390,'多出 17 个',mint,380,cue(6),60);tag(1270,250,'水面囤的',gold,360,cue(7),54)


def s09():
    y=440;tank(110,y,1000,230);v=ease(during(3,4)) if cue(3,.1)>.02 else 0;X=mix(1180,230,v)
    for k in range(25):
        x=135+39*k
        if x<X-10:mol(x,y+2,.03*sin(2*g.T+k),.66)
        else:
            i=(x-X)/39;t=min(i*.23,6.);r=26+5.5*t*2;mol(X+30+i*9,y-30-min(120,10*i)+6*sin(i),.5+.2*i,.5) if i<12 else None
    a=cue(2);poly([(X-26,y+10),(X+150,y-46),(X+162,y-22),(X-10,y+18)],'dfe8ec',a=a);poly([(X+138,y-72),(X+250,y-110),(X+262,y-60),(X+150,y-22)],'8a5a3a',a=a)
    b=cue(5);tag(820,210,'约 0.05 mm 厚',gold,460,b,58);txt(820,285,'半根头发丝',46,ice,b=1,a=b)
    c=cue(6)
    with layer(1330,420,opacity=.3+.7*c):
        path([(-70,-130),(-70,120),(70,120),(70,-130)],GLASS,8);box(-66,120-110*c,132,110*c+.1,'2f9a86',8)
        for k in range(5):
            if c>.5:dx,dy=wob(k,4);mol(-40+20*k+dx,60+dy+12*(k%2),atan_(k*2.),.4)
        txt(0,175,'拿去化验',46,ice,b=1)


def balance(x,y,f,wet=True,a=1,w=150):
    """Hanging plate dipping in the surface at y; pointer scale above. f in 0..1."""
    with layer(x,y,opacity=a):
        box(-130,-300,260,104,'173f52',14);box(-130,-300,260,104,ALLOY,14,5);line(-104,-236,104,-236,ice,4)
        for k in range(9):line(-104+26*k,-236,-104+26*k,-252,ice,4)
        X=-104+208*f+2*sin(8*g.T);poly([(X,-236),(X-14,-208),(X+14,-208)],coral)
        line(0,-196,0,-110,'d8dfe3',5);box(-16,-110,32,140,'dfe8ec',4)
        if wet:
            for s in(-1,1):path([(s*16,-34),(s*20,-16),(s*36,-4),(s*70,0)],WAT,7)


def s10():
    tank(110,470,800,200);balance(510,470,.86,a=1);a=cue(5)
    if cue(6)>.02:
        for s in(-1,1):arr(510+s*60,500,510+s*60,600,coral,11,cue(6))
    tag(1250,250,'水面绷得多紧',gold,460,cue(3),56);tag(1250,400,'往下拉多大劲',coral,460,cue(6),56);tag(1250,550,'秤上有数',mint,400,cue(8),56)


def s11():
    tank(110,490,600,190);v=clamp(during(2,4));n=int(4*v*.999) if v<1 else 4;e=(n+ease(clamp((4*v-n)*1.6)))/4 if v<1 else 1
    f=mix(.9,.3,e);balance(410,490,f)
    for k in range(12):
        x=(134+22*k if k<6 else 556+24*(k-6));m=clamp(e*1.3*1.6-.13*((k*5)%12)+.0)
        mol(x,492,.04*sin(2*g.T+k),.6,m)
    gx,gy=880,590;line(gx,gy,1480,gy,ALLOY,6);line(gx,gy,gx,170,ALLOY,6)
    Y=lambda u:200+300*u;path([(gx+20+540*e*i/30,Y(e*i/30)) for i in range(31)],mint,9) if e>.01 else None
    dot(gx+20+540*e,Y(e),17,'ffffff')
    for k in range(5):line(gx+20+135*k,gy-10,gx+20+135*k,gy+10,ice,5);txt(gx+20+135*k,gy+44,('1','2','4','8','16')[k],42,ice,b=1)
    for k in range(4):
        q=clamp(4*e-k);X=gx+20+135*(k+1)
        if q>.9:line(X,Y(k/4),X,Y((k+1)/4),coral,7,q);line(X-135,Y(k/4),X,Y(k/4),ALLOY,3)
    txt(1180,686,'放了几份洗洁精',42,ice,b=1);txt(gx+20,160,'水面多紧',42,ice,-1,b=1);tag(1290,200,'退一截',coral,280,cue(3),50)


def s12():
    for k,(x0,d,q,i) in enumerate(((130,4,mint,3),(860,2,gold,4))):
        a=.35+.65*cue(i);v=cue(2,1.3)*(1 if k==0 else 1);v=cue(i,1.2);u=52
        with layer(opacity=a):
            line(x0,180,x0+600,180,ALLOY,4);line(x0+60,180,x0+60+400*v,180+d*u*v,q,11);dot(x0+60,180,13,'ffffff');dot(x0+60+400*v,180+d*u*v,16,'ffffff')
            if v>.95:line(x0+460,186,x0+460,180+d*u-14,coral,7);txt(x0+530,180+d*u/2,f'退 {d}',64,coral,b=1)
            tank(x0,560,600,110)
            m=cue(5,1.) 
            for j in range(12 if k==0 else 6):mol(x0+30+(49 if k==0 else 98)*j+(0 if k==0 else 24),562,.04*sin(2*g.T+j),.66,clamp(m*2-.09*j))
    txt(330,440,'浓度加一倍',44,ice,b=1,a=cue(2));txt(1060,440,'浓度加一倍',44,ice,b=1,a=cue(2))
    tag(800,700,'囤的也是两倍',mint,440,cue(6),52)


def s13():
    x0,y0,s=130,160,80;box(x0,y0,8*s,6*s,'1b5f80',6);v=cue(4,1.6)
    for r in range(6):
        for c in range(8):
            a=clamp(v*2.4-.03*(r*8+c));X,Y=x0+(c+.5)*s,y0+(r+.5)*s;dx,dy=wob(r*8+c,3)
            if a>0:dot(X+dx,Y+dy,23*a,NON);dot(X+dx,Y+dy,23*a,'1d7a66',4)
    b=cue(5)
    if b>.02:
        for c in range(9):line(x0+c*s,y0,x0+c*s,y0+6*s,gold,3,.5*b)
        for r in range(7):line(x0,y0+r*s,x0+8*s,y0+r*s,gold,3,.5*b)
        box(x0+3*s,y0+2*s,s,s,gold,2,7,a=b)
    txt(1180,270,'1.4 × 10¹⁸ 个',86,mint,b=1,a=cue(4));txt(1180,360,'每平方米',48,ice,b=1,a=cue(3))
    txt(1180,510,'0.71 nm²',86,gold,b=1,a=b);txt(1180,600,'每个分到的',48,ice,b=1,a=b);txt(450,686,'从上往下看水面',36,g.sub)


def s14():
    tank(110,330,560,330)
    for k in range(14):mol(135+39*k,332,.03*sin(2*g.T+k),.66,.35+.65*cue(3))
    for k,(x,y) in enumerate(((260,560),(540,500))):dx,dy=wob(k,8);mol(x+dx,y+dy,atan_(1.7*k+.3*g.T),.6)
    a=cue(3)
    if a>.02:line(700,284,700,332,gold,7,a);line(688,284,712,284,gold,7,a);line(688,332,712,332,gold,7,a);txt(725,308,'2 nm',50,gold,-1,b=1,a=a)
    v=cue(4,1.6);x0=930
    txt(x0,455,'底下',48,ice,-1,b=1);box(x0,490,6,70,WAT2,1);txt(x0,205,'水面',48,NON,-1,b=1)
    for r in range(4):
        q=clamp(v*4-r)
        if q>.01:box(x0,240+44*r,540*q,36,NON,4)
    txt(1200,620,'十万倍上下',92,mint,b=1,a=cue(5));txt(1200,690,'长短只是示意',32,g.sub)


def pairs(x,y,a=1,s=.9,ion=True):
    mol(x,y,0,s,a,74,-1,1)
    if ion:dot(x,y+44,19,'ff8f6b',a=a);txt(x,y+44,'+',32,'ffffff',b=1,a=a)


def s15():
    y=390;tank(110,y,820,270);v=ease(during(2,3)) if cue(2,.1)>.02 else 0
    for k in range(9):
        p=ease(clamp(v*1.9-.1*k));X=160+90*k;dx,dy=wob(k,5);yy=mix(560+20*(k%3),y+2,p)
        mol(X+dx*(1-p),yy+dy*(1-p),(atan_(1.3*k))*(1-p)*.4,.9,1,74,-1,1)
        ix,iy=mix(X+46*cos(k*2.),X,p),mix(yy+40*abs(sin(k*2.))+20,y+52,p);dot(ix+dx*(1-p),iy,19,'ff8f6b');txt(ix+dx*(1-p),iy,'+',32,'ffffff',b=1)
    dashed_box(484,y-90,76,172,gold,5,cue(4),8);a=cue(5)
    if a>.02:arr(1140,200,1140,330,NEG,13,a);arr(1300,200,1300,330,'ff8f6b',13,a)
    txt(1140,165,'脑袋',46,NEG,b=1,a=a);txt(1300,165,'离子',46,'ff8f6b',b=1,a=a)
    tag(1220,420,'退了两份',ice,360,a,54);tag(1220,570,'÷ 2',gold,300,cue(6),96)


def salt(x,y,k,a=1,shell=0.,lose=0.):
    q,t,r=(('c3a9e8','+',20),('9be08a','−',26))[k%2]
    if shell>0:
        for j in range(6):
            o=1-lose if j in(0,1) else 1;th=-pi/2+(j-.5)*pi/3+.3*sin(g.T);R=64+110*lose*(j in(0,1));X,Y=x+R*cos(th),y+R*sin(th)*(1-.3*lose*(j in(0,1)))
            dot(X,Y,20,'5db2ff',a=shell*a*(.35+.65*o));dot(X-15,Y-13,10,'ffffff',a=shell*a*(.35+.65*o));dot(X+15,Y-13,10,'ffffff',a=shell*a*(.35+.65*o))
    dot(x,y,r,q,a=a);txt(x,y,t,32,'10202a',b=1,a=a)


def s16():
    tank(110,430,800,250);v=ease(during(3,4)) if cue(3,.1)>.02 else 0;balance(510,430,mix(.55,.9,v));P=spots(44,26,150,530,720,120,40)
    for k in range(26):
        s=clamp((6+20*v)*cue(1,1.)-k);dx,dy=wob(k,4)
        if s>0:
            with layer(P[k][0]+dx,P[k][1]+dy,.8):salt(0,0,k,s)
    b=cue(6);dashed_box(126,438,768,62,gold,5,b,6);txt(260,470,'盐少',42,gold,b=1,a=b)
    tag(1250,300,'越放越紧',coral,400,cue(4),60);tag(1250,470,'水面上更少',gold,440,b,56)


def s17():
    y=300;tank(110,y,860,370);v=ease(during(4,5)) if cue(4,.1)>.02 else 0;b=ease(cue(6,1.));h=v*(1-b)
    Y=mix(520,y+24,h);salt(540,Y,0,1,cue(3,.8),clamp(h*1.5-.4))
    for k,(x,yy) in enumerate(((250,560),(820,570))):dx,dy=wob(k,7);salt(x+dx,yy+dy,k+1,1,cue(3,.8))
    if .05<v<.95 and b<.05:arr(700,500,700,380,ALLOY,9,1)
    if 0.05<b:arr(700,380,700,500,mint,9,b)
    tag(1250,280,'裹着一圈水','5db2ff',440,cue(3),56);tag(1250,420,'得脱掉几个',coral,440,cue(5),56);tag(1250,560,'舍不得，躲着',mint,460,cue(7),56)


def s18():
    x,y,w,h=420,290,360,400;box(x,y,w,h-5,'1b5f80',8,a=.9);path([(x,170),(x,y+h),(x+w,y+h),(x+w,170)],GLASS,9)
    v=cue(3,.8);P=spots(31,20,x+24,y+40,w-48,h-80,48);e=clamp(during(4,5)) if cue(4,.1)>.02 else 0
    for k in range(20):
        p=clamp(e*1.5-.07*k) if k<15 else 0;X,Y=P[k];dx,dy=wob(k,5);dot(X+dx,Y+dy,11,'ffcf5a',a=(1-clamp(p*4))*cue(2,.6))
    for k in range(8):
        u=(g.T*.32+k*.37)%1;R=Random(k+70);u=(g.T*.32+R.random())%1;X=x+50+(w-100)*R.random()+10*sin(6*u+k);Y=mix(y+h-20,y+6,u)
        if v>.02:
            dot(X,Y,24,'dff4fb',4,a=v*min(1,5*(1-u)))
            if e>.05 and e<.98:
                for j in range(4):t=1.57*j+k;dot(X+24*cos(t),Y+24*sin(t),9,'ffcf5a',a=min(1,5*(1-u))*u)
    f=clamp(e*1.2);s=cue(5,1.2)
    with layer(mix(600,1180,ease(s)),mix(290,420,s)-110*sin(pi*s),.8 if 1 else 1):
        for k,(u,z,r) in enumerate(((-150,-20,46),(-62,-34,54),(40,-30,54),(136,-22,48),(-104,-96,42),(-8,-106,48),(88,-98,44))):
            q=clamp(max(v*.4,f)*2-.16*k)
            if q>0:
                dot(u,z,r*q,'dff4fb',a=.15);dot(u,z,r*q,'dff4fb',4)
                for j in range(5):t=1.26*j+k;dot(u+r*q*cos(t),z+r*q*sin(t),11*q,'ffcf5a',a=clamp(f*1.5-.3))
    tag(210,420,'稀稀的',ice,260,cue(2),54);tag(1180,560,'捞浓了',gold,360,cue(6),62)


def s19():
    w=cue(6,1.4);v=cue(4,1.);basin(160,330,760,330)
    for k in range(15):
        p=clamp(v*2-.07*k);mol(215+47*k,402-40*p,.04*sin(2*g.T+k),.6,(.35+.65*cue(3))*(1-p))
    for k,(x,y) in enumerate(spots(3,5,280,480,520,130,110)):dx,dy=wob(k,6);mol(x+dx,y+dy,atan_(1.7*k+.3*g.T),.5)
    X,Y=mix(540,1250,ease(w)),mix(385,520,w)-150*sin(pi*w);foam(X,Y,v)
    if w>.02:
        with layer(X,Y):line(-210,34,210,34,'d8dfe3',12);line(210,34,290,-40,'d8dfe3',12)
    tag(1250,230,'十万倍浓',mint,440,cue(3),68);tag(1250,630,'带走了',gold,340,cue(6),58)


def bowl(x,y,r):
    dot(x,y,r+26,'dfe6ea');dot(x,y,r+26,'9fb0b8',5);dot(x,y,r,'8a5a2c')


def slick(x,y,r):
    dot(x,y,r,OILQ,a=.55)
    for k,q in enumerate(('ff9f7a','9fe0c8','a9b8ff')):dot(x,y,r*(.86-.2*k+.02*sin(2*g.T+k)),q,6,a=.6)
    dot(x,y,r,'fff0c2',6)


def s20():
    a=1-cue(5,.5)
    if a>.01:
        with layer(opacity=a):
            tank(110,450,1380,210);v=cue(1,1.2)
            for k in range(34):mol(140+40*k,452,(.25-.0*v)*sin(1.4*g.T+k)*cue(2),.66,clamp(v*2.4-.04*k))
            u=cue(3,1.3)
            if u>.02:
                y=mix(170,352,u*u);r=44;poly([(800+r*cos(t),y+r*sin(t)) for t in [-.35+(pi+.7)*i/40 for i in range(41)]]+[(800,y-1.9*r)],OILQ)
            qmark(1050,270,140,cue(4,.4));tag(330,590,'水面松了',mint,360,cue(2),54)
    b=cue(5,.6)
    if b>.01:
        with layer(opacity=b):
            v=cue(6,1.3)
            for k in range(2):bowl(420+760*k,370,200);slick(420+760*k,370,mix(40,192,v) if k==0 else 46)
            tag(420,650,'铺开了',mint,340,cue(6),56);tag(1180,650,'缩成一圈',coral,360,cue(7),56)


def poster():
    g.T=1.
    tank(110,360,1380,300)
    for k in range(34):mol(140+40*k,362,.03*sin(k),.8)
    for k,(x,y) in enumerate(((380,560),(840,600),(1220,540))):mol(x,y,1.5*k+.6,.8)
    tag(800,220,'浓了十万倍',mint,560,1,76)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
