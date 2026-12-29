"""Episode 013 · original vector animation. Run from the episode folder."""
from pathlib import Path
import sys
from math import atan2, cos, exp, floor, hypot, log, pi, sin, sqrt

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from gasboard import *
import model as m

PAPER_SHOTS = {5, 6, 7, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20, 22}


MID=(m.LIQ+m.GAS)/2

def exchanger(x,y,s,active=1):
    local(x,y,s)
    shade='7da3af'
    ellipse(0,196,325,25,'06111b',a=.43)
    for j in (-1,1):box(188*j-42,121,84,67,shade,7)
    box(-307,-192,607,352,'405d71',24)
    box(-325,-204,605,352,grad(-287,-172,284,177,'ebfbf2','a0c2c9','6e99a7'),24)
    box(34,-169,215,274,'2a495b',12)
    for i in range(7):
        y0=-141+i*35
        Q='ed7a32' if i<4 else '64dbd2'
        line(65,y0,218,y0,Q,12,.9)
        if i<6:
            X=218 if i%2==0 else 65
            line(X,y0,X,y0+35,Q,12)
        u=(g.T*.9)%1
        dot(mix(65,218,u if i%2==0 else 1-u),y0,5,ice,a=active)
    local(-140,-26)
    dot(0,0,144,'263e51')
    dot(0,0,132,'152b3e')
    for k in range(5):
        local(0,0)
        g.c.rotate(2.6*g.T+k*2*pi/5)
        g.c.new_path()
        g.c.move_to(0,0)
        g.c.curve_to(36,-11,106,-24,118,30)
        g.c.curve_to(118,91,16,41,0,0)
        finish(grad(11,0,121,33,'93b3b4','355b72'))
        g.c.restore()
    dot(0,0,25,shade)
    for k in (46,75,102,127,144):dot(0,0,k,'8eacbb',3,.65)
    for k in range(5):
        a0=k*pi/5
        line(-144*cos(a0),-144*sin(a0),144*cos(a0),144*sin(a0),'99b3b8',2.2,.68)
    g.c.restore()
    for j in range(3):
        path([(-141-4*i,-48+j*52+14*sin(i*.17+g.T*3)) for i in range(75)],gold,4,active*.88)
    g.c.restore()

def twins(n):
    a,b,o,d=colors()
    for j,t in enumerate((m.HOT,m.COLD)):
        x=289+718*j
        nvol=10
        if n==4:nvol=10-1.61*during(1,3)
        if n==19:nvol=10-6.59*(during(1,2) if j else during(3,4))
        _,fraction,fill=m.state(nvol,t)
        temp='110 K' if j else '298 K'
        piston(x,472,276,225,nvol/10,22,liquid=fill,bath=True,temp=temp)
        if n==4:
            for k in (-1,1):
                X=x+138+158*k
                arr(X,374,X+92*k,374,o,4)
        if n==19:
            tag(x+138,165,'气液分界' if j else '均匀流体',b if j else o,397,cue(2 if j else 4))
    foot(3 if n==3 else 1,-1)

def engine(n):
    a,b,o,d=colors()
    if n in (1,21):
        exchanger(527,439,.947,cue(2,1.2))
        tag(465,686,'盘管中流动的是制冷剂',b,630,cue(-2))
        side('夏天的外机',2,-1)
    elif n==2:
        exchanger(548,379,.89,cue(1))
        piston(1096,492,239,230,.89-.38*during(1,2),19,temp='室温空气')
        foot(3,5)
    elif n in (3,4,19):twins(n)

def trace(n):
    a,b,o,d=colors()
    warm=n==5
    t=m.HOT if warm else m.COLD
    if n==5:v=11.4-8.35*during(2,4)
    elif n==6:v=11.4-(11.4-m.GAS)*during(1,3)-.28*cue(4,1.13)
    elif n==7:v=m.GAS-.28-(m.GAS-.28-MID)*during(1,3)
    elif n==12:v=MID-(MID-m.LIQ)*during(1,1)-(m.LIQ-1.61)*cue(4,1.06)
    p,x,fill=m.state(v,t)
    top=29 if warm else 4
    xy=graph(143,544,625,271,[(v,v) for v in (2,4,6,8,10,12)],
             [(z,z) for z in ([0,10,20] if warm else [0,1,2,3,4])],
             'Vₘ / b','p / MPa',1,12,0,top)
    fn=lambda v:m.state(v,t)[0]
    left=2.52 if warm else 1.59
    curve(xy,fn,left,12,b,5,steps=342)
    if not warm:
        for l in (m.LIQ,m.GAS):point(*xy(l,m.PSAT),b,7,True)
    guides(xy,v,p,o,1)
    tag(646,219,f'{t:.0f} K',b,212,z=30)
    count=round(31*(1-x)/max(.01,1-fill))
    top=piston(891,515,224,263,v/12,count,liquid=fill)
    gauge(1333,341,136,p,0,30 if warm else 4,'MPa',6 if warm else 4)
    tag(1335,536,f'{p:.2f} MPa',o,301,z=32)
    if n==6 and fill>0:
        dot(1003,499,24,a,4)
        dot(1003,504,6,a)
    if n==7:
        dash(878,509-(263-6)*m.GAS/12,1124,509-(263-6)*m.GAS/12,g.sub)
        tag(994,561,'液层逐渐增厚',a,281,cue(2),25)
    foot(1 if n!=6 else 3,-1,top=629)

