"""第 149 集（§14.13 纳米粒子）原创动画。请从本集目录运行，每镜只用镜内时间。"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from lesson import *
import model as m

PAPER_SHOTS = {3}
R1,R2_,DEL = m.R_LARGE,m.R_SMALL,m.DELTA_DEFAULT
F1,F2_ = 100*m.shell_fraction(R1),100*m.shell_fraction(R2_)
SHELL, CORE = gold, '3a6f95'


def particle(x,y,r,shell=14,name='',core=1,a=1):
    """Sphere section. The shell is drawn thicker than true scale and keeps one width."""
    with layer(opacity=a):
        dot(x,y,r,SHELL)
        gr=cairo.RadialGradient(x-r*.3,y-r*.35,0,x,y,r)
        gr.add_color_stop_rgb(0,.45,.72,.88);gr.add_color_stop_rgb(1,.14,.33,.48)
        dot(x,y,max(0,r-shell),gr,a=1)
        if name:
            line(x,y,x+r-shell,y,ice,5);dot(x,y,7,ice)
            tag(x,y-36 if r>90 else y-28,name,ice,2*r-30,1,46 if r>90 else 38)


def two(right,a=1,show=1):
    particle(430,400,176,16,'30 nm')
    particle(1170,400,88,16,'15 nm',a=a)
    tag(430,634,f'{F1:.2f}%',gold,420,1,76)
    tag(1170,634,right,gold,420,show,76)


def s01():
    a=cue(-2)
    particle(430,400,176,16,'30 nm')
    tag(430,634,f'{F1:.2f}%',gold,420,cue(4,.5,.1),76)
    b=cue(-2,.9)
    if b>.01:
        particle(1170,400,mix(176,88,b),16,'15 nm' if b>.7 else '',a=b)
    tag(1170,634,'？',gold,300,cue(-1),96)
    tag(800,250,'外层厚',g.sub,300,cue(3),42);tag(800,306,'0.30 nm',gold,300,cue(3),54)
    dash(700,300,592,330,gold,4,cue(3))
    base('壳厚放大了画　·　表层占整颗的体积',g.sub,38,720)


def s02():
    particle(330,400,150,16,'30 nm');particle(680,400,75,16,'15 nm')
    tag(330,610,f'{F1:.2f}%',gold,300,1,60);tag(680,610,'？',gold,200,1,76)
    a=cue(3)
    for j,(t,u) in enumerate([('正好翻倍','5.94%'),('差一点','< 5.94%')]):
        y=306+180*j
        box(900,y-70,580,140,'082036',20);box(900,y-70,580,140,gold if j else mint,20,4,.3+.7*a)
        tag(1050,y,t,ice,270,.4+.6*a,50);tag(1330,y,u,gold if j else mint,270,.4+.6*a,56)
    base('壳还是 0.30 nm 厚',ice,46,710)


def s03():
    def right():
        x0,w=850,620
        line(x0,430,x0+w,430,g.ink,6)
        X=lambda v:x0+w*(log10(v)+1)/4
        for v,t in ((.1,'0.1'),(1,'1'),(10,'10'),(100,'100'),(1000,'1000')):
            line(X(v),418,X(v),442,g.ink,4);tag(X(v),480,t,g.sub,150,1,38)
        a=cue(2,.9)
        box(X(1),398,(X(100)-X(1))*a,64,BRICK,8,a=.35)
        tag((X(1)+X(100))/2,352,'纳米粒子',BRICK,400,a,52)
        tag(X(.25),330,'原子团',TEAL,220,cue(3),44);tag(X(560),330,'粉末',TEAL,190,cue(-1),44)
        tag(1160,546,'nm',g.sub,120,1,40)
    signpost('§14.13','纳米粒子','第六版下册　第 497–505 页','1–100 nm，有什么不同？',right)


def s04():
    t=during(3,4)
    x,y,r=480,430,210
    # shell slides away from the core
    dot(x-175*t,y,r,SHELL);dot(x-175*t,y,r-26,'0b2c40')
    particle(x+250*t,y,r-26,0)
    a=cue(-2)
    if a>.01:
        X=x+250*t
        line(X,y,X+r-26,y,ice,6,a);tag(X+(r-26)/2,y-40,'r − δ',ice,200,a,52)
    if t>.3:tag(305,172,'壳',gold,120,cue(4),56)
    tag(1250,300,'整颗球　r',ice,560,cue(2),58)
    tag(1250,410,'壳　厚 δ',gold,560,cue(4),58)
    tag(1250,520,'芯　r − δ',blue,560,cue(-1),58)
    base('模型　·　当成光滑的球',g.sub,40,712)


def s05():
    a,b=cue(2),cue(-2)
    tag(1120,246,'芯占多少',blue,600,a,50)
    tag(1120,346,'(1 − δ/r)³',blue,700,cue(3),76)
    line(840,420,1400,420,g.sub,2,.4)
    tag(1120,496,'壳占多少',gold,600,b,50)
    tag(1120,600,'1 − (1 − δ/r)³',gold,760,cue(-1),76)
    # volume as a stack of r³ and (r−δ)³
    for k,(s_,q,z) in enumerate([(330,SHELL,1),(290,CORE,cue(3))]):
        x0,y0,d=180+20*k,620-20*k,s_*.34
        with layer(opacity=z):
            box(x0,y0-s_,s_,s_,q,4)
            poly([(x0,y0-s_),(x0+d,y0-s_-d),(x0+s_+d,y0-s_-d),(x0+s_,y0-s_)],'ffd98c' if not k else '5d95bb')
            poly([(x0+s_,y0),(x0+s_+d,y0-d),(x0+s_+d,y0-s_-d),(x0+s_,y0-s_)],'c98f33' if not k else '2a5578')
    tag(370,690,'边长变一点，体积按三次方变',ice,680,cue(1),44)


def s06():
    for j,(r,f_,x,k) in enumerate([(30,F1,420,1),(15,F2_,1180,2)]):
        tag(x,186,f'{r} nm',ice,400,1,52)
        tag(x,264,f'1 − {1-DEL/r:.2f}³',g.sub,500,1,54)
        tag(x,356,f'{f_:.2f}%',gold,500,1 if not j else cue(2),96)
    # magnified ruler 5.86..5.96
    x0,w=270,1060;X=lambda v:x0+w*(v-5.86)/.10
    line(x0,580,x0+w,580,g.sub,5)
    for v in (5.86,5.88,5.90,5.92,5.94,5.96):line(X(v),568,X(v),592,g.sub,4);tag(X(v),628,f'{v:.2f}',g.sub,130,1,38)
    dot(X(F2_),580,17,gold)
    a=cue(3)
    dot(X(2*F1),580,17,mint,a=a);tag(X(2*F1),530,'正好翻倍',mint,300,a,46)
    b=cue(-1)
    if b>.01:bracket(X(F2_)+20,488,X(2*F1)-20,488,red,5,13);tag(X(5.91),446,'差 0.06',red,300,b,50)
    base('放大看这一小段　·　百分数',g.sub,38,704)


def s07():
    t=cue(2,1.8)
    # an arc of shell unrolls; the inner side is shorter and leaves gaps
    pieces=12
    for x,R in ((420,270),(1180,135)):
        th=520/ (2*R)
        y0=290
        for k in range(pieces):
            f=(k+.5)/pieces-.5
            ang=f*2*th
            out=2*R*th/pieces; inn=out*(R-84)/R
            xa,ya=x+R*sin(ang),y0+R*(1-cos(ang))
            xb,yb=x+f*520,y0+80
            X,Y,A=mix(xa,xb,t),mix(ya,yb,t),mix(ang,0,t)
            with layer(X,Y,1,A):
                poly([(-out/2,0),(out/2,0),(inn/2,84),(-inn/2,84)],gold)
    tag(420,210,'大颗粒',ice,500,1,50);tag(1180,210,'小颗粒',ice,500,1,50)
    a=cue(4)
    tag(420,540,'缝小',mint,400,a,52);tag(1180,540,'缝大',red,400,cue(-1),52)
    tag(800,640,'里面那圈比外面短，摊不满',ice,1200,cue(3),50)
    base('按平板算：3δ / r，就算多了',gold,44,712,cue(4))


def s08():
    t=cue(3,1.6)
    particle(400,420,190,0)
    tag(400,420,'30 nm',ice,300,1,52)
    arr(640,420,760,420,g.sub,9)
    for k in range(8):
        X,Y=925+182*(k%4),330+182*(k//4)
        particle(mix(1198,X,t),mix(420,Y,t),95*(.55+.45*t)*.93,0,a=cue(3,.5))
    tag(1198,200,'15 nm　× 8',ice,700,cue(3),50);tag(400,190,'切开重做',g.sub,500,cue(2),44)
    tag(400,668,'材料 1 份　·　表面 1 份',g.sub,660,1,46)
    tag(1205,668,'材料 1 份　·　表面 2 份',gold,720,cue(-1),50)


def s09():
    xy=axes(210,610,1240,410,[(0,'0'),(20,'20'),(40,'40'),(60,'60'),(80,'80'),(100,'100')],[(0,'0'),(20,'20'),(40,'40'),(60,'60')],'颗粒半径 / nm','表层占比 / %',0,104,0,68)
    f=lambda r:100*m.shell_fraction(r)
    if g.T<g.playing[3][0]:r=mix(100,96,cue(2,1.))
    else:
        r=mix(96,5,cue(4,1.6,.3))
        if cue(-2)>0:r=mix(5,1,cue(-2,1.5))
    path([xy(v,f(v)) for v in (100**(k/120) for k in range(121))],g.sub,4,.28)
    path([xy(v,f(v)) for v in (r*(100/r)**(k/120) for k in range(121))],gold,8)
    dot(*xy(r,f(r)),15,red)
    tag(xy(91,0)[0],xy(0,9.5)[1],'0.90%',gold,240,cue(3),52)
    a=cue(-3)
    if a>.01:
        dot(*xy(5,f(5)),11,gold);tag(xy(21,0)[0],xy(0,f(5)+8)[1],'5 nm　17%',gold,320,a,52)
    b=cue(-1)
    tag(xy(25,0)[0],xy(0,56)[1],'1 nm　66%',red,360,b,52)
    for v in (30,15):
        if r<v:dot(*xy(v,f(v)),9,ice)
    tag(xy(66,0)[0],xy(0,40)[1],'壳厚固定 0.30 nm',g.sub,520,1,44)


def atoms(x,y,R,sp,q='8fc3e0',edge=gold,pulse=0):
    n=int(R/sp)+1;out=[]
    for j in range(-n,n+1):
        for i in range(-n,n+1):
            X=(i+.5*(j%2))*sp;Y=j*sp*.866
            if hypot(X,Y)<=R:out.append((X,Y))
    for X,Y in out:
        e=hypot(X,Y)>R-sp*.95
        g.ball(x+X,y+Y,sp*.48,edge if e else q)


def s10():
    t=cue(2,1.3)
    particle(430,410,190,18,a=1-t)
    with layer(opacity=t):atoms(430,410,198,62)
    tag(430,660,'一个一个数',gold,600,cue(3),50)
    tag(1160,226,'课本数出来的表面原子',ice,720,cue(4),46)
    for j,(d,p,q,a) in enumerate([(5,50,g.sub,cue(4)),(2,82,gold,cue(5,.4,.2))]):
        y=340+150*j
        tag(890,y,f'直径 {d} nm',ice,260,.35+.65*a,44)
        bar(1040,y-34,330,68,a*p/100,q);tag(1452,y,f'{p}%',q,170,a,60)
    tag(1160,620,'直径，不是半径',red,600,cue(5),46)
    base('光滑球壳的算法，到这里就不能用了',ice,44,718,cue(1))


def s11():
    sp=104;x0,y0=230,240
    hi=cue(3)*(1-cue(5,.4));hs=cue(5)
    for j in range(4):
        for i in range(6):
            X,Y=x0+sp*i,y0+sp*j+50
            if i<5:line(X,Y,X+sp,Y,'5f8ca5',6)
            if j<3:line(X,Y,X,Y+sp,'5f8ca5',6)
            if j==0:
                path([(X,Y-36),(X,Y-84)],gold,6,.25+.75*hs,True)
    for j in range(4):
        for i in range(6):
            X,Y=x0+sp*i,y0+sp*j+50
            g.ball(X,Y,34,'f0c36a' if j==0 else '7fb6d6')
    for (i,j,a,q,ns) in ((2,2,hi,mint,((1,0),(-1,0),(0,1),(0,-1))),(3,0,hs,red,((1,0),(-1,0),(0,1)))):
        if a>.01:
            X,Y=x0+sp*i,y0+sp*j+50
            dot(X,Y,48,q,7,a)
            for u,v in ns:line(X+40*u,Y+40*v,X+sp*u-40*u,Y+sp*v-40*v,q,10,a)
    tag(1180,300,'里面　4 个邻居',mint,640,cue(4),54)
    tag(1180,410,'表面　少了 1 个',gold,640,cue(6),54)
    tag(1180,530,'能量更高，更容易反应',red,700,cue(-1),50)
    base('剖面示意　·　上边是外面',g.sub,38,718)


def s12():
    line(800,200,800,650,g.sub,2,.4)
    t=cue(2,1.8)
    for k in range(5):
        th=2*pi*k/5+.3
        R0=190+14*sin(g.T+k)
        for side_,x in ((0,420),(1,1180)):
            R=mix(R0,79,t) if not side_ else mix(R0,138+3*sin(g.T*2+k),t)
            X,Y=x+R*cos(th),420+R*.95*sin(th)
            if side_:
                dot(X,Y,68,'7bd3c6',a=.25);dot(X,Y,68,mint,5,.35+.65*cue(-2))
            particle(X,Y,46,8)
    tag(420,206,'光着',ice,400,1,52);tag(1180,206,'穿件外衣',mint,500,cue(-2),52)
    tag(420,668,'抱成团，表面少了',gold,660,cue(4),50);tag(1180,668,'隔开，还是散着',mint,660,cue(-1),50)


def s13():
    for j,(x,T,name,q) in enumerate([(520,m.AG_MELT_BULK_K,'块状银',g.sub),(1000,m.AG_MELT_NANO_K,'纳米银',gold)]):
        a=cue(3,1.1) if not j else cue(6,.9)
        h=380
        box(x-56,620-h,112,h,g.sub,12,a=.14);box(x-56,620-h*a*T/1300,112,h*a*T/1300,red if not j else gold,12)
        tag(x,668,name,ice,300,1,50)
        tag(x+196,620-h*T/1300,f'{T} K',red if not j else gold,240,a,60)
    for v in (0,500,1000):
        y=620-380*v/1300
        line(330,y,350,y,g.sub,4);tag(290,y,str(v),g.sub,110,1,38)
    line(350,240,350,620,g.sub,4)
    tag(350,202,'熔点 / K',g.sub,300,1,40)
    tag(1370,330,'水的沸点',blue,300,cue(-1),46);tag(1370,394,'也就 100 ℃',blue,340,cue(-1),50)
    base('课本第 498 页　·　小尺寸效应',g.sub,40,722)


def s14():
    t=during(4,6)
    for j,(x,name) in enumerate([(430,'大块金属'),(1150,'小颗粒')]):
        tag(x,200,name,ice,440,1 if not j else cue(4),52)
        box(x-210,250,420,360,'082036',14)
        if not j:
            for k in range(58):line(x-180,266+5.8*k,x+180,266+5.8*k,blue,3.4,.9)
        else:
            gap=mix(7,66,t);k=0
            while 12+gap*k<345:
                line(x-180,594-gap*k,x+180,594-gap*k,gold,7);k+=1
            if t>.5:bracket(x+236,594-gap*2,x+236,594-gap*3,red,5,12)
    tag(430,660,'挤成一片',blue,500,cue(3),50);tag(1150,660,'一格一格',gold,500,cue(5),50)
    tag(800,724,'间隔和原子数 N 成反比　·　式 14.39',g.sub,1000,cue(-1),40)


def s15():
    x0,y0=250,640
    V=lambda u:y0-(300*max(0,(1-u*u))**2+ (0 if abs(u)<1 else 900*(abs(u)-1)**2)+20)
    X=lambda u:800+360*u
    path([(X(-1.5+3*k/120),V(-1.5+3*k/120)) for k in range(121)],ALLOY,9)
    E_=y0-130
    dash(X(-1.36),E_,X(1.36),E_,g.sub,3,.6)
    a=cue(3)*(1-cue(-1,.4));b=cue(-1,1.3)
    u=-1+.28*sin(g.T*2.6)*(1-b)
    if g.T<g.playing[-1][0]:g.ball(X(u),V(u)-34,32,gold)
    else:
        xx=mix(X(-.70),X(1),b)
        ins=clamp(1-abs(b-.45)*2.4)
        g.ball(xx,mix(E_,V(1)-34,clamp(b*2-1)),32-10*ins,gold)
        dash(X(-.60),E_,X(.60),E_,gold,9,1)
    tag(800,V(0)-44,'一道坎',ice,300,cue(3),52)
    tag(360,250,'翻不过去',red,420,cue(5)*(1-b),52);tag(1250,250,'穿过去了',mint,420,b,54)
    tag(X(-1),y0+40,'朝上',g.sub,200,1,44);tag(X(1),y0+40,'朝下',g.sub,200,1,44)
    base('宏观量子隧道效应　·　低温',g.sub,38,724)


def s16():
    line(700,200,700,650,g.sub,2,.4)
    t=cue(2,1.5)
    for k in range(9):
        th=k*2.4;R=16+130*t*sqrt((k+.5)/9)
        with layer(370+R*cos(th),420+R*sin(th),1,k):
            poly([(-44,-30),(10,-46),(46,-8),(28,40),(-30,38)],'a5b6bf')
    tag(370,206,'磨碎',ice,400,cue(2),54)
    tag(1130,206,'关在小孔里长',mint,640,cue(4),54)
    box(780,270,700,330,'8fa3ad',16)
    grow=during(4,5)
    for k in range(5):
        x=850+140*k
        box(x-42,270,84,290,'0a2438',20)
        r=mix(6,42,grow)
        for j in range(3):dot(x,530-85*j,r*.97,gold)
        for q_ in range(4):
            u=(g.T*.5+q_/4+k*.13)%1
            if grow<.97:dot(x+24*sin(q_*9+k),276+u*200,5,ice,a=.9)
    a=cue(-2)
    if a>.01:bracket(850+280-42,640,850+280+42,640,red,5,12)
    tag(1130,690,'孔多大，颗粒就多大',gold,700,cue(-1),50)
    tag(370,690,'大块变小块',g.sub,500,cue(2),46)


def s17():
    two(f'{F2_:.2f}%',1,cue(-3,.4,.1))
    a=cue(-2)
    tag(800,300,'不到 2 倍',red,360,a,52)
    tag(800,420,'→',gold,160,1,80)
    base('光滑的球　·　壳厚 0.30 nm　·　没有抱团',g.sub,40,718)


def s18():
    a=[cue(1),cue(1,.5,-.5),cue(2,.5,.1),cue(2,.5,-.5)]
    with layer(opacity=.3+.7*a[0]):
        poly([(150,300),(330,300),(306,420),(174,420)],'dfeaec');ellipse(240,300,90,18,'8a5a2e')
        ellipse(345,346,26,32,'dfeaec',10)
        for k in range(3):path([(205+35*k+7*sin(j*.5+g.T*2),270-6*j) for j in range(12)],ice,4,.5)
    with layer(opacity=.3+.7*a[1]):
        piston(500,420,190,200,.55+.06*sin(g.T*1.4),14)
    with layer(opacity=.3+.7*a[2]):
        x,y=850,420
        line(x,y,x+230,y,g.sub,4);line(x,y,x,y-210,g.sub,4)
        path([(x+20+190*k/30,y-30-k-110*(k/30)**2.4) for k in range(31)],blue,7)
        path([(x+96-16*k/10,y-52-140*k/10) for k in range(11)],mint,7)
    with layer(opacity=.3+.7*a[3]):particle(1360,330,92,14)
    for j,(s_,k) in enumerate([('研究的是哪一块？',5),('条件是什么？',6),('哪一项说了算？',7)]):
        tag(300+500*j,560,s_,[blue,mint,gold][j],480,cue(k),54)
    line(200,490,1400,490,g.sub,2,.4)
    txt(800,680,'《物理化学》　全书完',46,g.sub,b=1,a=cue(-1))


def poster():
    particle(1080,470,190,18,'30 nm');particle(1390,566,95,18,'15 nm')
    tag(1390,720,'？',gold,z=96)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
