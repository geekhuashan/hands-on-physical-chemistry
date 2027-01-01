"""第 143 集（§14.7 溶胶的稳定性和聚沉作用）原创动画。请从本集目录运行，每镜只用镜内时间。"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from lesson import *
import model as m

PAPER_SHOTS = {3}
def arr(x,y,X,Y,q,w=6,a=1):
    """Arrow whose head grows with its weight."""
    L=hypot(X-x,Y-y)
    if a<.02 or L<2:return
    H=min(L,10+2.2*w);u,v=(X-x)/L,(Y-y)/L;B=H*.62
    with layer(opacity=a):
        line(x,y,X-u*H*.8,Y-v*H*.8,q,w)
        poly([(X,Y),(X-u*H-v*B,Y-v*H+u*B),(X-u*H+v*B,Y-v*H-u*B)],q)


PIG, PIGD, WATER, CLEAR = 'e0ab84', 'a8714c', '2f88b4', '6fb7d6'


def grain(x,y,r,a=1,q=None,sign=''):
    """A hard pigment grain. It keeps its outline when it touches another."""
    with layer(opacity=a):
        dot(x,y,r,q or PIG);dot(x,y,r,PIGD,3)
        dot(x-r*.32,y-r*.34,r*.16,'fff0e0',a=.8)
        if sign:
            n=max(6,int(r/9))
            for k in range(n):
                t=2*pi*k/n
                txt(x+r*.70*cos(t),y+r*.70*sin(t),sign,34,navy,b=1)


def halo(x,y,r,thick,a=1,n=26,seed=0):
    """Counter-ions around a grain. `thick` is how far the cloud reaches."""
    with layer(opacity=a):
        for j in range(4):
            with layer(opacity=.10):dot(x,y,r+thick*(j+1)/4,blue)
        for k in range(n):
            t=2*pi*k*.381966+seed;u=(.5+.7548777*k)%1
            R=r+15+thick*u*u+3*sin(g.T*2+k)
            X,Y=x+R*cos(t),y+R*sin(t)
            dot(X,Y,12,blue);line(X-6,Y,X+6,Y,'ffffff',3);line(X,Y-6,X,Y+6,'ffffff',3)


def cup(x,y,w,h,cloudy=1.,a=1):
    with layer(opacity=a):
        top=y-h*.82
        box(x-w/2+8,top,w-16,h*.82-6,'2b6f8e',14)
        if cloudy>.01:
            with layer(opacity=.82*cloudy):box(x-w/2+8,top,w-16,h*.82-6,PIG,14)
        line(x-w/2+10,top,x+w/2-10,top,ice,5,.8)
        path([(x-w/2,y-h),(x-w/2,y-10),(x-w/2+14,y),(x+w/2-14,y),(x+w/2,y-10),(x+w/2,y-h)],ALLOY,8)


def clump(x,y,s=1.,n=12,a=1):
    for k in range(n):
        t=2*pi*k*.381966;R=17*sqrt(k)*s
        grain(x+R*cos(t),y+.8*R*sin(t),13*s,a)


def sediment(x,y,w,t):
    """Clumps that fall to the floor of a cup whose base is y."""
    for k in range(7):
        X=x-w/2+84+(w-168)*k/6
        clump(X,mix(y-230+23*((k*5)%7),y-34,ease(clamp(1.5*t-.08*k))),1.05,11,min(1,4*t))


def stirrer(x,y,a):
    w=26*sin(g.T*7)
    with layer(x+w,y,opacity=a):line(0,-270,0,0,'c9d6da',11);box(-20,-16,40,66,'c9d6da',18)


def stream(x,y0,y1,q,a):
    if a>.02:
        with layer(opacity=a):box(x-9,y0,18,y1-y0,q,9);dot(x+5*sin(g.T*9),y1,15,q)


def s01():
    head('水性粉底冲稀　·　两杯一样',ice,48,160)
    for j,(x,n_,i,q) in enumerate([(430,'加清水',4,'8fd3ee'),(1170,'加等量盐水',5,'d7f2ff')]):
        cup(x,620,430,360)
        p=during(i,i) if g.T<1e9 else 0
        stream(x,206,334,q,clamp(6*p)*clamp(6*(1-p)))
        tag(x,664,n_,ice,460,cue(i,.4),54)
    st=clamp(4*cue(6,1.8,-.3))*(1-cue(7,.4))
    if st>.02:stirrer(430,520,st);stirrer(1170,520,st)
    c=cue(-1,.5)
    if c>.02:
        with layer(opacity=c):box(970,330,400,280,'17384b',14);qmark(1170,466,130)
        with layer(opacity=c):box(230,330,400,280,'17384b',14);qmark(430,466,130)


def s02():
    cup(330,620,400,360);tag(330,664,'加清水，还是匀的',ice,560,1,48)
    for k in range(20):
        X,Y=scatter(k,170,350,320,240);grain(X+5*sin(g.T+k),Y+4*cos(g.T*.8+k),8)
    for j,(y,n_,i,q) in enumerate([(330,'再也不变',4,mint),(540,'只是还没变',5,gold)]):
        a=cue(i,.9);line(720,y,1460,y,'35566a',5)
        L=720+700*a
        if a>.01:
            if not j:line(720,y,L,y,q,13);dot(L,y,20,q)
            else:
                f=lambda X:y+(0 if X<1240 else 74*ease(clamp((X-1240)/150)))
                pts=[(X,f(X)) for X in range(720,int(L)+1,8)]
                if len(pts)>1:path(pts,q,13);dot(*pts[-1],20,q)
        tag(950,y-54,n_,q,520,.25+.75*a,56)
    qmark(1480,250,110,cue(-1,.4))


def s03():
    def right():
        t=cue(4,1.4)
        for k in range(30):
            X,Y=scatter(k,930,210,420,360)
            T=2*pi*k*.381966;R=25*sqrt(k)
            grain(mix(X+6*sin(g.T*1.3+k),1140+R*cos(T),t),mix(Y+5*cos(g.T+k),400+R*sin(T),t),18)
        tag(1140,610,'抱成大团，更省能量',g.ink,660,t,44)
    signpost('§14.7','溶胶的稳定性','第六版下册　第 463–472 页','为什么不抱？',right)


def s04():
    box(130,200,1000,440,'1d5573',16);box(130,200,1000,440,ALLOY,16,6)
    P=[]
    for k in range(18):
        X,Y=scatter(k,190,260,880,320)
        P.append((X+46*sin(g.T*1.5+k*1.9)+20*sin(g.T*3.7+k),Y+40*cos(g.T*1.3+k*2.3)+16*sin(g.T*4.1+2*k)))
    for i,p in enumerate(P):
        for q in P[i+1:]:
            d=hypot(p[0]-q[0],p[1]-q[1])
            if d<78:glow((p[0]+q[0])/2,(p[1]+q[1])/2,64,gold,.8*(1-d/78))
    st=cue(-1,1.)
    for i,(x,y) in enumerate(P):
        if st>0 and i%4==1:
            u=P[i-1];x,y=mix(x,u[0]+50,st),mix(y,u[1]+16,st)
        grain(x,y,27)
    head('放大看　·　颗粒一直在碰',ice,48,156)
    a=cue(5)
    tag(1365,300,'要是一碰就粘',ice,430,cue(4),48)
    tag(1365,420,'0.07 秒',gold,430,a,84);tag(1365,508,'抱上一半',ice,430,cue(6),52)
    base('体积占 1%　·　半径 100 nm　·　估算',g.sub,42,706)


def s05():
    near=during(3,4);gap=mix(330,128,near)+6*sin(g.T*2)
    y=390
    L=mix(40,150,near)*(.25+.75*cue(2))
    grain(800-gap,y,100);grain(800+gap,y,100)
    for s in (-1,1):
        x0=800+s*(gap+120+L)
        arr(x0,y,x0-s*L,y,red,8+12*near) if L>20 else None
    head('两颗颗粒互相拉',ice,48,166)
    tag(800,600,'离得越近，吸得越狠',red,900,cue(3),56)
    base('van der Waals 引力',g.sub,46,700,cue(2))


def s06():
    near=during(3,4);back=cue(5,1.)
    gap=mix(mix(360,205,near),330,back);y=400
    for s in (-1,1):halo(800+s*gap,y,92,110,cue(2,1.),30,s)
    for s in (-1,1):grain(800+s*gap,y,92,sign='−')
    ov=near*(1-back)
    if ov>.05:
        glow(800,y,150,gold,.5*ov)
        for k in range(12):
            X,Y=scatter(k,752,300,96,200);dot(X,Y,12,blue,a=ov);line(X-6,Y,X+6,Y,'ffffff',3,ov);line(X,Y-6,X,Y+6,'ffffff',3,ov)
    if back>.05:
        for s in (-1,1):arr(800+s*(gap+120),y,800+s*(gap+120+130*back),y,mint,16,back)
    head('颗粒带负电　·　外面围着正离子',ice,48,160,cue(2))
    tag(800,650,'中间太挤',gold,600,cue(4)*(1-cue(5)),56)
    base('两圈一叠，就往外推',mint,52,690,cue(5))


X0,X1,YB,YT=170,1130,640,190


def hx(h):return X0+(X1-X0)*(h-1.2)/(26-1.2)
def hy(e):return YB-(YB-YT)*(e+9)/(22)


def hill(kappa,q,w=9,v=1.,a=1,dashed=False):
    pts=[]
    for k in range(221):
        h=26-(26-1.2)*k/220;e=m.energy(h,kappa)
        if e<-8.8:break
        pts.append((hx(h),hy(e)))
    pts=pts[:max(2,int(len(pts)*v))]
    if dashed:
        for k in range(0,len(pts)-5,10):path(pts[k:k+6],q,w,a)
    else:path(pts,q,w,a)
    return pts[-1]


def frame_hill():
    arr(X0,YB+10,X0,YT-26,g.sub,5);line(X0,hy(0),X1+20,hy(0),g.sub,4,.7)
    txt(X0+18,YT-16,'能量',40,g.sub,-1,1,maxw=200)
    txt(X1+30,hy(0)+14,'0',38,g.sub,-1,1)
    txt(X1,YB+30,'两颗颗粒隔多远',40,g.sub,1,1,maxw=520)


def ball(h,kappa=.1,a=1,r=24):
    dot(hx(h),hy(m.energy(h,kappa))-r-4,r,gold,a=a);dot(hx(h),hy(m.energy(h,kappa))-r-4,r,'fff2c4',3,a=a)


def pair(x,y,gap,r=46):
    grain(x-r-gap/2,y,r);grain(x+r+gap/2,y,r)


def s07():
    frame_hill();v=during(2,4)
    end=hill(.1,ice,10,max(.01,v))
    if v<.99:dot(*end,15,ice)
    walk=during(5,5)
    h=mix(25,12,walk)
    if v>.98:ball(h)
    pair(1370,300,mix(150,50,walk) if v>.9 else 150)
    tag(1370,410,'推力　＋　吸力',ice,440,1,48)
    a=cue(-1)
    gap,high=m.barrier();x=hx(gap)
    dash(x,hy(0),x,hy(high),red,5,a);tag(x+230,hy(high)-16,'一座小山',red,330,a,56)
    base('图 14.25　·　左近右远',g.sub,42,728)


def roll(h_far,top,speed,phase=0.):
    """Runs up the slope to `top`, then rolls back."""
    u=(g.T*speed+phase)%1
    return mix(h_far,top,sin(pi*u)**.8)


def s08():
    frame_hill();hill(.1,ice,10)
    n=int(g.T*.62)
    top=[9.5,7.6,11,8.2,6.9,10][n%6]
    ball(roll(21,top,.62))
    gap,high=m.barrier();x=hx(gap)
    a=cue(4)
    arr(x,hy(0)-4,x,hy(high)+8,red,7,a);tag(x+250,hy(high)-54,'10 份热能',red,360,a,56)
    b=cue(5)
    tag(1370,330,'碰两万次',gold,440,b,68);tag(1370,430,'才粘一次',gold,440,cue(6),68)
    pair(1370,560,34+70*abs(sin(pi*((g.T*.62)%1)-pi/2)),42)
    base('大多半路滚回来',mint,50,728,cue(3))


def s09():
    frame_hill();hill(.1,ice,10)
    a=cue(1);x=hx(1.45)
    arr(x+6,hy(1),x+6,hy(-8.2),red,10,a);tag(330,672,'最低处',red,260,a,52)
    ball(17+1.6*sin(g.T*1.5))
    b=cue(2);h=17+1.6*sin(g.T*1.5);arr(hx(h),hy(8),hx(h),hy(m.energy(h))-66,gold,8,b);tag(hx(17),hy(10),'清水这杯停在这',gold,520,b,50)
    c=cue(4)
    tag(1380,300,'过不去',ice,420,c,68)
    with layer(opacity=c):
        for s in (-1,1):line(hx(5)-28,hy(10.2)-28*s,hx(5)+28,hy(10.2)+28*s,red,12)
    base('放得住，不等于到了最低处',mint,50,728,cue(5))


def s10():
    t=during(5,6)
    k_=mix(.10,.19,t)
    frame_hill()
    hill(.1,g.sub,5,1,.8,True);hill(k_,ice,10)
    gap,high=m.barrier(k_)
    ball(roll(19,gap+4,.5),k_)
    arr(hx(gap),hy(0)-4,hx(gap),hy(high)+6,red,7)
    tag(hx(gap)+240,hy(max(high,5.))-52,f'{high:.0f} 份热能' if t<.02 else f'{high:.1f} 份热能',red,380,1,56)
    thin=cue(3,1.2)
    halo(1380,350,78,mix(95,28,thin),1,26);grain(1380,350,78,sign='−')
    salt=cue(1,1.6)
    for k in range(14):
        u=clamp(1.5*salt-.5*k/14);X,_=scatter(k,1240,0,280,1)
        if 0<u<1:box(X,150+400*u,15,15,'ffffff',2)
    tag(1380,560,'外圈被压薄',blue,420,thin,50)
    base('推力伸不远，山就矮了',mint,50,728,cue(4))


def s11():
    t=cue(3,1.6);f=cue(4,1.8)
    x,y,w,h=560,640,800,420
    cup(x,y,w,h,1-.94*f)
    for c in range(6):
        cx=x-w/2+100+(w-200)*c/5;cy=y-250+38*((c*3)%5)-20
        Y=mix(cy,y-46,ease(clamp(1.3*f-.06*c)))
        for k in range(9):
            X,Y0=scatter(c*9+k,x-w/2+40,y-h*.82+36,w-80,h*.82-80)
            T=2*pi*k*.381966;R=24*sqrt(k)
            grain(mix(X+5*sin(g.T*2+k),cx+R*cos(T),t),mix(Y0,Y+.75*R*sin(T),t),18)
    a=cue(1)
    tag(1290,300,'碰 20 次',gold,480,a,68);tag(1290,396,'粘上 1 次',gold,480,cue(2),68)
    tag(1290,540,'聚沉',red,420,cue(-1),84)
    base('按山高 2.9 份热能估算',g.sub,42,716)


def s12():
    head('让同一种溶胶沉下来',ice,50,158)
    X=(400,960,1340);S=46
    f=1-cue(3,.5)
    if f>.02:
        for x in X:cup(x,560,230,240,1,f)
    for (name,z,c),x,i,n_ in zip(m.TABLE_14_3,X,(3,4,5),('食盐','镁盐','铝盐')):
        a=cue(i,.9);y0=590
        if c>5:
            for k in range(51):
                r,s=k//10,k%10
                if k<a*51:box(x-240+48*s,y0-48*(r+1),44,44,'e9f6fb',5)
        else:
            L=44*sqrt(c)
            if a>.05:
                with layer(opacity=a):box(x-L/2,y0-L,L,L,gold,3)
        line(x-(250 if c>5 else 130),y0+4,x+(250 if c>5 else 130),y0+4,ALLOY,7)
        tag(x,y0+54,n_,ice,260,.3+.7*a,54)
        tag(x,290 if c>5 else 440,f'{c:g}',gold if c<5 else ice,260,a,76)
    base('表 14.3　·　单位 mmol/L',g.sub,44,718)


def s13():
    S=52;t=cue(5,1.)
    for k in range(64):
        i,j=k%8,k//8
        box(200+S*i,206+S*j,S-6,S-6,'e9f6fb' if k else gold,5,a=1 if not k else 1-.86*t)
    tag(408,664,'一份电，要 64 格' if t<.5 else '两份电，只要 1 格',ice if t<.5 else gold,600,1,50)
    for j,(z,v,i) in enumerate([(1,'1',1),(2,'1/64',5),(3,'1/729',5)]):
        y=262+140*j;a=cue(i,.6,.5*(j==2))
        with layer(opacity=.2+.8*a):
            dot(900,y,48,blue);txt(900,y,'+' if z==1 else f'{z}+',48,'ffffff',b=1)
            arr(980,y,1070,y,g.sub,6)
            txt(1250,y,v,70,gold if z>1 else ice,b=1)
    base('用量跟电荷数的六次方成反比',mint,50,726,cue(3))


def s14():
    op=cue(2,1.5);cv=cue(3,1.3);fl=cue(4,.6);pu=cue(5,1.)
    P=[(-1,-.6),(1,-.6),(0,.75)]
    C=(560,420)
    for k,(u,v) in enumerate(P):
        d=mix(78,186,max(op*.55,pu))
        x,y=C[0]+u*d*1.15,C[1]+v*d*.86
        x+=4*sin(g.T*1.4+k);y+=4*cos(g.T*1.2+k)
        with layer(opacity=1):
            grain(x,y,76,sign='−' if fl<.5 else '+')
            for j in range(9):
                t=2*pi*j/9+.3;on=clamp(cv*9-j)
                if on>0:
                    R=mix(150,90,on);X,Y=x+R*cos(t),y+R*sin(t);dot(X,Y,23,GRAPE,a=on);txt(X,Y,'3+',30,'ffffff',b=1,a=on)
    tag(1230,290,'一开始，带负电',ice,560,1,50)
    tag(1230,400,'贴满三价离子',GRAPE,560,cv,50)
    tag(1230,510,'翻成正电',gold,560,fl,60)
    base('又散开了',mint,54,716,pu)


def s15():
    T_=m.TABLE_14_6
    for j,(x,s,q,n_) in enumerate([(200,'+','d9743a','氢氧化铁'),(470,'−','e0ab84','硫化锑')]):
        grain(x,320+6*sin(g.T*1.5+j),80,cue(j+1,.5),q,s);tag(x,450,n_,ice,260,cue(j+1),46)
    go=during(3,5)*3 if g.T and cue(6)<.02 else 3
    pos=mix(3,0,clamp(2*cue(6,2.4))) if 0<cue(6,2.4)<=.5 else (mix(0,6,2*cue(6,2.4)-1) if cue(6,2.4)>.5 else go)
    L=650;W=116
    for k,(mg,tb,ch) in enumerate(T_):
        x=L+W*k+50
        box(x-44,250,88,260,'2b6f8e',8)
        with layer(opacity=.9*tb):box(x-44,250,88,260,'d99a62',8)
        if tb<.05:
            for z in range(9):dot(x-34+17*(z%5),498-13*(z//5),10,'b5652f')
        path([(x-46,226),(x-46,512),(x+46,512),(x+46,226)],ALLOY,6)
        txt(x,566,f'{mg:.1f}',40,g.ink if k!=3 else gold,b=1)
    X=L+W*pos+50
    poly([(X-22,172),(X+22,172),(X,208)],gold)
    txt(L+W*3+50,624,'氢氧化铁加了多少 mg',42,g.sub,maxw=800)
    tag(335,600,'刚好抵完，才清',gold,520,cue(4),52)
    base('表 14.6',g.sub,42,716)


def brush(x,y,r,L,a=1,n=22,sq=0,side=0):
    """Long chains rooted on a grain. Chains facing the other grain get pressed."""
    for k in range(n):
        t=2*pi*k/n
        f=max(0,side*cos(t))**2 if side else 0
        l=L*a*(1-.55*sq*f)
        pts=[]
        for u in range(13):
            s=u/12;w=9*sin(5*s+g.T*1.7+k*1.3)*s
            pts.append((x+(r+l*s)*cos(t)-w*sin(t),y+(r+l*s)*sin(t)+w*cos(t)))
        path(pts,mint,6,min(1,2*a))


def s16():
    near=during(3,4);a=cue(2,1.2)
    bounce=.5-.5*cos(g.T*2.2) if cue(5)>.1 else 0
    gap=mix(400,212,near)+28*bounce;sq=near*(1-bounce)
    for s in (-1,1):
        brush(800+s*gap,418,92,118,max(.01,a),sq=sq,side=-s);grain(800+s*gap,418,92)
    head('裹一层长链分子',ice,50,158,cue(2))
    base('链子先顶住，碰不到颗粒',mint,52,676,cue(4))
    base('墨汁加动物胶',g.sub,44,732,cue(5))


def s17():
    t=cue(2,1.6);f=cue(3,1.6);d=cue(4,1.6)
    C=(560,370);P=[(-210,-110),(-20,-150),(190,-90),(-240,80),(-60,40),(130,70),(300,50),(10,190)]
    far=[(-360,-150),(-60,-180),(330,-150),(-390,60),(-90,20),(210,110),(400,20),(40,210)]
    y0=120*d
    Q=[]
    for k,(p,q) in enumerate(zip(P,far)):
        Q.append((C[0]+mix(q[0],p[0]*.78,f)+4*sin(g.T+k),C[1]+y0*.62+mix(q[1],p[1]*.78,f)+4*cos(g.T*1.1+k)))
    for chain in ([0,1,2],[3,4,5,6],[4,7]):
        pts=[]
        for a,b in zip(chain,chain[1:]):
            (xa,ya),(xb,yb)=Q[a],Q[b]
            for u in range(17):
                s=u/16;pts.append((mix(xa,xb,s),mix(ya,yb,s)+26*sin(3*pi*s+g.T*1.2+a)))
        n=max(2,int(len(pts)*t));path(pts[:n],mint,8,min(1,3*t+.01))
    for k,(x,y) in enumerate(Q):grain(x,y,42)
    line(130,660,1000,660,ALLOY,8)
    tag(1280,300,'一条链',mint,480,cue(1),60);tag(1280,390,'搭住好几颗',mint,480,t,60)
    tag(1280,530,'串成一大团',red,520,f,60)
    base('净水厂也用这一手　·　絮凝',ice,48,724,cue(4))


def mini(x,y,kappa,q,a):
    with layer(opacity=a):
        box(x-130,y-120,260,200,'0e2d3e',12)
        pts=[]
        for k in range(90):
            h=24-22.6*k/89;e=m.energy(h,kappa)
            if e<-4:break
            pts.append((x-115+230*(h-1.2)/23,y+36-11*e))
        path(pts,q,7)


def s18():
    f=cue(4,1.6)
    for x,n_ in ((350,'加清水'),(1050,'加等量盐水')):
        cup(x,620,400,360,1 if x<800 else 1-.94*f);tag(x,666,n_,ice,460,1,52)
    for k in range(22):
        X,Y=scatter(k,190,350,320,240);grain(X+5*sin(g.T+k),Y+4*cos(g.T*.8+k),9)
        X,Y=scatter(k,890,350,320,240);grain(X,Y,9,1-min(1,2*f)) if f<.5 else None
    if f>.01:sediment(1050,620,400,f)
    mini(1390,440,.19,red,cue(3));tag(1390,570,'山矮',red,260,cue(3),50)
    mini(690,440,.10,mint,cue(6));tag(690,570,'山高',mint,220,cue(6),50)
    tag(1050,214,'抱成团',red,420,f,56);tag(350,214,'还匀',mint,420,cue(5),56)
    base('翻得慢，不是不翻',mint,50,732,cue(7))


def s19():
    y=330;a=during(1,2);b=cue(3,1.)
    line(170,y,1430,y,'35566a',5)
    line(170,y,170+980*max(.01,a),y,mint,14)
    if a<1:dot(170+980*a,y,20,mint)
    if b>.02:
        pts=[(X,y+80*ease(clamp((X-1150)/180))) for X in range(1150,1150+int(200*b)+1,10)]
        if len(pts)>1:path(pts,red,14)
        clump(1420,y+84,1.25,12,b)
    for k in range(9):
        on=clamp(a*9-k)
        if on>.1:
            for j in range(3):grain(215+104*k+18*(j-1),y-70+16*((j*2)%3)+3*sin(g.T*2+k+j),10,on)
    tag(660,200,'匀着的一段，可以很长',mint,900,a,54);tag(1385,520,'终归想抱团',red,420,b,48)
    c=cue(4)
    for s in (-1,1):
        brush(420+s*130,560,44,54,max(.01,c),16);grain(420+s*130,560,44,max(.02,c))
    tag(860,560,'还有长链护着',ice,500,c,50)
    base('放得住　≠　已经平衡',gold,54,722,cue(3))


def drop(x,y,r):
    dot(x,y,r,'f2b84b');dot(x,y,r,'c98a22',3);dot(x-r*.32,y-r*.34,r*.16,'fff3cf',a=.8)


def s20():
    t=cue(2,.9);R=84
    for s in (-1,1):grain(330+s*mix(150,R,t),300,R)
    tag(330,440,'硬颗粒，还是两颗',ice,560,cue(3),48)
    a=cue(4,.5);mv=cue(4,1.,.3);mg=cue(4,1.2,1.1)
    with layer(opacity=.05+.95*a):
        if mg<.02:
            for s in (-1,1):drop(330+s*mix(150,R,mv),580,R*.8)
        else:
            r0=R*.8;big=r0*2**(1/3);pts=[]
            for k in range(97):
                th=2*pi*k/96;two=max(2*r0*abs(cos(th)),r0*.55);r=mix(two,big,mg)
                pts.append((330+r*cos(th),580+r*sin(th)))
            poly(pts,'f2b84b');path(pts,'c98a22',4)
    b=cue(5)
    with layer(opacity=.1+.9*b):
        cup(1120,640,480,350,0)
        y=mix(210,250,cue(6,.8))+5*sin(g.T*1.6)
        pts=[]
        for k in range(61):
            T=2*pi*k/60;q=82+8*sin(3*T+.6)+6*sin(5*T+1.4);pts.append((1120+q*1.18*cos(T),y+q*.7*sin(T)))
        poly(pts,'f6e7b0');path(pts,'d8bd68',4)
    qmark(1120,490,140,cue(6))
    base('下一集　·　乳状液',mint,50,716,cue(-1))


def poster():
    cup(980,650,320,350);cup(1370,650,320,350,.05);sediment(1370,650,320,1)
    for k in range(18):
        X,Y=scatter(k,850,390,260,230);grain(X,Y,10)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
