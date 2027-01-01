"""第 142 集（§14.6 双电层理论和 ζ 电势）原创动画。请从本集目录运行，每镜只用镜内时间。"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from lesson import *
import model as m

PAPER_SHOTS = {3}
INK, INKD, POS, NEG = '4f86e8', '2b55ab', 'f0876a', '8fd3ee'


def arr(x,y,X,Y,q,w=6,a=1):
    """Arrow whose head grows with its weight."""
    L=hypot(X-x,Y-y)
    if a<.02 or L<2:return
    H=min(L,10+2.2*w);u,v=(X-x)/L,(Y-y)/L;B=H*.62
    with layer(opacity=a):
        line(x,y,X-u*H*.8,Y-v*H*.8,q,w)
        poly([(X,Y),(X-u*H-v*B,Y-v*H+u*B),(X-u*H+v*B,Y-v*H-u*B)],q)


def ion(x,y,s='+',r=17,a=1,q=None):
    with layer(opacity=a):
        dot(x,y,r,q or (POS if s!='−' else NEG))
        k=r*.52
        if len(s)>1:txt(x,y,s,r*1.25,'ffffff',b=1)
        else:
            line(x-k,y,x+k,y,navy if s=='−' else 'ffffff',4)
            if s=='+':line(x,y-k,x,y+k,'ffffff',4)


def grain(x,y,r,a=1,n=None,sign='−'):
    """A pigment grain with its surface charges."""
    with layer(opacity=a):
        dot(x,y,r,INK);dot(x,y,r,INKD,4);dot(x-r*.3,y-r*.32,r*.15,'d8e6ff',a=.8)
        n=n if n is not None else max(6,int(r/8))
        for k in range(n):
            t=2*pi*k/n
            X,Y=x+.78*r*cos(t),y+.78*r*sin(t);c=max(7,r*.09)
            line(X-c,Y,X+c,Y,'ffffff',4)
            if sign=='+':line(X,Y-c,X,Y+c,'ffffff',4)


def cloud(x,y,r,L,n=34,a=1,dx=0.,seed=0.):
    """Counter-ions, dense near the surface. `L` is the cloud thickness in pixels."""
    with layer(opacity=a):
        for j in range(5):
            with layer(opacity=.08):dot(x+dx,y,r+L*2*(j+1)/5,POS)
        for k in range(n):
            u=(.5+.7548777*k)%1;t=2*pi*k*.381966+seed
            R=r+20-L*log(1-.9*u)+3*sin(g.T*2.1+k)
            ion(x+dx+R*cos(t),y+R*sin(t),r=13)


def lane(y,x0,x1,tint,pos,q=1.,a=1):
    """A thin trough with a pigment band that moves from the start line."""
    with layer(opacity=a):
        box(x0,y-62,x1-x0,124,'1f5f7c',12)
        with layer(opacity=tint):box(x0,y-62,x1-x0,124,'bfe6ef',12)
        box(x0,y-62,x1-x0,124,ALLOY,12,6)
        for x,s in ((x0+20,'−'),(x1-20,'+')):box(x-9,y-82,18,128,'dfe7ea',4)
        xs=x0+130
        dash(xs,y-56,xs,y+56,ice,4,.8)
        if q>0:
            with layer(opacity=q):
                for j in range(5):
                    with layer(opacity=.34):box(xs-26+pos-7*j+14,y-54,40+7*j-14,108,INK,10)


def troughs(pos,cover_=0.,q=1.):
    for y,t,n_ in ((300,.06,'盐少'),(540,.34,'盐多 100 倍')):
        lane(y,360,1480,t,pos[0 if y<400 else 1],q)
        tag(190,y,n_,ice,300,1,48)
        if cover_>.02:
            with layer(opacity=cover_):
                box(560,y-54,870,108,'17384b',8);qmark(990,y,84)


def s01():
    v=cue(6,.4)
    drop=cue(2,.6)
    troughs((90*cue(6,1.6),90*cue(6,1.6)),cue(7,.5),max(.01,drop))
    for j,(y,i,n) in enumerate([(300,3,1),(540,5,16)]):
        p=cue(i,1.3)
        for k in range(n):
            u=clamp(1.6*p-.6*k/n);X=640+46*k if n>1 else 800
            if 0<u<1:box(X,y-130+150*u,13,13,'ffffff',2,a=1-max(0,u-.8)*5)
    head('同样的颜料　·　同样的电压',ice,48,160)
    base('通电，颜料往正极跑',gold,46,690,v)


def dial(x,y,f,name,a=1):
    with layer(x,y,opacity=a):
        dot(0,0,118,'10303f');dot(0,0,118,ALLOY,7)
        for k in range(7):
            t=pi+pi*k/6;line(92*cos(t),18+92*sin(t),106*cos(t),18+106*sin(t),ice,4)
        t=pi+pi*f;line(0,18,84*cos(t),18+84*sin(t),red,8);dot(0,18,11,red)
        txt(0,74,'电流',38,g.sub)
    tag(x,y+164,name,ice,360,a,48)


def s02():
    a=cue(2,1.2)
    dial(260,380,.07+.01*sin(g.T*5),'盐少');dial(600,380,mix(.07,.86,a)+.012*sin(g.T*6),'盐多')
    for j,(y,n_,i,L) in enumerate([(320,'更快？',3,380),(500,'更慢？',4,150)]):
        b=cue(i,.7)
        grain(910,y,52,.3+.7*b)
        arr(985,y,985+L*b,y,gold if not j else mint,16,b)
        tag(985+L+120,y,n_,gold if not j else mint,260,b,56)
    base('盐水导电好，颜料呢',ice,48,690)


def s03():
    def right():
        b=cue(3,.8);c=cue(5,1.4)
        grain(1130,400,105,n=max(0,int(12*b)))
        for k in range(20):
            t=2*pi*k*.381966;R0=230+40*((k*7)%5)/5;R=148+50*((k*3)%7)/7
            r=mix(R0,R,c);ion(1130+r*cos(t),400+.86*r*sin(t)+4*sin(g.T*2+k),'+',18)
    signpost('§14.6','双电层','第六版下册　第 459–463 页','把什么拉过来？',right)


def wall(x,y0,y1,n=9,a=1,q=INK):
    with layer(opacity=a):
        box(x-90,y0,90,y1-y0,q,4)
        for k in range(n):
            y=y0+(y1-y0)*(k+.5)/n;line(x-34,y,x-12,y,'ffffff',5)


def s04():
    for j,(x,i,n_) in enumerate([(430,2,'粘上一种离子'),(1170,4,'掉下一种离子')]):
        a=cue(i,1.4,0.);b=.35+.65*cue(i,.5)
        with layer(opacity=b):
            box(x-250,520,500,110,INK,8);line(x-250,520,x+250,520,ice,5)
            for k in range(6):
                X=x-200+80*k;u=ease(clamp(1.6*a-.1*k))
                if not j:
                    ion(X+10*sin(g.T+k)*(1-u),mix(230+34*((k*5)%4),500,u),'−',20)
                    ion(X+38,250+60*((k*3)%4)+5*sin(g.T*1.4+k),'+',20,.75)
                else:
                    line(X-12,552,X+12,552,'ffffff',5)
                    ion(X+12*sin(g.T+k)*u,mix(518,240+42*((k*5)%4),u),'+',20)
            tag(x,680,n_,mint if not j else gold,560,1,54)
    head('表面带负电　·　两个来路',ice,48,160)


def ions_wall(x,y0,y1,t,L,n=27,r=18,seed=0):
    """t=0: one tidy layer. t=1: a cloud with an exponential fall-off."""
    for k in range(n):
        Y0=y0+(y1-y0)*(k+.5)/n if n<12 else y0+(y1-y0)*((k%9)+.5)/9
        X0=x+r+2
        u=(.5+.7548777*k)%1;v=(.5+.5698403*k)%1
        X1=x+r+4-L*log(1-.93*u);Y1=y0+20+(y1-y0-40)*v
        ion(mix(X0,X1,t)+7*t*sin(g.T*2+k),mix(Y0,Y1,t)+7*t*cos(g.T*1.7+k),'+',r,1 if k<9 or t>.02 else 0)


def s05():
    wall(330,200,630)
    t=cue(2,1.)
    for k in range(9):
        u=ease(clamp(1.5*t-.5*k/9))
        ion(mix(600+30*((k*4)%5),352,u),200+430*(k+.5)/9,'+',20)
    b=cue(4)
    if b>.02:
        line(376,210,376,620,POS,8,b);tag(490,420,'电容',POS,200,b,48)
    c=cue(5,1.)
    x0,y0=880,600
    arr(x0,y0,x0,220,g.sub,5);line(x0,y0,1450,y0,g.sub,5)
    txt(x0+22,232,'电势',40,g.sub,-1,1);txt(1450,y0+44,'离表面多远',40,g.sub,1,1)
    if c>.01:
        p=[(x0,290),(x0+90,y0),(1420,y0)];n=c*2
        pts=[p[0]];pts.append((mix(p[0][0],p[1][0],min(1,n)),mix(p[0][1],p[1][1],min(1,n))))
        if n>1:pts.append((mix(p[1][0],p[2][0],n-1),y0))
        path(pts,mint,11)
    tag(1180,420,'一下就到零',mint,460,cue(6),54)
    base('图 14.19(a)　·　亥姆霍兹，1879',g.sub,42,706)


def s06():
    wall(330,200,640)
    t=cue(3,1.6,.2)
    with layer(opacity=t*.6):
        box(330,200,900,440,grad(330,0,1230,0,'8a4636','0d2b3c'),0)
    ions_wall(330,200,640,t,190)
    a,b=cue(2)*(1-cue(5)),cue(3)*(1-cue(5))
    arr(1290,300,1060,300,INK,18,a);tag(1430,300,'电，往里拉',ice,300,a,46)
    arr(1060,520,1290,520,gold,18,b);tag(1430,520,'热，往外推',gold,300,b,46)
    tag(1330,410,'一团云',POS,300,cue(5),68)
    base('图 14.19(b)　·　越靠近越密',g.sub,44,706,cue(4))


def curve(x0,y0,w,h,L,v=1.,q=mint,wd=10):
    pts=[(x0+w*k/120,y0-h*exp(-(w*k/120)/L)) for k in range(121)]
    path(pts[:max(2,int(121*v))],q,wd)


def plot(x0,y0,w,h):
    arr(x0,y0,x0,y0-h-60,g.sub,5);line(x0,y0,x0+w,y0,g.sub,5)
    txt(x0+22,y0-h-46,'电势',40,g.sub,-1,1)


def s07():
    x0,y0,w,h,L=260,620,1120,350,290
    wall(x0,y0-h-30,y0,7);plot(x0,y0,w,h)
    curve(x0,y0,w,h,L,cue(3,1.2))
    t=(during(4,5)+during(6,7))*L+ease(clamp(2*cue(7,1.8)-1))*L
    X=x0+t;Y=y0-h*exp(-t/L)
    a=cue(2)
    line(X,Y-16,X,230,ice,7,a);dot(X,Y,19,gold,a=a)
    for k,(i,p) in enumerate([(5,'37%'),(7,'14%'),(7,'5%')]):
        b=cue(i,.5) if k<2 else clamp(2*cue(7,1.8)-1)
        x=x0+L*(k+1);y=y0-h*exp(-(k+1))
        dash(x,y0,x,y,gold,5,b);tag(x+74,y-58,p,gold,220,b,62)
        line(x0+L*k+8,y0+34,x0+L*(k+1)-8,y0+34,blue,9,b);tag(x-L/2,y0+74,'一段',blue,200,b,42)


def s08():
    wall(250,210,620)
    px=78
    for j,(y,c,i,q) in enumerate([(310,1,4,mint),(520,100,6,gold)]):
        a=cue(i,1.);d=m.debye_nm(c)
        with layer(opacity=.25+.75*cue(i-1,.5)):
            for k in range(4):
                with layer(opacity=.22):box(250,y-64,px*d*(.4+.6*a)*(k+1)/4,128,q,4)
            tag(1270 if not j else 760,y-22,f'{d:.1f} nm' if not j else f'{d:.2f} nm',q,420,a,76)
            tag(1270 if not j else 760,y+48,f'盐 {c} mmol/L',ice,460,1,44)
        line(250,y+70,250+px*d,y+70,q,8,a)
    for k in range(11):line(250+px*k,620,250+px*k,636 if k%5 else 646,ice,4);(k%5==0) and tag(250+px*k,672,f'{k}' if k<10 else '10 nm',g.sub,160,1,40)
    line(250,620,250+px*10,620,ice,5)
    base('浓 100 倍，薄 10 倍',mint,48,728,cue(-1))


def s09():
    for j,(x,n,L) in enumerate([(190,16,230),(930,46,40)]):
        wall(x,200,620,7)
        box(x,200,520,420,ALLOY,6,5)
        near=cue(4,1.) if j else cue(3,1.)
        pairs=[]
        for k in range(n):
            X,Y=scatter(k+3*j,x+30,222,460,376)
            # The seven ions needed to cancel the wall light up.
            pairs.append((X,Y,k))
        pairs.sort()
        need={k for _,_,k in pairs[:7]}
        for X,Y,k in pairs:
            hot=k in need
            ion(X+5*sin(g.T*1.8+k),Y+5*cos(g.T*1.5+k),'+',19 if hot and near>.3 else 16,1 if hot else .42,POS if hot and near>.3 else '9c7468')
        e=pairs[6][0]+28
        dash(e,206,e,614,gold,7,near)
        tag(x+260,664,'盐少，要伸很远' if not j else '盐多，近处就够',ice if not j else gold,560,cue(3 if not j else 4),50)
    head('一样的表面，一样多的负电',ice,48,158)


def hydrated(x,y,a=1,r=24):
    with layer(opacity=a):
        for k in range(6):
            t=2*pi*k/6+.3*sin(g.T+x);X,Y=x+(r+13)*cos(t),y+(r+13)*sin(t)
            dot(X,Y,11,'7fc6e6')
        ion(x,y,'+',r)


def s10():
    wall(330,200,640,7)
    b=cue(2,.8)
    for k in range(7):hydrated(376,200+440*(k+.5)/7,.35+.65*b)
    for k in range(16):
        u=(.5+.7548777*k)%1;v=(.5+.5698403*k)%1
        ion(480-170*log(1-.93*u)+9*sin(g.T*1.8+k),226+390*v+9*cos(g.T*1.5+k),'+',20,.9)
    dash(428,186,428,654,gold,7,cue(4))
    tag(1290,290,'紧密层',gold,420,cue(4),64);tag(1290,366,'贴死，拖着水',ice,420,cue(3),46)
    arr(1120,300,452,216,gold,5,cue(4)*.7)
    tag(1290,520,'散开的云',POS,420,cue(5),64)
    base('图 14.20(a)　·　斯特恩',g.sub,42,706)


def s11():
    t=during(2,4)
    x,y=mix(900,690,t),410
    sep=150*during(4,5)
    for k in range(26):
        u=(.5+.7548777*k)%1;a_=2*pi*k*.381966
        R=196-62*log(1-.85*u)
        ion(x+sep*1.4+R*cos(a_)+5*sin(g.T*2+k),y+.82*R*sin(a_),'+',17,.85)
    for k in range(12):
        a_=2*pi*k/12;hydrated(x+142*cos(a_),y+142*sin(a_),1,15)
    grain(x,y,106)
    c=cue(5)
    if c>.02:
        for k in range(30):
            a_=2*pi*k/30;a2=a_+.13
            line(x+180*cos(a_),y+180*sin(a_),x+180*cos(a2),y+180*sin(a2),gold,8,c)
    arr(x-200,y,x-200-130*max(.05,t),y,mint,16,cue(2));arr(x+330+sep,y,x+450+sep,y,POS,16,cue(4))
    tag(190,230,'＋',gold,120,cue(1),76);tag(1410,230,'−',gold,120,cue(1),90)
    tag(x,206-20,'滑动面',gold,360,cue(6),58)
    base('里面的一起走，外面的往回走',mint,48,700,cue(4))


def s12():
    x0,y0,w,h,L=380,620,980,350,330
    wall(x0,y0-h-30,y0,7);plot(x0,y0,w,h);curve(x0,y0,w,h,L)
    s=120;zx=x0+s;zy=y0-h*exp(-s/L)
    a=cue(1);dash(zx,y0,zx,210,gold,6,a);tag(zx+40,y0+48,'滑动面',gold,300,a,48)
    b=cue(2)
    arr(x0+34,y0-h,x0+34,zy,red,8,b)
    c=cue(3)
    arr(zx+30,y0-4,zx+30,zy+8,gold,11,c)
    tag(zx+96,y0-72,'ζ',gold,110,cue(5),96)
    tag(1190,300,'表面电势',ice,420,1,48);line(x0,y0-h,1040,y0-h,ice,3,.5)
    tag(1190,420,'跑起来亮出的电',gold,520,cue(4),50)
    base('图 14.20(b)',g.sub,42,722)


def s13():
    x0,y0,w,h=380,610,1000,360
    px=230
    wall(x0,y0-h-30,y0,7);plot(x0,y0,w,h)
    for c,q,i,n_,yy in ((1,mint,3,'盐少',0),(100,gold,5,'盐多',0)):
        L=m.debye_nm(c)*px;a=cue(i,1.)
        if a>.01:curve(x0,y0,w,h,L,a,q)
        b=cue(i+1,.5) if c==1 else cue(7,.5)
        f=m.left(m.SLIP,c);Y=y0-h*f
        dot(x0+px,Y,19,q,a=b);tag(x0+px+(270 if c==1 else 210),Y-(54 if c==1 else 20),f'{n_}　{100*f:.0f}%',q,440,b,62)
    dash(x0+px,y0,x0+px,216,ice,5,cue(2));tag(x0+px,y0+48,'滑动面　1 nm',ice,440,cue(2),46)
    dot(x0,y0-h,17,'ffffff');
    base('示例　·　滑动面取 1 nm',g.sub,42,722)


def s14():
    t=during(4,6)
    for y,f,q,n_ in ((310,m.left(1,1),mint,'盐少'),(520,m.left(1,100),gold,'盐多')):
        line(200,y+78,1440,y+78,'35566a',5)
        x=330+t*720*f
        line(330,y,x,y,q,8,.45)
        grain(x,y,64)
        arr(x+80,y,x+80+230*f*cue(3,.8),y,q,18,cue(3))
        tag(150,y,n_,ice,200,1,48)
    head('电场的推力，看滑动面上剩多少',ice,48,166,cue(2))
    tag(800,690,'剩得少，推得轻',gold,700,cue(5),54)


def s15():
    a=cue(2,.5)
    box(120,200,1360,420,'1f5f7c',16);box(120,200,1360,420,ALLOY,16,6)
    tag(160,410,'−',ice,60,1,70);tag(1440,410,'＋',ice,60,1,60)
    for k in range(44):
        s='+' if k%2 else '−'
        j=k//2;v=(.5+.5698403*j+.31*(k%2))%1;u=(.5+.7548777*j+.47*(k%2))%1
        sp=90 if s=='−' else -70
        X=210+(1180*u+sp*g.T)%1180;Y=230+360*v
        ion(X,Y,s,17,.35+.65*a)
    for k in range(3):grain(430+300*k+13*g.T,300+100*((k*2)%3),44)
    head('电流靠小离子搬',NEG,52,158,a)
    base('电流大，不等于颜料快',gold,52,690,cue(5))


def s16():
    wall(250,200,620,7)
    t=cue(2,1.5)
    for k in range(9):
        u=ease(clamp(1.5*t-.5*k/9))
        ion(mix(620+40*((k*3)%5),290,u),200+420*(k+.5)/9,'3+',25,1,GRAPE)
    x0,y0,w,h=800,420,560,190
    arr(x0,620,x0,206,g.sub,5);line(x0,y0,x0+w,y0,g.sub,5);txt(x0+20,222,'表面电势',38,g.sub,-1,1)
    f=cue(3,1.2)
    pts=[]
    for k in range(101):
        s=k/100;plain=exp(-3*s);over=exp(-16*s)-1.15*(exp(-3.6*s)-exp(-16*s))
        pts.append((x0+w*s,y0-h*mix(plain,over,f)))
    path(pts,mix_color(f),10)
    sx=x0+80;dash(sx,620,sx,230,gold,5,.8);tag(sx+30,656,'滑动面',gold,260,1,44)
    txt(x0+w+30,y0,'0',40,g.sub)
    b=cue(4,.8)
    gx=1250;gy=566
    grain(gx,gy,46,1,8,'+' if f>.6 else '−')
    d=mix(1,-1,b)
    arr(gx+62*d,gy,gx+(62+100*abs(d))*d,gy,red if b>.5 else mint,13)
    tag(430,686,'塞进太多，正负翻过来',GRAPE,760,cue(3),50)
    tag(1250,686,'掉头',red,260,cue(4),56)
    base('图 14.21(b)',g.sub,38,734)


def mix_color(f):return mint if f<.5 else red


def s17():
    y0,y1=230,520
    for y,h in ((y0-60,60),(y1,60)):
        box(260,y,1080,h,'7d6a52',6)
        for k in range(22):
            X=284+48*k;yy=y+(h-16 if y<300 else 16);line(X-8,yy,X+8,yy,'ffffff',4)
    box(260,y0,1080,y1-y0,'1f5f7c')
    sp=cue(3,.8)
    for k in range(34):
        j=k//2;u=(.5+.7548777*j+.4*(k%2))%1;v=(.5+.5698403*j)%1
        # Ions crowd near both walls.
        d=26+46*(-log(1-.9*v));Y=y0+d if k%2 else y1-d
        Y=min(max(Y,y0+22),y1-22)
        X=280+(1040*u+120*during(3,6)*5*sp)%1040
        ion(X,Y,'+',16)
    for k in range(5):
        X=330+(210*k+120*during(3,6)*5)%1000
        arr(X,375,X+90,375,NEG,13,sp)
    a=cue(4)
    for x,s in ((210,'＋'),(1390,'−')):box(x-14,160,28,430,'dfe7ea',5,a=.3+.7*a);tag(x,640,s,gold,100,a,68)
    h=150*during(5,6)
    glass=[(1440,430),(1440,600),(1560,600),(1560,430)]
    if h>2:
        with layer(opacity=.7):box(1446,596-h,108,h,'5db4dc',4)
    path(glass,ALLOY,6)
    tag(800,640,'固体不动，水往负极走',mint,800,cue(3),52)
    base('湿泥脱水　·　电渗，图 14.22',g.sub,44,722,cue(4))


def s18():
    r=during(4,5) if cue(5,.2)<.01 else 1
    d1=m.travel_mm(m.SURFACE*m.left(1,1));d2=m.travel_mm(m.SURFACE*m.left(1,100))
    k=58
    troughs((d1*k*r,d2*k*r))
    for y,d,i,q in ((300,d1,5,mint),(540,d2,6,gold)):
        a=cue(i,.5);x=360+130
        line(x,y+92,x+d*k,y+92,q,8,a);tag(x+d*k+150,y+94,f'{d:.1f} mm',q,260,a,54)
    head('同样的颜料　·　1 V/cm　·　1 小时',ice,46,160)
    base('按示例电势估算　·　25 ℃ 恒温',g.sub,42,712)


def s19():
    t=during(2,3)
    x,y=540,410
    L=mix(74,16,t)
    cloud(x,y,120,L,40);grain(x,y,120,n=14)
    f=mix(m.left(1,1),m.left(1,100),t)
    bar(1010,380,420,56,f,gold);tag(1220,330,'外面看得见的电',ice,560,1,48)
    bar(1010,560,420,56,1,INK);tag(1220,510,'颜料自己的电',ice,560,1,48)
    tag(1220,660,'没变少',mint,400,cue(1),54)
    base('条件　·　温度一样，还没抱团',g.sub,44,728,cue(4))


def s20():
    t=during(1,3)
    gap=mix(250,150,t);L=mix(60,12,t)
    for s in (-1,1):cloud(400+s*gap,380,84,L,22,seed=s)
    for s in (-1,1):grain(400+s*gap,380,84)
    tag(400,610,'推力伸不远了',gold,620,cue(3),54)
    for x,n_,i in ((1010,'加清水',5),(1330,'加盐水',6)):
        a=.15+.85*cue(4)
        with layer(opacity=a):
            box(x-112,330,224,250,'e0ab84',10)
            path([(x-122,270),(x-122,580),(x-108,592),(x+108,592),(x+122,580),(x+122,270)],ALLOY,8)
        tag(x,636,n_,ice,300,cue(i),50)
    qmark(1170,210,110,cue(-1))
    base('下一集　·　溶胶的稳定',mint,50,722,cue(-1))


def poster():
    cloud(930,420,86,58,26);grain(930,420,86);cloud(1320,420,86,12,26);grain(1320,420,86)
    arr(820,600,1080,600,mint,18);arr(1260,600,1370,600,gold,18)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
