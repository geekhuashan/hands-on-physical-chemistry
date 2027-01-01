"""第 132 集（§13.5 膜）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


def cap(x,y,th,A=26000,q=WAT,a=1,rim='dff4fb',turn=0.):
    """A drop of fixed section area sitting at (x, y) with contact angle th degrees. Returns half-width, height."""
    t=min(max(th,6),174)*pi/180;R=sqrt(A/(t-sin(t)*cos(t)));c=-R*cos(t)*-1
    pts=[(R*sin(u),R*cos(t)-R*cos(u)) for u in [-t+2*t*i/60 for i in range(61)]]
    with layer(x,y,1,turn,opacity=a):
        poly(pts,q,a=.92);path(pts,rim,5)
        if th>40:dot(-R*.35*sin(t),R*cos(t)-R*.6,max(6,R*.1),'ffffff',a=.75)
    return R*sin(t),R*(1-cos(t))


def slab(x,y,w,h=70,q='5f8fa3',a=1,t=''):
    with layer(opacity=a):
        box(x,y,w,h,q,6,a=.55);line(x,y,x+w,y,'cfe6ee',5)
        if t:txt(x+70,y+h/2+4,t,40,'ffffff',b=1)


def leaf0():
    pts=[(-310,0)]+[(-310+20*i,-10*sin(pi*i/31)) for i in range(1,31)]+[(310,0)]+[(310-20*i,70*sin(pi*i/31)) for i in range(1,31)]
    poly(pts,'3f8f4f');path(pts+pts[:1],'246332',5);line(-310,8,350,8,'246332',6)
    for k in range(6):line(-210+80*k,8,-165+80*k,44,'246332',3)


def mol(x,y,turn,s=.62,a=1,c=0):surf(x,y,turn,s,(0,-1,1)[c],a,0)


PX,PY,NP,GAP=380,450,20,34


def trough(k1,k2,k3=0.,N=NP,view=1.,lev=True,bar=True):
    """Side view of a trough. k1, k2, k3: molecules moved to the plate on the up, down and second up stroke."""
    off=(k1-k2+k3)*GAP;box(110,PY,1010,255,'1b5f80',8,a=.85);line(110,PY,PX-60,PY,GLASS,6)
    box(PX-60,PY-32-off,60,282,'a8c9d6',5,a=.85);line(PX,PY-32-off,PX,PY+250-off,'eaf7fb',5)
    D=17*.62*2+70*.62
    for i in range(N):
        u=i-(k1+k2+k3)+.5
        if u>=.5:x,y,t=PX+22+GAP*(u-.0),PY+2,0
        else:
            f=clamp(.5-u);
            if i<k1:y=PY-GAP*(k1-i-.5)+GAP*(k2-k3);x=PX+12;t=pi/2;L=0
            elif i<k1+k2:y=PY+GAP*(k1+k2-i-.5)-GAP*k3;x=PX+12+D;t=-pi/2
            else:y=PY-GAP*(k1+k2+k3-i-.5);x=PX+12+D+17;t=pi/2
            e=ease(min(1,f*1.0+.0)) if f<1 else 1
            x,y,t=mix(PX+22+GAP*.5,x,e),mix(PY+2,y,e),t*e
        mol(x,y,t)
    line(PX,PY,1120,PY,GLASS,4,.45)
    xb=PX+22+GAP*(N-k1-k2-k3)+GAP*.55
    if bar:box(xb,PY-70,24,110,coral,5)
    return xb


def stack(x,y,w,n,dirs,s=.62,a=1,cols=None,lit=None):
    """Plate on the left at x, layers to the right; dirs: 1 head inward, -1 tail inward."""
    D=(17*2+70)*s;rows=int(w/36)
    for j in range(ceil_(n)):
        b=clamp(n-j)
        for r in range(rows):
            d=dirs[j%len(dirs)];X=x+D*j+(17*s+2 if d>0 else D-17*s-2)
            mol(X+120*(1-b),y+36*r+18,pi/2 if d>0 else -pi/2,s,a*b,cols[j] if cols else 0)
    return x+D*n


def ceil_(n):return int(n) if n==int(n) else int(n)+1


def plate(x,y,w,h,a=1,q='a8c9d6'):
    with layer(opacity=a):box(x,y,w,h,q,6,a=.85);line(x+w,y,x+w,y+h,'eaf7fb',5)


def bath(x,y,w,h):
    box(x+5,y+60,w-10,h-65,'2c7ea6',8,a=.75);line(x+5,y+60,x+w-5,y+60,GLASS,5,.8);path([(x,y),(x,y+h),(x+w,y+h),(x+w,y)],GLASS,8)


def lens(x,y,r,a=1):
    dot(x,y,r,'0b2431',a=a);dot(x,y,r,gold,9,a=a)


def s01():
    v=during(3,3) if cue(3,.1)>.02 else 0;e=ease(v);d=ease(cue(2,.9))*(1-e)
    y=mix(150,330,d);box(390,y,110,300,'a8c9d6',6,a=.85);line(390,y+4,390,y+296,'eaf7fb',4);bath(220,390,450,260)
    a=cue(5,.6)
    if a>.02:
        line(505,y+110,905,300,gold,4,a);line(505,y+130,905,520,gold,4,a);lens(1090,410,230,a)
        with layer(opacity=a):
            pts=[(1090+226*cos(t),410+226*sin(t)) for t in [pi*.62+2*pi*.38*i/30 for i in range(31)]];poly(pts,'a8c9d6',a=.85);line(pts[0][0],pts[0][1],pts[-1][0],pts[-1][1],'eaf7fb',6)
        q=cue(6,1.2);X=1090+226*cos(pi*.62)
        for r in range(9):
            b=clamp(q*2-.12*r);Y=410-176+44*r
            if b>0:mol(X+20+150*(1-b),Y,pi/2,.95,b)
    tag(1090,690,'一层，一个分子厚',mint,620,cue(7),52) if a>.5 else None


def s02():
    v=cue(2,1.2);x=150
    plate(x,190,90,360);stack(x+96,190,360,10*v,(1,-1),.36)
    txt(x+300,610,'十层',56,ice,b=1,a=cue(2));dot(920,370,160,'5a3d2e');dot(920,370,160,'a87f66',7);dot(920,370,56,'3c271c',a=.7);tag(920,610,'头发丝',OIL,300,.3+.7*cue(4),56)
    for k,(y,t,i) in enumerate(((240,'十分之一',4),(380,'百分之一',5),(520,'几千分之一',6))):
        b=.2+.8*cue(i,.4);tag(1300,y,t,ice,380,b,60)
    qmark(1300,655,110,cue(7,.4))


def s03():
    def right():
        a=.35+.65*cue(2);b=.2+.8*cue(3)
        with layer(opacity=a):
            box(900,170,60,210,'8fb0bd',5);line(960,170,960,380,'5d7f8d',5)
            for j in range(4):
                for r in range(5):
                    d=1 if j%2==0 else -1;X=966+62*j+(12 if d>0 else 50)+50*(1-clamp(cue(2,1.2)*3-.5*j));
                    with layer(X,195+40*r,.6,d*pi/2):path([((5 if i%2 else -5)*(i>0),-14-10*i) for i in range(6)],'b98a2f',8);dot(0,0,16,'2f7f9c')
        with layer(opacity=b):
            for k in range(26):
                t=2*pi*k/26+.1*g.T
                for R,s in((128,1),(96,-1)):
                    with layer(1130+R*1.1*cos(t),555+R*.85*sin(t),.42,t+(-pi/2 if s>0 else pi/2)):line(0,0,0,-34,'b98a2f',8);dot(0,0,16,'2f7f9c')
        txt(1370,275,'人贴的',44,'7c5a14',b=1,a=a);txt(1400,555,'细胞的',44,'2f7f9c',b=1,a=b)
    signpost('§13.5','膜','第六版下册　第 360–363 页','',right)


def s04():
    v=cue(4,1.8);box(110,430,1380,240,'1b5f80',8,a=.85);line(110,430,1490,430,GLASS,5,.7)
    R=Random(4)
    for i in range(22):
        b=cue(1,1.2);x0=150+58*i+22*(R.random()-.5);x1=150+39*i;dx,dy=wob(i,1);q=clamp(b*2.2-.05*i);x=mix(x0,x1,v)
        mol(x+14*(1-v)*sin(1.3*g.T+i),432-170*(1-q)*(1-q),(.55*sin(1.1*g.T+2.1*i))*(1-v)*1.0,.72,min(1,2*q))
    xb=mix(1440,150+39*21+34,v);box(xb,350,28,130,coral,6)
    if v>.05:arr(xb+150,300,xb+30,300,coral,10,min(1,3*v)*(1-.6*max(0,v-.9)*10))
    tag(300,610,'脑袋在水里',NON,420,cue(2),50);tag(300,250,'尾巴翘在天上',gold,480,cue(3),50);tag(800,610,'一个挨一个',mint,440,cue(5),54);tag(1240,610,'挡板',coral,240,cue(4),50)


def s05():
    k=7*ease(during(1,5));xb=trough(k,0)
    tag(700,250,'脑袋抓住玻璃',NON,480,cue(2),50);tag(1320,300,'挡板跟着补',coral,400,cue(5),54)
    if 0<k<6.9:arr(280,330,280,230,gold,10,1);arr(xb+130,480,xb+36,480,coral,9,cue(4))
    txt(1320,440,f'玻璃上 {int(k+.3)} 个',50,ice,b=1,a=cue(3));txt(1320,520,f'水面上 {NP-int(k+.3)} 个',50,ice,b=1,a=cue(3))


def s06():
    k=6*ease(clamp(during(2,4)*1.05));xb=trough(7,k)
    if 0<k<5.9:arr(280,230,280,330,gold,10,1)
    tag(1320,260,'外头全是尾巴',gold,440,cue(2),52);tag(1320,380,'尾巴碰尾巴',mint,440,cue(3),52);tag(1320,540,'一上一下，两层',ice,460,cue(6),54)


def s07():
    for k,(x,i,d,t,u) in enumerate(((110,2,(-1,),'只在按下去时贴','X 型'),(600,3,(1,),'只在提上来时贴','Z 型'),(1090,5,(-1,1),'上下都贴','Y 型'))):
        b=.25+.75*cue(i,.5);v=cue(i,1.5) if k<2 else cue(5,1.5)
        plate(x,210,70,290,b);stack(x+76,210,290,4*v if v>.01 else 0,d,.62,b)
        txt(x+190,565,t,46,(ice,ice,mint)[k],b=1,a=b);txt(x+190,635,u,40,g.sub,a=b)
        y=mix(-34,34,(g.T*.6)%1)*(1 if k==0 else -1 if k==1 else 0)+(34*sin(3*g.T) if k==2 else 0);s=1 if k==0 else -1 if k==1 else (1 if cos(3*g.T)>0 else -1)
        arr(x+35,345+y-34*s,x+35,345+y+34*s,gold,9,b)
    txt(1060,160,'',30,ice) ;txt(800,690,'图 13.17',32,g.sub)
    if cue(6)>.02:
        D=104*.62
        for j,i in((1,6),(2,7),(3,6)):line(1166+D*j,196,1166+D*j,512,NON if j%2 else gold,5,cue(i))


def s08():
    n=max(cue(1,.6),10*ease(during(2,2)) if cue(2,.1)>.02 else 0);plate(110,200,80,330);D=(17*2+70)*.46
    e=stack(194,200,330,n,(1,-1),.46)
    line(194,565,e,565,mint,6);line(194,553,194,577,mint,6);line(e,553,e,577,mint,6);txt((194+e)/2 if n>3 else 280,625,f'{2*n:.0f} nm',80,mint,b=1)
    a=.2+.8*cue(3);dot(1180,360,200,'5a3d2e',a=a);dot(1180,360,200,'a87f66',7,a=a);dot(1180,360,66,'3c271c',a=.7*a)
    txt(1180,620,'头发丝约 80 000 nm',50,OIL,b=1,a=a);b=cue(4)
    if b>.02:line(1180,160,1180,160,mint,1);txt(1180,360,'4000 倍',84,'ffffff',b=1,a=b)
    txt(1180,686,'不按比例',32,g.sub)


def tiles(x,y,n,q,a=1,miss=(),s=78):
    for k in range(10):
        X,Y=x+(k%2)*s,y+(k//2)*s;dashed_box(X+4,Y+4,s-8,s-8,ALLOY,3,.7*a,4);b=clamp(n-k)
        if b>0 and k not in miss:box(X+4,Y+4,(s-8),(s-8)*b,q,4,a=a)


def s09():
    v=ease(during(3,3)) if cue(3,.1)>.02 else 0;w=ease(during(3,4)) if cue(3,.1)>.02 else 0
    v=w;plate(290,160,166,440);tiles(295,180,10*v,'7fe0c6')
    box(770,180,440,400,'1b5f80',8);N=10*(1-v)
    for k in range(60):
        r,c=k//10,k%10
        dot(792+44*c*1.0*(1),210+68*r,13,NON,a=1 if 792+44*c<mix(1186,1036,v) else 0);dot(792+44*c,210+68*r,13,'1d7a66',3,a=1 if 792+44*c<mix(1186,1036,v) else 0)
    X=mix(1206,1052,v);box(X,170,24,420,coral,5)
    if v>.03:dashed_box(X+28,184,max(8,1182-X),392,coral,4,1,6)
    tag(372,655,'玻璃走过 10 cm²',mint,500,cue(3),50);tag(990,655,'水面少了 10 cm²',coral,500,cue(4),50);txt(990,140,'从上往下看水面',36,g.sub)
    tag(1390,370,'贴满了',gold,280,cue(5),62)


def s10():
    v=cue(1,1.2);plate(150,150,166,410);tiles(155,160,10,'7fe0c6',1,(3,8) if 0 else ())
    m=cue(2,.6)
    for k in(3,8):
        X,Y=155+(k%2)*78,160+(k//2)*78;box(X+3,Y+3,72,72,'a8c9d6',4,a=m);dashed_box(X+4,Y+4,70,70,coral,5,m,4)
    txt(238,625,'少了 8 cm²',52,coral,b=1,a=v);tag(470,300,'漏两成',coral,280,m,58)
    a=.25+.75*cue(3);k=cue(4,1.);u=38;x0=720
    txt(x0,210,'贴满，十层',46,ice,-1,b=1,a=a);box(x0,245,20*u,80,mint,8,a=a);txt(x0+10*u,288,'20 nm',52,'0c2a3a',b=1,a=a)
    txt(x0,420,'每层漏两成',46,ice,-1,b=1,a=a);dashed_box(x0,455,20*u,80,ALLOY,4,a,8);box(x0,455,mix(20,16,k)*u,80,coral,8,a=a);txt(x0+8*u,498,f'{mix(20,16,k):.0f} nm',52,'2b0f08',b=1,a=a)


def s11():
    v=10*ease(during(2,3)) if cue(2,.1)>.02 else 0;x0,y0,s=180,170,110
    plate(x0-12,y0-12,4*s+24,4*s+24)
    for r in range(4):
        for c in range(4):
            bad=(r==3 and c==3)or(r==3 and c==2)or(r==2 and c==3);X,Y=x0+c*s,y0+r*s
            if bad:dashed_box(X+4,Y+4,s-8,s-8,coral,5,cue(2),4)
            elif v>.05:box(X+3,Y+3,s-6,s-6,'2fae93',4,a=min(.95,.25+.07*v));txt(X+s/2,Y+s/2,str(int(v)),46,'ffffff',b=1)
    tag(1100,230,'平均 16 nm',ice,420,cue(1),62)
    y=560;box(820,y,620,40,'a8c9d6',4,a=.85)
    for j in range(int(v)):box(820,y-14*(j+1),500,12,'2fae93',2)
    a=cue(4)
    if a>.02:arr(1380,430,1380,545,coral,10,a)
    tag(1380,385,'还是光玻璃',coral,360,a,54);txt(1070,650,'从侧面看',38,g.sub)


def s12():
    n=ease(during(3,5)) if cue(3,.1)>.02 else 0
    v=8*n;plate(110,170,80,370);e=stack(194,170,370,v,(1,-1),.62,1,[0,0,0,2,2,0,0,0])
    txt(450,620,f'{int(v+.2)} 层',80,mint,b=1);tag(450,118 if 0 else 690,'中间换一种',POS,400,cue(5),46)
    a=cue(6);b=cue(7)
    box(980,250,440,130,'173f52',14,a=.3+.7*a);txt(1200,316,'传感器',54,ice,b=1,a=.3+.7*a)
    box(980,450,440,130,'173f52',14,a=.3+.7*b);txt(1200,516,'光电器件',54,ice,b=1,a=.3+.7*b)
    for y,z in((316,a),(516,b)):
        line(740,y,980,y,ALLOY,6,.3+.7*z);dot(1365,y,17,mint,a=z*(.5+.5*sin(6*g.T)**2));p=(g.T*.8)%1;dot(mix(740,980,p),y,10,gold,a=z)
    


def sheet(y=400,x0=110,x1=1120,skip=(),a=1,s=.72):
    """A lipid bilayer seen from the side."""
    n=int((x1-x0)/34)
    for k in range(n):
        x=x0+17+34*k
        if any(abs(x-c)<w for c,w in skip):continue
        d=3*sin(1.7*g.T+k*.5);mol(x,y-64+d,pi,s,a);mol(x,y+64+d,0,s,a)


def s13():
    a=1-.75*0;v=cue(3,.8);dot(330,390,200,'1d5a6e',a=.8)
    for k in range(64):
        t=2*pi*k/64+.06*g.T
        for R in(200,178):dot(330+R*cos(t),390+R*sin(t),8,NON)
    for k,(u,w,r) in enumerate(((0,0,64),(-90,70,24),(80,-80,28),(70,90,20),(-80,-70,18))):dx,dy=wob(k,7);dot(330+u+dx,390+w+dy,r,'3f8ba3',a=.85)
    txt(330,390,'细胞',50,'ffffff',b=1)
    if v>.02:
        dot(528,390,38,gold,6,a=v);line(560,368,720,250,gold,4,v);line(560,412,720,540,gold,4,v)
        sheet(395,740,1490,(),v,.95)
    b=cue(5);
    if b>.02:line(750,395,1480,395,gold,6,.7*b)
    tag(1110,600,'尾巴对尾巴',gold,420,cue(5),54);tag(1110,195,'脑袋朝两边',NON,420,cue(6),54)


def ion(x,y,q,t='',a=1,r=21):
    dot(x,y,r,q,a=a)
    if t:txt(x,y,t,26,'10202a',b=1,a=a)


K,NA='c3a9e8','ffb35c'


def gate(x,v,q='4f86a8'):
    for s in(-1,1):
        with layer(x+s*(34+16*v),400,1,s*.12*v):box(-26,-110,52,220,q,24);box(-26,-110,52,220,'bfe0ee',24,4)


def s14():
    o=cue(3,.6);v=ease(during(4,5)) if cue(4,.1)>.02 else 0;sheet(400,110,1120,((615,90),));gate(615,o)
    T=spots(5,16,160,150,900,140,70);B=spots(6,9,160,520,900,150,90)
    for k in range(16):
        x,y=T[k];dx,dy=wob(k,8)
        if k<7:
            p=clamp(v*3.2-.34*k);X,Y=B[k+2]
            if p<.35:e=ease(p/.35);x,y=mix(x,615,e),mix(y,285,e)
            elif p<.65:x,y=615,mix(285,515,(p-.35)/.3)
            else:e=ease((p-.65)/.35);x,y=mix(615,X,e),mix(515,Y,e)
            dx*=(p<=0 or p>=1);dy*=(p<=0 or p>=1)
        ion(x+dx,y+dy,'7cc4ea')
    for k in range(2):dx,dy=wob(k+30,8);ion(B[k][0]+dx,B[k][1]+dy,'7cc4ea')
    tag(1330,230,'多的这边',ice,340,cue(4),52);tag(1330,590,'少的这边',ice,340,cue(5),52);tag(1330,400,'不费力气',mint,360,cue(6),56)


def sides(a=1):
    txt(1330,200,'细胞外头',50,ice,b=1,a=a);txt(1330,620,'细胞里头',50,ice,b=1,a=a)


def s15():
    sheet();sides();P=spots(11,31,150,505,930,170,64);Q=spots(12,13,150,145,930,150,84)
    a,b=cue(2,1.6),cue(4,1.6)
    for k in range(30):dx,dy=wob(k,5);ion(P[k][0]+dx,P[k][1]+dy,K,'K',clamp(a*3-.07*k))
    dx,dy=wob(41,5);ion(Q[12][0]+dx,Q[12][1]+dy,K,'K',cue(2))
    for k in range(12):dx,dy=wob(k+50,5);ion(Q[k][0]+dx,Q[k][1]+dy,NA,'Na',clamp(b*3-.15*k),25)
    dx,dy=wob(77,5);ion(P[30][0]+dx,P[30][1]+dy,NA,'Na',cue(5),25)
    tag(1330,510,'钾 30 倍',K,380,cue(3),58);tag(1330,310,'钠 12 倍',NA,380,cue(5),58)


def pump(x,t,a=1,dead=0.):
    q='ff8f6b' if dead<.5 else '6d7f88'
    for s in(-1,1):
        with layer(x+s*54,400,1,s*.2*t):box(-36,-116,72,232,q,30,a=a);box(-36,-116,72,232,'ffe2d5' if dead<.5 else 'a9b7bd',30,4,a=a)


def s16():
    sheet(400,110,1120,((615,104),));sides();P=spots(11,16,150,520,930,150,80);Q=spots(12,10,150,150,930,140,84)
    for k in range(3,16):
        if abs(P[k][0]-615)>110:dx,dy=wob(k,5);ion(P[k][0]+dx,P[k][1]+dy,K,'K')
    for k in range(3,10):
        if abs(Q[k][0]-615)>110:dx,dy=wob(k+50,5);ion(Q[k][0]+dx,Q[k][1]+dy,NA,'Na',1,25)
    u=(g.T*.42)%1;up=clamp(u*2);dn=clamp(u*2-1);pump(615,cos(2*pi*u))
    a,b=cue(3),cue(4)
    for k in range(3):y=mix(560,215,ease(up));ion(615+(k-1)*46*(1 if y<250 or y>530 else .62),y-(k==1)*26,NA,'Na',a*min(1,8*up)*min(1,6*(1-max(0,dn*2-.5))) if dn<.7 else 0,25)
    for k in range(2):y=mix(215,590,ease(dn));ion(615+(k-.5)*50,y,K,'K',b*min(1,8*dn)*min(1,9*(1-dn)+.0))
    tag(1330,300,'钠往外搬',NA,360,a,52);tag(1330,500,'钾往里搬',K,360,b,52)
    c=cue(7,.5)
    if c>.02:
        for j in range(3):dot(1195+44*j,400+5*sin(5*g.T+j),20,gold if j<2 else coral,a=c*(1 if j<2 else 1-min(1,2*u)))
        for j in range(2):line(1213+44*j,400,1221+44*j,400,gold,6,c)
        txt(1330,404,'烧能量',44,gold,-1,b=1,a=c)


def s17():
    f=ease(during(3,4)) if cue(3,.1)>.02 else 0;r=ease(cue(5,2.));L=f*(1-r);dead=1 if cue(1)>.3 and cue(5)<.5 else 0
    sheet(400,110,1120,((615,104),));sides();pump(615,.0 if dead else cos(4*g.T)*(1-.0),1,dead)
    P=spots(11,24,150,505,930,170,70);Q=spots(12,18,150,145,930,150,70)
    for k in range(16):
        p=clamp(L*1.4-.06*k) if k<7 else 0;x,y=P[k];X,Y=Q[(k+10)%18];dx,dy=wob(k,5);ion(mix(x,X,p)+dx,mix(y,Y,p)+dy,K,'K')
    for k in range(10):
        p=clamp(L*1.4-.07*k) if k<5 else 0;x,y=Q[k];X,Y=P[(k+17)%24];dx,dy=wob(k+50,5);ion(mix(x,X,p)+dx,mix(y,Y,p)+dy,NA,'Na',1,25)
    tag(1330,300,'冻着了，缺氧了','9fd4ee',460,cue(1)*(1-cue(5)),48);tag(1330,400,'泵慢了',coral,360,cue(3)*(1-cue(5)),56);tag(1330,510,'漏平了',gold,360,cue(4)*(1-cue(5)),56);tag(1330,400,'缓过来了',mint,400,cue(6),56)


def s18():
    v=ease(during(3,4)) if cue(3,.1)>.02 else 0;box(110,310,1010,180,'5c6b8f',10,a=.55);R=Random(8)
    for k in range(7):path([(110+1010*i/50,330+24*k+8*sin(i*.55+k*1.7+.6*g.T)) for i in range(51)],'93a5cf',5,a=.7)
    a=cue(2,1.)
    for k in range(10):
        x,y=170+98*k,360+75*((k*7)%3)/2;b=clamp(a*2-.1*k)
        if b>0:dot(x,y+9,27*b,gold);dot(x,y-10,17*b,'12303e')
    T=spots(21,13,150,140,930,130,72);B=spots(22,15,150,540,930,130,72)
    for k in range(6):
        p=clamp(v*2.-.2*k);x,y=T[k];X,Y=B[k];dx,dy=wob(k,6);ion(mix(x,X,p)+dx,mix(y,Y,p)+dy,K if k%2 else NA,'K' if k%2 else 'Na',1,24)
    for k in range(6,14):dx,dy=wob(k,6);ion(B[k][0]+dx,B[k][1]+dy,K if k%2 else NA,'K' if k%2 else 'Na',1,24)
    txt(1330,200,'少的一边',50,ice,b=1,a=.4+.6*cue(3));txt(1330,610,'多的一边',50,ice,b=1,a=.4+.6*cue(4));tag(1330,400,'会挑拣的基团',gold,440,cue(2),50)
    if v>.05:arr(1330,265,1330,345,mint,9,v);arr(1330,460,1330,555,mint,9,v)


def s19():
    box(150,160,130,330,'a8c9d6',6,a=.85);bath(70,400,330,240)
    lens(700,360,200);v=cue(3,1.8);X=590
    poly([(700+196*cos(t),360+196*sin(t)) for t in [pi*.69+2*pi*.31*i/30 for i in range(31)]],'a8c9d6',a=.85)
    D=104*.3
    for j in range(10):
        b=clamp(10*v-j)
        for r in range(1,12):
            x=X-8+D*j+(6 if j%2==0 else D-6);y=360-180+30*r
            if b>0 and hypot(x+10-700,y-360)<178:mol(x+60*(1-b),y,pi/2 if j%2==0 else -pi/2,.3,b)
    line(284,300,505,310,gold,4)
    tag(700,620,'厚度，数层数',mint,460,cue(5),54)
    w=cue(7,1.2);a=.3+.7*cue(6)
    with layer(opacity=a):
        box(1020,200,460,300,'1b5f80',8)
        for k in range(40):
            x,y=1046+46*(k%8),228+60*(k//8)
            if x<mix(1470,1290,w)-10:dot(x,y,13,NON)
        for k in range(10):
            x,y=1046+46*(8+k%2),228+60*(k//2)
            if x<mix(1480,1290,w)-10:dot(x,y,13,NON)
        X=mix(1476,1290,w);box(X,190,22,320,coral,5)
        if w>.03:dashed_box(X+28,204,max(8,1452-X),292,coral,4,1,6)
    tag(1250,620,'贴没贴满，看水面',coral,540,cue(6),54)


def s20():
    a=1-cue(3,.5)
    if a>.01:
        with layer(opacity=a):
            plate(380,170,110,400);stack(496,170,400,1,(1,),1.);tag(1020,370,'玻璃抓得住水',NON,520,cue(2),60)
            for k in range(10):
                x=640+60*(k%5);dx,dy=wob(k,5)
    b=cue(3,.6,-.05)
    if b>.01:
        with layer(opacity=b):
            with layer(420,420,1,.3):slab(-310,0,620,44);h=cue(3,.7);cap(0,mix(-240,0,h*h),62,11000,a=min(1,3*h))
            with layer(1180,420,1,.3):
                leaf0();u=cue(5,.4);k=(g.T*.5)%1
                if u>.02:x=-250+680*k*k;q=u*min(1,8*k)*min(1,6*(1-k));dot(x,-44,42,WAT,a=q);dot(x+22*cos(54*k/3),-44+22*sin(54*k/3),8,'ffffff',a=q)
            tag(420,650,'粘住',WAT,320,cue(4),60);tag(1180,650,'滚走',coral,320,cue(6),60)
    qmark(800,290,150,cue(7,.4))


def poster():
    g.T=.6
    plate(260,150,110,440);stack(376,150,440,8,(1,-1),.9);tag(1330,300,'一层',mint,300,1,70);tag(1330,430,'又一层',gold,300,1,70)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