def fractions(n):
    a,b,o,d=colors()
    if n==8:
        for j,r in enumerate((1,m.LIQ/m.GAS)):
            x=179+j*373
            ht=317*r
            box(x,572-ht,241,ht,b if not j else a,4,a=.17)
            box(x,572-ht,241,ht,b if not j else a,5,3)
            gas(x+7,576-ht,227,ht-11,17,r=4.2,scale=.6 if not j else .16)
            tag(x+120,628,'饱和蒸气' if not j else '饱和液体',g.ink,315)
            tag(x+120,524-ht,'1 mol',b if not j else a,175)
        side('纯氮　·　110 K',1,4)
    elif n==9:
        box(179,218,541,411,b,6,3)
        gas(189,234,521,231,19,scale=.43)
        box(180,471,539,157,a,a=.46)
        for j in range(5):
            for i in range(14):
                x=208+i*37+3*sin(j+2*g.T+i)
                y=489+j*29+3*cos(i+3*g.T)
                dot(x,y,6,a)
        line(180,471,719,471,a,4)
        arr(399,527,399,383,o,6)
        arr(513,383,513,527,b,6)
        tag(454,691,'动态平衡　·　平均进出速率相等',b,696,cue(2))
        side('保持两相平衡',4,1)
    elif n==10:
        p,x,f=m.state(MID)
        piston(168,627,226,379,1,16,liquid=f)
        for j,v in enumerate((x,f)):
            X=454;Y=317+206*j
            u=cue(2 if j==0 else 4,1.32)
            tag(645,Y-65,'物质的量' if not j else '所占体积',g.ink,342)
            box(X,Y-20,369,40,b,5,a=.29)
            box(X,Y-20,369*v*u,40,a,4)
            tag(632,Y+68,f'液相 {100*v:.1f}%',a,372,u)
        side('取共存段的正中点',2,5)
    else:
        for j,z in enumerate((m.LIQ,m.GAS)):
            X,Y=220,287+188*j
            width=556*z/m.GAS
            tag(163,Y,'液' if not j else '气',g.ink,79,z=37)
            box(X,Y-32,width*cue(1+j*2,1.6),64,[a,b][j],7,a=.81)
            tag(439,Y+75,f'{z*m.B*1000:.4f} L/mol',[a,b][j],440,cue(1+j*2))
        tag(430,665,'两相各取 1 mol 来比较',g.sub,600,cue(4))
        side('同样的物质的量',2,5)

