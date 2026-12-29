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

PAPER_SHOTS = {2, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18}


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
        foot(2 if n==1 else 1,-1)
    elif n==2:
        u=during(1,3)
        bracket(173,258,815,258,b)
        tag(492,201,'1 m',b,z=33)
        line(173,400,815,400,g.sub,2)
        point(173+642*u,400,o,18)
        tag(469,563,'假如中途一次都不碰',o,664,cue(3),33)
        side('取平均速率 450 m/s',3,4)
    elif n==3:
        orange(270,439,139)
        for j in range(3):
            for k in range(4):g.ball(518+j*105,253+k*112,27,b)
        tag(612,686,'空气硬球模型',b,401,cue(3))
        side('先把两种粒子分清',3,4)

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
    if n==6:P=[(x,235+(y-235)*.68) for x,y in P]
    length=sum(hypot(X-x,Y-y) for (x,y),(X,Y) in zip(P,P[1:]))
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
        if n==6 and cue(1)>.01:
            f=cue(1,2.16)
            line(mix(x,138+666*start/length,f),mix(y,604,f),
                 mix(X,138+666*(start+s)/length,f),mix(Y,604,f),a if j%2 else b,8,.85)
        if n==14:
            dot(x,y,14,o,3,clamp(during(3,4)*11-j))
        start+=s
    if n==5 and cue(3)>.1 or n==6:arr(*P[0],*P[-1],o,5)
    tag(465,673,{5:'青色折线　·　橙色位移',6:'把每一段排在一起',14:'数清总路程和碰撞数'}[n],g.ink,674,cue(2))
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
        tag(449,676,'路长' if n==10 else '1 秒的平均路程',o,494)
        side('画出目标区',2,4)

def other_balls(n):
    a,b,o,d=colors()
    if n==12:
        for j in range(2):
            t=during(1,2) if not j else during(3,3)
            y=245+223*j
            tag(221,y,'同向' if j==0 else '迎面',g.ink,183,z=37)
            x=399+363*t
            X=721+363*t if not j else 1172-363*t
            line(308,y,1369,y,g.sub,2)
            for xx,q,direction in ((x,b,1),(X,o,1 if not j else -1)):
                if abs(X-x)>187 or not j:arr(xx,y,xx+92*direction,y,q,5)
                point(xx,y,q,21)
            bracket(x,y+74,X,y+74,g.sub)
        foot(2,3)
    else:
        xy=graph(134,602,697,377,[(-3,'−3'),(0,'0'),(3,'3')],[],'速度分量（归一化）','概率密度',-4,4,0,.44)
        for j,q in enumerate([b,o]):
            sd=sqrt(1+j)
            f=lambda v:exp(-.5*(v/sd)**2)/(sqrt(2*pi)*sd)
            curve(xy,f,-4,4 if not j else -4+8*cue(2,1.6),q,5)
            tag(704,243+66*j,['单颗','两颗之差'][j],q,221,cue(1+j))
        side('两颗硬球都在动',3,-1)

def measure(n):
    a,b,o,d=colors()
    if n==15:
        tag(436,303,'v均',b,372,cue(1),52)
        tag(436,484,'√2 nπd² v均',b,565,cue(1),52)
        line(137,392,757,392,g.sub,3)
        for X,Y in ((432,303),(549,484)):
            line(X-44,Y+37,X+57,Y-36,o,6,cue(2))
        tag(447,638,'z = √2 nσv均',o,563,cue(3),38)
        side('路程除以碰撞次数',2,-1)
    elif n==16:
        for j in range(4):
            for i in range(5):
                x=217+121*i+35*sin(i+j*2.23)
                y=249+j*117+23*sin(j+i)
                dot(x,y,34,b if (i,j)!=(2,1) else o,a=.54)
        bracket(183,185,251,185,b)
        tag(315,185,'d',b)
        tag(473,696,'相同大小　·　示意',g.sub)
        side('室温附近的练习数',2,4)
    elif n==17:
        lengths=[46,104,32,18,155,72,34,67]
        h=m.path_length()*1e9
        X=191+3.74*sum(lengths)/len(lengths)
        dash(X,197,X,611,o,3)
        for j,v in enumerate(lengths):
            y=227+52*j
            line(191,y,191+3.74*v*cue(1+j//2,.88),y,b,6)
            point(191,y,b,7)
        tag(465,675,'示意样本　·　长短不一',g.sub,556)
        tag(X,170,'均值',o)
        side('理论平均自由程',1,2,extra=f'保留两位小数约 {h:.2f} nm')
    elif n==18:
        tag(447,262,'450 m/s',a,592,1,56)
        line(131,369,761,369,g.sub,3)
        tag(450,453,'65.76 × 10⁻⁹ m',b,628,cue(2),45)
        num=round(m.frequency()/1e8*during(2,4))
        number(447,623,num,'亿次 / 秒',o,55,614,cue(3))
        side('看每颗球的平均值',3,4)
    else:
        for j,q in enumerate((a,b)):
            X=166+700*j
            box(X,198,586,269,q,8,4)
            f=1/(1+j*cue(1,1.3))
            gas(X+8,212,570,247,round(28*f),r=7,scale=.64)
            tag(X+286,550,'n' if not j else 'n / 2',q,555,cue(1),37)
            if n==20:
                l=218*(1+j*cue(3,1.11))
                bracket(X+15,498,X+15+l,498,o)
                tag(X+93,553,f'{round(m.path_length(m.N/(j+1))*1e9)} nm',o,166,cue(3))
        foot(1 if n==19 else 3,-1)

def scene(n):
    if n<=3 or n>=21:home(n)
    elif n in (4,5,6,14):paths(n)
    elif n<=11:target(n)
    elif n<=13:other_balls(n)
    else:measure(n)

def closing():
    f=1-.47*during(3,5)
    piston(1064,559,302,294,f,24)
    tag(1222,605,'空间越来越小',gold,552,cue(3))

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
    return compose(row,t,scene,PAPER_SHOTS,closing,burn)

if __name__=='__main__':
    g.main(TITLES,frame)
