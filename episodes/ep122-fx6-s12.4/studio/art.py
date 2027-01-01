"""第 122 集（§12.4 分子反应动态学）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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


POT, POTD, IOD, IODD, SOL, SOLD = 'f0a070', '7a4220', 'b06fe0', '5a2d80', '3f7fa6', '1b4a63'
BLUE, TEAL = '4d8dff', '3fd6c0'


def atom(x,y,r=26,q=IOD,e=IODD,a=1):
    if a<.02:return
    dot(x,y,r,q,a=a);dot(x,y,r,e,4,a=a)


def bike(x,y,q,d=1,roll=0.,s=1.,a=1):
    """A bicycle with its rider; d = 1 rides right, -1 left; roll is distance covered."""
    if a<.02:return
    m=lambda u:d*u
    with layer(x,y,s,opacity=a):
        for w in(-52,52):
            dot(m(w),0,36,'d8e2e6',7)
            for k in range(3):t=pi*k/3+d*roll/36;line(m(w)-32*cos(t),-32*sin(t),m(w)+32*cos(t),32*sin(t),'8fa0aa',2.5)
        path([(m(-52),0),(m(-16),-52),(m(34),-52),(m(52),0)],q,8);path([(m(-52),0),(m(2),0),(m(-16),-52)],q,8);line(m(2),0,m(34),-52,q,8);line(m(34),-52,m(30),-74,q,7);line(m(24),-76,m(44),-74,q,7)
        line(m(-16),-52,m(-20),-64,q,7);path([(m(-20),-70),(m(10),-38),(m(4),-4)],'31556a',13);path([(m(-20),-72),(m(-2),-122)],'f2f6f8',22);path([(m(-2),-112),(m(30),-80)],'f2f6f8',10);dot(m(8),-150,21,'f0c6a4');path([(m(8)+22*cos(t),-154+22*sin(t)) for t in [pi+pi*i/12 for i in range(13)]],q,9)


def burst(x,y,r,a,q=gold):
    if a<.02:return
    poly([(x+(r if k%2 else .5*r)*cos(pi*k/9),y+(r if k%2 else .5*r)*sin(pi*k/9)) for k in range(18)],q,a=a)


def road(x,y,w,a=1):line(x,y,x+w,y,ALLOY,6,a)


def s01():
    road(110,330,900);road(110,640,900,max(.3,cue(4)));t=cue(1,1.5);x1=mix(200,500,ease(t))+8*clamp(during(2,3));x2=mix(560,660,t);bike(x1,290,BLUE,1,x1);bike(x2+20*cue(2),290,TEAL,1,x2)
    burst(580,262,44,cue(2,.25)*(1-cue(3,.6)))
    v=ease(cue(4,.8));a=.3+.7*cue(4,.3);X1=mix(190,478,v);X2=mix(940,640,v);h=cue(5,.5);bike(X1-50*h,600,BLUE,1,X1,1,a);bike(X2+50*h,600,TEAL,-1,-X2,1,a);burst(560,560,110,clamp(v*12-11)*(1-.5*h),coral)
    tag(1230,250,'蹭一下',ice,360,cue(2),56);tag(1230,560,'惨了',coral,300,cue(5),72);qmark(1440,400,150,cue(7,.4))


def s02():
    for Y,d,t in((310,1,'追尾'),(600,-1,'迎面')):
        road(110,Y+40,860);u=(g.T*.25)%1;bike(230+20*sin(1.3*g.T)*.5,Y,BLUE,1,g.T*90);bike(800,Y,TEAL,d,d*g.T*60);arr(320,Y-60,320+150,Y-60,BLUE,11,cue(1));arr(800+(100 if d>0 else -100),Y-60,800+d*200,Y-60,TEAL,11,cue(2))
        txt(575,Y+5,t,48,ice if d>0 else coral,b=1)
    txt(400,175,'3 m/s',48,BLUE,b=1,a=cue(1));txt(930,175,'2 m/s',48,TEAL,b=1,a=cue(2))
    for k,t in enumerate(('五倍','十倍','二十五倍')):tag(1280,230+150*k,t,ice,360,.2+.8*cue(5+k,.4),62)
    qmark(1280,670,110,cue(8,.4))


def s03():
    def right():
        u=(g.T*.35)%1;X,Y=1190,430;dash(900,Y,1180,Y,'b8a982',5);dash(X,660,X,Y+10,'b8a982',5)
        for k in range(4):
            v=(u+k/4)%1;dot(mix(900,X,v),Y,15,'c0392b',a=min(1,6*v));dot(X,mix(660,Y,v),15,'2f6f92',a=min(1,6*v))
        for k in range(7):t=-pi*.15*k-.1;line(X+50*cos(t),Y+50*sin(t),X+(70+60*abs(sin(3*g.T+k)))*cos(t),Y+(70+60*abs(sin(3*g.T+k)))*sin(t),'c98a2b',6)
        txt(1390,590,'一对一对',54,'8a4a28',b=1,a=cue(4,.5,.2))
    signpost('§12.4 *','分子反应动态学简介','第六版下册　第 270–276 页','',right)


def s04():
    for j,(Y,i,d,n) in enumerate(((310,2,1,1),(620,4,-1,5))):
        a=.3+.7*cue(i) if j else 1;road(70,Y+40,940,a);X=760
        for k in range(10):xx=150+100*k-(g.T*40)%100;line(xx,Y+52,xx+36,Y+52,'4a6a78',5,a) if 110<xx<970 else None
        v=during(i,i+1) if cue(i,.05)>.02 else 0;L=84*n;x=(496 if n==1 else 160)+L*clamp(v)
        bike(X,Y,TEAL,d,0,1,a);bike(x,Y,BLUE,1,x,1,a)
        xs=496 if n==1 else 160
        for k in range(n):w=clamp(clamp(v)*n-k);box(xs+84*k,Y+70,80*w+.1,26,gold,4,a=a)
        txt(1260,Y-40,f'{n} 米',110,gold,b=1,a=cue(i+1))
    txt(1260,Y-250,'一秒近',46,ice,b=1,a=cue(3));txt(1260,Y+50,'一秒近',46,ice,b=1,a=cue(5))


def s05():
    u=78;X,Y=250,620;box(X,Y-u,u-5,u-5,gold,4);line(X,Y+12,X+u-5,Y+12,gold,8);txt(X+u/2,Y+50,'1',50,gold,b=1);txt(X+u/2,Y-130,'追尾',48,ice,b=1)
    x=520;v=cue(3,1.);L=mix(1,5,v);line(x,Y+12,x+L*u-5,Y+12,coral,8);txt(x+L*u/2,Y+50,'5',50,coral,b=1,a=v);w=during(4,5) if cue(4,.1)>.02 else 0
    for k in range(25):
        c=clamp(w*30-k)
        if c>.02:box(x+u*(k%5),Y-u*(k//5+1),u-5,u-5,coral,4,a=c)
    dashed_box(x-3,Y-5*u-3,5*u,5*u,ALLOY,4,v*.8,4);txt(x+2.5*u,170,'迎面',48,ice,b=1)
    txt(1260,300,'5 × 5',90,ice,b=1,a=cue(4));tag(1260,460,'25 倍',gold,420,cue(6),110)


def s06():
    for j,(Y,n,c,r) in enumerate(((270,'追尾',12.5,.5),(520,'迎面',.5,12.5))):
        u=62;x=240;txt(x-30,Y,n,52,ice,1,b=1);a=cue(3,.9);b=cue(6,.9);box(x,Y-44,13*u,88,'31556a',8);box(x,Y-44,c*u*a+.1,88,'7f95a0',8);box(x+c*u,Y-44,r*u*b+.1,88,coral,8)
        d=(g.T*50)%160
        if cue(2)>.02:arr(x+20+d,Y+80,x+90+d,Y+80,'7f95a0',8,cue(2)*(1 if j==0 else .35))
    txt(480,180,'一起走的',46,'b4c4cc',b=1,a=cue(3));txt(690,420,'互相冲的',50,coral,b=1,a=cue(6));txt(1260,270,'0.5',80,coral,b=1,a=cue(6));txt(1260,520,'12.5',100,coral,b=1,a=cue(6));txt(1260,640,'两辆一样重，随便取个单位',34,g.sub,a=cue(3));tag(640,660,'用不上','b4c4cc',360,cue(4),54);tag(1260,390,'差 25 倍',gold,360,cue(6),54)


def s07():
    X,Y=250,400;box(120,280,260,240,'5a3a2a',14);box(120,280,260,240,'c9854f',14,7);box(150,310,200,180,'2a1510',8);box(372,384,16,32,'2a1510',0)
    R=Random(6)
    for k in range(12):p=(g.T*(.4+.3*R.random())+R.random());atom(170+160*abs((p*1.3)%2-1),328+140*abs((p*1.7+R.random())%2-1),11,POT,POTD)
    for k in range(6):H=34+14*sin(9*g.T+2*k);poly([(140+44*k-16,566),(140+44*k,566-H),(140+44*k+16,566)],'ff9d4d')
    a=cue(4,.6)
    for x in(620,760):
        for s in(-1,1):box(x-8,Y-8+s*(95)-72,16,150,'9fb0b9',3,a=max(.25,a))
    if cue(3)>.02:
        for k in range(22):
            u=(g.T*.33+k*.147)%1;t=(k*7%11-5)/5*.36;x=390+720*u;y=Y+(x-390)*t
            if cue(4)>.5 and abs(t)>.05:
                lim=612
                if x>lim:continue
            atom(x,y,10,POT,POTD,min(1,8*u,6*(1-u))*cue(3)) if 140<y<700 else None
        for k in range(8):u=(g.T*.33+k/8)%1;atom(390+760*u,Y,10,POT,POTD,min(1,8*u,8*(1-u))*cue(3))
    txt(250,620,'炉子',46,ice,b=1,a=cue(2));txt(690,620,'缝',46,ice,b=1,a=cue(4));tag(1290,400,'都朝一边飞',POT,420,cue(6),54);txt(1290,640,'图 12.11',32,g.sub)


def s08():
    txt(270,180,'一瓶气',46,ice,b=1);box(130,220,280,380,'123a4d',14,a=.8);box(130,220,280,380,GLASS,14,6)
    for k,(X,Y) in enumerate(spots(9,34,160,250,220,320,42)):dx,dy=(13*sin(5*g.T+k*1.9),13*cos(4.3*g.T+k*2.7));atom(X+dx,Y+dy,13,SOL,SOLD)
    a=max(.25,cue(1));box(520,170,560,500,'081a25',14,a=a);box(520,170,560,500,'c9d3d8',14,7,a=a);X,Y=800,410;b=cue(5,.6)
    if b>.02:
        u=(g.T*.5)%1;z=ease(min(1,u*2));w=max(0,u*2-1)
        if w<=0:atom(mix(560,X-16,min(1,u*2)),Y,17,POT,POTD,b);atom(X+4,mix(640,Y+18,min(1,u*2)),17,IOD,IODD,b)
        else:atom(X+190*w,Y-120*w,17,POT,POTD,b*(1-w*.6));atom(X-60*w,Y-170*w,17,IOD,IODD,b*(1-w*.6));burst(X,Y,46,b*(1-3*w))
        dash(560,Y,1040,Y,ALLOY,3,.5*b);dash(X,190,X,650,ALLOY,3,.5*b)
    else:
        u=(g.T*.3)%1;atom(mix(545,1055,u),Y,17,POT,POTD,a*min(1,5*u,5*(1-u)))
    txt(1310,300,'50 米',100,gold,b=1,a=cue(3));txt(1310,400,'才碰一回',48,ice,b=1,a=cue(4));txt(1310,620,'课本第 271 页',32,g.sub,a=cue(3))


def s09():
    Ds=(430,640,850);om=1.5;Y=400;L=(('快了',1.9,coral,6),('正好',1.,mint,4),('慢了',.55,BLUE,6))
    for k,(t,v,q,i) in enumerate(L):
        a=max(.3,cue(i));u=(g.T*.34)%1;x=150+950*u*v
        if v!=1.:x=min(x,Ds[0]-34 if v<1 else Ds[1]-34)
        y=Y-36+36*k;atom(x,y,15,q,'173043',a*(min(1,6*u)*min(1,6*(1-u))))
    for k,X in enumerate(Ds):
        with layer(X,Y,1):
            P=lambda R:[(.34*R*cos(t),R*sin(t)) for t in [2*pi*i/40 for i in range(41)]]
            poly(P(190),'24404d',a=.82);path(P(190),'c9d3d8',6)
            for j in range(6):t=2*pi*j/6+om*g.T-.55*k;c=(.34*150*cos(t),150*sin(t));poly([(c[0]+7*cos(s),c[1]+17*sin(s)) for s in [2*pi*i/12 for i in range(12)]],'081a25')
    u=(g.T*.34)%1;atom(150+950*u,Y,15,mint,'14604f',min(1,6*u,6*(1-u)));line(330,Y,950,Y,'9fb0b9',5,.6)
    tag(1290,270,'快了，挡住',coral,400,cue(6),52);tag(1290,400,'正好，穿过去',mint,440,cue(5),52);tag(1290,530,'慢了，挡住',BLUE,400,cue(7),52);txt(640,660,'转着的圆盘',46,ice,b=1,a=cue(2))


def s10():
    v=during(1,5);t=pi*ease(clamp(v*1.1));X,Y=380,400;arr(X-240,Y,X-16,Y,BLUE,16);B=170;arr(X-B*cos(t),Y-B*sin(t),X-16*cos(t),Y-16*sin(t),TEAL,16);burst(X,Y,26+62*(13-12*cos(t))/25,.9,coral)
    path([(X-90*cos(t*i/20),Y-90*sin(t*i/20)) for i in range(21)],gold,6) if t>.05 else None;txt(X,Y+190,f'{t*180/pi:.0f}°',70,gold,b=1)
    X0,Y0=760,620;line(X0,Y0,X0+640,Y0,ALLOY,6);line(X0,Y0,X0,Y0-420,ALLOY,6);txt(X0+14,165,'撞上的劲',44,ice,-1,b=1);F=lambda s:13-12*cos(pi*s);n=int(60*t/pi);path([(X0+6+580*i/60,Y0-15*F(i/60)) for i in range(n+1)],coral,11) if n else None;dot(X0+6+580*t/pi,Y0-15*F(t/pi),15,'ffffff')
    for s,l,q in((0,'同向 1',ice),(.5,'直角 13',ice),(1,'迎面 25',gold)):
        txt(X0+6+580*s,Y0+46,l.split()[0],40,ice,b=1);txt(X0+6+580*s+(34 if s==0 else -58 if s==.5 else 0),Y0-15*F(s)-(24 if s==.5 else 42),l.split()[1],50,q,b=1,a=clamp((t/pi-s)*12+.6))


def probe(x,y,t,a=1):
    with layer(x,y,1,t,opacity=a):box(-14,-34,70,68,'c9d3d8',8);box(-26,-24,14,48,gold,3)


def s11():
    X,Y=560,400;dash(160,Y,X-20,Y,BLUE,5);dash(X,690,X,Y+20,TEAL,5)
    for k in range(4):v=(g.T*.5+k/4)%1;atom(mix(160,X,v),Y,13,POT,POTD,min(1,6*v));atom(X,mix(690,Y,v),13,IOD,IODD,min(1,6*v))
    burst(X,Y,34+6*sin(8*g.T),.9);v=during(2,5) if cue(2,.1)>.02 else 0;n=15;A=lambda k:-pi*.98+pi*1.15*k/(n-1);W=lambda t:40+150*2.718281828**(-((t+.55)/.5)**2)
    for k in range(n):
        t=A(k);c=clamp(v*n-k+.2)
        if c>.02:line(X+60*cos(t),Y+60*sin(t),X+(60+W(t)*.9*c)*cos(t),Y+(60+W(t)*.9*c)*sin(t),gold,13,.9)
    t=mix(A(0),A(n-1),v);path([(X+268*cos(s),Y+268*sin(s)) for s in [mix(A(0),A(n-1),i/40) for i in range(41)]],ALLOY,4,.7);probe(X+268*cos(t),Y+268*sin(t),t,cue(2,.5,.2))
    tag(1290,300,'绕着圈接',ice,400,cue(3),58);tag(1290,460,'这边多',gold,340,cue(4),62);txt(1290,640,'图 12.11',32,g.sub)


def fan(x,y,t0,a,spread=.62,n=9,L=250,q=mint):
    for k in range(n):
        s=(k-(n-1)/2)/((n-1)/2);t=t0+s*spread;r=L*(1-.38*s*s);arr(x,y,x+r*a*cos(t),y+r*a*sin(t),q,8,a)


def i2(x,y,d=24,a=1,t=0.):
    for s in(-1,1):atom(x+s*d*cos(t),y+s*d*sin(t),28,IOD,IODD,a)


def s12():
    X,Y=540,290;f=cue(1,.9);h=cue(2,.6);w=cue(3,1.2);txt(200,200,'钾',50,POT,b=1);txt(900,200,'碘',50,IOD,b=1)
    if h<.02:atom(mix(190,X-60,ease(f)),Y,32,POT,POTD);i2(mix(900,X+30,ease(f)),Y)
    else:
        fan(X+30,Y,0,w,.55);x=X+mix(-60,330,w);atom(x-22,Y,32,POT,POTD);atom(x+26,Y,28,IOD,IODD);atom(X+54-170*w,Y+46*w,28,IOD,IODD,1-.5*w)
    txt(1290,290,'往前飞',66,mint,b=1,a=cue(3));a=cue(4);u=(g.T*.4)%1
    if a>.02:
        road(150,690,880,a);xx=mix(200,960,ease(during(4,5)));got=xx>560
        with layer(xx,600,1,opacity=a):
            path([(-14,0),(-34+16*sin(9*g.T),44),(-44+26*sin(9*g.T),84)],'31556a',13);path([(-14,0),(6-16*sin(9*g.T),44),(-4-26*sin(9*g.T),84)],'31556a',13);path([(-14,0),(6,-64)],'f2f6f8',24);path([(4,-54),(48,-44)],'f2f6f8',10);dot(14,-94,22,'f0c6a4')
            if got:dot(58,-50,16,'e0433a')
        with layer(620,600,1,opacity=a):
            path([(0,0),(-10,84)],'5a4a78',13);path([(0,0),(14,84)],'5a4a78',13);line(0,0,0,-62,'c9b8f0',24);path([(0,-50),(-44,-44)],'c9b8f0',10);dot(0,-94,22,'f0c6a4')
            if not got:dot(-54,-50,16,'e0433a')
    tag(1290,600,'抢了就跑',gold,400,cue(5),62);txt(1290,400,'图 12.12',32,g.sub)


def s13():
    f=cue(3,1.);p=cue(5,.3);r=cue(7,1.2);Y=360;xk=mix(250,560,ease(r));x2=mix(880,660,ease(r));atom(xk,Y,58,POT,POTD)
    if p<.5:i2(880,Y,34)
    else:atom(x2,Y,44,IOD,IODD);atom(mix(954,1040,r),Y-60*r,36,IOD,IODD,1-.4*r)
    a=cue(3,.15);ex=mix(310,836,ease(f)) if p<.5 else x2-44
    if a>.02:
        path([(mix(xk+58,ex,i/20),Y+26*(1-r)*sin(pi*i/20)*(1-.6*f)) for i in range(21)],'f0d9a0',5,a)
        if p<.5:dot(ex,Y,15,'ffe98a');poly([(ex+34,Y),(ex+8,Y-15),(ex+8,Y+15)],'ffe98a')
    txt(xk,Y,'+' if p>.5 else '钾',70 if p>.5 else 50,'ffffff',b=1);
    if p>.5:txt(x2,Y,'−',70,'ffffff',b=1)
    dash(310,520,820,520,ALLOY,4,cue(1)*(1-r)) if r<.95 else None;txt(565,565,'隔着一截',46,ice,b=1,a=cue(1)*(1-r));txt(565,230,'电子',48,'ffe98a',b=1,a=cue(3)*(1-cue(6)))
    tag(1310,330,'像扔鱼叉',gold,400,cue(4),60);tag(1310,490,'拽回来',mint,340,cue(7),60);txt(1310,640,'课本第 276 页',32,g.sub)


def s14():
    X,Y=640,290;f=cue(1,.9);w=cue(3,1.2);txt(220,200,'钾',50,POT,b=1);txt(960,200,'碘甲烷',50,IOD,b=1);x=mix(200,X-62,ease(f))
    xi=mix(960,X,ease(f))
    def ch3(x,y):
        for v in(-34,0,34):dot(x+34,y+v,11,'f3f6f8')
        dot(x,y,25,'59656d');dot(x,y,25,'20282d',4)
    if w<.02:atom(x,Y,32,POT,POTD);ch3(xi+46,Y);atom(xi,Y,30,IOD,IODD)
    else:fan(X-20,Y,pi,w,.62);z=X-mix(30,330,w);atom(z-24,Y,32,POT,POTD);atom(z+26,Y,30,IOD,IODD);ch3(X+46+130*w,Y)
    a=cue(4);txt(1290,290,'往回飞',66,coral,b=1,a=cue(3));txt(1290,400,'图 12.13',32,g.sub)
    if a>.02:
        box(820,500,46,200,'8a5a44',2,a=a)
        for k in range(5):line(820,540+40*k,866,540+40*k,'5a3626',4,a)
        v=(g.T*.55)%1;hit=abs(v-.5)<.05;bx=mix(240,785,v*2) if v<.5 else mix(785,240,v*2-1);poly([(bx+(26 if hit else 34)*cos(t),610+34*sin(t)) for t in [2*pi*i/24 for i in range(24)]],'e0654a',a=a);road(150,700,660,a)
    tag(1290,600,'碰实了才弹',gold,420,cue(5),58)


def s15():
    X,Y=480,410;f=cue(2,.6);v=during(3,4) if cue(3,.1)>.02 else 0;w=cue(5,1.);t=2*pi*3.2*v;o=min(1,f)
    if w<.05:
        d=mix(300,34,ease(f));atom(X-d*cos(t),Y-d*sin(t),38,'e8c84a','6b5410');atom(X+d*cos(t),Y+d*sin(t),38,IOD,IODD)
        if v>.02:path([(X+92*cos(t-2.2*i/20),Y+92*sin(t-2.2*i/20)) for i in range(21)],gold,8,.8);arr(X+92*cos(t-.1),Y+92*sin(t-.1),X+92*cos(t+.12),Y+92*sin(t+.12),gold,8)
    else:
        for k in range(16):s=2*pi*k/16+.1;L=(210+50*(k%2))*w;arr(X+44*cos(s),Y+44*sin(s)*.9,X+L*cos(s),Y+L*sin(s)*.9,mint,8,w)
        dot(X,Y,20,gold)
    txt(1290,270,f'{min(3,int(3.2*v))} 圈',90,gold,b=1,a=cue(3));tag(1290,420,'转晕了',coral,360,cue(4),62);tag(1290,560,'前后一样多',mint,420,cue(6),56);txt(1290,680,'图 12.14',32,g.sub)


def s16():
    X,Y=300,400;t=2*pi*((g.T*.35)%1);dot(X,Y,140,'12303d');dot(X,Y,140,'c9d3d8',9)
    for k in range(12):s=pi*k/6;line(X+114*cos(s),Y+114*sin(s),X+128*cos(s),Y+128*sin(s),'c9d3d8',6)
    for s,q,e in((-1,'e8c84a','6b5410'),(1,IOD,IODD)):atom(X+s*36*cos(t),Y+s*36*sin(t),32,q,e)
    txt(X,600,'转一圈',46,ice,b=1);txt(X,672,'10⁻¹² 秒',60,gold,b=1,a=cue(2))
    a=.25+.75*cue(3);fan(620,270,0,min(1,cue(3)+.001) if cue(3)>.02 else .25,.4,7,260,mint);txt(1180,270,'散得快，记得方向',48,mint,b=1,a=a)
    b=cue(5);r=max(.25,b)
    for k in range(12):s=2*pi*k/12;arr(740+20*cos(s),540+20*sin(s),740+130*r*cos(s),540+110*r*sin(s),coral,8,max(.3,b))
    txt(1180,540,'散得慢，全忘了',48,coral,b=1,a=max(.25,cue(6)))


def s17():
    P=((3,'飞',mint,.45),(4,'转',gold,.2),(5,'抖',coral,.35));x=170;W=860
    for i,t,q,f in P:
        a=cue(i,.8);box(x,175,W*f*a+.1,80,q,6);txt(x+W*f/2,216,t,52,'12303d',b=1,a=a);x+=W*f
    box(170,175,W,80,ice,6,5)
    a=max(.25,cue(3));u=(g.T*.5)%1;xx=170+210*u;atom(xx,420,30,mint,'14604f',a*min(1,5*u,5*(1-u)));atom(xx+44,420,20,'f3f6f8','7d8a92',a*min(1,5*u,5*(1-u)))
    for k in range(3):line(xx-60-20*k,400+20*k,xx-36,400+20*k,mint,6,.6*a)
    a=max(.25,cue(4));t=5*g.T;atom(590-22*cos(t),420-22*sin(t),30,gold,'6b4a0c',a);atom(590+32*cos(t),420+32*sin(t),20,'f3f6f8','7d8a92',a)
    a=max(.25,cue(5));d=16*sin(14*g.T);line(880-20,420,940+d,420,'c9d3d8',9,a);atom(870,420,30,coral,'7a2b20',a);atom(946+d,420,20,'f3f6f8','7d8a92',a)
    a=cue(6)
    if a>.02:
        for k in range(3):
            u=(g.T*.5+k/3)%1;path([(960+180*u+2*i,480+90*u+12*sin(pi*i/35)*sin(i*.55)) for i in range(36)],'ff6a5a',6,a*min(1,5*u,4*(1-u)))
        box(1190,540,150,110,'24404d',12,a=a);box(1190,540,150,110,'c9d3d8',12,6,a=a);path([(1210+5*i,620-55*2.718281828**(-((i-11)/3.)**2)) for i in range(23)],'ff6a5a',6,a)
    for X,t in((280,'飞得快'),(590,'转'),(905,'抖')):txt(X,510,t,44,ice,b=1,a=.9)
    tag(1310,290,'劲分三份',gold,380,cue(2),54);tag(640,640,'看红外光，知道抖多凶','ff8f84',640,cue(7),50)


def s18():
    box(130,210,330,390,'123a4d',14,a=.8);box(130,210,330,390,GLASS,14,6)
    for k,(X,Y) in enumerate(spots(13,26,165,245,260,320,46)):atom(X+15*sin((3+k%4)*g.T+k),Y+15*cos((2.6+k%3)*g.T+2*k),14,(mint,gold,coral,BLUE)[k%4],'173043')
    dash(110,405,480,405,'ffffff',6,cue(2));txt(295,660,'只有平均',48,ice,b=1,a=cue(2))
    a=.25+.75*cue(3);x1,x2=620,950
    for x,t in((x1,'撞之前'),(x2,'撞之后')):
        for k in range(5):line(x,620-85*k,x+170,620-85*k,GLASS,8,a)
        txt(x+85,690,t,44,ice,b=1,a=a)
    L=((0,2,mint),(1,4,gold),(3,1,coral));w=during(4,6)*3.2 if cue(4,.1)>.02 else 0
    for j,(p,q_,c) in enumerate(L):
        z=clamp(w-j)
        if z>0:y1,y2=620-85*p,620-85*q_;line(x1+170,y1,mix(x1+170,x2,z),mix(y1,y2,z),c,7);atom(x1+85,y1-20,18,c,'173043');atom(x2+85,y2-20,18,c,'173043',clamp(3*z-2))
    tag(1330,300,'从哪一级',ice,340,cue(4),50);tag(1330,420,'到哪一级',gold,340,cue(5),50)


def s19():
    road(110,330,900);road(110,640,900);t=(g.T*.16)%1;x1=mix(200,520,t);bike(x1,290,BLUE,1,x1);bike(680,290,TEAL,1,g.T*30);v=ease(clamp(cue(3,1.1)));X1=mix(190,440,v);X2=mix(940,680,v);bike(X1,600,BLUE,1,X1);bike(X2,600,TEAL,-1,-X2);burst(560,560,100,clamp(v*12-11)*(.8+.2*sin(7*g.T)),coral)
    txt(1180,260,'1',130,ice,b=1,a=cue(2));txt(1180,560,'25',170,coral,b=1,a=cue(5));txt(1400,260,'近得慢',46,ice,b=1,a=cue(2));txt(1400,560,'近得快',46,coral,b=1,a=cue(4));tag(1290,410,'还看往哪儿飞',mint,460,cue(7),48)


def s20():
    a=1;o=cue(2);box(130,190,470,420,'081a25',16,a=.9);box(130,190,470,420,'c9d3d8',16,6);txt(365,665,'空屋子',52,ice,b=1)
    box(700,190,470,420,'123a4d',16,a=.75*max(.2,o));box(700,190,470,420,GLASS,16,6,a=max(.2,o));txt(935,665,'油里',52,ice,b=1,a=max(.2,o))
    for k,(X,Y) in enumerate(spots(5,40,730,220,410,360,66)):
        if hypot(X-935,Y-400)>118:dx,dy=wob(k,5);atom(X+dx,Y+dy,30,SOL,SOLD,.6*o)
    c=cue(3,.5);u=cue(4,1.1);d=20+14*c+190*u
    for s in(-1,1):atom(365+s*d*.9,400-s*d*.72,28,a=1-.6*clamp(3*u-2))
    e=cue(6);w=(20 if c<.3 else 20+40*abs(sin(3*g.T)))*(1-e)+20*e;t=.6*sin(.9*g.T)
    for s in(-1,1):atom(935+s*w*cos(t),400+s*w*sin(t),28,a=max(.2,o))
    k=cue(3,.7)
    if 0<k<1:
        for x in(365,935):path([(mix(x-230,x-30,k)-40+2*i,mix(230,385,k)+12*sin(pi*i/40)*sin(i*.9)) for i in range(41)],'9dffb0',7)
    qmark(1370,400,210,cue(6,.4))


def poster():
    g.T=1.
    road(200,470,1200);bike(480,420,BLUE,1,0,1.7);bike(1120,420,TEAL,-1,0,1.7);burst(800,330,120,1,coral)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
