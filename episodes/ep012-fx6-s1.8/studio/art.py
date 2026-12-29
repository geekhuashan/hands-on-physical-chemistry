"""Episode 012 · original vector animation. Run from the episode folder."""
from pathlib import Path
import sys
from math import atan2, cos, exp, floor, hypot, log, pi, sin, sqrt

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from gasboard import *
import model as m

PAPER_SHOTS = {5, 6, 8, 9, 10, 14, 15, 16, 17, 18, 19, 20}


def pump(x,y,scale,f,heat=0):
    """A floor pump, closed outlet. Dial deflection is schematic, not safety advice."""
    local(x,y,scale)
    q,b,o,d=colors()
    rubber='123244'
    for w,c in ((24,'04101a'),(13,'456374'),(3,'b9c8c2')):
        g.c.new_path()
        g.c.move_to(59,-36)
        g.c.curve_to(237,53,307,-87,268,-195)
        finish(c,w)
    ellipse(7,4,194,25,'051525',a=.62)
    metal=grad(-85,0,85,0,'587c8b','dae0dc','698fa3','2c4859')
    box(-167,-22,334,34,grad(0,-22,0,12,'5b8699','072236'),13)
    box(-92,-353,184,331,metal,14)
    box(-71,-338,142,302,'142e42',6)
    top=-36-302*f
    box(-69,top,138,-36-top,'107c90',6,a=.46)
    box(-69,top,138,-36-top,'f99534',6,a=.4*heat)
    gas(-65,top+2,130,-40-top,20,r=4.3,scale=.62)
    for j in range(1,11):
        line(48 if j%2==0 else 57,-36-j*30.2,68,-36-j*30.2,ice,2,.64)
    box(-12,top-305,24,305,grad(-12,0,12,0,'51788a',ice,'497084'),2)
    box(-68,top-22,136,22,grad(0,top-22,0,top,'e4edea','618196'),4)
    line(-66,top,66,top,gold,5)
    box(-108,-372,216,34,metal,12)
    box(-158,top-327,316,42,rubber,17)
    for j in (-1,1):
        box(-51+106*j,top-331,102,51,grad(0,top-331,0,top-280,'ed9657','d4682f','95391d'),13)
        for k in range(-3,4):
            X=106*j+k*11
            line(X,top-324,X,top-288,'89451e',2,.62)
    gauge(264,-241,141,100*.89/f*(1+.19*heat),0,350,'kPa',7,False,True)
    g.c.restore()

def hook(n):
    a,b,o,d=colors()
    if n in (1,2,21):
        f=.89-.48*(cue(1,1.02) if n==1 else 1)
        heat=(cue(1,1) if n==1 else 1)-(cue(5,1.21) if n==1 else (cue(3,2) if n==2 else 1))
        pump(315,683,.82,f,heat)
        if n==2:
            for j in range(3):
                y=562+39*j
                path([(230-i*5,y+6*sin(i*.65+g.T*4)) for i in range(20)],o,4,heat)
        tag(531,712,'封闭出口的示意模型　·　绝对压强',g.sub,754,z=25)
        side('先等一等' if n!=21 else '回到生活中',2,-1,extra='不用于判断设备安全' if n==21 else '')
    elif n==4:
        for j,f in enumerate((1,1-.5*cue(2,1.51))):
            x=222+685*j
            piston(x,495,249,243,f,17,temp=f'{f:.2f} L/mol')
            gauge(x+384,350,105,m.pressure(1),0,6,'MPa',6,hidden=bool(j))
        foot(2,3)
    else:
        piston(257,602,336,338,1,21,bath=True,temp='300 K')
        tag(713,306,'N₂',b,154,cue(3),44)
        side('换一只恒温容器',3,4)

