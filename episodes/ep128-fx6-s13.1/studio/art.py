"""第 128 集（§13.1 表面张力）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


FILM='bfe9ff'


def sheen(x,y,w,h,a=1):
    """A flat soap film with drifting colour bands."""
    if w<2 or h<2:return
    box(x,y,w,h,FILM,0,a=.2*a)
    for k,q in enumerate(('ff9fc4','ffe08a','9fe8c8','a9b8ff')):
        pts=[]
        for i in range(21):
            X=x+w*i/20;Y=y+h*(.18+.2*k)+h*.06*sin(3*i/20*pi+.8*g.T+k);pts.append((X,Y))
        path(pts,q,9,.38*a)


def wire(x,y,w,h,X,a=1,film=1.):
    """U-shaped wire lying flat, open on the right; rod at X."""
    with layer(opacity=a):
        sheen(x+5,y+5,X-x-5,h-10,film);path([(x+w,y),(x,y),(x,y+h),(x+w,y+h)],'c9d3d8',11);line(X,y-26,X,y+h+26,'e8eef0',14);dot(X,y,13,ALLOY,5);dot(X,y+h,13,ALLOY,5)


def hand(x,y,a=1,grip=1.):
    """A simple gripping hand from the right."""
    with layer(x,y,opacity=a):
        box(58,-38,150,84,'e8b894',34)
        for k in range(4):box(-16+14*(1-grip),-46+25*k,92,21,'f0c6a4',10);box(-16+14*(1-grip),-46+25*k,92,21,'b98662',10,3)


def s01():
    v=ease(during(2,3)) if cue(2,.1)>.02 else 0;b=cue(5,.55);s=v*(1-b);X=470+430*s;wire(160,230,840,330,X)
    h=cue(2,.5)*(1-cue(4,.35));hand(X+(1-cue(2,.5))*160,395,h)
    if b>.05 and b<.98:arr(X+130,300,X+30,300,mint,12,1)
    tag(1260,300,'没有弹簧',ice,380,cue(6),60);qmark(1260,480,190,cue(7,.4))


def beads(x0,x1,y,n,q,r=17,wide=8):
    pts=[x0+(x1-x0)*i/(n-1) for i in range(n)]
    line(x0,y,x1,y,q,wide)
    for p in pts:dot(p,y,r,q);dot(p,y,r,'1b2f3a',3)


def s02():
    v=cue(3,1.5);L=mix(300,600,v)
    y=250;w=60*(300/L)**.5;box(150,y-w/2,L,w,'d98a5f',14);box(150,y-w/2,L,w,'8a4a28',14,4);hand(150+L-10,y,1)
    wire(150,410,680,200,150+mix(300,600,v),.35+.65*cue(2));txt(300,165,'橡皮筋',48,'f0b08a',b=1);txt(300,665,'肥皂膜',48,FILM,b=1,a=.35+.65*cue(2))
    for k,(Y,t,i) in enumerate(((230,'一点不变',5),(380,'两倍',6),(530,'四倍',7))):tag(1230,Y,t,ice,360,.2+.8*cue(i,.4),62)
    qmark(1470,380,150,cue(8,.4))


def s03():
    def right():
        v=cue(3,1.8);line(880,560,1500,560,'7c6a46',7);box(880,563,620,50,'d8cba8',4)
        A=33000;t=mix(28,125,v)*pi/180;R=sqrt(A/(t-sin(t)*cos(t)));pts=[(1190+R*sin(u),560+R*cos(t)-R*cos(u)) for u in [-t+2*t*i/60 for i in range(61)]];poly(pts,'5aa9d6');path(pts,'2f6f92',6)
        for s in(-1,1):
            if .03<v<.97:arr(1190+s*(R*sin(min(t,pi/2))+110),500,1190+s*(R*sin(min(t,pi/2))+25),500,'c0392b',10,1)
        txt(1190,260,'想缩小',56,'2f6f92',b=1,a=cue(3,.5,.3))
    signpost('§13.1','表面张力','第六版下册　第 335–340 页','',right)


def mole(x,y,r=34,q='4c9fd0',a=1):dot(x,y,r,q,a=a);dot(x,y,r,'bfe3f5',4,a=a)


def s04():
    y=270;box(110,y-36,900,430,'15465e',8,a=.8);line(110,y-38,1010,y-38,GLASS,5)
    for r in range(5):
        for c in range(11):
            dx,dy=wob(r*11+c,3);X=155+81*c;Y=y+4+82*r;mole(X+dx,Y+dy,30,'2f7fa6',.75)
    a=cue(1,.6);b=cue(4,.6)
    X,Y=155+81*2,y+4+82*2;mole(X,Y,34,gold,a) if a>.02 else None
    for k in range(8):
        t=pi/4*k
        if cue(2)>.02:arr(X+38*cos(t),Y+38*sin(t),X+(38+52*cue(2))*cos(t),Y+(38+52*cue(2))*sin(t),mint,7,cue(2))
    X,Y=155+81*8,y+4
    if b>.02:
        mole(X,Y,34,coral,b)
        for k in range(5):
            t=pi/4*k;arr(X+38*cos(t),Y+38*sin(t),X+90*cos(t),Y+90*sin(t),mint,7,b)
        dashed_box(X-46,Y-130,92,70,ALLOY,4,cue(5),8)
    c=cue(6,.7)
    if c>.02:arr(X,Y+40,X,Y+40+150*c,coral,16,c)
    tag(1290,430,'抵掉了',mint,320,cue(3),58);tag(1290,230,'头顶没人',ALLOY,360,cue(5),54);tag(1290,620,'被往里拽',coral,380,cue(6),60);txt(560,690,'图 13.1',32,g.sub)


def s05():
    v=ease(during(6,7)) if cue(6,.1)>.02 else 0;n=36
    A=[(140+66*(k%12),330+66*(k//12)) for k in range(n)]
    B=[(0,0)];
    for R,m in((1,6),(2,12),(3,17)):B+=[(R*66*cos(2*pi*j/m+.3*R),R*66*sin(2*pi*j/m+.3*R)) for j in range(m)]
    for k in range(n):
        e=(k//12 in(0,2)) or k%12 in(0,11);o=k>=19
        x,y=A[k];i=k;X,Y=520+B[k][0],400+B[k][1];dx,dy=wob(k,3);q0=coral if e else '2f7fa6';q1=coral if o else '2f7fa6'
        mole(mix(x,X,v)+dx,mix(y,Y,v)+dy,28,(q0 if v<.5 else q1) if cue(3)>.3 else '2f7fa6')
    m=26 if v<.5 else 17
    txt(1250,330,f'{m}',150,coral,b=1,a=cue(4));txt(1250,440,'个站在面上',50,ice,b=1,a=cue(4));tag(1250,580,'能缩就缩',mint,380,cue(7),62);txt(1250,210,'一共 36 个',46,g.sub,a=cue(3))


def rack(x,y,w,h,X,a=1):
    """Upright frame; the rod hangs at height X below the top bar."""
    with layer(opacity=a):
        sheen(x+6,y+6,w-12,X-6);path([(x,y+h),(x,y),(x+w,y),(x+w,y+h)],'c9d3d8',11);line(x-24,y+X,x+w+24,y+X,'e8eef0',14);dot(x,y+X,13,ALLOY,5);dot(x+w,y+X,13,ALLOY,5);line(x+w/2,y-38,x+w/2,y,'c9d3d8',7);box(x+w/2-90,y-52,180,16,ALLOY,4)


def s06():
    a=cue(2,.8);n=3*clamp(during(3,5)) if cue(3,.1)>.02 else 0;y=mix(90,210,ease(clamp(n/3)))*1.;y+=4*sin(6*g.T)*(1-cue(6));rack(230,190,420,330,y)
    X=440;Y=190+y;line(X,Y,X,Y+56,'c9d3d8',5,cue(3))
    for k in range(3):
        q=clamp(n-k)
        if q>.02:box(X-60,Y+56+38*k+30*(1-q),120,34,'d9a441',6,a=q);box(X-60,Y+56+38*k+30*(1-q),120,34,'7a5a14',6,3,a=q)
    b=cue(4);c=cue(5)
    for s in(-1,0,1):
        if b>.02:arr(X+120*s,Y-14,X+120*s,Y-95*b-14,mint,11,b)
    if c>.02:arr(X+100,Y+40,X+100,Y+40+120*c,coral,14,c)
    tag(1150,270,'膜往上拽',mint,420,b,58);tag(1150,410,'东西往下坠',coral,440,c,58);tag(1150,560,'不动，就量出来了',gold,520,cue(7),54);txt(1150,670,'图 13.2',32,g.sub)


def s07():
    v=cue(2,1.);d=90*v
    with layer(430,0):
        poly([(-210-d,170+d*.5),(190-d,170+d*.5),(190-d,520+d*.5),(-210-d,520+d*.5)],mint,a=.3*v+.1);path([(-210-d,170+d*.5),(190-d,170+d*.5),(190-d,520+d*.5),(-210-d,520+d*.5),(-210-d,170+d*.5)],mint,6,.3+.7*v)
        poly([(-210+d,170-d*.4),(190+d,170-d*.4),(190+d,520-d*.4),(-210+d,520-d*.4)],gold,a=.3*v+.1);path([(-210+d,170-d*.4),(190+d,170-d*.4),(190+d,520-d*.4),(-210+d,520-d*.4),(-210+d,170-d*.4)],gold,6,.3+.7*v)
        line(-250-d,520+d*.5,230+d-120*v,520+d*.5,'e8eef0',14) if v<.05 else None
        for q,X,Y in((mint,-10-d,520+d*.5),(gold,-10+d,520-d*.4)):
            if cue(3)>.02:arr(X,Y,X,Y-160*cue(3),q,15,cue(3))
        txt(-120-d,600,'前面',46,mint,b=1,a=v);txt(200+d,560,'后面',46,gold,b=1,a=v)
    a=cue(4);line(930,240,1250,240,'e8eef0',14,a);txt(1090,190,'杆长 4 cm',50,ice,b=1,a=a)
    txt(1090,360,'2 mN',110,mint,b=1,a=cue(5))
    for k in range(10):rice(880+46*k,480+14*(k%2),clamp(cue(6,1.)*3-.2*k))
    tag(1090,590,'十粒米',ice,360,cue(6),60)


def rice(x,y,a=1):
    if a<.02:return
    with layer(x,y,1,.5,opacity=a):
        pts=[(21*cos(t),10*sin(t)) for t in [2*pi*i/24 for i in range(25)]];poly(pts,'f7f1e1');path(pts,'b9ae90',3)


def s08():
    for k,(x,w,t,f,n) in enumerate(((180,220,'4 cm','2 mN',10),(700,440,'8 cm','4 mN',20))):
        a=1 if k==0 else .15+.85*cue(1)
        rack(x,190,w,240,170,a)
        if a>.9 or k==0:
            m=cue(2 if k else 1,.8)
            for j in range(2*(k+1)):X=x+55+110*j;arr(X,346,X,346-90*m,mint,11,m)
        txt(x+w/2,495,t,52,ice,b=1,a=a);txt(x+w/2,570,f,72,mint,b=1,a=1 if k==0 else cue(3))
        for j in range(n):rice(x+w/2-4.5*42+42*(j%10),640+30*(j//10)+6*(j%2),(1 if k==0 else cue(4))*.98)
    tag(1380,300,'杆长一倍',ice,320,cue(2),50);tag(1380,420,'劲大一倍',mint,320,cue(3),54)


def s09():
    v=ease(during(2,3)) if cue(2,.1)>.02 else 0;L=mix(360,720,v);txt(160,180,'橡皮筋',48,'f0b08a',-1,b=1);beads(170,170+L,270,10,'f0a070');
    if v>.03:arr(190+L,270,270+L,270,coral,12,v)
    b=cue(4,.5);w=ease(during(4,5)) if cue(4,.1)>.02 else 0;L2=mix(360,720,w)
    with layer(opacity=.3+.7*b):
        txt(160,400,'膜',48,FILM,-1,b=1);box(150,470,L2+40,130,'2b7697',10,a=.7);line(150,470,L2+190,470,GLASS,5)
        R=Random(5)
        for k in range(19):
            X=170+40*k
            if k<10:mole(X,472,17,'5db2ff')
            else:
                p=clamp(w*9.6-(k-9.6));x0=190+300*R.random();y0=540+45*R.random()
                mole(mix(x0,X,ease(p)),mix(y0,472,ease(p)),17,'5db2ff' if p>.9 else '3b86ac')
        for k in range(10):dx,dy=wob(k,6);mole(190+(L2-40)*((k*.618)%1)+dx,535+40*((k*.37)%1)+dy,15,'2f7fa6',.8)
        if w>.03:arr(210+L2,535,290+L2,535,coral,12,w)
    tag(1290,270,'硬拉开',coral,320,cue(3),58);tag(1290,470,'补到面上来',mint,420,cue(5),56);tag(1290,590,'挤得一样',gold,360,cue(6),56)


def axes(x,y,w,h,a,b,low=46):
    line(x,y,x+w,y,ALLOY,6);line(x,y,x,y-h,ALLOY,6);txt(x+w/2,y+low,a,44,ice,b=1);txt(x+14,y-h-26,b,44,ice,-1,b=1)


def s10():
    axes(230,600,780,410,'拉开多长','往回拽的劲');v=cue(3,1.6);w=cue(4,1.6)
    if v>.01:line(250,560,250+700*v,560-340*v,'f0a070',11);dot(250+700*v,560-340*v,16,'ffffff')
    if w>.01:line(250,440,250+700*w,440,mint,11);dot(250+700*w,440,16,'ffffff')
    txt(700,240,'橡皮筋',50,'f0a070',b=1,a=v);txt(880,485,'肥皂膜',50,mint,b=1,a=w);tag(1290,360,'一点不变',gold,420,cue(2),76)


def s11():
    axes(190,600,560,400,'拉开 cm','劲 mN',92);v=ease(during(4,5)) if cue(4,.1)>.02 else 0;u=105;h=75
    Y=600-2*h;line(190,Y,740,Y,mint,9)
    if v>.01:box(193,Y,2*u*2*.5*v*1.,2*h-3,gold,0,a=.55);dot(193+2*u*v,Y,15,'ffffff')
    for k in(1,2,4):txt(190+u*k,632,str(k),40,ice,b=1)
    for k in(2,4):txt(165,600-k*h,str(k),40,ice,1,b=1)
    wire(900,230,560,150,900+150+130*v);a=cue(3);txt(880,305,'4 cm',40,ice,1,b=1,a=a)
    dashed_box(1050,222,130*v+.1,166,gold,5,min(1,4*v),4);txt(1180,450,f'多出 {16*v:.0f} cm²',54,gold,b=1,a=cue(5));txt(1180,560,f'{40*v:.0f} µJ',110,mint,b=1,a=cue(6,.5,.3))


def s12():
    u,h=165,42
    for k,(x,f,d,i,t) in enumerate(((150,2,2,0,'4 cm 的杆'),(660,4,1,1,'8 cm 的杆'))):
        a=1 if k==0 else .2+.8*cue(1);v=1 if k==0 else cue(2,1.2)
        with layer(opacity=a):
            line(x,560,x+360,560,ALLOY,6);line(x,560,x,330,ALLOY,6);box(x+3,560-f*h,d*u*v+.1,f*h-3,gold,0,a=.6);line(x,560-f*h,x+340,560-f*h,mint,8);txt(x+180,620,t,48,ice,b=1)
        txt(x+d*u/2+4,560-f*h/2,'40 µJ',50,'ffffff',b=1,a=1 if k==0 else cue(4))
        txt(x+180,250,f'{f} mN × {d} cm',50,ice,b=1,a=1 if k==0 else cue(2))
    tag(1290,330,'都多出 16 cm²',gold,440,cue(3),50);tag(1290,480,'一个价',mint,320,cue(6),76);txt(1290,590,'每 cm² 2.5 µJ',46,ice,b=1,a=cue(6))


def s13():
    u=2.15;x=330
    for k,(t,v,q,i) in enumerate((('酒精',22,'c8a8ff',3),('水',73,WAT2,4),('水银',485,'c3ccd1',5))):
        y=230+150*k;a=cue(i,1.1);txt(x-30,y,t,54,q,1,b=1,a=.3+.7*a)
        if a>.01:box(x,y-42,v*u*a,84,q,8);txt(x+v*u*a+20 if k<2 else x+v*u*a-20,y,f'{v}',58,q if k<2 else '1b2f3a',-1 if k<2 else 1,b=1,a=a)
    tag(1020,305,'拉得越紧，价越高',mint,620,cue(7),56);txt(800,680,'mN/m，课本表 13.2',34,g.sub)


def s14():
    y=430;X=(390,800,1210);p=cue(4,1.1);s=cue(3,.7)*(.5+.5*p)
    f=lambda x:y+46*s*sum(2.718281828**(-((x-c)/62)**2) for c in X)
    pts=[(110+10*i,f(110+10*i)) for i in range(139)];poly(pts+[(1490,680),(110,680)],'1b5f80',a=.9);path(pts,GLASS,7)
    b=8*sin(2*g.T)*.4;a=cue(3,.7)
    with layer(0,(1-a)*-160+b*.3,opacity=a):
        poly([(560,250),(640,226),(980,230),(1060,252),(980,272),(640,276)],'9a774e');dot(1075,251,22,'7a5c3a');dot(1086,244,5,'ffffff')
        for k,c in enumerate(X):
            hx=(650,800,950)[k];path([(hx,262),((hx+c)/2,190 if c!=800 else 330),(c,f(c)-6)],'b08a5c',8);line(c-26,f(c)-8,c+26,f(c)-8,'b08a5c',8)
    for c in X:
        if cue(4)>.3:arr(c,f(c)+105,c,f(c)+22,mint,12,cue(4))
    tag(800,645,'压出小坑，不破',gold,520,cue(5),60)


def s15():
    axes(190,600,640,400,'温度','水面多紧');v=ease(during(2,7)) if cue(2,.1)>.02 else 0
    line(210,250,210+560*v,250+348*v,coral,10) if v>.01 else None;dot(210+560*v,250+348*v,16,'ffffff')
    line(770,250,770,600,gold,4,cue(6)) if cue(6)>.02 else None;txt(770,215,'临界温度',42,gold,b=1,a=cue(6))
    box(960,180,500,330,'0b2431',14);box(960,180,500,330,ALLOY,14,5)
    R=Random(3)
    for k in range(28):
        gx,gy=1000+62*(k%7)+28*((k//7)%2),330+44*(k//7);X,Y=990+440*R.random(),205+280*R.random();w=clamp(v*1.3-.3);amp=4+20*v
        dx=amp*sin((3+7*v)*g.T+k*1.9);dy=amp*.8*cos((2.7+6*v)*g.T+k*2.7);mole(min(1440,max(980,mix(gx,X,w)+dx)),min(492,max(200,mix(gy,Y,w)+dy)),17,'5db2ff')
    tag(1210,590,'越热越松' if v<.9 else '分不清了，没有了',coral if v<.9 else gold,480,max(cue(5),.0),54)


def s16():
    axes(190,610,820,430,'放了多少','水面多紧');x0=196;y0=330
    F=(('盐','ffe08a',3,lambda t:y0-90*t,'紧一点'),('酒','c8a8ff',5,lambda t:y0+105*(1-2.718281828**(-1.6*t))/.8,'慢慢松'),('洗洁精',mint,7,lambda t:y0+210*(1-2.718281828**(-14*t)),'一丁点就够'))
    dot(x0,y0,14,'ffffff')
    for t,q,i,f,z in F:
        v=cue(i,1.5)
        if v>.01:n=int(40*v)+1;path([(x0+740*j/40*min(1,1),f(j/40)) for j in range(n+1) if j<=40],q,10)
        Y=f(1);txt(1035,Y,t,52,q,-1,b=1,a=v);txt(1230,Y,z,48,ice,-1,b=1,a=cue(i+1))
    txt(1290,680,'图 13.4',32,g.sub)


def s17():
    x0=180;v=cue(2,2.);u=.0
    for k,(n,L) in enumerate(((1,26),(2,26*3.2),(3,26*3.2**2),(4,26*3.2**3))):
        a=clamp(v*4-k+.4) if k else 1;y=190+110*k
        if a<.02:continue
        m=2+k
        with layer(x0,y,opacity=min(1,a)):
            dot(0,0,26,NON);dot(0,0,26,'1d7a66',4)
            P=[(0,0)]+[(44+36*i,-15 if i%2 else 15) for i in range(m-1)]
            path(P,TAIL,9);dot(0,0,26,NON);dot(0,0,26,'1d7a66',4)
            for p in P[1:]:dot(p[0],p[1],14,'5f6c74');dot(p[0],p[1],14,'dfe6ea',3)
        b=clamp(cue(4,2.4)*4-k) 
        W=min(L,1020)*1.;box(450,y-32,max(4,W*b),64,mint if k<3 else gold,6,a=min(1,a))
        if k:txt(450+W*b+18,y,f'× {3.2**k:.1f}' if k<2 else f'× {3.2**k:.0f}',46,ice,-1,b=1,a=b)
    tag(700,655,'多一个碳，多 3.2 倍',gold,620,cue(6),56);txt(1330,655,'第 339 页',32,g.sub)


def s18():
    a=cue(1);p=cue(2,.6);x,y=310,360
    with layer(opacity=.3+.7*a):
        r=130*(1-.0*p)
        if p<.5:dot(x,y,r*cue(1,.9)+.1,'5db2ff',a=.15);dot(x,y,r*cue(1,.9)+.1,'9fdcf8',6)
        else:
            dashed_box(x-130,y-130,260,260,ALLOY,4,.7,130)
            for k in range(18):t=2*pi*k/18;d=130+150*(p-.5);dot(x+d*cos(t),y+d*sin(t)+120*(p-.5)**2,9*(1.3-p),'9fdcf8',a=1.6-p*1.2)
        txt(x,600,'清水，破了' if p>.5 else '清水',50,coral if p>.5 else ice,b=1)
    b=cue(3);v=cue(5,.8);w=cue(7,1.4);d=v*(1-w)
    with layer(opacity=.15+.85*b):
        X0,X1,c=620,1480,1050;H=lambda X:62-44*d*2.718281828**(-((X-c)/120)**2)
        up=[(X0+10*i,380-H(X0+10*i)) for i in range(87)];dn=[(X0+10*i,380+H(X0+10*i)) for i in range(87)];poly(up+dn[::-1],'5db2ff',a=.55);path(up,'dff4fb',5);path(dn,'dff4fb',5)
        for k in range(21):
            s=(k-10)/10;X=c+410*(s*(1-.0*d)+.16*d*(1 if s>0 else (-1 if s<0 else 0))*(1-abs(s)))
            surf(X,380-H(X),0,.62,0,1,0);surf(X,380+H(X),pi,.62,0,1,0)
    e=cue(6,.5)*(1-cue(7,.5,1.3))
    if e>.02:
        for s in(-1,1):arr(c+s*290,380,c+s*130,380,coral,14,e)
    txt(1050,600,'洗洁精水',50,mint,b=1,a=b);tag(1050,215,'薄的地方更紧',coral,440,cue(6)*(1-cue(7,.4,.8)),52);tag(1050,215,'拉过来补上',mint,440,cue(7,.5,.9),54)


def s19():
    v=1-cue(5,1.);X=470+430*v;wire(160,230,840,330,X)
    if 0<v<1:arr(X+140,300,X+36,300,mint,12,1)
    a=cue(3,.6)
    dot(1270,330,170,'0b2431');dot(1270,330,170,gold,7);line(X-60,300,1110,280,gold,4,.7)
    n=9
    for k in range(n):
        s=cue(4,1.6) if k%2 else 0;x=1150+30*k;y=mix(290,380+20*(k%3),s);x=mix(x,1270+(x-1270)*.55,s*.4);mole(x,y,14,coral if k%2 and s<.9 else '5db2ff')
    for k in range(7):dx,dy=wob(k,4);mole(1180+30*k+dx,350+34*(k%2)+dy,14,'2f7fa6')
    if a>.02:arr(1270,200,1270,262,coral,11,a)
    tag(1270,570,'都想回里头去',coral,460,a,54);tag(560,660,'没有弹簧',ice,360,cue(2),54)


def soap(x,y,r,a=1):
    if r<2:return
    dot(x,y,r,FILM,a=.13*a)
    for k,q in enumerate(('ff9fc4','9fe8c8','a9b8ff')):
        t0=2.1*k+.35*g.T;path([(x+(r-9-3*k)*cos(t0+1.5*i/16),y+(r-9-3*k)*sin(t0+1.5*i/16)) for i in range(17)],q,6,.65*a)
    dot(x,y,r,FILM,5,a=a);dot(x-r*.42,y-r*.46,max(3,r*.1),'ffffff',a=.85*a)


def s20():
    a=1-cue(4,.5)
    if a>.01:
        with layer(opacity=a):
            r=190-26*cue(2,1.2)+3*sin(3*g.T);r*=cue(1,.8);soap(800,390,r)
            for k in range(8):
                t=2*pi*k/8;b=cue(2)
                if b>.02:arr(800+(r+100)*cos(t),390+(r+100)*sin(t),800+(r+18)*cos(t),390+(r+18)*sin(t),coral,11,b)
            R=Random(2)
            for k in range(22):t=2*pi*R.random();q=sqrt(R.random())*(r-30);dx,dy=wob(k,8);dot(800+q*cos(t)+dx,390+q*sin(t)+dy,8,'ffe08a',a=cue(3))
            tag(1270,390,'里头压紧了','ffe08a',400,cue(3),56)
    b=cue(4,.5,-.05)
    if b>.01:
        with layer(opacity=b):
            for X in(470,1130):line(X-15,510,X-15,585 if X==1130 else 615,GLASS,6);line(X+15,510,X+15,615 if X==1130 else 585,GLASS,6)
            line(485,585,1115,585,GLASS,6);line(455,615,1145,615,GLASS,6);dot(800,600,34,'35586a');dot(800,600,34,ALLOY,6)
            with layer(800,600,1,pi/2):line(-26,0,26,0,'dff4fb',13);line(0,0,0,-64,coral,11)
            soap(470,362,150*cue(5,.6));soap(1130,403,108*cue(5,.6))
    qmark(800,300,190,cue(7,.4))


def poster():
    g.T=1.
    wire(300,190,1000,400,1020);arr(1240,390,1060,390,mint,20)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
