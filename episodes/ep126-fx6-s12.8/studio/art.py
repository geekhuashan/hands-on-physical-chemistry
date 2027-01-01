"""第 126 集（§12.8 化学激光）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


RED, LOW, HIGH = 'ff5a4d', '5db2ff', 'ffc45a'


def photon(x,y,q=RED,a=1,turn=0.,s=1.,ph=0.):
    """One photon: a short wave packet with an arrow head, flying to the right when turn is 0."""
    if a<.02:return
    with layer(x,y,s,turn,opacity=a):
        path([(-46+2*i,17*sin(pi*i/46)*sin(2*pi*i/13+ph)) for i in range(47)],q,7);poly([(66,0),(44,-12),(44,12)],q)


def who(x,y,up,r=24,a=1,shake=0.):
    """A molecule; blue when it sits low, gold when it sits high."""
    if a<.02:return
    dx=shake*sin(17*g.T);q=HIGH if up>.5 else LOW;dot(x+dx,y,r,q,a=a);dot(x+dx,y,r,'173043',3,a=a)


def steps(x,y,w,h,a=1,low='低处',high='高处'):
    """Two energy levels; y is the lower one, h the gap."""
    line(x,y,x+w,y,GLASS,9,a);line(x,y-h,x+w,y-h,GLASS,9,a)
    txt(x-24,y,low,46,LOW,1,b=1,a=a);txt(x-24,y-h,high,46,HIGH,1,b=1,a=a)


def beam(x0,x1,y,w0,w1,a=1,q=RED):
    """A light beam whose width runs from w0 to w1."""
    if a<.02:return
    for k,o in((2.2,.16),(1.,.9)):poly([(x0,y-w0*k/2),(x1,y-w1*k/2),(x1,y+w1*k/2),(x0,y+w0*k/2)],q,a=o*a)
    line(x0,y,x1,y,'ffd9d4',2.5,.8*a)


BARS=(lambda r:[(r.uniform(5,16),r.uniform(6,15)) for _ in range(17)])(Random(3))


def carton(x,y,s=1.,a=1,bw=300):
    with layer(x,y,s,opacity=a):
        poly([(0,0),(0,-330),(70,-420),(290,-420),(360,-330),(360,0)],'eaf3f8');poly([(0,-330),(70,-420),(290,-420),(360,-330)],'bcd8e8');box(120,-446,120,34,'dbe9f1',6)
        box(0,-330,360,70,'58b7ec',0);txt(180,-294,'牛奶',46,'ffffff',b=1);box(20,-215,320,170,'ffffff',8);u=34
        for w,c in BARS:
            if u+w<328:box(u,-200,w,140,'1b2f3a',0)
            u+=w+c*.55


def s01():
    carton(180,660,1.12);k=.5+.5*sin(2.1*g.T);Y=425+180*(k-.5)*.5;line(170,Y,600,Y+14,RED,7);line(170,Y,600,Y+14,RED,20,.25)
    a=cue(3,.5)
    if a>.02:txt(820,215,'平常的光',46,g.sub,-1,b=1,a=a);beam(820,820+620*cue(3,1.2),300,34,34-24*cue(4,1.),a,'ffe9b0')
    b=cue(5,.5)
    if b>.02:box(950,410,360,170,'24404d',14,a=b);box(950,410,360,170,'c9d3d8',14,6,a=b);v=cue(5,1.3);beam(820,950,495,7,7,b);beam(950,950+360*v,495,7,7+35*v*cue(6,.8),b);beam(1310,1480,495,42*cue(6),42,cue(6));txt(820,640,'这束光',46,RED,-1,b=1,a=b)
    qmark(1400,655,110,cue(7,.4))


def s02():
    P=spots(4,14,260,230,520,340,84)
    for k,(X,Y) in enumerate(P):dx,dy=wob(k,7);who(X+dx,Y+dy,k%3==0,26)
    beam(90,90+170*cue(1,.6),400,20,20,1);a=cue(2);w=20+13*sin(2.2*g.T);beam(800,970,400,w,w,a)
    txt(880,310,'?',100,RED,b=1,a=a)
    for k,(t,i) in enumerate((('光有多亮',4),('分子有多少',5),('高处的多不多',6))):tag(1260,220+150*k,t,ice,420,.2+.8*cue(i,.4),56)
    qmark(1260,665,120,cue(7,.4))


def s03():
    def right():
        box(1030,400,320,150,'d8cba8',12);box(1030,400,320,150,'7c6a46',12,6);v=cue(2,1.3);beam(890,1030,475,8,8,1,'c0392b');beam(1030,1030+320*v,475,8,8+32*v,1,'c0392b');beam(1350,1500,475,40,40,clamp(v*4-3),'c0392b')
        for k in range(5):dx,dy=wob(k,4);dot(1075+58*k+dx,530+dy-110*(k%2),15,'b8860b')
        txt(1190,290,'越走越多',56,'8a4a28',b=1,a=cue(4,.5,.3))
    signpost('§12.8 *','化学激光简介','第六版下册　第 300–304 页','',right)


def s04():
    x,y,w,h=330,580,560,270;steps(x,y,w,h,1);f=cue(4,1.);j=cue(6,.7);q=cue(5,.25);X=x+w/2
    who(X-170,y-26,0,26);who(X+190,y-26,0,26);
    Y=y-26-h*ease(j);who(X,Y,j,26+6*q*(1-j))
    if q<.98:photon(mix(60,X-90,ease(f)),y-h/2+mix(0,h/2-26,ease(f)),RED,min(1,3*f)*(1-q))
    if cue(4)>.02 and j<.02:arr(X+60,y-8,X+60,y-h+10,RED,8,.5*cue(4));
    if j>.02:arr(X+60,y-30,X+60,y-30-(h-40)*j,mint,11,j)
    tag(1250,330,'正好一级台阶',RED,440,cue(4),52);tag(1250,500,'光少一颗',coral,400,cue(7),66);txt(1250,640,'图 12.19 (a)',32,g.sub)


def s05():
    x,y,w,h=330,600,560,270;steps(x,y,w,h);X=x+w/2
    for k in range(3):
        xx=X-190+190*k;t0=(0,1.6,2.6)[k]+.0;base=cue(2,.1);ph=(g.T*.36+k*.33)%1
        if cue(2)<.05:who(xx,y-h-26+2*sin(3*g.T+k),1,26);continue
        d=ease(clamp((ph-.15)/.14));u=ease(clamp((ph-.86)/.12));Y=y-26-h*(1-d+u) if d<1 or u>0 else y-26
        who(xx,Y,1-d+u,26);z=clamp((ph-.24)/.45)
        if z>0 and cue(3)>.02:
            n=int(g.T*.36+k*.33);ang=(-.5,-2.5,.35,2.7,-1.2,-2.0)[(n*3+k*2)%6];photon(xx+(60+330*z)*cos(ang),y-h/2+(40+250*z)*sin(ang)*.8,RED,min(1,4*z,3*(1-z))*cue(3),ang)
    tag(1260,290,'往哪边飞，没准儿',coral,500,cue(4),48);a=cue(6,.7)
    if a>.02:
        P=[(1120,560),(1120,430),(1220,560),(1220,430)];Q=[(1300,430),(1400,430),(1300,495),(1400,495),(1300,560),(1400,560)]
        for w0,o in((26,.22),(10,1)):path(P,'ff8f6b',w0,o*a*(.85+.15*sin(9*g.T)));line(1300,430,1400,430,'ff8f6b',w0,o*a);line(1300,495,1390,495,'ff8f6b',w0,o*a);line(1300,560,1400,560,'ff8f6b',w0,o*a);line(1300,430,1300,560,'ff8f6b',w0,o*a)
        txt(1260,640,'霓虹灯',46,ice,b=1,a=a)
    txt(610,690,'图 12.19 (b)',32,g.sub)


def s06():
    x,y,w,h=330,580,560,270;steps(x,y,w,h);X=x+w/2;f=cue(3,1.);d=cue(4,.7);o=cue(5,1.1);Y=y-h/2
    who(X,y-26-h*(1-ease(d)),1-d,28)
    if o<.02:photon(mix(40,X-95,ease(f)),Y,RED,min(1,3*f))
    else:
        for s in(-1,1):photon(mix(X-95,1000,ease(o)),Y+s*26*min(1,2*o),RED)
    txt(X,690,'图 12.19 (c)',32,g.sub);txt(1300,300,'1',120,RED,b=1,a=cue(6));a=cue(7)
    if a>.02:arr(1300,370,1300,440,ice,11,a);txt(1300,530,'2',150,RED,b=1,a=a)


def s07():
    v=cue(4,1.2);ys=(mix(240,290,v),mix(420,370,v));b=cue(5,.9)
    for k,Y in enumerate(ys):
        Y=mix(Y,330,b);sh=mix(1.9*k,0,v);path([(130+5*i,Y-40*(1+b)*sin(2*pi*(130+5*i)/130-3*g.T+sh)) for i in range(170)],RED,9,1-.0*b)
    if v>.02 and b<.5:
        for j in range(6):
            X=130+32.5+130*j+(3*g.T*130/(2*pi))%130;dash(X,ys[0]-60,X,ys[1]+10,ALLOY,4) if X<960 else None
    beam(130,130+850*b,600,9,9,b);txt(555,670,'又细又直',50,RED,b=1,a=b)
    for k,(t,i) in enumerate((('颜色一样',2),('方向一样',3),('步子一样',4))):tag(1280,240+140*k,t,(coral,ice,mint)[k],400,cue(i),58)


def s08():
    cols=(390,690,990);ys=[[400],[300,500],[250,350,450,550]];v=(cue(1,1.6),cue(2,1.6),cue(3,1.6));t=sum(v)
    for c,X in enumerate(cols):
        hit=clamp((t-c-.45)*4)
        for Y in ys[c]:who(X,Y,1-hit,28)
    for c in range(3):line(cols[c],190,cols[c],620,ALLOY,3,.25)
    st=int(min(2,t));u=ease(t-st) if t<3 else 1;A=[[400],[300,500],[250,350,450,550],[225,275,325,375,425,475,525,575]]
    x0=(150,390,690)[st];x1=(390,690,990)[st];X=mix(x0,x1,min(1,u*2)) if u<.5 else mix(x1,(540,840,1200)[st],(u-.5)*2)
    if u<.5:
        for Y in A[st]:photon(X-90*min(1,u*2),Y)
    else:
        for i,Y in enumerate(A[st+1]):photon(X,mix(A[st][i//2],Y,min(1,(u-.5)*4)))
    n=1 if t<.5 else 2 if t<1.5 else 4 if t<2.5 else 8;txt(1400,400,str(n),170,RED,b=1);txt(1400,520,'颗',56,ice,b=1);tag(690,680,'一路都是高处的',gold,560,cue(4),54)


def s09():
    seq=(1,0,1,1,0,0,1);v=during(2,7) if cue(2,.1)>.02 else 0;n=3;xs=[330+120*k for k in range(7)];pos=150+1000*v
    line(150,400,1150,400,RED,3,.25)
    for k,X in enumerate(xs):
        up=seq[k];hit=pos>X;st=(1-up) if hit else up;who(X,400-(70 if st else -70),st,30);line(X-42,368 if st else 508,X+42,368 if st else 508,GLASS,5,.7)
        if hit:n+=1 if up else -1;txt(X,230 if up else 600,'+1' if up else '−1',54,mint if up else coral,b=1)
    for i in range(n):photon(pos-60-(i%3)*0,400+(i-(n-1)/2)*26,RED)
    txt(1360,380,str(n),170,RED,b=1);txt(1360,500,'颗光子',52,ice,b=1);txt(650,690,'赚还是亏，看哪边多',50,ALLOY,b=1,a=cue(7))


def s10():
    b=cue(6,.9);R0=5*(1+b)
    for j,(Y,hi,i,i2,t) in enumerate(((290,6,2,3,'6 个在高处'),(540,4,4,5,'4 个在高处'))):
        a=.2+.8*cue(i);v=cue(i2,1.3);out=(12,8)[j];U=[1,0,1,1,0,1,0,1,1,0] if j==0 else [0,1,0,0,1,0,1,0,0,1]
        with layer(opacity=a):
            box(330,Y-80,600,160,'15465e',12,a=.7);box(330,Y-80,600,160,GLASS,12,5)
            beam(190,330,Y,10*R0/2,10*R0/2);beam(330,330+600*v+.1,Y,10*R0/2,mix(10,out,v)*R0/2,min(1,8*v));beam(930,1070,Y,out*R0/2,out*R0/2,clamp(5*v-4))
            for k in range(10):who(372+57*k,Y+(-42 if U[k] else 42)+3*sin(2*g.T+k),U[k],19)
        txt(630,Y-112,t,44,gold if j==0 else LOW,b=1,a=a);txt(120,Y,str(round(10*(1+b))),72,RED,b=1,a=a);txt(1140,Y,str(round(out*(1+b))),88,RED,b=1,a=v)
        tag(1370,Y,('赚' if j==0 else '亏')+f' {round(2*(1+b))}',mint if j==0 else coral,260,v,70)
    txt(120,690,'进',46,ice,b=1);txt(1140,690,'出',46,ice,b=1);txt(630,690,'十颗光子走一趟的小账' if b<.5 else '光加倍，赚亏都加倍',44,g.sub if b<.5 else ALLOY,b=1,a=cue(2))


def s11():
    x,y,w,h=330,630,640,360;steps(x,y,w,h);R=Random(8);P=spots(6,90,x+25,y-150,w-50,125,24)
    for k,(X,Y) in enumerate(P):dx,dy=wob(k,3);who(X+dx,Y+dy,0,14)
    who(x+w*.63,y-h-16,1,14,cue(4));dashed_box(x+w*.63-40,y-h-52,80,64,ALLOY,4,cue(4),30)
    f=cue(5,1.1);e=cue(6,.4)
    for k in range(4):X=mix(-60,x+80+70*k,ease(clamp(f*1.5-.12*k)));photon(X,y-100+24*k,RED,min(1,4*f)*(1-e) if f>.02 else 0)
    txt(1270,270,'一千来个',84,gold,b=1,a=cue(4));txt(1270,360,'在高处',48,ice,b=1,a=cue(4));txt(1270,500,'一杯水那么多',52,LOW,b=1,a=cue(3));txt(1270,575,'的分子里',46,ice,b=1,a=cue(3));tag(1270,680,'光被吃了',coral,360,e,50)


def s12():
    v=during(2,5) if cue(2,.1)>.02 else 0;T=.12+6*v;s=1/(1+2.718281828**(1/T));n=round(20*s);x,y,w,h=270,560,420,260;steps(x,y,w,h)
    for k in range(20):
        up=k<n;r=(k if up else k-n);X=x+34+39*(r%10);Y=(y-h if up else y)-20-36*(r//10);who(X+2*sin((3+6*v)*g.T+k),Y,up,16)
    for k in range(7):
        H=(30+70*v)*(.75+.25*sin(9*g.T+k*2));X=x+30+60*k;poly([(X-22,y+110),(X,y+110-H),(X+22,y+110)],'ff9d4d',a=.9);poly([(X-11,y+110),(X,y+110-H*.55),(X+11,y+110)],'ffe08a')
    X0,Y0=860,600;line(X0,Y0,X0+600,Y0,ALLOY,6);line(X0,Y0,X0,Y0-400,ALLOY,6);txt(X0+300,Y0+46,'有多热',44,ice,b=1);txt(X0+14,175,'高处占多少',44,ice,-1,b=1);yy=Y0-300;dash(X0,yy,X0+600,yy,coral,5);txt(X0+590,yy-34,'一半',46,coral,1,b=1)
    F=lambda t:1/(1+2.718281828**(1/t));m=int(50*v)+1;path([(X0+2+560*i/50,Y0-600*F(.12+6*i/50)) for i in range(m+1) if i<=50],gold,11);dot(X0+2+560*min(m,50)/50,Y0-600*F(.12+6*min(m,50)/50),15,'ffffff')
    tag(1180,440,'过不去',coral,320,cue(5),60);txt(1180,700,'添一颗，少一颗',44,g.sub,a=cue(6))


def s13():
    x,w=330,560;y0,y1,y2=640,400,220
    for y,q,t in((y0,LOW,'底下'),(y1,HIGH,'中间'),(y2,ice,'最高处')):line(x,y,x+w,y,GLASS,9);txt(x-24,y,t,44,q,1,b=1)
    N=18;v=during(2,6) if cue(2,.1)>.02 else 0;done=[clamp(v*15-k*.95) for k in range(12)];top=sum(1 for d in done if d>=.999)
    for k in range(N):
        z=17-k;bx=x+34+56*(z%9);by=y0-22-44*(z//9)
        if k>=12 or done[k]<=0:who(bx,by,0,18);continue
        d=done[k];mx=x+34+56*(k%9);my=y1-22-44*(k//9)
        if d<.45:who(bx,mix(by,y2-22,ease(d/.45)),0,18)
        elif d<1:who(mix(bx,mx,(d-.45)/.55),mix(y2-22,my,ease((d-.45)/.55)),1,18)
        else:who(mx,my,1,18)
    a=cue(2);arr(x+w+50,y0-6,x+w+50,y2+6,coral,13,a);txt(x+w+80,430,'推',60,coral,-1,b=1,a=a)
    txt(1280,260,f'{top}',130,gold,b=1,a=cue(3));txt(1280,360,'个在中间',48,ice,b=1,a=cue(3));txt(1280,510,f'{18-sum(1 for d in done if d>0)}',130,LOW,b=1,a=cue(3));txt(1280,610,'个在底下',48,ice,b=1,a=cue(3));txt(1280,695,'图 12.20 (a)',32,g.sub)


def s14():
    x,w=330,560;Y=(650,500,330,180);N=(ice,ALLOY,gold,ice);L=('底下','空的','歇着','最高')
    for k in range(4):line(x,Y[k],x+w,Y[k],GLASS if k!=1 else ALLOY,9);txt(x-24,Y[k],L[k],44,N[k],1,b=1,a=1 if k!=1 else .3+.7*cue(2))
    dashed_box(x+4,Y[1]-62,w-8,56,ALLOY,4,cue(2)*.9,8)
    for k in range(9):who(x+34+54*k,Y[0]-21,0,18)
    for k in range(3):who(x+120+70*k,Y[2]-21,1,18)
    ph=(g.T*.3)%1;X=x+34+54*9
    if ph<.25:u=ease(ph/.25);who(X,mix(Y[0],Y[3],u)-21,0,18)
    elif ph<.38:who(X,mix(Y[3],Y[2],ease((ph-.25)/.13))-21,1,18)
    elif ph<.66:who(X,Y[2]-21,1,18)
    elif ph<.78:who(X,mix(Y[2],Y[1],ease((ph-.66)/.12))-21,1,18);photon(x+w+80+300*(ph-.66)/.12*.5,Y[2]+85,RED,1)
    elif ph<.86:who(X,mix(Y[1],Y[0],ease((ph-.78)/.08))-21,0,18)
    else:who(X,Y[0]-21,0,18)
    tag(1290,540,'老是空着',ALLOY,380,cue(5),56);tag(1290,300,'三个，就算多',gold,420,cue(6),54);txt(1290,680,'图 12.20 (b)',32,g.sub)


def s15():
    a=cue(1,.7);X0,X1=300,1130;v=during(2,5) if cue(2,.1)>.02 else 0;gl=.15+.85*v;box(400,290,630,230,'15465e',14,a=.7);box(400,290,630,230,GLASS,14,5)
    P=spots(9,18,440,320,550,170,66)
    for k,(X,Y) in enumerate(P):dx,dy=wob(k,4);who(X+dx,Y+dy,k%3<2,18,.75)
    w=5+34*v
    if cue(2)>.02:beam(X0+20,X1,405,w,w,gl*cue(2));u=(g.T*.8)%2;X=mix(X0+50,X1-50,u if u<1 else 2-u);photon(X,405,'ffffff',cue(2),0 if u<1 else pi,1.2)
    for X,q,s in((X0-200*(1-a),'c9d3d8',-1),(X1+200*(1-a),'9fc7d6',1)):box(X-(20 if s<0 else 0),250,22,310,q,5,a=a)
    o=cue(5,.5);beam(X1+22,X1+22+330*o,405,9,9,o) if o>.02 else None
    txt(X0-10,620,'全挡回去',46,ice,b=1,a=a);txt(X1+10,620,'漏一点',46,ice,b=1,a=cue(5));tag(1330,300,'就是那条线',RED,360,cue(7),52)
    txt(715,620,f'第 {1+int(7*v)} 趟',50,mint,b=1,a=cue(3))


def cl2(x,y,a=1,gap=26):
    if a<.02:return
    for s in(-1,1):dot(x+s*gap,y,34,'7bd66a',a=a);dot(x+s*gap,y,34,'2c6b25',4,a=a)


def hcl(x,y,a=1,s=1.,q='7bd66a',e='2c6b25',shake=0.):
    if a<.02:return
    d=44+shake*sin(20*g.T)
    with layer(x,y,s,opacity=a):line(-10,0,d-10,0,'c9d3d8',8);dot(-10,0,34,q);dot(-10,0,34,e,4);dot(d+2,0,18,'f3f6f8');dot(d+2,0,18,'7d8a92',3)


def s16():
    Y=330;f=cue(4,1.);o=cue(5,.8);up=cue(6,.7)
    if o<.05:
        X=mix(110,470,ease(f));dot(X,Y,20,'f3f6f8');dot(X,Y,20,'7d8a92',3);cl2(560,Y,1)
        if f>.02 and f<.9:arr(X+34,Y,X+84,Y,mint,9)
    else:
        dot(mix(590,800,o),Y-90*o*0,34,'7bd66a');dot(mix(590,800,o),Y,34,'2c6b25',4)
        with layer(mix(530,300,o),Y,1.1,pi):hcl(0,0,1,1,shake=14)
    txt(200,210,'氢原子',46,ice,b=1,a=1-o);txt(560,230,'氯',50,'7bd66a',b=1,a=1-o)
    steps(1010,600,460,300,.25+.75*max(cue(1),cue(6)));arr(1240,585,1240,325,coral,14,cue(1)*(1-up))
    if up>.02:hcl(1230,mix(200,262,up),up,1.,shake=14)
    tag(1240,690,'一落地就在高处',gold,500,up,50);tag(450,560,'不用插电',mint,420,cue(2)*1.,62)


def s17():
    w=cue(6,.8);Q,E,N=('7bd66a','2c6b25','氯') if w<.5 else ('c3a9e8','6a4f96','氟');x,y,ww,h=300,560,640,260;steps(x,y,ww,h)
    for k in range(3):hcl(x+110+190*k,y-h-42,1,.85,Q,E,13)
    n=3 if w<.5 else 1
    for k in range(n):hcl(x+110+190*k,y-42,cue(1,.7) if w<.5 else 1,.85,Q,E,0)
    f=cue(3,1.2)
    if f>.02 and w<.5:
        for k in range(2):u=(g.T*.5+.5*k)%1;photon(mix(60,x+90+190*k,u),y-150+80*u,RED,min(1,4*(1-u)))
        txt(x+ww/2,660,'把光吃回去',50,coral,b=1,a=f)
    b=cue(4,.6)*(1-w)
    if b>.02:
        X,Y=1260,300;r=86+26*abs(sin(6*g.T));poly([(X+(r if k%2 else r*.55)*1.5*cos(pi*k/9),Y+(r if k%2 else r*.55)*1.3*sin(pi*k/9)) for k in range(18)],'ff9d4d',a=b);txt(X,Y,'见光就炸',46,'1b2f3a',b=1,a=b)
    tag(1260,330,'换成氟',"c3a9e8",360,w,70);txt(1260,540,f'{N}化氢' if w>.5 else '氯化氢',60,Q,b=1);txt(x+ww/2,660,'低处的少了',50,mint,b=1,a=w)


def s18():
    v=during(3,6) if cue(3,.1)>.02 else 0;X=mix(300,960,v);poly([(150,470),(1050,470),(1130,600),(230,600)],'8fa0aa');poly([(230,600),(1130,600),(1130,640),(230,640)],'5d6d76');poly([(150,470),(230,600),(230,640),(150,510)],'74858f')
    if v>.01:poly([(300-40,527),(X,527),(X+6,541),(300-30,541)],'0b2431');line(262,527,X,527,'ffb36b',4)
    box(X-46,160,92,120,'c9d3d8',10);poly([(X-46,280),(X+46,280),(X+14,330),(X-14,330)],'9fb0b9');o=cue(3,.4);
    if o>.02:
        line(X,330,X,532,RED,24,.28*o);line(X,330,X,532,RED,9,o);R=Random(int(g.T*12))
        for k in range(9):u=R.random();A=-pi*R.random();line(X+20*u*cos(A),535+20*u*sin(A),X+(30+70*u)*cos(A),535+(30+70*u)*sin(A),'ffd27a',4,.9*o)
    txt(1310,290,'几十万瓦',86,RED,b=1,a=cue(3));tag(1310,430,'不用插电',mint,380,cue(2),56);txt(1335,560,'切钢板' if cue(5)<.3 else '切钢板，切铝板',46,ice,b=1,a=cue(4));txt(1310,680,'课本第 303 页',32,g.sub)


def s19():
    off=cue(8,.4);carton(110,640,.95);Y=440+70*sin(2.1*g.T)*.6
    if off<.95:line(100,Y,470,Y+12,RED,7,1-off);line(100,Y,470,Y+12,RED,20,.25*(1-off))
    x,y,w,h=800,560,620,240;a=cue(2,.7)
    if a>.02:
        box(590,190,880,450,'0b2431',18,a=a);box(590,190,880,450,'c9d3d8',18,7,a=a);steps(x,y,w,h,a);v=cue(3,1.1)*(1-cue(8,1.))
        for k in range(10):
            goes=k in(0,2,3,5,7,9,4);u=ease(clamp(v*1.6-.06*k)) if goes else 0;who(x+40+60*k,y-24-h*u,u,20,a)
        arr(x+w-10,y-20,x+w-10,y-h+14,coral,12,cue(3)*(1-off));txt(x+w-36,y-h/2,'电',56,coral,1,b=1,a=cue(3)*(1-off))
        f=cue(5,1.2)*(1-off);beam(x-180,x-180+680*f+.1,y-h/2,6,6+34*f,min(1,4*f)) if f>.02 else None
    tag(1030,695,'添的比吃的多' if off<.5 else '电停，光就灭',mint if off<.5 else coral,560,max(cue(6),off),52)


def tank(x,y,w,h,grains,a=1):
    with layer(opacity=a):
        box(x,y+30,w,h-30,'123a4d',0,a=.8);path([(x,y),(x,y+h),(x+w,y+h),(x+w,y)],GLASS,7);box(x+4,y+14,w-8,18,'c9d3d8',5);R=Random(4)
        for k in range(grains):dot(x+14+(w-28)*(k+.5)/grains,y+h-18+5*R.random(),15,'a4714f');dot(x+14+(w-28)*(k+.5)/grains,y+h-18,15,'5f3d28',2,.7)
        for k,(X,Y) in enumerate(spots(7,15,x+45,y+70,w-90,h-150,52)):
            dx,dy=wob(k,8);X+=dx;Y+=dy;n=k<4
            with layer(X,Y,1,g.T*.6+k):
                for s in(-1,1):dot(s*(16 if n else 9),0,19 if n else 11,'4f8fe0' if n else 'f3f6f8')


def s20():
    b=cue(4,.5)
    if b<.98:
        with layer(opacity=1-b):
            x,y,w=330,600,640;steps(x,y,w,280);j=cue(1,1.);who(560,y-28-280*ease(j),j,28);photon(mix(120,420,ease(clamp(2*j))),y-150,RED,1-clamp(2*j-1))
            s=cue(2)
            if s>.02:
                q=abs(sin(2.4*g.T))*.3;who(800,y-28-280*q*.9,0,28,s);arr(800,y-40-280*q,800,y-100-280*q,coral,10,s);tag(1240,380,'推不动',coral,360,s,64)
            tag(1240,530,'找帮手',mint,360,cue(3),64)
    if b>.02:tank(170,190,380,420,7,b);tank(660,190,380,420,7+7*(cue(5)>.3),b);txt(360,670,'一份铁粉',48,ice,b=1,a=b);txt(850,670,'两份铁粉',48,gold,b=1,a=cue(5));qmark(1300,400,210,cue(6,.4))


def poster():
    g.T=1.
    box(300,270,900,330,'15465e',16,a=.8);box(300,270,900,330,GLASS,16,6);beam(80,300,435,12,12);beam(300,1200,435,12,90);beam(1200,1540,435,90,90)
    for k in range(12):who(360+72*k,340 if k%4 else 530,k%4>0,28)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
