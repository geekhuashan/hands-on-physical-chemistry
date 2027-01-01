"""第 140 集（§14.4 溶胶的光学性质）原创动画。请从本集目录运行，每镜只用镜内时间。"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from lesson import *
import model as m

PAPER_SHOTS = {3}
BEAM, BLUEL, ORANGEL, PIG, WAT = 'fff2b8', '86b8ff', 'ffa04d', 'f3ead2', '1b516b'


def arr(x,y,X,Y,q,w=6,a=1):
    """Arrow whose head grows with its weight."""
    L=hypot(X-x,Y-y)
    if a<.02 or L<2:return
    H=min(L,10+2.2*w);u,v=(X-x)/L,(Y-y)/L;B=H*.62
    with layer(opacity=a):
        line(x,y,X-u*H*.8,Y-v*H*.8,q,w)
        poly([(X,Y),(X-u*H-v*B,Y-v*H+u*B),(X-u*H+v*B,Y-v*H-u*B)],q)


def torch(x,y,on=1.):
    box(x-130,y-26,92,52,'8fa3ac',8);poly([(x-40,y-26),(x,y-44),(x,y+44),(x-40,y+26)],'b9c8ce')
    if on>.02:
        with layer(opacity=on):box(x-4,y-40,10,80,BEAM,4)


def ray(x0,x1,y,h0,h1,q,a,core=True):
    """A soft beam; edges fade because thin strips are stacked."""
    if a<.01:return
    for k in range(5):
        f=1-.17*k
        with layer(opacity=a*(.16+.07*k)):poly([(x0,y-h0*f),(x1,y-h1*f),(x1,y+h1*f),(x0,y+h0*f)],q)


def cup(x,y,w,h,a=1,water_=WAT,level=.82):
    """Glass with its base centre at (x, y)."""
    with layer(opacity=a):
        top=y-h*level
        box(x-w/2+8,top,w-16,h*level-6,water_,14)
        line(x-w/2+10,top,x+w/2-10,top,ice,5,.8)
        path([(x-w/2,y-h),(x-w/2,y-10),(x-w/2+14,y),(x+w/2-14,y),(x+w/2,y-10),(x+w/2,y-h)],ALLOY,8)


def grain(x,y,r,a=1,q=None):
    dot(x,y,r,q or PIG,a=a);dot(x,y,r,'b9a878',3,a=a)
    if r>12:dot(x-r*.3,y-r*.34,r*.15,'ffffff',a=.8*a)


def eye(x,y,s=1.,a=1,turn=0.):
    with layer(x,y,s,turn,opacity=a):
        up=[(-70+7*k,-38*sin(pi*k/20)) for k in range(21)]
        lo=[(70-7*k,34*sin(pi*k/20)) for k in range(21)]
        poly(up+lo,'f4f7f5');path(up+lo+up[:1],'20323c',6);dot(0,0,26,'3b7c9c');dot(0,0,12,'0b1c26')


def rings(x,y,q,a=1,rmax=130,n=3,sp=.7,w=5):
    for k in range(n):
        u=(g.T*sp+k/n)%1
        if a*(1-u)>.02:dot(x,y,14+rmax*u,q,w,a=a*(1-u))


def pair(beam=0.,light=0.,dark=0.):
    """Both cups, with the torches on the left of each."""
    for x in (480,1200):
        cup(x,620,400,360)
        torch(x-226,440,light)
    if light>.02:
        for x in (480,1200):ray(x-218,x-198,440,40,40,BEAM,light)
    if beam>.02:
        ray(1008,1392,440,40,24,BEAM,beam)
        for k in range(34):
            X,Y=scatter(k,1014,414,372,52);dot(X+3*sin(g.T*3+k),Y+3*cos(g.T*2.6+k),3.5,'ffffff',a=beam*.9)


def s01():
    pair(0,cue(4,.5))
    a,b=cue(2,1.6),cue(3,.9)
    for k in range(30):
        u=clamp(1.7*a-.7*k/30);X,_=scatter(k,420,0,120,1)
        if 0<u<1:box(X,210+370*u,15,15,'ffffff',2,a=min(1,3*(1-u)))
    if 0<b<1:droplet(1200,210+150*min(1,1.4*b),17,'fffaf0')
    if 0<a<.3:
        with layer(opacity=1-3*a):poly([(360,186),(560,186),(530,214),(390,214)],'c9d6da');line(560,190,700,160,'c9d6da',12)
    c=cue(5,.5)
    if c>.02:
        with layer(opacity=c):
            for x in (480,1200):box(x-186,334,372,278,'17384b',12);qmark(x,466,130)
    tag(480,664,'一大勺糖',ice,460,cue(2,.5),54);tag(1200,664,'一滴奶',ice,460,cue(3,.5),54)
    head('一样的清水，一样的手电',ice,46,156)


def s02():
    f=cue(3,1.)
    torch(260,330,1)
    box(270,290,int(1100*f)+1,80,BEAM,4,a=.5);ray(270,270+1100*f,330,40,40,BEAM,.9)
    dash(800,390,800,540,gold,6,cue(4))
    eye(800,600,1.2)
    qmark(890,470,100,cue(5,.4))
    tag(330,540,'糖，一大勺',ice,420,cue(1),52);tag(330,620,'奶，一滴',ice,420,cue(2),52)
    tag(1290,560,'光没对着你',gold,480,cue(4),56)


def s03():
    def right():
        f=during(2,2)
        ray(900,900+480*f,400,26,26,'f0b429',.9)
        t=cue(3,.8)
        for k in range(7):
            x=940+66*k
            dot(x,400+14*((k*3)%3-1),11,'b88a1e')
            for s in (-1,1):
                L=90*t*(.6+.4*sin(g.T*3+k))
                arr(x,400+s*34,x+20*s*((k%3)-1),400+s*(34+L),'d99a2b',6,t)
        eye(1130,600,.8,1)
    signpost('§14.4','溶胶的光学性质','第六版下册　第 450–454 页','什么时候拐出来？',right)


def s04():
    d=cue(1,.6)
    b=cue(6,.8)
    cv=1-cue(2,.5)
    pair(b,1)
    if d>.01:
        with layer(opacity=.72*d):
            box(0,112,1600,660,'020a10')
    if b>.01:
        ray(1008,1392,440,40,24,BEAM,b)
        for k in range(40):
            X,Y=scatter(k,1014,412,372,54);dot(X+3*sin(g.T*3+k),Y+3*cos(g.T*2.6+k),4,'ffffff',a=b)
    if cv>.02:
        with layer(opacity=cv):
            for x in (480,1200):box(x-186,334,372,278,'17384b',12);qmark(x,466,130)
    tag(480,664,'糖水　·　溶液',ice,520,cue(4),54);tag(1200,664,'奶　·　溶胶',BEAM,520,cue(6),54)
    tag(480,470,'黑的',g.sub,200,cue(4),52)
    base('丁达尔效应',mint,54,726,cue(7))


def wavefront(x0,x1,y,h,q,a=1,lam=54,sp=90,until=None):
    """Straight wave crests travelling to the right."""
    n=int((x1-x0)/lam)+1
    for k in range(n):
        x=x0+(k*lam+sp*g.T)%(n*lam)
        if x<x1:line(x,y-h,x,y+h,q,5,a*(.5 if until is None else .5))


def s05():
    A,B=cue(3,.6),cue(6,.6)
    for j,(y,al) in enumerate([(310,A),(550,B)]):
        with layer(opacity=.3+.7*al):
            wavefront(150,620 if not j else 640,y,70,BEAM)
            if not j:
                grain(740,y,98)
                for s in (-1,1):
                    arr(640,y+s*40,480,y+s*100,red,9,cue(4))
                arr(830,y-10,1010,y+56,mint,9,cue(4));arr(830,y+10,1010,y-50,mint,9,cue(4))
            else:
                grain(740,y,20)
                wavefront(700,960,y,70,BEAM,.45)
                rings(740,y,gold,cue(8),150,3)
    tag(1280,280,'大过波长',ice,480,A,58);tag(1280,352,'反射、折射，水就浑',ice,560,cue(5),46)
    tag(1280,520,'小过波长',gold,480,B,58);tag(1280,592,'绕过去，往四面散',gold,560,cue(8),46)
    base('可见光　400–750 nm',g.sub,44,716)


def s06():
    w=2*pi*.8
    pts=[(130+6*k,400-74*sin(.045*6*k-w*g.T)) for k in range(91)]
    path(pts,BEAM,8)
    a=cue(2,.6);ph=sin(.045*(800-130)-w*g.T)
    b=cue(4,.8)
    rings(800,400,gold,b,330,4,.55,6)
    dot(800,400,112,'35566a');dot(800,400,112,ALLOY,6)
    for k in range(7):
        t=2*pi*k/6;r=0 if k==6 else 62
        X,Y=800+r*cos(t),400+r*sin(t);d=20*a*ph
        dot(X,Y-d,18,'f0876a');line(X-8,Y-d,X+8,Y-d,'ffffff',4);line(X,Y-d-8,X,Y-d+8,'ffffff',4)
        dot(X+24,Y+d,18,'8fd3ee');line(X+16,Y+d,X+32,Y+d,navy,4)
    head('光来回摆，里面的电荷跟着摆',ice,48,162,a)
    eye(1330,600,.9,cue(5));arr(960,480,1230,566,gold,12,cue(6))
    tag(1330,690,'这份光，进了眼睛',gold,560,cue(6),46)


def s07():
    a=cue(3,.9)
    grain(330,360,46);grain(330,570,92*mix(.5,1,a))
    tag(160,360,'5 nm',ice,170,1,46);tag(130,690,'10 nm',ice,190,a,46)
    rings(330,360,gold,.5,80,2);rings(330,570,gold,a,190,3,.7,8)
    b=cue(5,1.2)
    S=43
    box(640,338,S-4,S-4,BEAM,4);tag(740,360,'1',ice,120,1,54)
    for k in range(64):
        i,j=k%8,k//8
        if k<64*b:box(820+S*i,250+S*j,S-4,S-4,BEAM,4)
    tag(1370,360,'64 倍',gold,360,b,92)
    tag(1370,480,'一颗对一颗',ice,420,cue(4),50)
    base('式 14.14　·　光强跟体积的平方走',g.sub,44,700)


def s08():
    t=cue(3,1.4)
    for k in range(8):
        t_=2*pi*k/8;R=mix(118,26,t)
        if t<.97:grain(330+R*cos(t_),400+R*sin(t_),38,1-max(0,t-.7)*3)
    if t>.6:grain(330,400,76,min(1,(t-.6)*3))
    tag(330,600,'同一份料',ice,420,1,52)
    B=[(690,1/8,'颗数','1/8',4,NEGQ),(980,64,'每颗','× 64',5,BEAM),(1270,8,'合起来','= 8 倍',7,gold)]
    base_=600
    for x,v,n_,s,i,q in B:
        h=32*(log10(v)/log10(2)) ;a=cue(i,.8)
        y0=430
        line(x-90,y0,x+90,y0,ALLOY,5)
        H=h*a
        box(x-60,y0-max(H,0),120,abs(H),q,6) if abs(H)>1 else None
        tag(x,y0-H-44 if H>=0 else y0-44,s,q,260,a,66)
        tag(x,628,n_,ice,260,.35+.65*a,52)
    base('柱高按倍数的对数画　·　式 14.16a',g.sub,42,716)


NEGQ = '8fd3ee'


def s09():
    grain(560,410,190);
    a=cue(1,.5)
    dot(900,410,4,'ffffff',a=1);dot(900,410,26,gold,4,a=.6+.4*a)
    line(370,620,750,620,ice,6,cue(3));tag(560,664,'奶里的颗粒，50 nm',ice,600,cue(3),48)
    tag(960,300,'糖分子，0.5 nm',gold,480,a,48)
    b=cue(6,1.)
    tag(1300,430,'弱 100 万倍',red,520,b,76)
    tag(1300,540,'料一样多',ice,420,cue(4),50)
    rings(560,410,BEAM,cue(4),200,3)
    base('同一把尺',g.sub,42,726)


def s10():
    L=[(450,'4f7dff','蓝'),(530,'48c774','绿'),(590,'ffd23f','黄'),(650,'ff5b4a','红')]
    for k,(l,q,n_) in enumerate(L):
        x=260+290*k
        a=cue(4,.5) if k==0 else cue(5,.5) if k==3 else .55
        s=m.colour_ratio(l,650)/m.colour_ratio(450,650)
        v=cue(2,.8)
        pts=[(x-90+3*j,560-20*sin(2*pi*3*j/(l*.13)-7*g.T)) for j in range(61)]
        path(pts,q,8);grain(x+104,560,20)
        H=300*s*v
        for d in (-22,22):arr(x+104+d,530,x+104+d,530-H,q,10,.4+.6*a)
        tag(x,640,f'{n_}　{l} nm',q,300,1,44)
    tag(1410,330,'4.4 倍',gold,320,cue(5),84);tag(1410,430,'蓝比红',ice,300,cue(5),50)
    base('波长越短，拐出来的越多',mint,50,716,cue(3))


def s11():
    x0,x1,y=300,1180,400
    torch(x0-10,y,1)
    box(x0+10,y-130,x1-x0,260,'17445a',16)
    a=cue(1,.8);b=cue(3,.8)
    N=40
    for k in range(N):
        f=k/N;X=x0+10+(x1-x0)*f
        q=mix_rgb('fff6d8','ff9a3c',f)
        with layer(opacity=.85*(1-.35*f)):box(X,y-34,(x1-x0)/N+1,68,q)
        with layer(opacity=.55*a*exp(-1.6*f)):box(X,y-110,(x1-x0)/N+1,220,'5a8dff')
    box(x0+10,y-130,x1-x0,260,ALLOY,16,7)
    for k in range(7):
        X=380+90*k;L=70*(1-.08*k)
        arr(X,y+142,X,y+142+L*.8,BLUEL,8,a)
    eye(620,660,.8,a);tag(820,664,'微微发蓝',BLUEL,360,cue(2),54)
    dot(1290,y,int(44),'ff9a3c',a=b);glow(1290,y,120,'ff8a2a',.6*b)
    eye(1430,y,.8,b,0);tag(1390,540,'偏橙红',ORANGEL,320,cue(5),56)


def mix_rgb(a,b,t):
    return ''.join(f'{int(mix(int(a[i:i+2],16),int(b[i:i+2],16),t)):02x}' for i in (0,2,4))


def s12():
    cx,cy,R=800,1290,760
    ang=during(4,5)
    for k in range(6):
        with layer(opacity=.16):dot(cx,cy,R+130-20*k,'3f7fe0')
    dot(cx,cy,R,'2c5a46')
    px,py=800,cy-R
    # Sun path: overhead at noon, on the horizon at dusk.
    for i,(al,n_,q,lab,j) in enumerate([(pi/2,'中午','fff3c8','路短',4),(0.10,'傍晚','ff8a3c','路长',5)]):
        a=.25+.75*cue(j,.6)
        X,Y=px+600*cos(al),py-360*sin(al)-(0 if i==0 else 20)
        dot(X,Y,46,q,a=a);glow(X,Y,110,q,.5*a)
        line(X,Y,px,py-30,q,9,a*.9)
        tag(X+(250 if i==0 else -40),Y+(0 if i==0 else -140),n_+'　'+lab,q,360,a,52)
    line(px,py,px,py-40,ice,10);dot(px,py-54,16,ice)
    for k in range(22):
        u=(.5+.618034*k)%1;X=px+70+500*u;Y=py-44-20*u-10*sin(k*2)
        arr(X,Y,X+26*cos(k),Y-44-18*(k%3),BLUEL,5,.8*cue(6))
    tag(360,330,'天蓝，是拐下来的光',BLUEL,620,cue(1),48)
    tag(360,410,'落日红，是剩下的光',ORANGEL,620,cue(2),48)


def s13():
    t=during(3,3);e=cue(5,1.4)
    dn=mix(mix(.35,1,t),0,e)
    torch(250,400,1)
    box(290,250,760,300,WAT,14);ray(300,1040,400,42,42,BEAM,.95*dn**1.5)
    for k in range(60):
        X,Y=scatter(k,310,268,720,264);dot(X,Y,9,mix_rgb(WAT,'ffffff',.12+.88*dn),a=.25+.75*dn)
    box(290,250,760,300,ALLOY,14,7)
    x0,x1,y=1140,1480,470
    line(x0,y,x1,y,g.sub,6);X=mix(x0,x1,dn);dot(X,y,24,gold)
    tag(x0,y+56,'一样',ice,160,1,46);tag(x1-20,y+56,'差得远',ice,220,1,46)
    tag(1310,330,'折射率',ice,360,cue(3),58)
    tag(670,620,'亮' if dn>.5 else '看不见光路',gold if dn>.5 else red,520,max(cue(4)*(1-e),clamp(2*e-1)),58)
    base('颗粒一颗没少',mint,48,712,cue(6))


def s14():
    for j,(y,tau,n_) in enumerate([(290,.55,'奶少'),(470,1.7,'奶多')]):
        torch(260,y,1);box(300,y-62,900,124,WAT,10)
        f=during(1,2)
        for k in range(45):
            s=k/45
            if s<f:
                with layer(opacity=.95*m.transmitted(tau*2,s)):box(300+900*s,y-34,21,68,BEAM)
        for k in range(int(12+34*j)):
            X,Y=scatter(k,316,y-52,868,104);dot(X,Y,5,'ffffff',a=.8)
        box(300,y-62,900,124,ALLOY,10,6)
        v=m.transmitted(tau*2,1);a=cue(4,.8)
        tag(1370,y,f'剩 {100*v:.0f}%',gold,320,a,64)
        tag(110,y+78,n_,ice,200,1,46)
    x0,x1,y0=300,1200,690
    for tau,q in ((.55,mint),(1.7,gold)):
        pts=[(x0+(x1-x0)*k/60,y0-120*m.transmitted(tau*2,k/60)) for k in range(61)]
        path(pts[:max(2,int(61*during(3,4)))],q,7)
    line(x0,y0,x1,y0,g.sub,4)
    tag(1370,640,'浊度',mint,300,cue(6),58)


def s15():
    t=during(5,6)
    q=mix_rgb('c8273c','7a3aa8',min(1,2*t)) if t<.5 else mix_rgb('7a3aa8','3a5bd0',2*t-1)
    a=cue(4,.6)
    box(280,210,230,420,q,40,a=.35+.6*a);path([(272,180),(272,590),(316,640),(474,640),(518,590),(518,180)],ALLOY,8)
    for k in range(14):
        X,Y=scatter(k,312,250,166,330);dot(X+4*sin(g.T*2+k),Y+4*cos(g.T*1.8+k),mix(6,13,t),'f5d76e')
    x0,x1,y0=720,1440,590
    G=[(430,'6a4bff'),(490,'2f9bff'),(530,'48c774'),(590,'ffd23f'),(650,'ff5b4a'),(700,'c7352c')]
    X=lambda l:x0+(x1-x0)*(l-420)/300
    for k in range(60):
        l=420+5*k
        for (la,qa),(lb,qb) in zip(G,G[1:]):
            if la<=l<=lb:c=mix_rgb(qa,qb,(l-la)/(lb-la));break
        else:c=G[0][1] if l<430 else G[-1][1]
        box(X(l),y0+8,13,34,c)
    for l in (450,550,650):tag(X(l),y0+78,f'{l}',g.sub,120,1,40)
    tag(x1+70,y0+78,'nm',g.sub,90,1,40)
    c=mix(522,620,t);w=mix(38,62,t)
    v=cue(2,.9)
    pts=[(X(420+5*k),y0-270*v*exp(-((420+5*k-c)/w)**2)) for k in range(61)]
    path(pts,ice,9)
    tag(X(c),y0-330,'吃掉的光',ice,360,v,50)
    tag(395,690,'透过来是红的' if t<.3 else ('变紫' if t<.7 else '变蓝'),red if t<.3 else GRAPE if t<.7 else BLUEL,520,a,52)
    base('颗粒长大，峰往长波走',g.sub,44,726,cue(5))


def s16():
    a=cue(3,.7);b=cue(4,.7);c=cue(6,.8)
    with layer(opacity=.3+.7*b):dot(500,400,200,'02070b')
    dot(500,400,200,ALLOY,10)
    for k in range(13):
        t=2*pi*k*.381966;R=47*sqrt(k)
        X,Y=500+R*cos(t)+7*sin(g.T*3.1+k*2),400+R*sin(t)+7*cos(g.T*2.7+k)
        if c<.05:dot(X,Y,9,g.sub,3,a=.25)
        else:
            f=.6+.4*sin(g.T*5+k*1.7);glow(X,Y,34,BEAM,.75*c*f);dot(X,Y,6,'ffffff',a=c)
    torch(200,400,a);ray(206,304,400,30,30,BEAM,a)
    box(900,210,150,80,'8fa3ac',10);box(940,290,70,80,'b9c8ce',6);poly([(946,370),(1004,370),(985,410),(965,410)],'dfe7ea')
    box(870,440,210,16,ALLOY,4);ray(820,960,430,10,8,BEAM,a);torch(820,430,a)
    for s in (-1,0,1):arr(975,432,975+46*s,380,BEAM,5,c)
    tag(975,510,'背后留黑',ice,360,b,48)
    tag(1310,330,'颗粒，看不见',g.sub,480,cue(5),54);tag(1310,440,'光点，看得见',BEAM,480,cue(7),60)
    base('超显微镜　·　图 14.12',g.sub,44,712)


def s17():
    box(620,210,440,400,'02070b',10);box(620,210,440,400,ALLOY,10,7)
    n=int(10.01*during(1,1))
    for k in range(10):
        X,Y=scatter(k+2,666,250,348,320);f=.7+.3*sin(g.T*4+k)
        glow(X,Y,34,BEAM,.7*f);dot(X,Y,7,'ffffff')
        if k<n:dot(X,Y,25,gold,4)
    tag(840,660,f'{n} 个',gold,300,cue(1,.3),60)
    a=cue(2,.8)
    # Balance pan with the same box of material.
    line(190,520,470,520,ALLOY,8);poly([(300,520),(360,520),(390,610),(270,610)],ALLOY)
    box(270,520-70*a,120,70,gold,6,a=a);tag(330,660,'有多少料',ice,360,a,48)
    b=cue(3,.6)
    txt(545,410,'÷',90,ice,b=1,a=b)
    c=cue(4,.8)
    grain(1330,390,110*c+2,c,'f5d76e');line(1330,390,1440,390,navy,7,c)
    tag(1330,570,'半径 18 nm',gold,480,c,68)
    base('例　·　金 50 mg/L，每毫升 10¹¹ 颗',g.sub,42,724)


def s18():
    b=cue(4,.6);e=cue(6,.8)
    pair(1,1)
    with layer(opacity=.55):box(0,112,1600,660,'020a10')
    ray(1008,1392,440,40,24,BEAM,1)
    dash(290,440,670,440,BEAM,5,.8*b)
    for k in range(46):
        X,Y=scatter(k,1014,412,372,54);dot(X+3*sin(g.T*3+k),Y+3*cos(g.T*2.6+k),4,'ffffff')
    for k in range(70):
        X,Y=scatter(k,300,350,360,240);dot(X,Y,2.5,NEGQ,a=.7)
    f=cue(7,.8)
    for k in range(7):arr(1040+54*k,480,mix(1040+54*k,1200,.5),570,BEAM,5,f)
    eye(1200,612,.72,f)
    tag(480,214,'分子太小，光直穿',ice,620,cue(3),50);tag(1200,214,'上万亿颗',BEAM,520,e,62)
    tag(480,700,'一大勺糖',ice,460,1,50);tag(1200,700,'一滴奶',ice,460,1,50)


def s19():
    t=during(3,5)
    torch(330,400,1)
    w=mix(0,1,t)
    cup(700,620,620,420)
    ray(398,1000,420,40,mix(36,20,t),BEAM,.35+.6*clamp(5*t)*(1-.85*clamp(2*t-1)))
    with layer(opacity=.86*clamp(1.7*t-.55)):box(398,280,604,332,'f3f4ec',14)
    for k in range(int(6+110*t)):
        X,Y=scatter(k,410,296,580,300);dot(X+4*sin(g.T*2+k),Y+4*cos(g.T*1.7+k),5,'ffffff',a=.8)
    n=max(0,int(20*t))
    tag(1270,300,'清水里的灰' if t<.02 else f'奶　{max(1,n)} 滴',ice,460,1,58)
    tag(1270,430,'淡淡一点' if t<.02 else ('光路清楚' if t<.5 else '光来回散'),BEAM,460,cue(2),54)
    tag(1270,540,'一片白，找不着',red,520,cue(6),54)
    for k in range(3):
        u=(g.T*1.3+k/3)%1
        if 0<t<1:droplet(700,200+80*u,13,'fffaf0')


def s20():
    a=cue(3,.7);d=110*during(3,4)
    box(130,230,720,330,'02070b',12);box(130,230,720,330,ALLOY,12,7)
    for x,s in ((166,'−'),(814,'＋')):box(x-9,206,18,378,'dfe7ea',4,a=a);tag(x,640,s,gold,90,a,66)
    for k in range(20):
        X,Y=scatter(k,210,262,420,270);X+=d+5*sin(g.T*3+k);Y+=5*cos(g.T*2.7+k)
        glow(X,Y,30,BEAM,.7);dot(X,Y,6,'ffffff')
    arr(420,604,620,604,gold,11,cue(4));
    b=.1+.9*cue(5,.6)
    with layer(opacity=b):
        cx,top,bend,R,w=1210,250,440,130,64
        arc=[(cx-R*cos(pi*k/40),bend+R*sin(pi*k/40)) for k in range(41)]
        path(arc,'4f86e8',w-6)
        for X in (cx-R,cx+R):box(X-w/2+3,top+40,w-6,70,'2c6c88');box(X-w/2+3,top+110,w-6,bend-top-108,'4f86e8')
        for q in (-w/2-3,w/2+3):path([(cx-R-q,top)]+[(cx-(R+q)*cos(pi*k/40),bend+(R+q)*sin(pi*k/40)) for k in range(41)]+[(cx+R+q,top)],ALLOY,7)
        for X,s in ((cx-R,'−'),(cx+R,'＋')):line(X,top-46,X,top+70,'dfe7ea',8);tag(X,top-70,s,gold,80,1,56)
    qmark(1210,400,110,cue(6))
    base('下一集　·　电泳',mint,50,724,cue(-1))


def poster():
    cup(1150,640,420,380);torch(910,450,1);ray(950,1350,450,44,26,BEAM,1)
    for k in range(40):
        X,Y=scatter(k,956,424,388,54);dot(X,Y,4,'ffffff')


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
