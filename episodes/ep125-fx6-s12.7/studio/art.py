"""第 125 集（§12.7 光化学反应）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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
BLUE, UV, GREEN, CLOTH, PALE = '4d8dff', 'b58cff', '5fd08a', 'c62f35', 'f0c9c4'


def pick(a,b,k):
    """Blend two hex colours."""
    k=clamp(k);return ''.join(f'{int(mix(int(a[i:i+2],16),int(b[i:i+2],16),k)):02x}' for i in(0,2,4))


def lump(x,y,q,size,a=1,turn=0.,t=None):
    """A photon whose energy shows as its height; short waves are packed tighter."""
    if a<.02:return
    n={RED:3,GREEN:4,BLUE:5,UV:7}.get(q,3)
    with layer(x,y,1,turn,opacity=a):
        path([(-46+2*i,size*17*sin(pi*i/46)*sin(2*pi*n*i/46)) for i in range(47)],q,7);poly([(66,0),(44,-12),(44,12)],q)


def curtain(x,y,w,h,fade=0.,a=1,n=7):
    """Hanging cloth with folds; fade turns it from red to pale."""
    with layer(opacity=a):
        q=pick(CLOTH,PALE,fade);d=pick('86181f','cf9d98',fade);top=[(x+w*i/56,y) for i in range(57)];bot=[(x+w*i/56+3*sin(.9*g.T+i*.2),y+h+10*sin(2*pi*n*i/56)) for i in range(57)];poly(top+bot[::-1],q)
        for k in range(n):
            X=x+w*(k+.72)/n;poly([(X-9,y),(X+13,y),(X+15+3*sin(.9*g.T+k),y+h-4),(X-11+3*sin(.9*g.T+k),y+h-4)],d,a=.55)
        box(x-26,y-20,w+52,20,'b98a4b',8)


def sun(x,y,r=54,a=1):
    for k in range(10):t=2*pi*k/10+.15*g.T;line(x+(r+14)*cos(t),y+(r+14)*sin(t),x+(r+40)*cos(t),y+(r+40)*sin(t),gold,8,a)
    dot(x,y,r,gold,a=a)


def lamp(x,y,q,a=1,s=1.,power=1.):
    """Desk lamp facing right."""
    with layer(x,y,s,opacity=a):
        for k,o in((1.5,.12),(1,.22)):poly([(34,-34),(34,34),(250,120*k),(250,-120*k)],q,a=o*power)
        poly([(-60,-26),(36,-50),(36,50),(-60,26)],'c9d3d8');poly([(28,-48),(40,-50),(40,50),(28,48)],q);line(-58,0,-104,70,'9fb0b9',12);line(-104,70,-104,190,'9fb0b9',12);line(-160,190,-48,190,'9fb0b9',14)


def rows(x,y,w,h,q,n,rate,a=1,seed=3,turn=0.,size=1.):
    """A stream of n photons flying right through a w by h window."""
    R=Random(seed)
    for k in range(n):
        p=R.random();Y=y+h*(k+.5)/n+R.uniform(-6,6);u=(p+rate*g.T)%1;lump(x+w*u,Y,q,size,a*min(1,8*u,8*(1-u)),turn)


def s01():
    v=ease(during(1,2));curtain(300,190,330,430,v*.9);sun(120,230,50)
    for k in range(4):
        u=(g.T*.5+k/4)%1;lump(mix(190,300,u)-10,mix(250,300,u)+75*k,(BLUE,UV,GREEN,RED)[k],.8,min(1,5*u,5*(1-u)),.25)
    a=cue(3,.5)
    if a>.02:
        curtain(1120,190,330,430,0,a);lamp(860,330,RED,a,1.,.8+.9*cue(4));rows(910,250,210,170,RED,3+int(5*cue(4)),.6,a)
        txt(1285,690,'几乎没变',50,RED,b=1,a=cue(6))
    txt(465,690,'发白了',50,ice,b=1,a=cue(2));qmark(745,620,140,cue(7,.4))


def s02():
    curtain(560,200,330,420);lamp(250,340,RED,1,1.15,1.);rows(310,250,230,180,RED,5,.5)
    for k,(t,i) in enumerate((('亮一倍',3),('多照十倍时间',4),('换成蓝光',5))):tag(1230,220+150*k,t,ice,460,.2+.8*cue(i,.4),56)
    qmark(1230,665,120,cue(6,.4))


def s03():
    def right():
        line(900,590,1480,590,'7c6a46',8);line(1180,410,1480,410,'7c6a46',8);f=cue(3,1.1);j=cue(3,1.9);j=clamp(j*2-1);lump(mix(880,1180,ease(f)),500,'3867c8',1.2,1-j)
        X=1290;Y=mix(562,382,ease(j));dot(X,Y,28,'b8860b');dot(X,Y,28,'5a4210',4);arr(X+60,570,X+60,430,'c0392b',11,cue(3,.5,.3));txt(1190,280,'一颗推一个',54,'8a4a28',b=1,a=cue(3,.5,.3))
    signpost('§12.7','光化学反应','第六版下册　第 287–300 页','',right)


def s04():
    for k,(q,t,E,i,i2) in enumerate(((RED,'红光',1.9,2,3),(BLUE,'蓝光',2.8,4,5),(UV,'紫外光',4.1,6,7))):
        y=230+175*k;a=.25+.75*cue(i);rows(330,y-30,420,60,q,3,.25,a,seed=(5,11,17)[k],size=1.5);txt(290,y,t,54,q,1,b=1,a=a);v=cue(i2,.8);box(850,y-40,130*E*v+.1,80,q,8);txt(850+130*E*v+22,y,f'{E}',60,q,-1,b=1,a=v)
    txt(1110,690,'一颗的劲，eV',44,g.sub,a=cue(3))


def s05():
    v=cue(2,1.6);lamp(260,300,RED,1,1.1,.5+1.3*v);n=3+int(11*v);rows(350,190,560,240,RED,n,.35,1,8,size=1.4)
    t=-2.2+3.6*v;dot(250,620,60,'24404d');dot(250,620,60,'c9d3d8',6);line(250,620,250+46*sin(t),620-46*cos(t),gold,10);txt(360,620,'调亮',48,ice,-1,b=1)
    txt(1240,210,'每秒来几颗',46,ice,b=1);box(1010,250,33*n,64,coral,8)
    txt(1240,440,'每一颗的劲',46,ice,b=1);box(1010,480,250,64,RED,8);txt(1290,512,'1.9 eV',52,RED,-1,b=1);tag(1240,640,'没变',mint,300,cue(4),66)


def sill(x,y,w,h,a=1,t='坎'):
    """Ground and a raised ledge: the step a molecule has to clear."""
    line(x,y,x+w*.52,y,GLASS,9,a);line(x+w*.52,y,x+w*.52,y-h,GLASS,9,a);line(x+w*.52,y-h,x+w,y-h,GLASS,9,a);txt(x+w*.52+24,y-h/2,t,52,ice,-1,b=1,a=a)


def s06():
    x,y,w,h=180,610,760,288;sill(x,y,w,h,1);f=cue(4,.9);d=cue(5,.8);k=cue(6,.9);j=cue(7,1.)
    top=1.9*120;X=x+300;Y=y-30;q=LOW
    if f>.6 and d<1 and k<.02:z=clamp((f-.6)/.4);up=top*ease(z)*(1-ease(d));Y-=up
    if j>.02:
        u=ease(j);Y-=min(1,u*1.8)*(h+50)-(50*clamp((u-.56)*2.3));X+=clamp((u-.5)*2)*240;q=HIGH if u>.3 else LOW
    dot(X,Y,30,q);dot(X,Y,30,'173043',4)
    if f<.62:lump(mix(40,X-90,f/.6),y-90,RED,1.3,min(1,4*f))
    if k>.02 and j<.02:lump(mix(40,X-90,k),y-90,BLUE,1.5,min(1,4*k))
    dash(x+40,y-top-30,x+w*.52,y-top-30,RED,5,cue(5)) if cue(5)>.02 else None;txt(x+20,y-top-66,'红的只到这儿',42,RED,-1,b=1,a=cue(5))
    for i,(t,E,q2,c) in enumerate((('坎',2.4,ice,2),('红',1.9,RED,4),('蓝',2.8,BLUE,6))):Y2=250+130*i;txt(1110,Y2,t,54,q2,1,b=1,a=cue(c));box(1135,Y2-34,100*E*cue(c,.8)+.1,68,q2,8);txt(1155,Y2,f'{E}',46,'12303d',-1,b=1,a=cue(c))
    txt(1260,640,'eV，坎高是示意数',34,g.sub,a=cue(2))


def s07():
    L=cue(6,.9);x,y,w,h=560,610,560,288;sill(x,y,w,h,1,'');X=x+180
    if L<.02:
        u=(g.T*.28)%1;z=clamp(1-abs(u-.36)/.1);Y=y-30-228*ease(z);lump(mix(40,X-90,clamp(u/.3)),y-110,RED,1.3,1-clamp((u-.28)*20));lump(mix(-420,X-90,clamp((u-.1)/.8)),y-110,RED,1.3,cue(3)*(u<.88))
        dot(X,Y,30,LOW);dot(X,Y,30,'173043',4);tag(320,290,'来得太稀',coral,400,cue(3),58)
    else:
        rows(40,y-230,560,210,RED,9,1.1,L,4,size=1.3);u=ease(clamp(L*1.4-.3));lump(mix(40,X-90,clamp(2*L)),y-110,RED,1.3,1-clamp(3*L-2));Y=y-30-min(1,u*1.8)*(h+50)+50*clamp((u-.56)*2.3);XX=X+clamp((u-.5)*2)*230;dot(XX,Y,30,HIGH if u>.3 else LOW);dot(XX,Y,30,'173043',4);tag(320,250,'强激光才行',RED,420,L,56)
    txt(1330,260,'1.9 + 1.9',62,RED,b=1,a=cue(1));txt(1330,370,'两颗得一起到',46,ice,b=1,a=cue(4));txt(1330,640,'课本第 290 页',32,g.sub)


def s08():
    R=Random(5);h=230
    for j,(x,q,n,i,t) in enumerate(((120,RED,16,3,'红光，很亮'),(820,BLUE,3,5,'蓝光，暗一点'))):
        a=.2+.8*cue(i);y=600;line(x,y,x+560,y,GLASS,9,a);line(x,y-h,x+560,y-h,ALLOY,6,.7*a)
        if cue(i)>.02:
            for k in range(n):
                X=x+45+(470*(k+.5)/n if n>3 else 70+150*k);p=R.random();u=(p+g.T*(.55 if j==0 else .3))%1
                if j==0:z=sin(pi*u)*(.5+.29*1);dot(X,y-20-h*z*.95,15,LOW,a=a)
                else:
                    z=ease(clamp(u*3));dot(X,y-26-(h)*z,24,HIGH if z>.6 else LOW,a=a*(1-clamp(u*8-7)));lump(mix(X-220,X-60,clamp(u*3.4)),y-70,BLUE,1.3,a*(1-clamp(u*6-1.6)))
        txt(x+280,665,t,48,q,b=1,a=a);txt(x+592,y-h,'坎',44,ALLOY,b=1,a=a)
    rows(90,170,620,90,RED,7,.5,cue(3)*.8,9);tag(1100,215,'换成蓝光',BLUE,460,cue(2),70)


def s09():
    curtain(620,190,330,430);a=cue(1,.5)
    for k,(q,Y) in enumerate(((RED,300),(GREEN,420),(BLUE,530))):
        for m in range(2):
            u=(g.T*.3+.5*m+.13*k)%1;s=min(1,2*u);b=.25+.75*(cue(4) if k==0 else cue(5))
            if u<.5:lump(mix(150,590,s),Y,q,1.3,a)
            elif k==0:
                z=(u-.5)*2;lump(mix(590,250,z),mix(Y,Y-110,z),q,1.3,b*(1-clamp(3*z-2)),pi+.3)
            else:
                z=(u-.5)*2;lump(mix(610,720,z),Y,q,1.3,b*(1-z))
    tag(1250,290,'红的，弹回来',RED,440,cue(4),52);tag(1250,430,'蓝的绿的，吃进去',BLUE,520,cue(5),50);txt(1250,590,'吃进去才算数',48,ice,b=1,a=cue(2))


def s10():
    n=1+2*cue(3,.1);x,w=480,620;line(x,610,x+w,610,GLASS,9);line(x,340,x+w,340,GLASS,9)
    for k in range(3):
        X=x+110+200*k;f=cue(1 if k==0 else 3,.9);j=cue(2 if k==0 else 4,.9);j=ease(clamp(j*(1 if k==0 else 1.5)-(0 if k==0 else .22*(k-1))));a=1 if k==0 else max(.35,cue(3))
        lump(mix(90,X-85,ease(f)),540-60*k if f<.7 else mix(540-60*k,560,(f-.7)/.3),BLUE,1.4,min(1,4*f)*(1-clamp(3*j)));dot(X,580-270*j,30,HIGH if j>.5 else LOW,a=a);dot(X,580-270*j,30,'173043',4,a=a)
    m=1 if cue(3)<.3 else 3;txt(1320,290,f'{m} 颗光',66,BLUE,b=1);txt(1320,390,'=',66,ice,b=1,a=cue(2));txt(1320,490,f'{m} 个分子',66,HIGH,b=1,a=cue(2));txt(1320,640,'课本第 290 页',32,g.sub)


def s11():
    x,w=230,780;y,h=610,300;line(x,y,x+w,y,GLASS,9);line(x,y-h,x+w,y-h,GLASS,9);U=cue(1,1.);R=Random(14);v=during(4,7) if cue(4,.1)>.02 else 0
    for k in range(20):
        X=x+20+39*k;t=.05+.8*((k*7)%20)/20;d=ease(clamp((v-t)*7)) if k!=12 else 0;up=ease(clamp(U*1.6-.03*k));Y=y-22-h*up*(1-d);white=k==12 and cue(7)>.02
        dot(X+2*sin(3*g.T+k),Y,16,('ffffff' if white else HIGH) if up*(1-d)>.5 else LOW)
        z=clamp((v-t-.12)*3.5)
        if 0<z<1:
            if k%3==0:lump(X+70*z,y-60-90*z,gold,1.,1-z,-.7)
            else:
                for m in(-1,0,1):path([(X+12*m+5*sin(i*1.3),y-45-50*z-7*i) for i in range(6)],coral,4,1-z)
    if cue(7)>.02:dot(x+20+39*12,y-h-22,34,mint,5)
    txt(1260,330,'变成热',52,coral,b=1,a=cue(5));txt(1260,410,'或者发光',52,gold,b=1,a=cue(6));tag(1260,540,'真变了的',"ffffff",400,cue(7),56);txt(1260,620,'一小部分',46,mint,b=1,a=cue(8));txt(620,690,'亿分之一秒上下',44,g.sub,a=cue(3))


def s12():
    y0,y1,y2=620,220,340;line(200,y0,1060,y0,GLASS,9);line(200,y1,560,y1,GLASS,9);line(700,y2,1060,y2,GLASS,9);off=cue(2,.3);off2=cue(6,.3)
    txt(880,y2-130,'歇脚的地方',44,ice,b=1,a=cue(4))
    for k in range(3):
        u=(g.T*.55+k/3)%1;X=300+90*k
        if off<.5:
            z=clamp(1-abs(u-.3)*6);Y=y0-24-(y0-y1)*(ease(clamp(u*5)) if u<.3 else 1-ease(clamp((u-.3)*5)));dot(X,Y,22,HIGH if z>0 else LOW);lump(X+40+60*(u-.5)*2,430,mint,1.2,clamp((u-.5)*8)*(1-clamp((u-.7)*5)))
        else:dot(X,y0-24,22,LOW)
    line(250,y1+6,250,y0-14,BLUE,7,.5*(1-off));txt(410,690,'荧光',48,mint,b=1,a=cue(1));txt(880,690,'磷光',48,gold,b=1,a=cue(3))
    a=cue(3)
    if a>.02:
        path([(560+14*i,y1+(y2-y1)*i/10+10*sin(i*2.2)) for i in range(11)],coral,8,a)
        for k in range(4):
            fall=.12+.24*k;t=during(5,6) if cue(5,.1)>.02 else 0;d=ease(clamp((t-fall)*9)) if k<3 else 0;X=760+80*k;dot(X,mix(y2-24,y0-24,d),22,HIGH if d<.5 else LOW,a=a);z=clamp((t-fall-.06)*5)
            if 0<z<1:lump(X+40+50*z,470,gold,1.3,min(1,4*z,3*(1-z)))
    q='ffe7a8' if off<.5 else '3a4750';dot(1300,230,62,q);box(1270,284,60,40,'9fb0b9',6);txt(1300,380,'灯亮着' if off<.5 else '灯关了',46,ice,b=1)
    tag(1300,500,'立刻就灭',mint,360,cue(2),50);tag(1300,610,'还亮几秒',gold,360,cue(6),50);txt(630,150,'图 12.18 的一角',32,g.sub)


def s13():
    P=((4,5,230,'碘甲烷'),(6,7,420,'碘化氢'),(8,9,610,'氢气和氯气'))
    for k,(i,i2,y,t) in enumerate(P):
        a=.2+.8*cue(i);b=cue(i2,1.);txt(330,y,t,50,ice,1,b=1,a=a)
        if k==0:
            for m in range(100):dot(380+13*(m%25),y-27+18*(m//25),5,BLUE,a=a)
            txt(545,y+75,'100 颗',42,BLUE,b=1,a=a);arr(760,y,850,y,ice,9,b);dot(930,y,22,HIGH,a=b);txt(1180,y,'1 个',70,HIGH,b=1,a=b)
        elif k==1:
            lump(540,y,BLUE,1.5,a);arr(760,y,850,y,ice,9,b)
            for m in(0,1):dot(930+60*m,y,22,HIGH,a=b)
            txt(1180,y,'2 个',70,HIGH,b=1,a=b)
        else:
            lump(540,y,BLUE,1.5,a);arr(760,y,850,y,ice,9,b);R=Random(3)
            for m in range(int(180*b)):dot(900+150*R.random(),y-60+120*R.random(),4,HIGH,a=.9)
            txt(1300,y,f'{10**(6*b):,.0f} 个',62,gold,b=1,a=b)
    txt(1270,690,'课本第 291 页，最多的时候',32,g.sub,a=cue(9))


def s14():
    f=cue(2,.9);v=during(3,5) if cue(3,.1)>.02 else 0;n=9;CL,CLD='7bd66a','2c6b25';S=[(330+205*(k%5) if k<5 else 1150-205*(k-5),300 if k<5 else 530) for k in range(n)]
    lump(mix(40,220,ease(f)),300,BLUE,1.6,(1 if f<.9 else 0)*min(1,.3+4*f));pos=v*n
    for k,(X,Y) in enumerate(S):
        on=f>.9 if k==0 else pos>k;gap=30+(26*(1+.15*sin(6*g.T+k)) if on else 0)
        for s in(-1,1):dot(X+s*gap,Y,32,CL);dot(X+s*gap,Y,32,CLD,4)
        if on and k:dot(X-gap-34,Y-22,13,'f3f6f8')
    if 0<v<1:
        k=int(pos);u=pos-k
        if k<n-1:a,b=S[k],S[k+1];X,Y=mix(a[0],b[0],u),mix(a[1],b[1],u)-46*sin(pi*u);dot(X,Y,20,coral);dot(X,Y,20,'7a2b20',4)
    txt(330,210,'光只拆头一个',46,BLUE,b=1,a=cue(2));tag(620,670,'一个带一个',coral,460,cue(4),58);txt(1370,410,f'{1+int(min(n-1,pos))}',150,gold,b=1);txt(1370,560,'还在传',52,ice,b=1,a=cue(5))


def s15():
    X0,Y0=220,620;line(X0,Y0,X0+760,Y0,ALLOY,6);line(X0,Y0,X0,Y0-420,ALLOY,6);txt(X0+380,Y0+46,'有多热',44,ice,b=1);txt(X0+14,168,'有多快',44,ice,-1,b=1)
    v=cue(3,2.);w=cue(5,1.8);F=lambda t:55*3**(t*1.9)
    for k in range(3):line(X0+40+360*k,Y0-8,X0+40+360*k,Y0+8,ALLOY,5);
    if v>.01:n=int(50*v)+1;path([(X0+40+720*i/50,Y0-F(i/50)) for i in range(n+1) if i<=50],coral,11);i=min(n,50);dot(X0+40+720*i/50,Y0-F(i/50),15,'ffffff')
    if w>.01:path([(X0+40+720*i/50,Y0-120-14*i/50) for i in range(int(50*w)+2) if i<=50],BLUE,11);dot(X0+40+720*w,Y0-120-14*w,15,'ffffff')
    txt(640,300,'平常的反应',48,coral,b=1,a=cue(2));txt(330,440,'光推的',48,BLUE,0,b=1,a=w)
    tag(1280,280,'热十度，快 2–4 倍',coral,480,cue(4),46);tag(1280,430,'冷天也差不多',BLUE,460,cue(7),52);txt(1280,600,'课本第 297 页',32,g.sub)


def leaf(x,y,s=1.,turn=0.,a=1,q='4fae5b'):
    with layer(x,y,s,turn,opacity=a):
        P=[(160*cos(t),62*sin(t)*(1+.25*cos(t))) for t in [2*pi*i/40 for i in range(41)]];poly(P,q);path(P,'2b6b37',5);line(-190,0,150,0,'2b6b37',6)
        for k in range(-2,3):
            for d in(-1,1):line(45*k,0,45*k+34,d*(34-5*abs(k)),'2b6b37',4)


def co2(x,y,a=1,s=1.):
    if a<.02:return
    with layer(x,y,s,opacity=a):
        for d in(-1,1):dot(31*d,0,18,'ff6f5e');dot(31*d,0,18,'8c351d',3)
        dot(0,0,20,'59656d');dot(0,0,20,'20282d',3)


def h2o(x,y,a=1,s=1.):
    if a<.02:return
    with layer(x,y,s,opacity=a):dot(-17,12,11,'f3f6f8');dot(17,12,11,'f3f6f8');dot(0,0,18,'ff6f5e');dot(0,0,18,'8c351d',3)


def sugar(x,y,a=1,s=1.):
    if a<.02:return
    with layer(x,y,s,opacity=a):
        P=[(44*cos(pi*k/3+pi/6),44*sin(pi*k/3+pi/6)) for k in range(6)];path(P+[P[0]],'fff3d6',10)
        for k,p in enumerate(P):dot(p[0],p[1],14,'59656d' if k else 'ff6f5e')


def s16():
    poly([(180,620),(1020,620),(1020,300)],'1b5f80',a=.5);line(180,620,1020,300,GLASS,9);T=lambda u:(mix(230,960,u),mix(600,322,u)-46);v=during(4,5) if cue(4,.1)>.02 else 0
    if v<=0:
        u=.1*abs(sin(2*g.T))*cue(2);X,Y=T(u);co2(X,Y);h2o(X+66,Y-26);tag(480,250,'自己上不去',coral,420,cue(3),52)
    else:
        st=v*5;k=int(st);u=min(1,(k+ease(st-k))/5);X,Y=T(u);b=clamp((u-.8)*6);co2(X,Y,1-b);h2o(X+66,Y-26,1-b);sugar(X-10,Y-20,b,1.1);lump(mix(X-330,X-100,st-k),Y+10-0*k,RED if k%2 else BLUE,1.4,(1-clamp((st-k)*5-4))*(v<1),-.36)
    leaf(1290,300,1.05,-.25,max(.15,cue(4)));txt(1290,430,'叶子',50,'7fd68a',b=1,a=cue(4));txt(840,235,'糖',54,gold,0,b=1,a=cue(3));tag(1290,580,'光一停，就不推了',ALLOY,480,cue(5),46)


def s17():
    u=(g.T*.36)%1;on=cue(3)
    ph=u if on>.3 else 0;lit=clamp(min((ph-.25)*10,(.72-ph)*10)) if on>.3 else 0
    for k in range(2):
        z=(g.T*.3+.5*k)%1
        if cue(2)>.02 and on<.5:lump(mix(700,1120,z),300+230*k,RED if k else BLUE,1.3,cue(2)*min(1,5*(1-z)))
    X,Y=480,420
    if lit>.02:dot(X,Y,122+10*sin(8*g.T),gold,a=.3*lit)
    dot(X,Y,90,pick('2f8f46','a8f06a',lit));dot(X,Y,90,'1d5a2c',7);txt(X,Y,'叶绿素',46,'ffffff',b=1);txt(X,Y-170,'替它们吃',50,mint,b=1,a=on)
    if on>.3 and ph<.27:lump(mix(60,X-130,ph/.27),Y,RED,1.5)
    gv=clamp((ph-.55)*5) if on>.3 and cue(4)>.3 else 0
    if 0<gv<1:dot(mix(X+90,860,gv),Y-60*sin(pi*gv),20,gold)
    hop=clamp((ph-.75)*8)*clamp((1-ph)*8) if cue(4)>.3 else 0;sh=10*hop*sin(25*g.T);co2(930+sh,370-26*hop,1,1.3);h2o(930-sh,480-26*hop,1,1.3)
    txt(930,590,'吃不进',48,coral,b=1,a=cue(2)*(1-on));tag(1290,330,'把劲递过去',gold,420,cue(4),54);tag(1290,480,'自己没变','7fd68a',420,cue(5),54)


def s18():
    w=cue(4,.5)*(1-cue(5,.5));room=pick('3a0d12','40586a',w);box(90,150,980,540,room,18);box(90,150,980,540,'c9d3d8',18,5)
    q=pick('ff3b30','dfefff',w)
    for k,o in((1.35,.1),(1,.16)):poly([(540,270),(620,270),(620+260*k,660),(540-260*k,660)],q,a=o)
    line(580,150,580,215,'20282d',8);dot(580,245,36,q)
    box(330,600,500,20,'5a3a22',4);d=.95*cue(4,1.3)*(1-cue(5,.6))
    for k,X in enumerate((390,620)):
        box(X,470,170,128,pick('fbf3e6','20242a',d if k else 0),4)
        if k==0:dot(X+85,520,20,'8d8f93');poly([(X+45,590),(X+85,545),(X+125,590)],'8d8f93')
    txt(475,650,'洗好的',36,ice,b=1,a=.9);txt(705,650,'新相纸',36,ice,b=1,a=.9)
    for k in range(3):
        u=(g.T*.5+k/3)%1;lump(mix(600,690,u),mix(290,460,u),RED if w<.5 else (BLUE,GREEN,BLUE)[k],1.,min(1,5*u,5*(1-u)),1.1)
    tag(1310,270,'蓝光绿光，变黑',BLUE,440,cue(4),48);tag(1310,420,'红光，没反应',RED,440,cue(6),52);txt(1310,600,'课本第 299 页',32,g.sub)


def s19():
    a=cue(5,.5);gl=cue(8,.7);f=.45*cue(5,2.2)*1.
    with layer(opacity=1):curtain(560,190,330,430,f)
    if a<.98:
        with layer(opacity=1-a):
            lamp(250,330,RED,1,1.1,1.4)
            for k in range(6):
                u=(g.T*.45+k*.37)%1;Y=250+34*k
                if u<.5:lump(mix(310,530,u*2),Y,RED,1.2)
                else:z=u*2-1;lump(mix(530,340,z),Y-60*z,RED,1.2,(1-z)*cue(3),pi+.25)
    if a>.02:
        sun(170,250,56,a)
        for k in range(6):
            u=(g.T*.4+k*.37)%1;q=(BLUE,UV,BLUE,UV,GREEN,UV)[k];Y=290+44*k;end=530 if gl<.5 else 425
            if u<.6:lump(mix(240,end,u/.6),Y,q,1.1,a*min(1,6*u))
            elif gl>.5:z=(u-.6)/.4;lump(mix(425,290,z),Y-70*z,q,1.1,a*(1-z),pi+.4)
    if gl>.02:box(470,170,26,470,'9fd8ef',5,a=.75*gl);txt(483,690,'挡光的玻璃',44,'9fd8ef',b=1,a=gl)
    tag(1240,270,'红光，不够劲',RED,440,cue(2),52);tag(1240,410,'蓝光、紫外光，够',BLUE,500,cue(6),48);tag(1240,560,'挡在外头',mint,400,gl,60)


def s20():
    b=cue(7,.5)
    if b<.98:
        with layer(opacity=1-b):
            p=(g.T*.6)%1;z=ease(clamp((p-.2)*4));fl=clamp((p-.4)*6)*clamp((1-p)*3)
            x,y=330,400
            for k in(3,2,1):dot(x-112,y+34,40+34*k,'d8ff6a',a=.13*fl*cue(1,.3))
            with layer(x,y,1.25):
                with layer(-20,-52,1,-.45+.08*sin(14*g.T)):box(-110,-24,150,46,'b9c6cc',23,a=.7)
                poly([(-130*cos(t)-10,36*sin(t)+12) for t in [2*pi*i/36 for i in range(36)]],'3b3026');poly([(-90+48*cos(t),27+27*sin(t)) for t in [2*pi*i/30 for i in range(30)]],pick('6d7a3a','e6ff7a',fl));dot(118,0,32,'a8432f');dot(132,-8,7,'ffffff');line(134,-26,176,-64,'3b3026',5);line(122,-30,140,-76,'3b3026',5)
            X0,W=700,360;line(X0,610,X0+W,610,GLASS,9);line(X0,340,X0+W,340,GLASS,9);a=max(.25,cue(2));m=5 if cue(5)>.3 else 1
            for k in range(m):
                X=X0+60+62*k if m>1 else X0+180;zz=z if m==1 else 0;dot(X,mix(316,586,zz),24,HIGH if zz<.5 else LOW,a=a)
            if cue(4)>.02 and m==1 and p>.4:lump(X0+220+200*(p-.4),470,'d8ff6a',1.4,fl)
            tag(1290,330,'正好在高处',gold,420,cue(3),54);tag(1290,480,'掉下来就亮','d8ff6a',420,cue(4),54);txt(1290,620,'越走越多？',52,RED,b=1,a=cue(6))
    if b>.02:carton(360,670,1.15,b);Y=430+90*sin(2.1*g.T)*.55;line(330,Y,800,Y+14,RED,7,b);line(330,Y,800,Y+14,RED,20,.25*b);qmark(1180,400,220,cue(7,.5,.3))


BARS=(lambda r:[(r.uniform(5,16),r.uniform(6,15)) for _ in range(17)])(Random(3))


def carton(x,y,s=1.,a=1,bw=300):
    with layer(x,y,s,opacity=a):
        poly([(0,0),(0,-330),(70,-420),(290,-420),(360,-330),(360,0)],'eaf3f8');poly([(0,-330),(70,-420),(290,-420),(360,-330)],'bcd8e8');box(120,-446,120,34,'dbe9f1',6)
        box(0,-330,360,70,'58b7ec',0);txt(180,-294,'牛奶',46,'ffffff',b=1);box(20,-215,320,170,'ffffff',8);u=34
        for w,c in BARS:
            if u+w<328:box(u,-200,w,140,'1b2f3a',0)
            u+=w+c*.55


def poster():
    g.T=1.
    curtain(330,210,420,440,.0);curtain(850,210,420,440,.9);lump(190,420,RED,1.8);lump(1400,420,BLUE,1.8,1,pi)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
