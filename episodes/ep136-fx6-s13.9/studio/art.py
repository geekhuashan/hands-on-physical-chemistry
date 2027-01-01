"""第 136 集（§13.9 气-固相表面催化反应）原创动画。请从本集目录运行，每镜只用镜内时间。"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from lesson import *
import model as m

PAPER_SHOTS = {3}
from math import log10
from random import Random

POW, POWD, SMOKE, SMOKED, HY, AMM, BLU = 'e8b04a', '8a5a14', 'c3a9e8', '6a4f96', 'f2f6f8', '6f9bff', '58b7ec'
coral = 'ff7f63'
SPOTS = {}


def arr(x,y,X,Y,q,w=6,a=1):
    """Arrow whose head grows with its weight."""
    L=hypot(X-x,Y-y)
    if a<.02 or L<2:return
    H=min(L,10+2.2*w);u,v=(X-x)/L,(Y-y)/L;B=H*.62
    with layer(opacity=a):
        line(x,y,X-u*H*.8,Y-v*H*.8,q,w)
        poly([(X,Y),(X-u*H-v*B,Y-v*H+u*B),(X-u*H+v*B,Y-v*H-u*B)],q)


def grain(x,y,r,a=1,q=POW,e=POWD):
    dot(x,y,r,q,a=a);dot(x,y,r,e,3,a=a)
    if r>11:dot(x-r*.3,y-r*.34,r*.16,'ffffff',a=.75*a)


def mix(a,b,k):return a+(b-a)*k


def wob(k,amp=5):return amp*sin(2.3*g.T+k*1.9),amp*cos(1.9*g.T+k*2.7)


def spots(seed,n,x,y,w,h,gap):
    """Random points that keep a minimum distance (repeatable)."""
    key=(seed,n,x,y,w,h,gap)
    if key not in SPOTS:
        R=Random(seed);p=[]
        for _ in range(9000):
            if len(p)==n:break
            X,Y=x+w*R.random(),y+h*R.random()
            if all(hypot(X-a,Y-b)>gap for a,b in p):p.append((X,Y))
        SPOTS[key]=p
    return SPOTS[key]


def cup(x,y,w,h,a=1):
    water(x+4,y+60,w-8,h-64,'2c6f8c',None,.8*a);path([(x,y),(x,y+h),(x+w,y+h),(x+w,y)],GLASS,8,a)


def puff(x,y,r=15,a=1,done=0.):
    """One smoke molecule; `done` turns it into product."""
    if a<.02:return
    dot(x,y,r,SMOKE,a=a*(1-done));dot(x+r*.9,y-r*.5,r*.62,SMOKED,a=a*(1-done))
    if done>0:dot(x,y,r*.8,mint,a=a*done);dot(x-r*.25,y-r*.25,r*.2,'ffffff',a=.7*a*done)


def seats(x,y,nx,ny,c,n,q=SMOKE,a=1,order=7):
    """Board of adsorption sites, `n` of them taken in a scattered order."""
    with layer(opacity=a):
        box(x-14,y-14,nx*c+28,ny*c+28,'23414f',16);box(x-14,y-14,nx*c+28,ny*c+28,ALLOY,16,5)
        N=nx*ny;perm=list(range(N));Random(order).shuffle(perm)
        for k,p in enumerate(perm):
            X,Y=x+c*(p%nx+.5),y+c*(p//nx+.5)
            dot(X,Y,c*.38,'0c2430');dot(X,Y,c*.38,'5d7f8d',3)
            v=clamp(n-k)
            if v>0:
                col_=q(k) if callable(q) else q
                dot(X,Y-26*(1-ease(v)),c*.3,col_,a=ease(v))


def deck(x,y,w,n,a=1):
    """A catalyst slab seen from the side with `n` hollows."""
    with layer(opacity=a):
        box(x,y,w,70,'5d7784',8);line(x,y,x+w,y,ALLOY,6)
        for k in range(n):dot(x+w*(k+.5)/n,y+4,25,'0c2430')


def s01():
    R=Random(5);d=cue(4,.7)
    for k in range(64):
        if k>=32 and d<.02:continue
        a=1 if k<32 else d
        u=(g.T*.16+R.random())%1;y=230+370*R.random();x=90+1120*u
        puff(x,y+9*sin(3*g.T+k),14,a*min(1,8*u,8*(1-u)),1. if x>690 else 0.)
    for k in range(9):
        box(640,196+50*k,100,24,'8ea4ae',6);box(662,196+50*k,56,24,'5d7784',4)
    box(640,186,100,454,ALLOY,10,5)
    tag(360,690,'烟 × 2' if d>.02 else '炒菜的烟',gold if d>.02 else ice,420,1,54);tag(690,690,'催化板',ice,300,cue(2),50)
    tag(1000,690,'干净了',mint,300,cue(3)*(1-cue(4,.3)),54);tag(1000,690,'也干两倍？',gold,420,cue(5),54)
    qmark(1400,410,190,cue(5,.4))


def board(a1,a2,b1,b2,show=0.,show2=0.):
    for x,t,n,on,dbl,sh,lo,hi,mul in((110,'烟很少',4,a1,a2,show,.091,.167,'× 1.83'),(840,'烟很多',22,b1,b2,show2,.909,.952,'× 1.05')):
        with layer(opacity=.2+.8*on):
            txt(x+325,175,t,54,ice,b=1)
            for j in(0,1):
                X=x+j*360
                with layer(opacity=1 if not j else dbl):
                    box(X,220,290,190,'0c3042',20);box(X,220,290,190,GLASS if not j else gold,20,5)
                    for k,(u,v) in enumerate(spots(3+n,n*(j+1),X+24,244,242,142,36 if n<9 else 21)):
                        dx,dy=wob(k,3);puff(u+dx,v+dy,13 if n<9 else 8)
            arr(x+300,315,x+352,315,gold,7,dbl)
            for j,(v,q) in enumerate(((lo,ice),(hi,gold))):
                w=600*v;yy=470+66*j;box(x,yy,650,48,'1c4355',8)
                if sh>.01:box(x,yy,max(4,650*v*sh),48,q,8)
            if sh<.99:
                with layer(opacity=1-sh):box(x,460,650,134,'35566a',12);qmark(x+325,527,88)
            if sh>.5:txt(x+325,650,mul,66,mint if lo<.5 else coral,b=1,a=2*sh-1)
    txt(800,690,'干的活',40,g.sub)


def s02():
    board(cue(1),cue(2,.6),cue(3),cue(4,.6))


def s03():
    def right():
        box(820,520,620,60,'8fa3ad',8);box(820,520,620,60,'5b6f79',8,4)
        for k in range(6):dot(880+100*k,522,26,'fffdf6')
        for k in range(4):
            u=(g.T*.24+k/4)%1;X0=880+100*[1,4,2,5][k]-0
            if u<.35:p=ease(u/.35);X,Y,d=X0-110*(1-p),mix(240,512,p),0
            elif u<.65:X,Y,d=X0,512,ease((u-.35)/.3)
            else:p=ease((u-.65)/.35);X,Y,d=X0+110*p,mix(512,240,p),1
            a=min(1,8*u,8*(1-u));dot(X,Y,17,'8d6cc4',a=a*(1-d));dot(X+16,Y-9,11,'4b3377',a=a*(1-d));dot(X,Y,15,'1f9f88',a=a*d)
        tag(1130,640,'板子一点没少',g.ink,560,cue(4),50)
    signpost('§13.9','气固表面催化','第六版下册　第 398–419 页','',right)


def s04():
    P=[(130,250),(400,300),(560,520),(800,520),(1040,520),(1200,300),(1470,250)]
    deck(470,530,660,6)
    st=[('飘过来',270,390),('落下',545,655),('反应',800,655),('松手',1055,655),('飘走',1340,390)]
    for j,(t,x,y) in enumerate(st):
        hot=j==2 and cue(7)>.02
        tag(x,y,t,coral if hot else ice,300,cue(j+2),60 if hot else 50)
    for j in(0,1,4,5):dash(*P[j],*P[j+1],'5f9fb2',4)
    v=sum(cue(i,.9) for i in range(2,7));v=min(5.99,v*1.2)
    slow=cue(7)
    if slow<.99:
        k=int(v);f=ease(v-k);x,y=mix(P[k][0],P[k+1][0],f),mix(P[k][1],P[k+1][1],f);puff(x,y,26,1-slow,clamp(v-2.4))
    if slow>.01:
        u=(g.T*.35)%1
        puff(800,520,26,slow,u)
        for j in range(5):
            dx,dy=wob(j,5);X,Y=[(580,505),(690,505),(500,420),(400,330),(300,270)][j];puff(X+dx,Y+dy,26,slow)
        p=(g.T*.35)%1;puff(mix(910,1470,p),505-240*ease(p),24,slow*min(1,8*(1-p)),1)
        line(690,455,910,455,coral,7,slow);tag(800,410,'最慢的一步',coral,420,slow,50)


def s05():
    X,Y,c=140,190,19;on=cue(6,.5)
    box(X-12,Y-12,40*c+24,25*c+24,'23414f',10)
    for k in range(1000):
        i,j=k%40,k//40;box(X+i*c+1.5,Y+j*c+1.5,c-3,c-3,'4b6673',3)
    i,j=27,11;x,y=X+(i+.5)*c,Y+(j+.5)*c
    if cue(2)>.01:
        a=cue(2);glow(x,y,60+12*sin(4*g.T),gold,.5*a);box(x-8,y-8,16,16,gold,3,a=a);dot(x,y,44,gold,5,a)
    R=Random(4)
    for k in range(6):
        u=(g.T*.33+k/6)%1;x1=X+760*R.random();y1=Y+440*R.random()
        puff(x1+80*sin(3*u+k),y1+50*cos(4*u+k),11,min(1,6*u,6*(1-u)))
    tag(1250,280,'活性中心',gold,560,cue(3),68);tag(1250,390,'合成氨的铁',ice,560,cue(4),50)
    tag(1250,530,'约 1 / 1000',mint,560,on,76)


def s06():
    box(130,210,620,400,'b4693a',20);box(130,210,620,400,'7d4320',20,6)
    act=[(3,1),(7,3),(5,4),(1,3),(8,0)];dr=cue(3,1.1)
    for i in range(10):
        for j in range(6):dot(174+59*i,250+63*j,20,'8f4f29')
    for k,(i,j) in enumerate(act):
        x,y=174+59*i,250+63*j;live=1-ease(clamp(dr*1.6-.15*k))
        glow(x,y,46,gold,.5*live*(.7+.3*sin(4*g.T+k)));dot(x,y,22,gold,a=live)
        p=ease(clamp(dr*1.5-.12*k))
        if p>.01:dot(x,mix(y-180,y,p),27,'c9d3d8',a=min(1,4*p));dot(x-8,mix(y-180,y,p)-9,7,'ffffff',a=p)
    tag(440,665,'铜　＋　一点点汞',ice,620,cue(3),52)
    for y,t,v,q,i,s in((270,'吸住的乙烯',.8,mint,4,'80%'),(480,'加氢的快慢',.005,coral,6,'0.5%')):
        txt(880,y,t,48,ice,-1,1,a=cue(i if i==4 else 5));box(880,y+44,460,50,'1c4355',8,a=cue(i if i==4 else 5))
        w=1-(1-v)*cue(i,1.) if i==6 else 1-(1-v)*cue(4,1.)
        with layer(opacity=cue(4 if i==4 else 5)):box(880,y+44,max(5,460*w),50,q,8)
        txt(1440,y+68,s,58,q,b=1,a=cue(i))


def hall(n0,n1,w0,w1,v,lab):
    """Waiting smoke on the left, seats in the middle, work on the right."""
    n=mix(n0,n1,v)
    seats(540,230,8,6,62,n)
    for k in range(max(w0,w1)):
        x,y=spots(9,max(w0,w1),100,215,350,390,46)[k] if max(w0,w1)>9 else spots(9,max(w0,w1),110,250,330,320,90)[k]
        dx,dy=wob(k,7);a=1 if k<w0 else clamp(v*3-1.6*(k-w0)/max(1,w1-w0));puff(x+dx,y+dy,16,a)
    tag(788,690,lab,ice,560,cue(2),52)
    txt(1330,200,'干的活',46,ice,b=1)
    for j,(h,q) in enumerate(((n0/48,ice),(n/48,gold))):
        x=1210+140*j;box(x,240,100,370,'1c4355',8);H=370*h
        if j==0 or v>.01:box(x,610-H,100,H,q,8)
    txt(1260,650,'原来',40,ice);txt(1400,650,'加倍',40,gold,a=min(1,3*v))


def s07():
    hall(4,8,4,8,cue(4,1.6),'空着一大片');tag(275,690,'烟少',mint,300,cue(2),54)


def s08():
    hall(43,45,20,40,cue(3,1.4),'快坐满了');tag(275,690,'外头等着',coral,400,cue(4),54)


def s09():
    X,Y,W,H=150,610,760,380;f=lambda p:m.occupied(.1,p)
    arr(X,Y,X+W+60,Y,ALLOY,5);arr(X,Y,X,Y-H-70,ALLOY,5)
    txt(X+W+50,Y+46,'分压 / Pa',38,g.sub,1);txt(X+16,Y-H-76,'坐了几成',38,g.sub,-1)
    for p in(100,200):txt(X+W*p/200,Y+46,str(p),38,ice) if p<200 else None
    dash(X,Y-H,X+W+30,Y-H,gold,4) if cue(6)>.02 else None
    v=mix(.06*cue(2,.8),1,during(3,5)) if cue(3)>0 else .06*cue(2,.8)
    n=max(2,int(240*v));path([(X+W*(i/240)**2,Y-H*f(200*(i/240)**2)) for i in range(max(2,int(240*min(1,v**.5)))+1)],mint,8)
    a=cue(4,.6)
    if a>.01:
        for p in(100,200):dot(X+W*p/200,Y-H*f(p),13,gold,a=a*(v>=p/200-.01))
        txt(X+W*.75,Y-H+62,'0.91 → 0.95',46,gold,b=1,a=cue(5))
    b=cue(2,.6)
    with layer(opacity=b):
        x,y,w,h=1060,600,400,330;box(x-30,y-h-50,w+90,h+110,'0c3042',18);box(x-30,y-h-50,w+90,h+110,mint,18,4)
        line(x,y,x+w,y,ALLOY,4);line(x,y,x,y-h,ALLOY,4);k=cue(3,1.)
        path([(x+w*i/40,y-h*f(4*i/40)/.32) for i in range(max(1,int(40*k))+1)],mint,8)
        for p in(1,2):dot(x+w*p/4,y-h*f(p)/.32,13,gold,a=k);txt(x+w*p/4,y+32,str(p),36,ice)
        txt(x+w*.74,y-44,'0.09 → 0.17',42,gold,b=1,a=k)
    dot(X+6,Y-30,42,mint,4,b);line(X+48,Y-36,1030,520,mint,3,.5*b)
    txt(800,704,'式 13.71　·　a = 0.1 Pa⁻¹，示例',34,g.sub);tag(600,150,'全坐满',gold,300,cue(7),46)


def s10():
    X=lambda p:190+1180*(log10(p/.13))/log10(660/.13);Y,H=560,330
    c=[(.13,1.3,mint,'来多少，干多少'),(1.3,130,gold,'越来越跟不上'),(130,660,coral,'不再变快')]
    v=during(3,5)
    for j,(p,q,cl,t) in enumerate(c):
        s=clamp((v*1.0-(X(p)-190)/1180)/((X(q)-X(p))/1180))
        box(X(p)+4,Y+10,X(q)-X(p)-8,30,'1c4355',6)
        if s>.01:box(X(p)+4,Y+10,(X(q)-X(p)-8)*s,30,cl,6)
        pts=[(X(p*(q/p)**(i/40)),Y-H*m.occupied(.1,p*(q/p)**(i/40))) for i in range(41)]
        if s>.02:path(pts[:max(2,int(41*s))],cl,9)
        tag([375,800,1290][j],[440,250,665][j] if j<2 else 190,t,cl,420,clamp(3*s-1.2),46)
    for p in(.13,1.3,130,660):line(X(p),Y+4,X(p),Y+50,ALLOY,4);txt(X(p),Y+80,f'{p:g}',40,ice)
    arr(190,Y,190,170,ALLOY,5);txt(210,160,'快慢',40,g.sub,-1)
    txt(800,704,'PH₃ 在钨上　·　压力 / Pa',36,g.sub)


def s11():
    n=mix(4,34,during(3,5))
    seats(160,230,8,5,70,40,lambda k:HY if k<n else AMM,order=12)
    R=Random(3)
    for k in range(8):
        u=(g.T*.3+k/8)%1;dot(160+560*R.random()+20*sin(5*u),210-60*u+0,10,HY,a=(1-u)*cue(3))
    dot(250,655,20,AMM);txt(290,655,'氨',46,ice,-1,1);dot(500,655,20,HY,a=cue(3));txt(540,655,'氢，赖着不走',46,ice,-1,1,a=cue(3))
    v=1-.82*during(4,6)
    with layer(1180,420):
        dot(0,0,190,'12303e');dot(0,0,190,ALLOY,9)
        for k in range(11):
            t=(135+27*k)*pi/180;line(150*cos(t),150*sin(t),174*cos(t),174*sin(t),ice,6)
        t=(135+270*v+2*sin(9*g.T))*pi/180;line(0,0,135*cos(t),135*sin(t),coral,11);dot(0,0,18,'ffffff')
        txt(0,110,'快慢',46,ice,b=1)
    tag(1180,670,'空座越少，越慢',coral,620,cue(5),52)
    txt(1180,190,'式 13.77',34,g.sub)


def s12():
    u=during(3,5);b=.12*(14/.12)**u;A,B=1/(2+b),b/(2+b);N=30
    nA,nB=round(N*A*2*.5),round(N*B)
    nA=round(N/(2+b));seats(150,220,6,5,80,nA+nB,lambda k:POW if k%30<nA else BLU,order=5)
    dot(210,672,20,POW);dot(262,672,20,BLU);txt(300,672,'挨着坐，才反应',46,ice,-1,1,a=cue(1))
    X,Y,W,H=830,590,600,360;f=lambda z:4*2*z/(2+z)**2/.999*.5*1.0
    arr(X,Y,X+W+50,Y,ALLOY,5);arr(X,Y,X,Y-H-50,ALLOY,5);txt(X+W+40,Y+44,'蓝的来多少',40,BLU,1,1);txt(X+18,Y-H-56,'快慢',40,g.sub,-1)
    zs=[14*(i/120)**2 for i in range(121)]
    k=max(2,sum(z<=b for z in zs));path([(X+W*z/14,Y-H*.95*8*z/(2+z)**2) for z in zs[:k]],mint,9)
    dot(X+W*b/14,Y-H*.95*8*b/(2+b)**2,16,'ffffff')
    tag(1200,250,'占满了，反倒慢',coral,520,cue(6),52);txt(1130,690,'图 13.47',34,g.sub)


def s13():
    deck(120,560,600,5)
    for k in range(5):
        x=180+120*k;dot(x,552,26,POW);dot(x,552,26,POWD,3)
    for k in range(5):
        p=(g.T*.5+[0,.4,.75,.2,.55][k])%1;x=180+120*k;a=cue(3)
        if p<.5:q=p/.5;dot(x-50*(1-q),mix(210,508,q),20,BLU,a=a*min(1,6*q))
        else:q=(p-.5)/.5;dot(x+40*q,mix(500,220,q),22,mint,a=a*(1-q))
    tag(420,690,'一个坐着，一个撞上来',ice,640,cue(2),48)
    X,Y,W,H=830,590,600,360;v=during(4,6)
    arr(X,Y,X+W+50,Y,ALLOY,5);arr(X,Y,X,Y-H-50,ALLOY,5);txt(X+W+40,Y+44,'气里来多少',40,g.sub,1);txt(X+18,Y-H-56,'快慢',40,g.sub,-1)
    zs=[14*(i/120)**2 for i in range(121)];k=max(2,int(121*v))
    path([(X+W*z/14,Y-H*1.0*z/(1.1+z)) for z in zs[:k]],gold,9)
    c=cue(7)
    if c>.01:path([(X+W*z/14,Y-H*.62*8*z/(2+z)**2) for z in zs],mint,6,.75*c);txt(X+W*.62,Y-H*.24+48,'上一种',42,mint,b=1,a=c)
    dash(X,Y-H*.99,X+W,Y-H*.99,GLASS,3);txt(X+W*.7,Y-H*.99-32,'走平',46,gold,b=1,a=cue(5));txt(1130,690,'图 13.48',34,g.sub)


def s14():
    X,W,Y,H=180,860,600,350
    f=lambda u:.1+.9*exp(-((u-.52)/(.2 if u<.52 else .26))**2)
    path([(X+W*i/100,Y-H*f(i/100)) for i in range(101)],GLASS,8)
    arr(X,Y+10,X+W+40,Y+10,ALLOY,5);txt(X+20,Y+56,'抓得松',44,ice,-1,1);txt(X+W,Y+56,'抓得紧',44,ice,1,1)
    u=mix(mix(.06,.95,cue(3,1.)),.52,cue(6,1.2));x,y=X+W*u,Y-H*f(u)
    dot(x,y-26,26,gold);dot(x,y-26,26,POWD,4)
    tag(X+W*.52,Y-H-100,'铁',gold,160,cue(6,.5,-.9),60)
    with layer(1310,400):
        deck(-150,110,300,1)
        lo=1-cue(3,.3);ti=cue(3,.3)*(1-cue(6,.3));ok=cue(6,.3);t=g.T
        if lo>.05:q=abs(sin(1.6*t));dot(70*sin(.8*t),90-210*q,30,BLU,a=lo)
        if ti>.05:dot(0,104,30,BLU,a=ti);[line(j*18,100,j*30,128,coral,8,ti) for j in(-1,1)];box(-40,122,80,16,coral,6,a=ti)
        if ok>.05:
            q=(t*.6)%1;dot(0,92-(0 if q<.5 else 280*(q-.5)),30,BLU if q<.35 else mint,a=ok*(1 if q<.5 else 2*(1-q)))
    tag(1310,660,'留不住' if lo>.5 else ('赖着不动' if cue(6)<.02 else '最快'),ice if lo>.5 else (coral if cue(6)<.02 else mint),420,1,58)
    txt(600,690,'图 13.45　·　合成氨，示意',34,g.sub)


KN=[(.105,1.05),(.16,-.95),(.235,.3),(.32,-.24),(.62,0.)]


def well(r):
    for (a,p),(b,q) in zip(KN,KN[1:]):
        if r<=b:
            s=clamp((r-a)/(b-a))
            if a==.105:return p+(q-p)*sin(s*pi/2)
            if b==.62:return q+(p-q)*exp(-7*s)*(1+7*s)
            return p+(q-p)*(1-cos(pi*s))/2
    return 0.


def pes(a=1,lab=1,top=170,sc=150,y0=400):
    X=lambda r:150+1480*(r-.07)
    for k in range(3):dot(95,240+170*k,84,'8fa3ad',a=a);dot(95,240+170*k,84,'56707c',5,a);txt(95,240+170*k,'Ni',48,'17384b',b=1,a=a)
    dash(200,y0,1020,y0,GLASS,3)
    path([(X(.105+.5*i/160),y0-sc*well(.105+.5*i/160)) for i in range(161)],mint,8,a)
    return X


def pair(x,y,s,a=1):
    for j in(-1,1):dot(x+j*(19+20*s),y,24,HY,a=a);dot(x+j*(19+20*s),y,24,'8ba0ab',4,a)
    if s<.5:line(x-8,y,x+8,y,'8ba0ab',7,a)


def s15():
    X=pes()
    a,b,c=cue(2,1.1),cue(5,1.),cue(7,.9)
    r=mix(mix(mix(.6,.32,a),.235,b),.16,c);y=400-150*well(r)
    pair(X(r),y-30,cue(6,.5))
    tag(X(.335)+20,520,'浅坑，沾着',ice,420,cue(3),48);tag(X(.235)+130,325,'小坎',gold,300,cue(5),52);tag(X(.16)+40,620,'深坑，抓牢',mint,420,cue(7),52)
    tag(1290,300,'H₂　0.32 nm',ice,480,cue(3),52);tag(1290,420,'H　0.16 nm',mint,480,cue(7),52)
    txt(1290,690,'图 13.49　·　高低是示意',34,g.sub)


def s16():
    X=pes(y0=540,sc=90)
    v=cue(2,1.4);top=210
    path([(X(.19+.41*i/80),540-330*(1-exp(-9*(i/80)))) for i in range(int(80*v)+1)] if v>.03 else [(0,0),(0,0)],coral,9)
    arr(960,540,960,top+8,coral,10,cue(3));txt(1000,360,'436 kJ·mol⁻¹',54,coral,-1,1,a=cue(3))
    w=cue(5)
    arr(X(.235)+80,540,X(.235)+80,540-90*.3-6,gold,9,w);txt(X(.235)+135,478,'小坎',52,gold,-1,1,a=w)
    r=mix(.6,.16,ease(clamp((g.T-g.playing[3][0])/2.6)))
    if cue(4)>.02:pair(X(r),540-90*well(r)-28,clamp((.24-r)*30),cue(4))
    tag(1240,200,'硬拆',coral,300,cue(2),58);tag(1240,620,'贴着镍走',gold,420,cue(4),58)
    txt(600,706,'图 13.49　·　高低是示意',34,g.sub)


def s17():
    v=cue(4,1.6);c=58
    A=[(i,j) for j in range(5) for i in range(8)]
    B=[(i,j) for j in range(7) for i in range(7) if not(i%2 and j%2)]
    pos=[(mix(150+c*a+120,240+c*p,v),mix(285+c*b,205+c*q,v)) for (a,b),(p,q) in zip(A,B)]
    for x,y in pos:box(x,y,c-2,c-2,'8fa3ad',5);box(x+6,y+6,c-14,c-14,'768c97',4)
    for S,al,ox,oy in((A,1-v*4,270,285),(B,v*4-3,240,205)):
        if al<=0:continue
        st=set(S)
        for i,j in S:
            for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
                if (i+dx,j+dy) not in st:dot(ox+c*(i+.5+.5*dx),oy+c*(j+.5+.5*dy),11,gold,a=min(1,al))
    tag(500,690,'料一样多',ice,420,cue(6),52)
    txt(1200,260,'露在外头的座',50,ice,b=1,a=cue(1))
    for j,(n,i,t) in enumerate(((26,1,'一整块'),(64,7,'全是孔'))):
        y=350+150*j;box(960,y,480,54,'1c4355',8,a=cue(i));k=cue(i,.9)
        if k>.01:box(960,y,480*n/64*k,54,ice if not j else gold,8)
        txt(960,y+92,t,44,ice if not j else gold,-1,1,a=cue(i));txt(1440,y+92,str(n),50,ice if not j else gold,1,1,a=cue(i))


def s18():
    for y,sp,t,land,q,i in((360,.16,'慢风',5,mint,1),(640,.85,'快风',0,coral,2)):
        a=.3+.7*cue(i)
        with layer(opacity=a):
            deck(200,y-10,900,9);R=Random(y)
            for k in range(15):
                u=(g.T*sp+R.random())%1;h=130*R.random()+50;x=150+1000*u
                if sp>.5:line(x-64,y-h,x-16,y-h,SMOKE,5,.5)
                puff(x,y-h+6*sin(4*g.T+k),14,min(1,8*u,8*(1-u)))
            n=min(7.,(g.T*1.1)) if land else 0
            for k in range(7):
                s=clamp(n-k);p=[2,5,0,7,3,6,1][k]
                if s>0:puff(200+100*(p+.5),y-6-60*(1-ease(s)),20,s)
        tag(1290,y-90,t,q,360,a,58)
    tag(1290,640,'不到 1 秒',coral,420,cue(3),54);tag(1290,360,'坐下了',mint,420,cue(1),50)


def s19():
    board(.0+1*cue(1),cue(3,.5),cue(5),cue(7,.5),cue(4,.8),cue(8,.7))


def s20():
    a=1-cue(3,.5);v=cue(2,1.)
    if a>.01:
        with layer(opacity=a):
            grain(800,410,150,1-v)
            if v>.01:
                for k in range(8):
                    i,j=k%4,k//4;grain(800+(i-1.5)*170*v,410+(j-.5)*170*v,mix(110,75,v),v)
    b=cue(3,.6,-.2)
    if b>.01:
        for x,n,r,gp,sd,i in((190,6,34,125,3,4),(790,48,17,41,5,5)):
            cup(x,200,480,430,b);P=spots(sd,n,x+44,306,392,285,gp) if n<9 else spots(sd,n,x+26,290,428,318,gp)
            f=cue(4,1.3)
            for k,(u,w) in enumerate(P):
                p=clamp(f*1.7-.7*((k*.618)%1));dx,dy=wob(k,5);grain(u+dx,w+dy-170*(1-p),r,min(1,5*p)*b)
        tag(430,690,'粗',ice,300,cue(4),56);tag(1030,690,'磨细一半',gold,420,cue(4),56)
    qmark(1420,410,190,cue(6,.4))


def poster():
    g.T=1.3
    seats(560,240,8,6,62,45)
    for k,(x,y) in enumerate(spots(9,26,110,230,370,380,58)):puff(x,y,19)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