def critical(n):
    a,b,o,d=colors()
    if n in (13,14):
        xy=graph(192,590,627,365,[(v,v) for v in (2,3,4,6,8)],[(v,v) for v in (2,2.5,3,3.5)],
                 'Vₘ / b','p / MPa',1,9,1.53,3.76)
        if n==13:
            for j,t in enumerate((110,115,120,124,126)):
                lo,hi,p=m.coexistence(t)
                frac=clamp(during(1,4)*5-j)
                x0=mix((lo+hi)/2,lo,frac)
                x1=mix((lo+hi)/2,hi,frac)
                if frac>.001:
                    line(*xy(x0,p),*xy(x1,p),b,5)
                    for X in (x0,x1):point(*xy(X,p),o,8)
                    tag(xy(hi,p)[0]+69,xy(hi,p)[1],str(t)+' K',g.sub,109,frac,23)
        else:
            u=during(1,2)
            t=110+(126.15-110)*u
            lo,hi,p=m.coexistence(round(t,3))
            if u<.999:
                line(*xy(lo,p),*xy(hi,p),b,5)
                for v in (lo,hi):point(*xy(v,p),o,10)
            else:
                curve(xy,lambda v:m.raw(v,m.TC),2.2,9,b,5)
                guides(xy,3,m.PC,o,1,1.53)
            tag(682,242,'临界等温线',b,297,cue(3))
        side('等温线的水平段',2 if n==13 else 4,-1)
    elif n==15:
        for j,(f,q) in enumerate(((lambda x:x*x,b),(lambda x:-x**3,o))):
            X=283+j*354
            line(X-147,410,X+147,410,g.sub,2)
            curve(lambda x,y:(X+128*x,410-132*y),f,-1,1,q,4)
            point(X,410,q)
            tag(X,637,'极小值' if not j else '水平拐点',q,304,cue(2+j))
            tag(X,219,'切线水平',g.sub,266,cue(3))
        side('示意　·　看两侧弯向',3,5)
    elif n in (16,17):
        texts=['RT / (V − b)² = 2a / V³','2RT / (V − b)³ = 6a / V⁴'] if n==16 else ['2V = 3(V − b)','RT = 2a(V − b)² / V³']
        for j,label in enumerate(texts):
            tag(463,281+j*171,label,[b,a][j],732,cue(1+j),44)
        line(140,360,802,360,g.sub,2,.55)
        tag(474,634,'V、T 均取临界值，V 代表摩尔体积',g.sub,756,cue(2),27)
        side('临界等温线' if n==16 else '整理，再代回',4 if n==16 else 2,-1)
    else:
        for j,(t,label,q) in enumerate(((110,'冷浴',a),(m.TC,'临界温度',o),(298,'室温',b))):
            X=156+(t-90)*3.02
            y=451
            line(154,y,826,y,g.sub,3)
            point(X,y,q,10)
            y0=282 if j!=1 else 565
            dash(X,y,X,y0,q)
            tag(X+49,y0-59 if j!=1 else y0+59,label,q,240,cue(1+j))
            tag(X+51,y0,f'{round(t)} K',q,242,cue(1+j),39)
        side('纯氮的范德华模型',2,-1,extra='临界摩尔体积约 0.116 L/mol')

def ending(n):
    a,b,o,d=colors()
    vals=(('室外气温','冷凝温度','工质临界温度') if n==20 else ('氮气临界温度','氧气临界温度','室温'))
    for i,(s,q) in enumerate(zip(vals,(a,b,o))):
        h=157+i*125
        if n==22:h=[166,204,393][i]
        X=218+i*255
        box(X-49,604-h*cue(i+1,1.19),98,h*cue(i+1,1.19),q,6,a=.62)
        tag(X,662,s,q,243,cue(i+1),27)
        if n==22:tag(X,559-h,('约 126 K','约 155 K','298 K')[i],q,211,cue(i+1),31)
    line(111,605,837,605,g.sub,3)
    if n==20:tag(234,197,'只看相对次序',g.sub,337)
    side('制冷剂的选择' if n==20 else '气体换了，结论呢？',2,-1)

def scene(n):
    if n<5 or n==21:engine(n)
    elif n in (5,6,7,12):trace(n)
    elif n<=11:fractions(n)
    elif n<=18:critical(n)
    elif n==19:twins(n)
    else:ending(n)

def closing():
    # First finish the nitrogen example. Switch to the two labelled air bottles exactly
    # when the question changes. The equal saturation pressures are not the new readings.
    if g.T<g.playing[2][0]:
        for j,v in enumerate((6.9,3.35)):
            _,_,fill=m.state(v)
            piston(1014+260*j,545,177,248,v/8,22-12*j,liquid=fill,temp='1.91 MPa')
        tag(1232,175,'纯氮 · 110 K',mint,491)
        return
    for j,p in enumerate((100,200)):
        x=1094+252*j
        pigment=('1e658c','66d2db','196587') if not j else ('ab4821','ffbd5d','a6461c')
        shade=grad(x-69,0,x+69,0,*pigment)
        y=558-292
        ellipse(x,559,96,13,'051f2b',a=.62)
        box(x-18,y,36,91,grad(x-18,0,x+18,0,'517183','deeeec','627e8b'),7)
        box(x-53,y+9,96,23,gray,4)
        box(x-70,y+2,33,37,red,7)
        box(x-76,y+70,152,215,shade,32)
        box(x-76,y+124,152,63,'f7f4e9',3)
        tag(x,y+156,'AIR',navy,130,1,34)
        tag(x,y+236,'10 L',navy,135,1,29)
        box(x-77,531,154,23,'456675',6)
        gauge(x+40,255,62,p,0,250,'bar',5,False,True)
        tag(x,602,f'{p} bar',gold if j else mint,211,1,34)

def poster():
    piston(952,702,239,351,.76,16,liquid=m.state(MID)[2],bath=True,temp='110 K')
    gauge(1372,398,151,m.PSAT,0,4,'MPa',4)
    line(1229,585,1399,585,gold,5)
    point(1316,585,gold,10)
    tag(1364,672,'两相共存',gold,234,z=39)


def frame(row,t,burn=True):
    return compose(row,t,scene,PAPER_SHOTS,closing,burn)

if __name__=='__main__':
    g.main(TITLES,frame)
