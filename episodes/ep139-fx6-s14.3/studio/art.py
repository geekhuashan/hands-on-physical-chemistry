"""第 139 集（§14.3 溶胶的动力性质）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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
from statistics import NormalDist

MILK, MILKD, WATERQ, VIEW = 'f3ead2', 'b9a878', '8fd3ee', '0c3042'


def arr(x,y,X,Y,q,w=6,a=1):
    """Arrow whose head grows with its weight."""
    L=hypot(X-x,Y-y)
    if a<.02 or L<2:return
    H=min(L,10+2.2*w);u,v=(X-x)/L,(Y-y)/L;B=H*.62
    with layer(opacity=a):
        line(x,y,X-u*H*.8,Y-v*H*.8,q,w)
        poly([(X,Y),(X-u*H-v*B,Y-v*H+u*B),(X-u*H+v*B,Y-v*H-u*B)],q)


def grain(x,y,r,a=1,q=None,e=None):
    dot(x,y,r,q or MILK,a=a);dot(x,y,r,e or MILKD,3,a=a)
    if r>12:dot(x-r*.3,y-r*.34,r*.15,'ffffff',a=.8*a)


def jit(k,amp,t=None):
    """Smooth, repeatable trembling for particle `k`."""
    t=g.T if t is None else t
    return (amp*(.5*sin(9.1*t+k*1.7)+.35*sin(15.7*t+k*3.1)+.45*sin(3.3*t+k*.9)),
            amp*(.5*cos(8.3*t+k*2.3)+.35*sin(17.3*t+k*1.3)+.45*cos(2.9*t+k*2.9)))


WALK = {}


def walk(seed,n,step):
    key=(seed,n,step)
    if key not in WALK:
        r=Random(seed);x=y=0.;p=[(0.,0.)]
        for _ in range(n):x+=r.gauss(0,step);y+=r.gauss(0,step);p.append((x,y))
        WALK[key]=p
    return WALK[key]


def view(x,y,R,n=12,amp=9,q=None,e=None,a=1,r=12,hide=0.,shape=None):
    """A microscope field with trembling grains."""
    with layer(opacity=a):
        dot(x,y,R,VIEW);dot(x,y,R,ALLOY,9)
        for k in range(n):
            t=2*pi*k*.381966;d=R*.86*sqrt((k+.5)/n)
            X,Y=jit(k,amp);X+=x+d*cos(t);Y+=y+d*sin(t)
            if shape:shape(X,Y,r,k)
            else:grain(X,Y,r,1,q,e)
        if hide>.02:
            with layer(opacity=hide):dot(x,y,R-5,'17384b');qmark(x,y,150)


def slide(x,y,a=1,seal=0.):
    with layer(x,y,opacity=a):
        box(-190,-26,380,52,'b9d8e2',6,a=.55);box(-190,-26,380,52,ALLOY,6,4)
        box(-62,-20,124,40,'f3ead2',12,a=.85);box(-76,-26,152,52,'e9f6fb',4,a=.3)
        if seal>0:box(-80,-30,160,60,GRAPE,6,6,a=seal)


def calendar(x,y,day,a=1):
    with layer(x,y,opacity=a):
        box(-90,-92,180,190,'fffdf6',12);box(-90,-92,180,52,BRICK,12)
        txt(0,-66,'第',34,'ffffff',b=1);txt(0,22,str(day),84,navy,b=1);txt(0,76,'天',32,'60747c')


def s01():
    view(560,420,215,hide=cue(7,.5))
    slide(1210,560,1,cue(2,.6))
    drop_=cue(1,.9)
    if drop_<1:droplet(1210,280+240*drop_,20,'fffaf0')
    d=1+int(29*during(5,6))
    calendar(1210,320,d,cue(5,.4))
    tag(1210,640,'封好，不碰',ice,420,cue(5),52)
    base('小颗粒抖个不停',mint,50,710,cue(4))


def s02():
    for j,(y,n_,i,q) in enumerate([(310,'越抖越慢',4,NEG_),(560,'一直抖下去',6,gold)]):
        a=.3+.7*cue(i,.5);v=cue(i,1.5)
        pts=[]
        for k in range(200):
            s=k/199;A=70*(exp(-3.4*s) if not j else 1)
            pts.append((430+960*s,y+A*(.6*sin(52*s)+.4*sin(83*s+1)+.3*sin(131*s))))
        path(pts[:max(2,int(200*v))],q,7,a)
        X,Y=jit(j,12 if j else 12*(1-v));grain(1460+X,y+Y,24,a)
        tag(230,y,n_,q,400,a,56)
    qmark(1460,435,96,cue(7,.4))
    base('没有风　·　没人晃　·　没接电',ice,46,706)


NEG_ = '8fd3ee'


def s03():
    def right():
        dot(1130,400,178,'dcebee');dot(1130,400,178,g.sub,6)
        for k in range(11):
            t=2*pi*k*.381966;d=150*sqrt((k+.5)/11);X,Y=jit(k,9)
            dot(1130+X+d*cos(t),400+Y+d*sin(t),12+4*(k%2),'d9a12b')
        tag(1130,620,'布朗，1827',g.ink,420,cue(2),46)
    signpost('§14.3','溶胶的动力性质','第六版下册　第 441–450 页','是花粉活着吗？',right)


def s04():
    def coal(X,Y,r,k):
        with layer(X,Y,1,k+.5*sin(g.T*3+k)):poly([(-r,-r*.6),(r*.3,-r),(r,0),(r*.4,r),(-r*.8,r*.7)],'2a2f33');path([(-r,-r*.6),(r*.3,-r),(r,0),(r*.4,r),(-r*.8,r*.7),(-r,-r*.6)],'9aa7ad',3)
    def fossil(X,Y,r,k):
        with layer(X,Y,1,k+.5*sin(g.T*3+k)):box(-r,-r*.7,2*r,1.4*r,'cdb083',5);dot(0,0,r*.42,'8a6b3f',3)
    def metal(X,Y,r,k):
        with layer(X,Y,1,k+.5*sin(g.T*3+k)):poly([(r*cos(pi*j/3),r*sin(pi*j/3)) for j in range(6)],'c6d2d8');line(-r*.4,-r*.4,r*.4,r*.2,'ffffff',3)
    for x,n_,i,f in ((320,'煤灰',2,coal),(800,'化石粉',4,fossil),(1280,'金属粉',6,metal)):
        a=.2+.8*cue(i,.5)
        view(x,390,185,9,10*cue(i,.3),a=a,r=19,shape=f)
        tag(x,620,n_,ice,360,a,56)
    base('都抖，跟活不活没关系',mint,52,706,cue(8))


def s05():
    x,y=620,410
    big=cue(3,.6)
    sx,sy=0,0
    N=34
    for k in range(N):
        # Each molecule flies in, hits, and leaves. Hits are out of step.
        rnd=Random(k+5);ang=2*pi*(k+.8*rnd.random())/N;u=(g.T*(.6+.3*rnd.random())+rnd.random())%1
        R=300-(300-132)*(1-abs(2*u-1))
        an=ang+(.35 if u>.5 else 0)
        X,Y=x+R*cos(an)*1.2,y+R*sin(an)*.86
        R2=hypot(X-x,Y-y)
        if R2<128:X,Y=x+(X-x)*128/R2,y+(Y-y)*128/R2
        dot(X,Y,13,WATERQ,a=(.2+.8*big)*min(1,(330-R)/50))
        h=max(0,1-abs(u-.5)/.10)
        if h>0:
            sx-=h*cos(ang);sy-=h*sin(ang)
            glow(x+118*cos(ang),y+118*sin(ang),34,gold,.7*h)
    a=cue(6)
    X,Y=jit(3,16*a)
    grain(x+X,y+Y,112)
    L=hypot(sx,sy)
    if L>.15:arr(x+X,y+Y,x+X+110*sx/max(1,L)*1.2,y+Y+110*sy/max(1,L)*1.2,red,14,a)
    tag(1260,300,'水分子',WATERQ,360,cue(2),60)
    tag(1260,410,'四面八方地撞',ice,480,cue(4),50)
    tag(1260,520,'左右撞得不一样多',red,520,a,50)
    base('图 14.9　·　水分子画大了',g.sub,42,712)


def s06():
    box(140,200,1320,420,VIEW,16);box(140,200,1320,420,ALLOY,16,6)
    for k in range(120):
        X,Y=scatter(k,160,216,1280,388);u,v=jit(k,14)
        X+=u;Y+=v
        if hypot(X-500,Y-410)<178 or hypot(X-1180,Y-410)<46:continue
        dot(X,Y,8,WATERQ,a=.8)
    grain(500+.6*sin(g.T*3),410,164)
    X,Y=jit(5,46);grain(1180+X,410+Y,26)
    b=cue(2,.6)
    for k in range(16):
        t=2*pi*k/16;f=.6+.4*sin(g.T*7+k*2)
        arr(500+(222+10*f)*cos(t)*1.0,410+(198)*sin(t),500+176*cos(t),410+172*sin(t),gold,5,b)
    tag(500,666,'左右抵平，稳',ice,520,cue(3),52);tag(1180,666,'一边多就歪，抖',gold,560,cue(6),52)
    base('撞得越多，越抵得平',g.sub,42,728)


def s07():
    X,Y=jit(2,30);box(150,210,440,400,VIEW,14);box(150,210,440,400,ALLOY,14,6)
    for k in range(40):
        u,v=scatter(k,170,230,400,360);p,q=jit(k,16);dot(u+p,v+q,8,WATERQ,a=.8)
    grain(370+X,410+Y,40)
    x0,y0,w=700,590,700
    arr(x0,y0,x0,216,g.sub,5);line(x0,y0,x0+w,y0,g.sub,5)
    txt(x0+20,232,'快慢',42,g.sub,-1,1);txt(x0+w,y0+48,'时间',42,g.sub,1,1)
    v=during(1,6);pts=[]
    for k in range(221):
        s=k/220
        if s>v:break
        pts.append((x0+w*s,410-70*(.55*sin(31*s)+.4*sin(53*s+1)+.35*sin(89*s+2))))
    if len(pts)>1:path(pts,WATERQ,7);dot(*pts[-1],14,MILK)
    dash(x0,410,x0+w,410,gold,7,cue(5))
    tag(x0+w-160,300,'温度定的线',gold,360,cue(5),48)
    base('撞快，又拖慢，来回不停',mint,50,710,cue(6))


def s08():
    P=walk(41,26,46)
    n=max(1,int(26.01*during(3,7)))
    xs=[p[0] for p in P];ys=[p[1] for p in P]
    sc=min(760/(max(xs)-min(xs)),400/(max(ys)-min(ys)))
    ox=(760-(max(xs)-min(xs))*sc)/2
    Q=[(150+ox+(p[0]-min(xs))*sc,210+(p[1]-min(ys))*sc) for p in P]
    box(110,180,860,460,VIEW,14);box(110,180,860,460,ALLOY,14,6)
    path(Q[:n+1],WATERQ,5)
    for p in Q[:n+1]:dot(*p,9,gold)
    dot(*Q[0],17,mint,6);a=cue(8)
    X,Y=jit(1,6);grain(Q[n][0]+X,Q[n][1]+Y,18)
    if n>6:dash(*Q[0],*Q[n],red,7,a)
    tag(1280,300,'隔一会儿，点一点',ice,520,cue(4),50)
    tag(1280,400,'走一步，折一下',gold,520,cue(6),50)
    tag(1280,520,'离起点多远',red,520,a,56)
    base('图 14.8　·　投在平面上看',g.sub,42,706)


def s09():
    x0,y0,w,h=230,590,900,350
    arr(x0,y0,x0,y0-h-40,g.sub,5);line(x0,y0,x0+w,y0,g.sub,5)
    txt(x0+22,y0-h-20,'离起点 / μm',42,g.sub,-1,1);txt(x0+w*.75,y0+42,'时间 / s',40,g.sub,b=1)
    X=lambda t:x0+w*t/1000;Y=lambda r:y0-h*r/50
    for t in (0,500,1000):tag(X(t),y0+42,str(t),g.sub,140,1,40)
    for r in (20,40):tag(x0-50,Y(r),str(r),g.sub,90,1,40)
    v=max(.0,during(3,5))
    if cue(1)>.02:
        a=m.rms_um(250,10);dot(X(10),Y(a),17,gold,a=cue(1));tag(X(10)+240,Y(a)-4,f'10 秒　{a:.1f} μm',gold,420,cue(2),50)
    pts=[(X(1000*(k/100)**2*v),Y(m.rms_um(250,1000*(k/100)**2*v+1e-9))) for k in range(101)]
    if v>.002:path(pts,mint,10);dot(*pts[-1],17,mint)
    tag(1370,300,'时间 × 100',ice,420,cue(4),64);tag(1370,410,'距离 × 10',gold,420,cue(5),72)
    tag(1370,530,f'{m.rms_um(250,1000):.0f} μm',mint,420,cue(5),64)
    base('半径 250 nm　·　水，25 ℃',g.sub,42,728)


def s10():
    N=100
    t=during(2,5);n=max(1,int(60*t))
    base_=600;x0=800
    bins={}
    for k in range(N):
        z=NormalDist().inv_cdf((k+.5)/N);X=(34*sqrt(n)*z+14*sin(k*2.1)) if t>.01 else 0
        b=int(round(X/46));j=bins.get(b,0);bins[b]=j+1
        if abs(b)<=15:
            if t<.02:dot(x0+((k%5)-2)*18,base_-12-19*(k//5),9,MILK)
            else:dot(x0+46*b,base_-12-(19 if max(bins.values())<22 else 15)*j,9 if max(bins.values())<22 else 8,MILK)
    line(100,base_,1500,base_,ALLOY,7);dash(x0,base_,x0,196,gold,5,.8)
    arr(x0-40,650,x0-40-420*t,650,WATERQ,11,cue(3));arr(x0+40,650,x0+40+420*t,650,WATERQ,11,cue(4))
    tag(330,250,'有的往左',WATERQ,360,cue(3),50);tag(1270,250,'有的往右',WATERQ,360,cue(4),50)
    base('越摊越宽，中间总是最多',mint,50,718,cue(5))


def knob(x,y,f,name,q,a):
    with layer(x,y,opacity=.3+.7*a):
        dot(0,0,82,'23495b');dot(0,0,82,ALLOY,7)
        for k in range(9):
            t=.75*pi+1.5*pi*k/8;line(98*cos(t),98*sin(t),112*cos(t),112*sin(t),ice,4)
        t=.75*pi+1.5*pi*f;line(18*cos(t),18*sin(t),66*cos(t),66*sin(t),q,12)
    tag(x,y+156,name,ice,340,.3+.7*a,52)


def s11():
    a,b,c=cue(1,1.),cue(3,1.),cue(5,1.)
    T_=298+50*(a if b<.02 else 1-b)
    knob(300,300,.3+.45*(a*(1-b)),'温度',red,cue(1))
    knob(800,300,.2+.65*b*(1-c),'黏度',GRAPE,cue(3))
    knob(1300,300,.7-.5*c,'颗粒大小',gold,cue(5))
    f=sqrt((1+.55*a*(1-b)))*(1-.93*b*(1-c))*(1+.9*c)
    x0=300;y=590
    L=420*f
    line(x0,y,1430,y,'35566a',6);line(x0,y-26,x0,y+26,ice,6)
    line(x0,y,x0+L,y,mint,16);X,Y=jit(4,9*f)
    grain(x0+L+X,y+Y,mix(30,15,c))
    tag(160,y,'走多远',mint,220,1,48)
    s='糖浆里，几乎不动' if b>.5 and c<.5 else '越小，走得越远' if c>.5 else '天热，走得远'
    base(s,mint if not(b>.5 and c<.5) else GRAPE,50,706,max(cue(2),0))


def s12():
    K=[(320,'走多远',1,mint),(560,'时间',1,gold),(800,'温度',1,red),(1040,'黏度',1,GRAPE),(1280,'颗粒大小',1,ice)]
    t=during(4,4)
    for j,(x,n_,i,q) in enumerate(K):
        a=cue(1,.6,.18*j)
        X=mix(x,800+(x-800)*.22,ease(clamp(2*t-.2*j)));Y=mix(290,452,ease(clamp(2*t-.2*j)))
        f=1-clamp(3*t-.2*j-1.2)
        with layer(opacity=a*max(f,0)):box(X-110,Y-50,220,100,'123a4c',16);box(X-110,Y-50,220,100,q,16,5);tag(X,Y,n_,q,210,1,46)
    b=cue(2,.8);e=cue(5,1.)
    with layer(opacity=b):
        box(520,410,560,170,'0e2d3e',18);box(520,410,560,170,gold,18,7)
        if e<.5:qmark(800,495,120)
        else:tag(800,495,'6 × 10²³',gold,540,2*e-1,96)
    tag(800,640,'一摩尔有多少个分子',ice,800,cue(3),54)
    tag(300,500,'爱因斯坦',g.sub,320,cue(1),46);tag(1300,500,'佩兰',g.sub,320,cue(4),46)
    base('式 14.3',g.sub,42,722)


def s13():
    box(130,200,620,440,VIEW,14);box(130,200,620,440,ALLOY,14,6)
    X0,Y0,S=360,340,160
    cnt=0
    P=[]
    for k in range(46):
        x,y=scatter(k,150,220,580,400);u,v=jit(k,46,g.T*.35)
        x+=u;y+=v;x=min(max(x,148),732);y=min(max(y,218),622)
        ins=X0<x<X0+S and Y0<y<Y0+S;cnt+=ins;P.append((x,y,ins))
    for x,y,i in P:grain(x,y,12,1,gold if i else None)
    box(X0,Y0,S,S,gold,4,8)
    x0,y0,w=860,590,600
    arr(x0,y0,x0,220,g.sub,5);line(x0,y0,x0+w,y0,g.sub,5)
    D=g.DUR if hasattr(g,'DUR') else 11.
    pts=[]
    for q in range(int(g.T*8)+1):
        t=q/8;c=0
        for k in range(46):
            x,y=scatter(k,150,220,580,400);u,v=jit(k,46,t*.35);x+=u;y+=v
            c+=X0<x<X0+S and Y0<y<Y0+S
        X=x0+w*t/12
        if pts:pts.append((X,pts[-1][1]))
        pts.append((X,y0-34*c))
    if len(pts)>1:path([p for p in pts if p[0]<=x0+w],gold,7)
    for c in (3,6,9):tag(x0-36,y0-34*c,str(c),g.sub,60,1,40)
    tag(1180,270,f'{cnt} 颗',gold,300,cue(2),84)
    tag(440,686,'整杯看着匀',ice,420,cue(7),48);tag(1160,650,'小格里总在变',gold,520,cue(8),50)


def s14():
    x0,y0,w,h=180,210,1240,360
    box(x0,y0,w,h,VIEW,12);box(x0,y0,w,h,ALLOY,12,7)
    t=during(3,7)
    for k in range(120):
        u,v=scatter(k,0,0,1,1);left=k<96
        X=x0+20+u*(w/2-40)+(0 if left else w/2)
        Xf=x0+20+(.5+.618034*k)%1*(w-40)
        s=ease(clamp(t*1.3-.3*((k*7)%10)/10));p,q=jit(k,14)
        x=mix(X,mix(X,Xf,.72),s)+p;y=y0+20+v*(h-40)+q
        dot(min(max(x,x0+14),x0+w-14),min(max(y,y0+14),y0+h-14),10,MILK)
    b=1-cue(3,.5)
    if b>.02:line(800,y0+4,800,y0+h-4,red,10,b)
    dash(800,y0+6,800,y0+h-6,gold,5,1-b)
    arr(560,620,1040,620,mint,26,cue(4));arr(880,676,720,676,NEG_,10,cue(5))
    tag(330,620,'过来的多',mint,360,cue(4),50);tag(1240,676,'回去的少',NEG_,360,cue(5),50)
    tag(330,172,'多',ice,120,cue(1),54);tag(1270,172,'少',ice,120,cue(2),54)
    base('扩散　·　图 14.10',g.sub,40,736)


def s15():
    x,y=430,620
    path([(x-250,230),(x-250,y),(x+250,y),(x+250,230)],ALLOY,10)
    box(x-244,330,240,y-334,'2c6c88',4);box(x+4,330,240,y-334,'2c6c88',4)
    dash(x,250,x,y,gold,8)
    for k in range(9):
        X,Y=scatter(k,x-225,360,200,230);u,v=jit(k,10);grain(X+u,Y+v,15)
    line(x-244,330,x-4,330,ice,5);line(x+4,330,x+244,330,ice,5)
    a=cue(6,.8)
    # Magnifier over the surface step at the membrane.
    dot(x,330,38,gold,6,a=a);line(x+30,306,815,250,gold,5,.7*a)
    with layer(opacity=max(.02,a)):
        g.c.save();g.c.arc(1010,390,205,0,2*pi);g.c.clip()
        box(800,180,420,420,'0b2636');d=86*cue(7,1.2)
        box(800,420-d,207,300,'2c6c88');box(1013,420,210,300,'2c6c88')
        line(800,420-d,1007,420-d,ice,7);line(1013,420,1220,420,ice,7)
        for k in range(7):dot(1010,210+66*k,9,gold)
        g.c.restore();dot(1010,390,205,gold,9)
        if d>20:
            arr(1070,420,1070,420-d,red,8)
    tag(1390,350,'0.24 mm',red,300,cue(7),58)
    tag(1390,440,'2.4 Pa',gold,300,cue(5),58)
    tag(x,676,'左边有颗粒，可是太少',ice,620,cue(3),46)
    base('例 14.1　·　半径 10 nm',g.sub,40,734)


def s16():
    x,w,top,bot=480,420,190,650
    path([(x-w/2,top-20),(x-w/2,bot),(x+w/2,bot),(x+w/2,top-20)],ALLOY,10)
    box(x-w/2+6,top+10,w-12,bot-top-16,VIEW,4)
    t=during(1,6)
    for k in range(110):
        u,v=scatter(k,0,0,1,1);H=bot-top-50
        h0=v*H;h1=-H*.27*log(1-v*(1-exp(-1/.27)))
        p,q=jit(k,10);h=mix(h0,h1,t)
        dot(min(max(x-w/2+26+u*(w-52)+p,x-w/2+18),x+w/2-18),bot-20-h+q*.8,9,MILK)
    a,b=cue(2),cue(4);e=cue(5)
    L=150
    arr(900,330,900,330+L*(1),red,20,a);tag(900,540,'沉',red,160,a,64)
    arr(1120,480,1120,480-L*(mix(.5,1,e)),mint,20,b);tag(1120,540,'散',mint,160,b,64)
    tag(1010,636,'抵住，就不变了',gold,560,e,56)
    tag(1400,260,'上面稀',ice,260,cue(7),50);tag(1400,600,'下面密',ice,260,cue(6),50)
    base('图 14.11　·　沉降平衡',g.sub,42,722)


def s17():
    C=[(330,'氧气','5 km',.5,NEG_,3,2),(800,'金，8.35 nm','5 cm',.5,gold,5,4),(1270,'金，83.5 nm','0.05 mm',.5,red,7,6)]
    for j,(x,n_,s,f,q,i,i0) in enumerate(C):
        a=.25+.75*cue(i0,.5)
        with layer(opacity=a):
            box(x-120,200,240,400,VIEW,6);box(x-120,200,240,400,ALLOY,6,6)
            for k in range(70):
                u,v=scatter(k+9*j,0,0,1,1);H=360;hh=.46
                h=-H*hh/.693*log(1-v*(1-exp(-.693/hh)));p,r=jit(k,7)
                dot(x-104+208*u+p,586-h+r,7,q)
            b=cue(i,.7)
            dash(x-120,600-.46*360-10,x+150,600-.46*360-10,'ffffff',5,b)
            arr(x+150,600,x+150,424,ice,7,b)
        tag(x,648,n_,ice,440,a,48);tag(x+10,168,s,q,360,cue(i),68)
    base('每升高这么多，就少一半　·　三根柱子比例不同',g.sub,40,724)


def s18():
    x,y=520,420
    w=g.T*mix(1,5.,cue(4,2.))
    dot(x,y,236,'12323f');dot(x,y,236,ALLOY,10)
    t=during(4,6)
    for s in range(6):
        with layer(x,y,1,w+s*pi/3):
            box(70,-26,150,52,'1b516b',12);box(70,-26,150,52,ice,12,4)
            for k in range(14):
                u,v=scatter(k+s,0,0,1,1);X=84+120*u;X=mix(X,176+30*u,t)
                dot(X,-16+32*v,6,gold)
    dot(x,y,46,'8fa3ac');dot(x,y,14,navy)
    f=cue(5)
    tag(1200,270,'重力　1',ice,420,cue(3),56)
    box(1000,320,8,34,ice)
    bar(1000,430,440,44,cue(5,1.2),red);tag(1200,392,'离心力',ice,420,cue(4),50)
    tag(1200,540,'上百万倍',red,480,f,80)
    base('沉得多快，就知道多重',mint,50,712,cue(6))


def s19():
    view(560,420,215,hide=1-cue(3,.5))
    calendar(1210,310,30,1)
    slide(1210,530,1,1)
    b=cue(4)
    for k in range(14):
        u=(g.T*.8+k*.37)%1;t=2*pi*k*.381966;R=300-70*(1-abs(2*u-1))
        dot(560+R*cos(t),420+R*.98*sin(t),11,WATERQ,a=b*.9)
    tag(1210,620,'还在抖',gold,420,cue(3),64)
    base('水不冷，就不会停　·　没干，也没抱团',mint,48,712,cue(6))


def s20():
    d=cue(1,.9)
    x,y,R=340,400,185
    dot(x,y,R,mix_rgb(VIEW,'02070b',d));dot(x,y,R,ALLOY,9)
    for k in range(12):
        t=2*pi*k*.381966;e=R*.86*sqrt((k+.5)/12);X,Y=jit(k,9);X+=x+e*cos(t);Y+=y+e*sin(t)
        grain(X,Y,12,1-d*.97)
        b=cue(2,.8)
        if b>.02:glow(X,Y,30,'fff2b8',.7*b);dot(X,Y,5,'ffffff',a=b)
    for X,n_,i in ((860,'一大勺糖',3),(1280,'一滴奶',4)):
        a=.15+.85*cue(i,.5)
        with layer(opacity=a):
            box(X-122,350,244,246,'1b516b',12);line(X-120,350,X+120,350,ice,5)
            path([(X-130,290),(X-130,590),(X-116,602),(X+116,602),(X+130,590),(X+130,290)],ALLOY,8)
            box(X-250,444,64,40,'8fa3ac',6);poly([(X-188,444),(X-158,430),(X-158,498),(X-188,484)],'b9c8ce')
            box(X-158,432,8,64,'fff2b8',a=cue(5))
        tag(X,654,n_,ice,360,a,50);qmark(X,470,100,cue(6))
    base('下一集　·　丁达尔效应',mint,50,726,cue(-1))


def mix_rgb(a,b,t):
    return ''.join(f'{int(mix(int(a[i:i+2],16),int(b[i:i+2],16),t)):02x}' for i in (0,2,4))


def poster():
    g.T=1.3;view(1160,440,235,14)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