def size(n):
    a,b,o,d=colors()
    if n==6:
        t=cue(2,1.25)
        r=5+110*t
        for j,q in enumerate((b,a)):
            X=441+(-1 if not j else 1)*(r+45*(1-t))
            dot(X,425,r,q,a=.26)
            dot(X,425,r,q,4)
            point(X,425,q)
        bracket(326,621,556,621,o)
        tag(441,687,'球心不能挤到一起',o,554,cue(3))
        side('先看大小',2,4)
    elif n==9:
        for j,v in enumerate((1,.5)):
            y=274+177*j
            w=907*v
            tag(211,y,f'{v:.2f} L/mol',b,211)
            box(354,y-37,w,74,b,6,a=.65)
            box(354+w-907*m.B,y-37,907*m.B,74,o,3)
            tag(354+w+108,y,f'{100*m.B/v:.2f}%',o,199,cue(2+j),34)
        tag(811,553,'色带长度不变，分母不同',g.ink,865,cue(2))
        foot(1,3)
    elif n in (8,11):
        piston(217,651,322,401,.94,21)
        bar_x=603
        span=(401-6)*.94
        box(bar_x,645-span,48,span,b,4,a=.43)
        box(bar_x,645-span*m.B,48,span*m.B,o,3,a=cue(2) if n==8 else 1)
        if cue(2)>.2:
            arr(760,638,656,638,o,4)
            tag(789,629,'b',o,75,z=38)
        tag(531,706,'色带用来记账',b,591,cue(5))
        side('每摩尔扣去同一份',2,-1)
    elif n==14:
        for j,f in enumerate((1,2)):
            x=358+716*j
            tag(x,198,'密度 n' if not j else '密度 2n',[b,a][j],291)
            for i in range(f):
                for k in range(f):
                    X=x+(i-.5*j)*136
                    Y=385+(k-.5*j)*136
                    box(X-65,Y-65,130,130,[b,a][j],6,a=cue(1+j+k)*.84)
                    tag(X,Y,'1 份',ice,116,cue(1+j+k),30)
        tag(747,385,'→',o,114,cue(3),62)
        tag(802,552,'近壁分子数 × 每颗分子受到的平均作用',g.ink,931,cue(4),29)
        foot(1,-1)
    else:
        t=cue(4,1.38) if n==12 else 1
        x=439+264*t
        box(111,216,673,403,g.sub,4,3)
        line(784,215,784,619,o,9)
        tag(733,175,'右壁',o,191)
        for j in range(14):
            a0=j*2*pi/14+.037*sin(g.T*2.1+j)
            X=x+234*cos(a0)
            Y=418+162*sin(a0)
            if X<753:
                g.ball(X,Y,18,GLASS)
                if cue(2)>.2 and j%2==0:arr(x,418,mix(x,X,.48),mix(418,Y,.48),b,4)
        g.ball(x,418,22,gold)
        if t>.9:
            arr(x-22,418,x-185,418,o,6)
            if n==13:arr(795,418,872,418,o,4)
        tag(435,685,'吸引项　·　示意',g.sub,493)
        side({7:'再看吸引',12:'平均作用',13:'回到压力表'}[n],2,-1)

