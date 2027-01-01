"""第 141 集（§14.5 溶胶的电学性质）原创动画。请从本集目录运行，每镜只用镜内时间。"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from lesson import *
import model as m

PAPER_SHOTS = {3}
INK, INKD, POS, NEG, CLEAR = '4f86e8', '2b55ab', 'f0876a', '8fd3ee', '2c6c88'


def arr(x,y,X,Y,q,w=6,a=1):
    """Arrow whose head grows with its weight."""
    L=hypot(X-x,Y-y)
    if a<.02 or L<2:return
    H=min(L,10+2.2*w);u,v=(X-x)/L,(Y-y)/L;B=H*.62
    with layer(opacity=a):
        line(x,y,X-u*H*.8,Y-v*H*.8,q,w)
        poly([(X,Y),(X-u*H-v*B,Y-v*H+u*B),(X-u*H+v*B,Y-v*H-u*B)],q)


def ion(x,y,s='+',r=17,a=1,q=None,label=None):
    with layer(opacity=a):
        dot(x,y,r,q or (POS if s!='−' else NEG))
        k=r*.52
        if label:txt(x,y,label,max(30,r*1.1),navy,b=1)
        else:
            line(x-k,y,x+k,y,navy if s=='−' else 'ffffff',4)
            if s=='+':line(x,y-k,x,y+k,'ffffff',4)


def grain(x,y,r,a=1,n=None,sign='−',q=None):
    with layer(opacity=a):
        dot(x,y,r,q or INK);dot(x,y,r,INKD if not q else 'a8872a',4);dot(x-r*.3,y-r*.32,r*.15,'ffffff',a=.7)
        n=n if n is not None else max(6,int(r/8))
        for k in range(n if sign else 0):
            t=2*pi*k/n
            X,Y=x+.76*r*cos(t),y+.76*r*sin(t);c=max(7,r*.09);p='ffffff' if not q else navy
            line(X-c,Y,X+c,Y,p,4)
            if sign=='+':line(X,Y-c,X,Y+c,p,4)


def utube(cx,top,w,h,left,right,bore=62,s=1.,ink=INK,a=1,pole=True,plug=False):
    """U tube. `left` and `right` are the heights of the ink above the bend."""
    R=w/2;bend=top+h
    with layer(opacity=a):
        arc=[(cx-R*cos(pi*k/40),bend+R*sin(pi*k/40)) for k in range(41)]
        path(arc,'0b2636',bore)
        for X in (cx-R,cx+R):box(X-bore/2,top,bore,h+2,'0b2636')
        for q in (-bore/2-3,bore/2+3):
            path([(cx-R-q,top)]+[(cx-(R+q)*cos(pi*k/40),bend+(R+q)*sin(pi*k/40)) for k in range(41)]+[(cx+R+q,top)],ALLOY,7)
        surf=top+34*s
        for X in (cx-R,cx+R):box(X-bore/2+3,surf,bore-6,bend-surf+1,CLEAR)
        path(arc,ink,bore-6)
        for X,H in ((cx-R,left),(cx+R,right)):box(X-bore/2+3,bend-H,bore-6,H+2,ink)
        for X in (cx-R,cx+R):line(X-bore/2+4,surf,X+bore/2-4,surf,'ffffff',5)
        if pole:
            for X,t in ((cx-R,'−'),(cx+R,'＋')):
                line(X,top-64*s,X,surf+46*s,'dfe7ea',9*s);tag(X,top-96*s,t,gold,90,1,64*s+10)


def cover_box(x,y,w,h,a):
    if a>.02:
        with layer(opacity=a):box(x-w/2,y-h/2,w,h,'17384b',10);qmark(x,y,84)


def s01():
    fill=during(2,2);p=cue(5,.5)
    H=110
    utube(620,270,360,210,H*max(.02,fill),H*max(.02,fill),pole=False)
    for X,t,sgn in ((440,'−',-1),(800,'＋',1)):
        y=mix(-90,0,cue(5,.7))
        if p>.02:
            with layer(0,y,opacity=p):line(X,206,X,350,'dfe7ea',9)
        tag(X,178,t,gold,90,cue(6,.4),74)
    lev=cue(4,.5);dash(380,290,860,290,ice,4,0)
    dash(400,480-H,840,480-H,gold,5,lev*(1-cue(8,.4)));
    c=cue(8,.5)
    for X in (440,800):cover_box(X,345,96,210,c)
    tag(1180,330,'清水',NEG,300,cue(3),58);tag(1180,450,'墨水',INK,300,cue(2),58)
    arr(1100,330,850,326,NEG,6,cue(3));arr(1100,450,850,440,INK,6,cue(2))
    tag(1180,610,'水面不动，界面呢？',gold,640,cue(7),52)


def s02():
    for k,(x,i,n_,l,r) in enumerate([(300,1,'一起往上',1,1),(800,2,'一升一降',-1,1),(1300,4,'纹丝不动',0,0)]):
        a=cue(i,.5);b=cue(i if k!=1 else 3,.9,.2)*55
        utube(x,260,190,210,95+l*b,95+r*b,44,.6,a=.3+.7*a,pole=False)
        tag(x,668,n_,[NEG,gold,mint][k],420,.3+.7*a,56)
    qmark(1490,210,100,cue(-1,.4))


def s03():
    def right():
        grain(1130,400,118,sign='')
        for k in range(9):
            t=2*pi*k/9+.15*sin(g.T);b=cue(5,.9)
            ion(1130+mix(250,160,b)*cos(t),400+mix(196,160,b)*sin(t),'−',22,.35+.65*b)
    signpost('§14.5','溶胶的电学性质','第六版下册　第 454–459 页','哪来的电？',right)


def s04():
    d=50*during(2,3)
    utube(430,270,330,210,110-d,110+d)
    dash(215,480-110,645,480-110,gold,4,.8)
    arr(190,374,190,380+d,red,12,cue(3));arr(670,366,670,360-d,mint,12,cue(2))
    a=cue(6)
    box(860,250,600,250,'1f5f7c',14,a=.35+.65*a)
    tag(900,540,'−',gold,100,a,66);tag(1420,540,'＋',gold,100,a,58)
    x=mix(960,1230,during(6,7))
    grain(x,375,66,.35+.65*a,sign='−' if cue(7)>.05 else '')
    arr(x+84,375,x+190,375,mint,16,a)
    tag(1160,210,'朝正极跑',mint,560,a,54)
    tag(1160,620,'带的是负电',INK,560,cue(7),56)
    base('电泳　·　图 14.13',ice,46,712,cue(8))


def s05():
    t=during(3,4);back=cue(6,1.6)
    mm=m.travel_mm(m.ZETA,5,10);px=62
    d=mm*px*t*(1-.75*back)
    x,y0=420,610
    box(x-70,190,140,430,ALLOY,14);box(x-60,186,120,426,CLEAR,8)
    box(x-60,y0-40-d,120,42+d,INK,4)
    for k in range(7):
        Y=y0-40-k*px;line(x+84,Y,x+112,Y,ice,5);tag(x+150,Y,str(k),g.sub,80,1,38)
    tag(x+150,y0-40-6.6*px,'mm',g.sub,100,1,38)
    arr(x-130,y0-60-d/2,x-130,y0-60-d/2-90*(1-2*back),mint if back<.5 else red,14,max(cue(3),back))
    stopwatch(880,372,1.4,10*t,10)
    tag(880,650,'10 分钟',ice,360,cue(3),52)
    tag(1330,300,'5 V/cm',gold,420,cue(2),68)
    tag(1330,430,f'{mm:.1f} mm',mint,420,cue(4),84)
    tag(1330,560,'对调，就掉头',red,480,cue(5),50)
    base('按 ζ = −25 mV 估算',g.sub,42,716)


def agi(x,y,R,a=1):
    """A silver iodide grain: a small checkerboard disc of silver and iodine."""
    with layer(opacity=a):
        dot(x,y,R,'e9cf62');dot(x,y,R,'a8872a',4)
        s=R/2.6
        for i in range(-2,3):
            for j in range(-2,3):
                if hypot(i,j)*s<R*.84:dot(x+i*s,y+j*s,s*.40,'d9dfe3' if (i+j)%2 else 'b98be0')


def s06():
    agi(520,410,140)
    t=cue(6,1.3);u2=cue(7,1.3)
    K=[('Ag⁺','d9dfe3'),('I⁻','b98be0'),('K⁺',POS),('NO₃⁻',NEG)]
    for k in range(16):
        i=k%4;an=2*pi*k/16+.2
        R=mix(270,178,(t if i==0 else u2 if i==1 else 0))
        R+=14*sin(g.T*1.4+k)*(1 if i>1 else 1-(t if i==0 else u2))+(20 if i>1 else 0)
        a=1 if i<2 or cue(5)<.02 else 1-.6*cue(5)
        X,Y=520+1.25*R*cos(an) if i>1 else 520+R*cos(an)*(1.15-.15*(t if i==0 else u2)),410+.82*R*sin(an) if i>1 else 410+R*sin(an)*(.86+.14*(t if i==0 else u2))
        dot(X,Y,38 if i<3 else 46,K[i][1],a=a);txt(X,Y,K[i][0],30,navy,b=1,a=a)
    tag(1230,290,'碘化银 AgI',gold,520,cue(3),58)
    tag(1230,410,'只认自己有的',ice,560,cue(5),52)
    tag(1230,520,'银离子，或碘离子',mint,600,cue(6),54)


def s07():
    mv=during(7,8)
    for j,(y,i,n_,s,lab,q) in enumerate([(300,2,'AgNO₃ 多','+','Ag⁺','d9dfe3'),(540,4,'KI 多','−','I⁻','b98be0')]):
        a=.3+.7*cue(i,.5)
        with layer(opacity=a):
            box(430,y-92,1020,184,'1f5f7c',14)
            tag(470,y,'−',ice,60,1,64);tag(1410,y,'＋',ice,60,1,56)
            x=940+(-250 if s=='+' else 250)*mv
            agi(x,y,54)
            c=cue(i,1.2,.3)
            for k in range(8):
                t=2*pi*k/8;R=mix(130,72,c);ion(x+R*cos(t),y+min(1,82/R)*R*sin(t),s,17,c,q if s=='+' else q)
            d=-1 if s=='+' else 1
            arr(x+d*100,y,x+d*(100+90*mv+2),y,gold,15,cue(7))
        tag(240,y-26,n_,ice,360,a,52);tag(240,y+44,'带正电' if s=='+' else '带负电',POS if s=='+' else NEG,360,cue(i+1),48)
    head('同一种碘化银',gold,48,160)


def s08():
    pts=[(360+22*k,400+60*sin(k*.42+g.T*.5)) for k in range(41)]
    path(pts,'c8b48a',18)
    a=cue(4,1.);b=cue(7,1.)
    xl,yl=pts[0];xr,yr=pts[-1]
    f=cue(3,.5);h=cue(6,.5)
    tag(xl-112,yl,'⁻OOC—' if a>.5 else 'HOOC—',NEG if a>.5 else ice,260,1,50)
    tag(xr+110,yr,'—NH₃⁺' if b>.5 else '—NH₂',POS if b>.5 else ice,260,1,50)
    if 0<a:ion(xl-60+30*a,yl-60-130*a,'+',24,1-.3*a,label='H⁺')
    if h>.01:ion(mix(xr+70,xr+60,b),mix(200,yr-66,b),'+',24,1 if b<.98 else 0,label='H⁺')
    tag(400,610,'水偏碱，掉氢',NEG,520,f,52);tag(1200,610,'水偏酸，抓氢',POS,520,h,52)
    tag(400,684,'带负电',NEG,520,cue(5),52);tag(1200,684,'带正电',POS,520,cue(8),52)
    head('蛋白质　·　两头都能变',ice,48,166)


def s09():
    # pH runs from acid to alkaline and then settles at the isoelectric point.
    u=during(1,1);e=cue(2,1.)
    ph=mix(mix(3,6.6,u),m.ISOELECTRIC,e)
    x0,x1,y=260,1340,590
    X=lambda v:x0+(x1-x0)*(v-3)/4
    box(x0,y-11,x1-x0,22,grad(x0,0,x1,0,POS,NEG),11)
    for v in range(3,8):line(X(v),y+16,X(v),y+34,ice,5);tag(X(v),y+68,str(v),g.sub,80,1,42)
    tag(x1+90,y,'pH',ice,120,1,50)
    poly([(X(ph)-26,y-64),(X(ph)+26,y-64),(X(ph),y-20)],gold)
    c=m.net_charge(ph)
    box(260,210,1080,240,'1f5f7c',14);tag(306,330,'−',ice,60,1,70);tag(1294,330,'＋',ice,60,1,60)
    f=max(-1,min(1,(m.ISOELECTRIC-ph)/1.2))
    px=800-300*f+4*sin(g.T*2)
    path([(px-70+14*k,330+20*sin(k*1.1+g.T)) for k in range(11)],'c8b48a',20)
    np=5
    for k in range(np):
        ion(px-64+32*k,288,'+',15,clamp(.55+.9*f));ion(px-64+32*k,374,'−',15,clamp(.55-.9*f))
    if abs(f)>.06:arr(px-(110 if f>0 else -110),330,px-(110 if f>0 else -110)-120*f,330,gold,15)
    tag(960,502,'不动',gold,300,cue(3)*e+.0,56)
    tag(X(4.7),172,'等电点 4.7',gold,520,cue(5),54)
    base('血浆蛋白',g.sub,44,728,cue(4))


def s10():
    t=cue(3,1.);s=92
    for j in range(5):
        for i in range(9):
            x,y=250+s*i,230+s*j
            if i<8:line(x,y,x+s,y,'5d7f8e',5)
            if j<4:line(x,y,x,y+s,'5d7f8e',5)
    for j in range(5):
        for i in range(9):
            x,y=250+s*i,230+s*j
            if (i+j)%2:dot(x,y,17,'d9785f')
            else:
                mid=(i,j)==(4,2)
                if mid:
                    yy=y-170*t
                    with layer(opacity=1-t):dot(x,yy,35,'b7c2c8');txt(x,yy,'3+',32,navy,b=1)
                    with layer(opacity=t):dot(x,y,35,mint);txt(x,y,'2+',32,navy,b=1);glow(x,y,90,mint,.5)
                else:dot(x,y,31,'b7c2c8');txt(x,y,'3+',30,navy,b=1)
    tag(1290,270,'铝　3+','b7c2c8',360,cue(2),58);tag(1290,370,'镁　2+',mint,360,cue(3),58)
    tag(1290,490,'少一份正电',gold,420,cue(4),54)
    b=cue(6)
    for k in range(10):ion(226+92*k-8,668,'−',18,b)
    base('整片带负电　·　同晶置换',NEG,46,730,cue(6))


BANDS=[('γ',.10,NEG),('β',.34,'f2b84b'),('α₂',.53,'e08bb0'),('α₁',.70,'b98be0'),('白蛋白',.95,mint)]


def s11():
    t=during(5,6)
    box(190,300,60,300,'dfe7ea',4);box(1350,300,60,300,'dfe7ea',4)
    for x in (110,1270):
        box(x,470,220,150,'1f5f7c',8);path([(x,420),(x,624),(x+220,624),(x+220,420)],ALLOY,7)
    path([(220,520),(220,330),(300,300),(1300,300),(1380,330),(1380,520)],'efe9d8',70)
    tag(220,210,'−',gold,90,cue(5),72);tag(1380,210,'＋',gold,90,cue(5),64)
    d=cue(4,.5)
    for n_,f,q in BANDS:
        x=mix(400,400+800*f,t)
        box(x-16,272,32,56,q if t>.05 else 'c0504a',8,a=.9*d)
        tag(x,392,n_,q,200,clamp(3*t-2),46)
    tag(800,500,'湿滤纸',ice,400,cue(4),48)
    arr(520,560,1080,560,mint,12,cue(5));
    base('一滴血清，排成五条带',mint,50,712,cue(6))


def s12():
    N=[.55,.42,.30,.22,1.0];C=[1.25,.55,.28,.20,.45]
    for j,(y0,A,n_) in enumerate([(390,N,'健康人'),(650,C,'肝硬变')]):
        a=.25+.75*(cue(1) if not j else cue(5))
        with layer(opacity=a):
            box(330,y0+6,1000,30,'efe9d8',4)
            for (nm,f,q),h in zip(BANDS,A):
                X=370+880*f
                with layer(opacity=min(1,.35+.6*h)):box(X-34,y0+6,68,30,q,4)
            v=cue(2,1.4) if not j else cue(5,1.4)
            pts=[]
            for k in range(261):
                x=330+1000*k/260;s=0
                for (nm,f,q),h in zip(BANDS,A):
                    w=26 if nm!='γ' else 52
                    s+=h*exp(-((x-370-880*f)/w)**2/1.0)
                pts.append((x,y0-140*s))
            path(pts[:max(2,int(261*v))],ice,8)
            tag(180,y0-30,n_,ice,280,1,52)
    for (nm,f,q) in BANDS[::4]:
        x=370+880*f
        tag(x if nm=='γ' else x+10,186,nm,q,260,1,48)
    arr(1400,520,1400,630,red,14,cue(6));tag(1480,576,'少',red,120,cue(6),54)
    arr(536,610,536,500,gold,14,cue(7));tag(606,506,'多',gold,120,cue(7),54)
    base('图 14.16 示意',g.sub,38,728)


def osmosis(x,y,w,h,sign,t,a=1,flow=1.):
    """A porous plug: charged walls, mobile counter-ions, and water that follows."""
    with layer(opacity=a):
        box(x,y,w,h,'1f5f7c',8)
        d=1 if sign=='−' else -1;o='+' if sign=='−' else '−'
        for j in range(3):
            Y=y+h*(j+.5)/3-16;box(x+30,Y,w-60,32,'a9a08c',16)
            for k in range(int((w-90)/46)):
                X=x+56+46*k;line(X-7,Y+16,X+7,Y+16,navy,4)
                if sign=='+':line(X,Y+9,X,Y+23,navy,4)
        for k in range(18):
            j=k%4;u=(.5+.618034*(k//4)+.23*j)%1
            X=x+24+(u*(w-48)+d*flow*t)%(w-48);Y=y+h*j/3
            Y=min(max(Y,y+20),y+h-20);ion(X,Y,o,13)
    return d


def s13():
    w_=during(5,7)
    cx,top,W,hh=520,250,420,220;R=W/2;bend=top+hh
    arc=[(cx-R*cos(pi*k/40),bend+R*sin(pi*k/40)) for k in range(41)]
    full=[(cx-R,top)]+arc+[(cx+R,top)]
    path(full,ALLOY,98);path(full,CLEAR,82)
    # porous plug at the bottom of the bend
    c=cue(2,.8)
    for k in range(64):
        X,Y=scatter(k,cx-96,bend+R-46,192,86);Y-=(X-cx)**2/(2*R)
        dot(mix(X,cx+(X-cx)*2.2,1-c),mix(Y,Y-170+40*sin(k),1-c),11,INK,a=.95)
    tag(cx,bend+R-90,'塞子',INK,260,cue(3),48)
    for X,t_ in ((cx-116,'＋'),(cx+116,'−')):tag(X,bend+70,t_,gold,80,cue(4),60)
    # side capillary with a moving meniscus
    path([(cx+R+34,top+60),(1360,top-20)],ALLOY,46);path([(cx+R+34,top+60),(1360,top-20)],'0b2636',32)
    f=mix(.18,.82,w_);x0,y0,x1,y1=cx+R+34,top+60,1360,top-20
    path([(x0,y0),(mix(x0,x1,f),mix(y0,y1,f))],NEG,28)
    dot(mix(x0,x1,f),mix(y0,y1,f),15,NEG)
    arr(mix(x0,x1,.18),y0+70,mix(x0,x1,max(.2,f)),y0+70-50*f,mint,12,cue(5))
    tag(1180,440,'走的是水',mint,520,cue(5),62)
    tag(1180,540,'颗粒没动',INK,520,cue(3),52)
    tag(1180,660,'电渗　·　图 14.18',g.sub,620,1,44)


def s14():
    for j,(x,s,i,n_,w_) in enumerate([(120,'−',1,'玻璃、棉花','水往负极'),(860,'+',4,'氧化铝','水往正极')]):
        a=.3+.7*cue(i,.5)
        b=cue(i+2,.5)
        d=osmosis(x,250,620,270,s,60*g.T*b,a)
        tag(x+40,212,'＋',gold,80,a,58);tag(x+580,212,'−',gold,80,a,66)
        tag(x+310,212,n_,ice,400,a,50)
        xs=x+310-d*150
        arr(xs,580,xs+d*300,580,NEG,20,b)
        tag(x+310,660,w_,NEG if s=='−' else POS,520,b,56)
    base('塞子上的电反过来，水就掉头',mint,46,728,cue(6))


def meter(x,y,f,a=1,r=92,name='V'):
    with layer(x,y,opacity=a):
        dot(0,0,r,'10303f');dot(0,0,r,ALLOY,7)
        for k in range(7):
            t=pi+pi*k/6;line(.76*r*cos(t),14+.76*r*sin(t),.9*r*cos(t),14+.9*r*sin(t),ice,4)
        t=pi+pi*f;line(0,14,.7*r*cos(t),14+.7*r*sin(t),red,8);dot(0,14,10,red);txt(0,.56*r,name,max(32,.44*r),g.ink,b=1)


def pipe(x,y,w,h,flow,a=1,ions=16):
    with layer(opacity=a):
        box(x,y-16,w,h+32,ALLOY,6);box(x,y,w,h,'1f5f7c')
        for k in range(int(w/56)):
            for Y in (y+12,y+h-12):line(x+22+56*k,Y,x+40+56*k,Y,'ffffff',4)
        for k in range(ions):
            j=k%2;u=(.5+.618034*(k//2)+.3*j)%1
            X=x+14+(u*(w-28)+flow)%(w-28);ion(X,y+38 if j else y+h-38,'+',14)


def s15():
    v=cue(3,.8);f=g.T*190*v
    pipe(260,260,760,130,f)
    arr(90,325,230,325,NEG,26,v);tag(150,240,'压',NEG,160,v,56)
    k=cue(4,1.2)
    meter(1260,320,.08+.72*k+.015*sin(g.T*7)*k)
    path([(300,420),(300,470),(1260,470),(1260,414)],ice,4,.6)
    tag(1260,200,'没接电源',ice,380,cue(2),44)
    b=cue(5);e=cue(7,.6)
    box(260,560,760,70,'7a5a22',10,a=.25+.75*b)
    tag(640,596,'油管',ice,300,b,44)
    sp=cue(6,.3)*(1-e)
    if sp>.05 and sin(g.T*23)>-.3:
        path([(1030,560),(1060,578),(1046,592),(1084,618)],gold,8,sp);glow(1060,590,90,gold,.8*sp)
    line(900,630,900,676,mint,7,e);line(866,676,934,676,mint,7,e);line(880,690,920,690,mint,6,e)
    tag(1250,600,'火花' if e<.5 else '接地，就没了',gold if e<.5 else mint,460,max(cue(6),e),54)
    base('流动电势',g.sub,42,728)


def s16():
    x,y,w,h=560,190,700,450
    box(x-w/2,y,w,h,'7a5a22',16);box(x-w/2,y,w,h,ALLOY,16,7)
    for k in range(20):
        X,Y=scatter(k,x-w/2+50,0,w-100,h-50)
        Y=y+24+(Y+46*g.T)%(h-50)
        dot(X,Y,19,'63b7df');line(X-9,Y,X+9,Y,navy,4)
    t=cue(3,1.6)
    for k in range(8):
        ion(x-w/2+60+83*k,y+h-24,'−',17,t);ion(x-w/2+60+83*k,y+24,'+',17,t)
    arr(x+w/2+50,y+100,x+w/2+50,y+h-80,NEG,16,cue(1))
    path([(x+w/2,y+24),(1250,y+24),(1250,300)],ice,4,.7);path([(x+w/2,y+h-24),(1250,y+h-24),(1250,484)],ice,4,.7)
    meter(1250,392,.08+.84*t,1,92)
    tag(1420,392,'危险',red,200,cue(4),60)
    base('沉降电势　·　水滴在油里',g.sub,44,712)


def s17():
    C=[(430,330,3,'电 → 颗粒走','电泳'),(1170,330,4,'电 → 水走','电渗'),(430,580,6,'颗粒沉 → 电','沉降电势'),(1170,580,5,'水流 → 电','流动电势')]
    for k,(x,y,i,n_,nm) in enumerate(C):
        a=.25+.75*cue(i,.5);d=(g.T*70*cue(i,.5))
        with layer(opacity=a):
            box(x-330,y-104,660,208,'123a4c',16)
            if k==0:
                X=x-170+d%220;grain(X,y+24,40);arr(X+52,y+24,X+120,y+24,gold,12)
            elif k==1:
                pipe(x-280,y-12,370,100,d,1,10);arr(x+110,y+38,x+190,y+38,NEG,14)
            elif k==2:
                for q in range(4):grain(x-220+74*q,y-16+(d*.7+37*q)%90,21,n=5)
                meter(x+200,y+34,.1+.75*cue(i,1.),1,58)
            else:
                pipe(x-290,y-12,350,100,d*2,1,10);meter(x+200,y+34,.1+.75*cue(i,1.),1,58)
            tag(x-80,y-70,nm,[gold,NEG,GRAPE,mint][k],460,1,50)
            if k<2:txt(x+255,y+30,'⚡' if 0 else '通电',40,gold,b=1)
    head('上排，电推着走　·　下排，走出了电',ice,46,166,cue(2))


def s18():
    d=52*during(3,4)
    utube(620,270,360,210,110-d,110+d)
    dash(340,304,900,304,'ffffff',5,cue(5))
    dash(400,370,840,370,gold,4,.6)
    arr(890,366,890,360-d,mint,12,cue(3));arr(350,374,350,380+d,red,12,cue(4))
    tag(1230,304,'水面一样高',ice,480,cue(6),54)
    tag(1230,430,'颜料爬向正极',mint,560,cue(3),54)
    X=1120+120*during(2,4);grain(X,560,52,cue(2));arr(X+66,560,X+150,560,mint,14,cue(2))
    tag(1230,680,'水没动，动的是颜料',gold,600,cue(5),50)


def s19():
    x,y=740,410
    box(150,200,1180,430,'31566a',18);box(150,200,1180,430,ALLOY,18,7)
    t=cue(6,2.,-.2);c=cue(7,1.)
    # car door outline with a slit
    P=[(520,560),(520,400),(640,270),(960,270),(960,560)]
    poly(P,'8f9ba1');W=[(600,398),(662,316),(900,316),(900,398)];poly(W,'31566a')
    box(700,440,200,18,'20323c',6)
    def edge(u,poly_):
        Q=poly_+poly_[:1];L=[hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(Q,Q[1:])];s=u*sum(L)
        for (a,b),l in zip(zip(Q,Q[1:]),L):
            if s<=l:return mix(a[0],b[0],s/l),mix(a[1],b[1],s/l)
            s-=l
        return Q[0]
    S=[edge(k/56,P) for k in range(56)]+[edge(k/26,W) for k in range(26)]+[(708+12*k,449) for k in range(16)]
    for k,(X,Y) in enumerate(S):
        slit=k>=82;u=ease(clamp(1.4*(c if slit else t)-.4*((k*7)%10)/10))
        A,B=scatter(k,180,226,1120,380)
        if 490<A<990:A=A-340 if k%2 else A+340
        dot(mix(A+8*sin(g.T*2+k),X,u),mix(B+6*cos(g.T*1.7+k),Y,u),11 if not slit else 9,'d4503c')
    line(740,150,740,272,gold,7,cue(4));tag(870,166,'−',gold,80,cue(4),70)
    box(196,170,16,420,'dfe7ea',4);tag(240,166,'＋',gold,80,cue(5),58)
    tag(1460,330,'表面',ice,220,cue(6),50);tag(1460,430,'缝里',mint,220,cue(7),50)
    base('电泳涂漆　·　这里画的是带正电的漆',g.sub,42,706)


def s20():
    a=cue(2,1.);f=cue(1,.5)
    for y,n_,tint in ((300,'盐少',.06),(540,'盐多',.34)):
        box(330,y-62,800,124,'1f5f7c',12)
        with layer(opacity=tint if y<400 else tint*a):box(330,y-62,800,124,'bfe6ef',12)
        box(330,y-62,800,124,ALLOY,12,6)
        box(420,y-54,40,108,INK,10)
        for x in (350,1110):box(x-9,y-82,18,128,'dfe7ea',4)
        tag(190,y,n_,ice,240,1,54)
        qmark(780,y,92,cue(4))
        arr(480,y,640,y,mint,14,cue(4))
    for k in range(26):
        u=clamp(1.6*cue(1,1.6)-.6*k/26);X,_=scatter(k,480,0,600,1)
        if 0<u<1:box(X,390+130*u,14,14,'ffffff',2)
    b=cue(3,1.)
    meter(1330,300,.1,name='A');meter(1330,540,.1+.75*b+.012*sin(g.T*6),name='A')
    tag(1330,420,'电流',g.sub,240,1,42)
    base('下一集　·　双电层',mint,50,716,cue(-1))


def poster():
    utube(1170,300,300,210,60,190,60)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
