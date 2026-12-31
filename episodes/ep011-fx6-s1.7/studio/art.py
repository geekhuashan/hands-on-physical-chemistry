"""Episode 011 · original vector animation. Run from the episode folder."""
from pathlib import Path
import sys
from math import atan2, cos, exp, floor, hypot, log, pi, sin, sqrt

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from gasboard import *
import model as m

PAPER_SHOTS = {5, 7, 8, 9, 11, 15, 16, 18}


def orange(x,y,r):
    """Citrus flesh, pith, peel and a loose segment. Drawn entirely as paths."""
    local(x,y,r/184)
    ellipse(0,148,225,43,'081b2b',a=.61)
    fruit=cairo.RadialGradient(-96,-109,12,0,0,193)
    for t,q in ((0,'ffe993'),(.4,'ffb638'),(.73,'f38519'),(1,'ae4914')):
        fruit.add_color_stop_rgb(t,*g.color(q))
    dot(0,-16,176,fruit)
    for j in range(267):
        a=j*2.4
        u=(j/267)**.5*167
        dot(u*cos(a),-16+u*sin(a),1.2+(j%3)*.29,'ac5518',a=.36)
    path([(-81,-143),(-56,-187),(3,-199)],'7e6e36',9)
    poly([(-64,-172),(-115,-214),(-168,-221),(-224,-206),(-195,-178),(-107,-143)],
         grad(-169,-206,-127,-148,'97d76c','27643f'))
    path([(-77,-166),(-127,-182),(-213,-205)],'b4de80',3)
    local(57,21,.96)
    g.c.scale(.84,1)
    dot(0,0,171,'ffd876')
    dot(0,0,161,'fff4cc')
    for j in range(10):
        a,b=(j+.047)*pi/5,(j+.95)*pi/5
        g.c.new_path()
        g.c.arc(0,0,148,a,b)
        g.c.arc_negative(0,0,16,b,a)
        g.c.close_path()
        finish(grad(-44,-120,64,188,'ffcd4c','ff8e1c','fab145'))
        for i in range(13):
            theta=mix(a,b,(i+.6)/13)
            dist=38+(17*i+7*j)%67
            u=dist*cos(theta);v=dist*sin(theta)
            line(u,v,u+34*cos(theta),v+34*sin(theta),'ffef9e',3,.61)
    dot(0,0,12,'fff9df')
    g.c.restore()
    g.c.restore()

def stream(x,y,w,t,shift):
    """A spreading plume with or without advection. No time calibration."""
    for j in range(89):
        u=((j*53)%89)/89
        dist=(.3+.68*u)*sqrt(t)
        X=x+w*(.04+(dist*(.27+.2*sin(37*j))+.55*shift*t))
        Y=y+126*sin(j*2.39+t*2.1)*dist+24*sin(1.6*g.T+j)
        r=3.2+(j%5)*.64
        dot(X,Y,r+2,gold,a=.08)
        dot(X,Y,r,gold,a=.4+.53*u)