def plots(n):
    a,b,o,d=colors()
    if n in (5,10):
        x0,x1,yt=.4,1.12,7.2
        xt=[.5,.75,1];ys=[0,2,4,6]
    elif n==19:
        x0,x1,yt=.093,.28,33.
        xt=[.1,.15,.2,.25];ys=[0,10,20,30]
    else:
        x0,x1,yt=.022,.246,154.
        xt=[.1,.15,.2];ys=[0,50,100,150]
    xy=graph(188,595,639,361,[(v,v) for v in xt],[(v,v)for v in ys],
             'Vₘ / (L/mol)','压强 / MPa',x0,x1,0,yt)
    curve(xy,m.ideal,x0,x1,g.sub,3,.86,111,True)
    if n in (5,10):
        v=mix(1,.5,cue(2,1.71))
        f=m.ideal
        if n==10:
            u=cue(2,1.5)
            f=lambda x:mix(m.ideal(x),m.terms(x)[0],u)
            curve(xy,f,x0,x1,a,4.7)
            tag(579,227,'蓝线　只修正体积',a,401,cue(2),26)
        guides(xy,v,f(v),a,x0)
        point(*xy(1,m.ideal(1)),g.sub,7)
    elif n==19:
        v=mix(.26,.10,cue(2,2.21))
        curve(xy,m.pressure,x0,x1,a,4.6)
        for z,q in ((m.pressure(v),a),(m.ideal(v),o)):
            point(*xy(v,z),q,8)
        dash(*xy(v,0),*xy(v,m.pressure(v)),b)
        tag(665,219,'实线　完整模型',a,333,cue(2),26)
        tag(665,267,'虚线　理想参照',g.sub,333,cue(2),26)
    else:
        dash(*xy(m.B,0),*xy(m.B,yt),o,4)
        tag(xy(m.B,0)[0],640,'b',o,64)
        v=mix(.105,.0553,during(1,3))
        curve(xy,lambda x:m.terms(x)[0],v,x1,a,5)
        point(*xy(v,m.terms(v)[0]),a)
        tag(660,261,'只看体积项',a,324)
    side({5:'先画理想虚线',10:'只减去体积 b',19:'再小一些',20:'不能越过的边界'}[n],2,-1)

def evaluate(n):
    a,b,o,d=colors()
    if n==15:
        for j,label in enumerate(('RT / (Vₘ − b)','− a / Vₘ²')):
            X=446+j*679
            tag(X,355,label,[a,o][j],603,cue(1+j),73)
            tag(X,489,'先减体积' if j==0 else '再减压强',[a,o][j],567,cue(4+j),37)
        foot(2,3)
    elif n in (16,17):
        v=1 if n==16 else .5
        up,down=m.terms(v)
        t=cue(4,1.31)
        for j,(value,label,q) in enumerate(((up,'只减体积',a),(up-down*t,'再减压强',b))):
            x=258+351*j
            scale=316/(up+.07)
            height=value*scale*cue(2,1.25)
            box(x-83,604-height,166,height,q,7,a=.74)
            tag(x,561-height,f'{value:.3f}',q,222,cue(2),37)
            tag(x,654,label,q,269,cue(2+j))
            if j:box(x-83,604-height-down*t*scale,166,down*t*scale,o,a=.7)
        line(115,604,800,604,g.ink,3)
        tag(433,172,'压强 / MPa',g.sub)
        side(f'Vₘ = {v:.2f} L/mol',3,5)
    else:
        yref=4.82
        xy=graph(205,589,592,372,[],[(p,f'{p:.2f}') for p in (4.82,4.86,4.90,4.94)],
                 '只放大读数附近','压强 / MPa',0,1,yref,4.96)
        values=[2*m.pressure(1),m.pressure(.5)]
        for j,(value,q) in enumerate(zip(values,(a,o))):
            y=mix(yref,value,cue(1+j*2,1.47))
            X,Y=xy(.27+.46*j,y)
            line(X,589,X,Y,q,5)
            point(X,Y,q)
            tag(X,Y-45,'初压 × 2' if not j else '终压',q,223,cue(1+j*2))
            dash(X,Y,xy(.5,y)[0],Y,q)
        if cue(3)>.96:
            bracket(*xy(.5,values[0]),*xy(.5,values[1]),b)
        side('把差别放大看',3,5)

def scene(n):
    if n<5 or n==21:hook(n)
    elif n in (5,10,19,20):plots(n)
    elif n<15:size(n)
    else:evaluate(n)

def closing():
    for j in range(2):
        x=1008+267*j
        piston(x,493,145,209,.88-.43*during(3,5),13,bath=True,temp='较冷' if j else '较热')
        tag(x+72,181,'N₂',mint,172,cue(2))

def poster():
    pump(1060,748,1.02,.60,.3)
    arr(942,333,942,478,gold,6)


def frame(row,t,burn=True):
    return compose(row,t,scene,PAPER_SHOTS,closing,burn)

if __name__=='__main__':
    g.main(TITLES,frame)