def home(n):
    a,b,o,d=colors()
    if n in (1,21,22):
        table=grad(0,500,0,599,'cc9251','784925','583922')
        box(96,511,1391,51,table,13)
        line(106,513,1475,513,'ffe0a7',3)
        for x in (211,1392):box(x,559,51,41,'764527',3)
        line(413,228,413,503,g.sub,6)
        line(368,228,469,228,g.sub,8)
        twist=(.77+.15*sin(g.T*4.39))*cue(2,1.1) if n==22 else .027*sin(g.T*2.34)
        local(458,231)
        g.c.rotate(-twist)
        path([(0,0),(4,46),(-4,87),(1,117)],'ffebbe',17)
        g.c.restore()
        stream(330,377,1119,during(),cue(2) if n!=21 else 0)
        orange(243,410,115)
        if n==1:
            bracket(341,190,1333,190,b)
            tag(818,239,'1 m',b,z=32)
        else:
            tag(952,186,'示意路径　·　无时间刻度',g.sub,593,z=25)
        line(1336,273,1336,510,g.sub,5)
        poly([(1337,270),(1423,286),(1337,322)],b)
        if n==21:
            box(1258,317,146,134,b,12,4)
            tag(1166,256,'察觉门槛',b,238,cue(3))
        if n==1:
            tag(479,662,'假如直飞  ·  450 m/s',mint,691,1,41)
            tag(940,662,'2.2 ms',gold,328,1,54)
            tag(1312,662,'能闻到吗？',ice,447,cue(2),42)
            tag(805,734,'空气分子的练习速率',gray,700,1,35)
        else:foot(1,-1)
    elif n==2:
        bracket(170,280,814,280,b)
        tag(492,215,'1 m',b,z=45)
        line(170,400,814,400,g.sub,3)
        u=during(1,3)
        for j in range(8):
            x=170+644*j/7
            if j/7<u:dot(x,400,7,b,a=.45)
        g.ball(170+644*u,400,23,o)
        tag(492,544,'假设空气分子一路直飞',g.ink,720,1,42)
        tag(492,633,'速率 450 m/s',b,604,1,49)
        tag(1190,242,'直飞 1 m',b,600,1,43)
        tag(1190,356,'约 2.2 ms',o,600,1,80)
        tag(1190,451,'1 ÷ 450 ≈ 0.0022 s',g.ink,640,1,39)
        line(904,515,1484,515,b,2,.7)
        tag(497,339,f'{u:.2f} m',ice,425,1,37)
        tag(1190,598,'闻到橙香也只用这么久？',g.ink,635,1,43)
        tag(1190,683,'中间会碰到谁？',o,573,cue(-1),41)
    elif n==3:
        if g.T<4.93:
            orange(288,432,148)
            tag(303,663,'气味分子',gold,z=44)
            tag(610,438,'≠',ice,z=69)
            for j in range(3):
                for k in range(3):g.ball(823+j*119,302+k*119,35,b)
            tag(975,663,'空气分子',b,z=44)
            tag(1327,391,'大小不同',ice,365,cue(2),43)
            tag(1327,494,'质量不同',ice,365,cue(2,1.8),43)
        else:
            box(119,172,749,538,PAPER,18)
            box(149,196,9,485,TEAL,3)
            txt(225,260,'上册  ·  第 39–44 页',41,TEAL,-1,1)
            txt(225,370,'§1.7　分子的碰撞频率',48,navy,-1,1)
            txt(225,454,'与平均自由程',48,navy,-1,1)
            for i in range(3):line(225,542+i*41,774-98*(i==2),542+i*41,navy,7,.16)
            for j in range(3):
                for k in range(3):g.ball(1037+j*166+16*cos(g.T+2*j+k),271+k*125+9*sin(k-3*j+g.T),29,b)
            tag(1210,632,'同种硬球模型',b,620,1,45)
            tag(1210,699,'平均能直走多远？',gold,643,cue(-1),43)

def paths(n):
    a,b,o,d=colors()
    if n==4:
        r=24
        t=during(2,2)
        u=during(3,5)
        P=(203+298*t+162*u,498-162*u)
        g.ball(203-2*r,498,r,b)
        g.ball(501+r*sqrt(2)+162*u,498+r*sqrt(2)+162*u,r,b)
        line(203,498,203+298*t,498,o,5)
        if u>.0:line(501,498,*P,o,5)
        g.ball(*P,r,gold)
        if u<.13:dot(501,498,39,o,4,clamp(t*3-2)*(1-u/.13))
        bracket(203,411,501,411,b)
        tag(353,358,'一次自由程',b,417,cue(4))
        side('只盯住金色这颗球',3,5)
        return
    P=[(173,337),(251,243),(381,295),(431,426),(576,357),(603,239),(753,331),
       (681,508),(516,566),(377,527),(288,422)]
    if n==6:
        P=[(175+(x-173)*.84,246+(y-239)*.84) for x,y in P]
        # Rotate the links as rigid rods, preserving arc length at every instant.
        L=sum(hypot(X-x,Y-y) for (x,y),(X,Y) in zip(P,P[1:]))
        f=cue(1,3.15)
        h=cue(1,.85)
        A=173
        now=0
        path(P,b,5)
        for x,y in P:point(x,y,b,8)
        for j,((x,y),(X,Y)) in enumerate(zip(P,P[1:])):
            seg=hypot(X-x,Y-y)
            C=mix((x+X)/2,A+now+seg/2,f)
            D=mix((y+Y)/2,601,f)
            theta=atan2(Y-y,X-x)*(1-f)
            dx,dy=seg*cos(theta)/2,seg*sin(theta)/2
            line(C-dx,D-dy,C+dx,D+dy,a if j%2 else b,9,.88*h)
            now+=seg
        g.ball(*P[-1],14,gold)
        arr(*P[0],*P[-1],o,6)
        direct=hypot(P[0][0]-P[-1][0],P[0][1]-P[-1][1])
        tag(1125,232,'同一把尺  ·  原长展开',g.ink,725,1,43)
        tag(1125,353,'路程  ≈  位移大小的',b,703,cue(2),46)
        tag(1125,445,f'{L/direct:.1f} 倍',o,538,cue(3),67)
        if cue(4)>.02:
            for k,(x,y) in enumerate(P[1:-1]):
                w=clamp(10*during(4,5)-k)
                if w:dot(x,y,18,gold,3,w)
            tag(1125,531,'转弯处发生了什么？',g.ink,616,cue(4),38)
        if f>.996:bracket(A,666,A+direct,666,o,5)
        tag(822,704,'青蓝   各段总长       金色   两端直线距离',g.ink,1198,1,40)
        return
    length=sum(hypot(X-x,Y-y) for (x,y),(X,Y) in zip(P,P[1:]))
    if n==5:
        for (x,y),(X,Y) in zip(P,P[1:]):dash(x,y,X,Y,b,2,.37)
        g.ball(*P[0],13,gold)
    u=during(1,2) if n==5 else 1
    position=u*length
    start=0
    for j,((x,y),(X,Y)) in enumerate(zip(P,P[1:])):
        s=hypot(X-x,Y-y)
        show=clamp((position-start)/s)
        if show>.0:
            end=(mix(x,X,show),mix(y,Y,show))
            line(x,y,*end,b,4.5)
            point(x,y,b,6)
            if show>=1:point(X,Y,b,6)
            if show<1 or j==len(P)-2:g.ball(*end,13,gold)
        if n==14:
            dot(X,Y,14,o,3,clamp(during(2,4)*11-j))
        start+=s
    if n==5 and cue(3)>.1:arr(*P[0],*P[-1],o,5)
    tag(465,673,{5:'青色折线　·　橙色位移',6:'把每一段排在一起',14:'数清总路程和碰撞数'}[n],g.ink,674,cue(2))
    if n==14:
        tag(1171,222,'邻居也在动',g.ink,678,1,45)
        tag(1171,319,'每秒平均路程    v均 × 1 s',b,655,cue(2),41)
        tag(1171,412,'z = √2 z₀ = √2 nσv均',o,713,cue(3,.35),51)
        line(887,479,1466,479,g.sub,3,cue(3))
        tag(1171,565,'λ = v均 / z',b,640,cue(4),61)
        tag(1171,685,'平均自由程',g.ink,600,cue(-1),42)
    else:
        side('跟着金点走',2,-1)

def target(n):
    a,b,o,d=colors()
    if n in (7,8):
        u=cue(2,1.51) if n==7 else 1
        x=200+375*u
        dash(123,327,830,327,a)
        for X,Y,Q in [(x,327,a),(575,507,b)]:
            dot(X,Y,90,Q,a=.26)
            dot(X,Y,90,Q,4)
            point(X,Y,Q,7)
        if n==8:
            for i,q in enumerate((a,b)):
                y=327+90*i
                line(575,y,575,y+90,q,6,cue(1+i))
                tag(420,y+45,'d/2',q,148,cue(1+i),32)
            bracket(712,327,712,507,o)
            tag(767,417,'d',o,103,cue(4),44)
        else:
            tag(405,661,'球心沿虚线运动',g.sub)
        side('球心的距离',2,4)
    elif n==9:
        r=112*(1+cue(4,1.54))
        dot(424,418,r,b,a=.16)
        dot(424,418,r,b,4)
        dot(424,418,r/2,a,a=.29)
        point(424,418,b,10)
        bracket(424,418,424+r,418,o)
        tag(424+r/2,378,'d',o,104,z=39)
        tag(433,688,'碰撞截面的半径为 d',b,608)
        side('沿飞行方向看过去',3,-1)
    else:
        if n==10 and cue(-1)>.06:
            pts=[(149,339),(412,542),(455,264),(668,509),(773,234)]
            for j,((x,y),(X,Y)) in enumerate(zip(pts,pts[1:])):
                angle=atan2(Y-y,X-x)
                local(x,y)
                g.c.rotate(angle)
                length=hypot(X-x,Y-y)
                box(0,-39,length,78,b,a=.22)
                for sign in (-1,1):line(0,39*sign,length,39*sign,b,3)
                ellipse(0,0,13,39,a,3)
                ellipse(length,0,13,39,b,3)
                line(0,0,length,0,g.ink,2,.65)
                g.c.restore()
            tag(480,666,'忽略拐角的重叠',b,763,1,42)
            tag(1180,273,'分段相加',g.ink,629,1,44)
            tag(1180,391,'扫过体积 ≈ σ × 路程',o,637,1,48)
            tag(1180,536,'平均目标数 ≈ nσL',g.ink,637,1,42)
            return
        width=538*(during(1,2) if n==10 else during(1,3))
        x,y=191,397
        box(x,y-126,width,252,b,a=.18)
        ellipse(x,y,47,126,b,4)
        for j in (1,-1):line(x,y+126*j,x+width,y+126*j,b,3)
        for j in range(36):
            X,Y=148+((97*j)%663),209+((j*71)%387)
            inside=abs(Y-y)<126 and x<X<x+width
            dot(X,Y,8,o if inside else g.sub,a=1 if inside else .48)
        ellipse(x+width,y,47,126,b,a=.28)
        ellipse(x+width,y,47,126,b,4)
        bracket(x,605,x+width,605,o)
        if n==10:
            tag(449,676,'路长  L',o,494,1,43)
            tag(1170,246,'圆面面积  σ',g.ink,619,1,43)
            tag(1170,367,'扫过体积   σL',o,660,cue(2),58)
            tag(1170,489,'数密度 n   每立方米的球数',g.ink,692,cue(2),42)
            tag(1170,606,'平均目标数   nσL',b,686,cue(3),50)
        else:
            tag(449,676,'1 秒的平均路程',o,494)
            side('画出目标区',2,4)

def other_balls(n):
    a,b,o,d=colors()
    if n==12:
        tag(800,178,'两支等长的速度箭头   ·   速率都是 v',g.ink,1327,1,44)
        for j,x in enumerate((334,805,1276)):
            if j:line(x-242,236,x-242,676,g.sub,2,.32)
            q=('同向','迎面','垂直')[j]
            hit=(2,4,6)[j]
            tag(x,280,q,b,421,1,43)
            if g.playing[hit-1][0]<=g.T<g.playing[(4,6,0)[j]-1][0] or j==2 and cue(hit)>.05:
                line(x-65,324,x+65,324,o,5,cue(hit,.6))
            if j<2:
                y=451
                if j==0:
                    for Y,c in ((407,b),(501,o)):arr(x-86,Y,x+88,Y,c,7)
                    line(x+88,411,x+88,496,g.sub,2,.68)
                else:
                    arr(x,y,x+174,y,b,7)
                    arr(x,y,x-174,y,o,7)
                    bracket(x-174,y+61,x+174,y+61,g.ink)
            else:
                y=533
                line(x-48,y-35,x-48,y,g.sub,3)
                line(x-84,y-35,x-48,y-35,g.sub,3)
                arr(x-84,y,x-84,y-174,b,7)
                arr(x-84,y,x+90,y,o,7)
                if cue(-3)>.015:
                    f=cue(-3,1.2)
                    arr(x+90,y,x+90-174*f,y-174*f,g.ink,6)
            tag(x,647,['0','2v','√2 v'][j],o,384,cue((2,4,-1)[j],.5),60)
        tag(800,726,'相对速率   ·   观察速度矢量之差',g.ink,1380,1,38)
    else:
        def pr(u,s):
            return exp(-.5*(u/s)**2)/(sqrt(2*pi)*s)
        xy=graph(126,582,623,320,[(-3,'−3'),(0,'0'),(3,'3')],[],'','',-4,4,0,.455,fs=33)
        tag(125+132,201,'概率密度',g.sub,398,1,40)
        tag(448,677,'速度分量 / 单颗标准差',g.ink,731,1,38)
        curve(xy,lambda v:pr(v,1),-4,4,b,6)
        p=cue(5,1.7)
        if p>.03:curve(xy,lambda v:pr(v,sqrt(2)),-4,4,o,6,p)
        tag(646,280,'单颗',b,249,1,37)
        tag(656,355,'两颗之差',o,260,p,37)
        if p>.02:
            k=mix(1,sqrt(2),p)
            bracket(*xy(-k,.093),*xy(k,.093),o)
        tag(1132,204,'同种稀薄气体  ·  热平衡',g.ink,696,1,42)
        tag(1132,293,'独立的高斯分量相减',b,680,cue(4),41)
        u=during(1,4)
        xx,yy=xy(-2.6+4.9*u,pr(-2.6+4.9*u,1))
        line(xx,yy,xx,582,b,3,.54*(1-p))
        dot(xx,yy,10,b,a=1-p)
        tag(1132,383,'方差 ×2    标准差 ×√2',o,719,cue(6),48)
        for j,c in enumerate((b,a,d)):
            x=866+196*j
            tag(x,465,'xyz'[j],c,80,1,39)
            L=103*mix(1,sqrt(2),cue(-2,1.4))
            line(x-51,530,x-51+L,530,c,10)
            line(x+52,500,x+52,557,g.ink,3)
        tag(1142,609,'三轴同比例放大',g.ink,687,cue(-2),42)
        tag(1142,693,'平均相对速率 = √2 × 平均速率',o,715,cue(-1),48)

def measure(n):
    a,b,o,d=colors()
    if n==15:
        tag(436,303,'v均',b,372,1,52)
        tag(436,484,'√2 nπd² v均',b,565,1,52)
        line(137,392,757,392,g.sub,3)
        for X,Y in ((432,303),(549,484)):
            line(X-44,Y+37,X+57,Y-36,o,6,cue(2))
        tag(447,638,'z = √2 nσv均',o,563,cue(3),38)
        side('路程除以碰撞次数',2,-1)
        if cue(3)>.01:line(1293,445,1388,445,b,5,cue(3))
    elif n==16:
        for j in range(4):
            for i in range(5):
                x=217+121*i+35*sin(i+j*2.23)
                y=249+j*117+23*sin(j+i)
                dot(x,y,34,b if (i,j)!=(2,1) else o,a=.54)
        bracket(183,185,251,185,b)
        tag(315,185,'d',b)
        tag(473,696,'同种硬球  ·  示意',g.ink,700,1,41)
        tag(1187,231,'室温附近的练习数',g.ink,658,1,44)
        tag(1187,370,'d = 0.37 nm',o,660,cue(2),59)
        tag(1187,506,'n = 2.5 × 10²⁵ m⁻³',b,711,cue(3),49)
        tag(1187,628,'平均速率 450 m/s',g.ink,672,cue(5),43)
    elif n==17:
        lengths=[46,104,32,18,155,72,34,67]
        h=m.path_length()*1e9
        X=191+3.74*sum(lengths)/len(lengths)
        dash(X,197,X,611,o,3)
        for j,v in enumerate(lengths):
            y=227+52*j
            f=1 if j==0 else cue(1+j//2,.88)
            if f>.025:
                line(191,y,191+3.74*v*f,y,b,6)
                point(191,y,b,7)
        tag(477,697,'8 段示例  ·  长度 / nm',g.ink,740,1,41)
        tag(X,165,'样本均值 66 nm',o,584,1,42)
        tag(1186,219,'同种硬球模型',g.ink,690,1,44)
        tag(1186,341,f'理论值  {h:.2f} nm',o,707,cue(1),52)
        tag(1186,450,'1 nm = 10⁻⁹ m',b,706,cue(2),45)
        tag(1186,571,'均值描述整组',ice,720,cue(3),42)
        tag(1186,646,'单段可长可短',ice,720,cue(4),45)
        for k in (0,50,100,150):
            xx=191+3.74*k
            line(xx,619,xx,632,g.sub,2)
            tag(xx,655,str(k),g.sub,93,1,32)
        line(191,619,782,619,g.sub,3)
    elif n==18:
        tag(447,262,'450 m/s',a,592,1,56)
        line(131,369,761,369,g.sub,3)
        tag(450,453,'65.76 × 10⁻⁹ m',b,628,cue(2),45)
        tag(1183,213,'同种硬球模型  ·  单颗平均',g.ink,736,1,42)
        tag(1183,355,'z = v均 / λ',o,697,cue(2),56)
        tag(1183,484,'约 6.8 × 10⁹ s⁻¹',b,707,cue(3),57)
        tag(1183,610,f'约 {m.frequency()/1e8:.0f} 亿次 / 秒',o,708,cue(4,.24,.23),60)
        if cue(5)>.01:
            bracket(155,612,732,612,g.sub)
            tag(451,683,'直走 1 m？',g.ink,662,cue(5),44)
    else:
        for j,q in enumerate((a,b)):
            X=166+700*j
            box(X,198,586,269,q,8,4)
            f=1/(1+j*(cue(1,1.3) if n==19 else 1))
            gas(X+8,212,570,247,round(28*f),r=7,scale=.64)
            den='n' if not j else ('减半中' if n==19 and cue(1,1.3)<.99 else 'n / 2')
            tag(X+(286 if n==19 else 414),554,den,q,310,1,43)
            if n==20 and cue(3)>.01:
                l=218*(1+j)
                bracket(X+15,498,X+15+l,498,o)
                tag(X+139,554,f'{round(m.path_length(m.N/(j+1))*1e9)} nm',o,210,cue(3,.35),42)
        if n==19:
            tag(800,155,'同体积  ·  同温  ·  同种硬球',g.ink,1250,1,41)
            tag(800,674,'数密度减半，平均能走多远？',o,1373,cue(4),47)
        else:
            tag(800,675,'单颗球的碰撞频率减半，平均自由程翻倍',g.ink,1393,cue(2),46)

def scene(n):
    if n<=3 or n>=21:home(n)
    elif n in (4,5,6,14):paths(n)
    elif n<=11:target(n)
    elif n<=13:other_balls(n)
    else:measure(n)

def closing():
    f=1-.5*during(3,5)
    piston(1064,559,302,294,f,24)
    tag(1222,605,'气体量、温度不变',gold,600,cue(3),41)

def poster():
    for j in range(3):
        path([(930+i*5.45,310+j*99+66*sin(i*.096+.9*j)) for i in range(101)],mint,2.4,.47)
    orange(1108,622,166)
    trail=[(1162,429),(1217,319),(1139,252),(1273,276),(1322,383),(1414,318),
           (1487,432),(1409,552),(1487,635)]
    path(trail,gold,5)
    for x,y in trail:g.ball(x,y,11,gold)
    for x,y in ((1000,295),(1247,202),(1349,489),(1499,265),(1359,672),(1291,320)):
        g.ball(x,y,19,GLASS)


def frame(row,t,burn=True):
    if row["id"]==23:
        def revisit():
            if cue(3)<.08:
                orange(225,404,112)
                line(115,516,1456,516,g.sub,7)
                line(1369,288,1369,510,mint,6)
                poly([(1369,288),(1434,311),(1369,342)],mint)
                dash(348,396,1369,396,gray)
                P=[(354,396),(503,305),(756,414),(670,224),(912,343),(805,472),(516,408),(693,314),(442,362)]
                path(P,mint,5)
                g.ball(*P[-1],14,gold)
                tag(910,180,'一直向前  ·  1 m 约需 2.2 ms',ice,1312,1,44)
                tag(795,610,'频繁碰撞，走得远也可能还在原处',gold,1414,1,50)
                tag(795,704,'闻到还需局部浓度达到门槛',ice,1240,1,42)
            else:
                tag(467,253,'下一集    §1.8    实际气体',mint,783,1,42)
                tag(460,393,'体积减半',ice,730,1,68)
                tag(464,506,'压强会翻倍吗？',gold,788,1,58)
                closing()
                endline()
        return g.compose(row,t,TITLES[-1],revisit,paper=False,burn=burn)
    return compose(row,t,scene,PAPER_SHOTS,closing,burn)

if __name__=='__main__':
    g.main(TITLES,frame)
