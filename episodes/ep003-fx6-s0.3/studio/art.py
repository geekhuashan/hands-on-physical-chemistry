"""EP003. Draw at the spoken cue boundaries, with all cooling paths driven by model.py."""
from math import cos, sin, pi, exp, log, ceil
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if Path.cwd() != HERE:
    raise SystemExit("请在第三集目录运行 studio/art.py")
sys.path.insert(0, str((HERE if (HERE/"pipeline").is_dir() else HERE.parent)/"pipeline"))
import cairo
import graphics as g
from graphics import (
    E, arr, box, blue, clamp, col, dot, ease, finish, glow, gold, grad, gray,
    ice, line, local, mint, navy, poly, red, txt,
)
from model import A, B, EXAMPLE, switch

TITLES = [
    "第三格，先盖住", "探针留在原处", "再减十八度？", "让直线再往前走",
    "换个起点看温度", "两支温度尺", "到底是谁留下七成？", "七成，再留七成", "把室温加回来",
    "哪一杯散热更快？", "给这杯茶做减法", "整杯茶的热容", "温差与降温速度",
    "等长时间，相同比例", "七成从哪儿来？", "两条线都能过两点", "写好预测，再揭答案",
    "第三次读数 · 练习", "这一次，谁猜得更近？", "差零点六度，算大吗？",
    "从头换一只盖", "这一次，只剩六成", "等五分钟再换呢？", "先七成，后六成",
    "什么时候要重来？", "从观察到检验", "轮到你来量", "下一问 · 保温杯里",
]
LILAC, GLASS, INK = "c4b7ff", "a7eeed", "0b2738"
PAPER, BROWN, TEAL, RUST, COBALT = "fff9e9", "865222", "086d71", "ad402a", "235f9a"


def cue(n, span=.56, advance=.02):
    """Cue numbers start at one within each take."""
    return ease((g.T-g.playing[n-1][0]+advance)/span)


def mix(x,y,p):
    return x+(y-x)*p


def ellipse(x, y, rx, ry, color, w=0, alpha=1):
    c=g.c
    c.new_path()
    c.save()
    c.translate(x,y)
    c.scale(rx,ry)
    c.arc(0,0,1,0,2*pi)
    c.restore()
    finish(color,w,alpha)


def dash(x,y,X,Y,color,w=2,a=.55):
    g.c.set_dash([9,9])
    line(x,y,X,Y,color,w,a)
    g.c.set_dash([])


def path(ps,color,weight=4,alpha=1,dotted=False):
    if len(ps)<2:
        return
    if dotted:
        g.c.set_dash([10,10])
    poly(ps,color,weight,alpha)
    if dotted:
        g.c.set_dash([])


def point(x,y,q,solid=True,r=10):
    glow(x,y,r*3.6,q,.25)
    dot(x,y,r+2,navy if g.ink==ice else PAPER)
    dot(x,y,r,q,0 if solid else 4)


def label(x,y,s,q=None,w=None,z=25,a=1):
    q=q or g.accent
    w=w or max(129,len(s)*(z+1)+42)
    box(x-w/2,y-24,w,48,q,24,a=a*.115)
    txt(x,y,s,z,q,b=1,a=a,maxw=w-21)


def lead(x,y,s,q=None,a=1,width=660,z=29):
    q=q or g.accent
    line(x,y,x+39,y,q,5,a)
    txt(x+57,y,s,z,q,-1,1,a=a,maxw=width)


def note(s,y=702,q=None,z=32,a=1):
    txt(800,y,s,z,q or g.sub,b=1,a=a,maxw=1400)


def fraction(x,y,up,low,w,q,z=38,a=1):
    txt(x,y-z*.88,up,z,q,b=1,a=a,maxw=w-8)
    line(x-w/2,y,x+w/2,y,q,3,a)
    txt(x,y+z*.88,low,z,q,b=1,a=a,maxw=w-8)


def tea_lid(x,y,s=1,alt=False,alpha=1):
    """The probe stays fixed. Two halves meet at a slot in each interchangeable lid."""
    if alpha<=0:
        return
    local(x,y,s)
    a,b,c=("d6c3ff","9173d0","634d9a") if alt else ("81e9eb","23839b","104258")
    g.c.push_group()
    box(-171,-10,342,28,grad(-170,0,170,0,c,b,a,b,c),10)
    ellipse(0,-9,171,21,grad(0,-31,0,12,a,b))
    ellipse(0,-9,150,15,c,2,.72)
    ellipse(0,-8,35,7,INK)
    box(-28,-19,56,11,c,5)
    ellipse(0,-18,28,6,a)
    ellipse(0,-18,11,4,INK)
    line(27,-9,141,-9,c,2,.65)
    if alt:
        for n in range(-3,4):
            line(35*n-7,9,35*n+7,9,ice,4,.8)
    g.c.pop_group_to_source()
    g.c.paint_with_alpha(alpha)
    g.c.restore()


def vapour(x,y,s,amp):
    if amp<=0: return
    for k in range(3):
        pts=[(x+(k-1)*44*s+14*s*sin(6*j/23+1.8*g.T+k),y-j/23*112*s)
             for j in range(24)]
        path(pts,ice,5*s,.32*amp)


def cup(x,y,s=1,temp=80,alt=False,lid=1,probe=True,bare=False,
        level=.78,mixflow=0,flux=0,show=True,stamp=None):
    """Clear tea glass, gold meniscus, handle, condensation and digital immersion probe."""
    local(x,y,s)
    c=g.c
    tea_top=145-276*level
    phase=g.T
    glow(0,8,266,"16677b",.37)
    ellipse(18,204,247,25,"041828",alpha=.62)
    ellipse(2,195,184,18,GLASS,alpha=.10)
    # Tapered glass with a curved, double-walled handle.
    for width,color,alpha in [(42,GLASS,.74),(33,"124559",1),(20,"518a94",.82),(10,ice,.42)]:
        c.new_path()
        c.move_to(142,-69)
        c.curve_to(315,-127,290,88,131,112)
        finish(color,width,alpha)
    ellipse(0,-140,156,26,GLASS,alpha=.22)
    c.new_path()
    c.move_to(-156,-140)
    c.line_to(-139,153)
    c.curve_to(-135,206,135,206,139,153)
    c.line_to(156,-140)
    c.curve_to(114,-100,-114,-100,-156,-140)
    c.close_path()
    finish(grad(-155,0,156,0,"528590","163f4c","194b58","165064","62929a"))
    # Tea in front of the far wall, with discrete curving convection lines.
    c.new_path()
    c.move_to(-139,tea_top)
    c.line_to(-125,147)
    c.curve_to(-108,186,108,186,125,147)
    c.line_to(139,tea_top)
    c.close_path()
    finish(grad(0,tea_top,6,171,"ef9330","c6641c","873712","5e2312"))
    ellipse(0,tea_top,139,21,grad(0,tea_top-22,0,tea_top+20,"ffc35b","d67720"))
    ellipse(0,tea_top,139,21,"ffda87",2,.9)
    for j in range(3):
        base=24+j*45
        pts=[(-113+k*7,base+6*sin(k*.21+phase*1.8+j)) for k in range(33)]
        path(pts,"ffe6a4",2,.14)
    if mixflow:
        for n in range(9):
            w=phase*.74+2*pi*n/9
            dot(100*cos(w),49+88*sin(w),4,"ffdf87",a=mixflow*.7)
        for sign in (1,-1):
            path([(sign*(53+48*cos(t/14*pi)),49+83*sin(t/14*pi)) for t in range(-9,15)],
                 "fff5c1",3,.57*mixflow)
    # Reflected glints, graduations, a small engraved sprig.
    for m in (-1,1):
        line(155*m,-133,138*m,151,GLASS,6,.82)
        line(141*m,-104,127*m,131,ice,3,.3)
    line(-119,-91,-107,135,ice,14,.22)
    line(-97,-80,-91,41,ice,4,.25)
    for j in range(6):
        line(105-j,0+j*20,85-j if j%2==0 else 94-j,j*20,ice,2.5,.57)
    c.new_path()
    c.move_to(-139,152)
    c.curve_to(-133,207,133,207,139,152)
    finish(GLASS,5,.87)
    ellipse(0,168,123,14,"ffedc0",alpha=.10)
    if not bare:
        # Drops stay below each lid. Steam appears outside only while the glass is open.
        for j in range(8):
            u=(.18*phase+.273*j)%1
            dx=-106+31*j
            dot(dx,-116+u**8*36,2+3*u,GLASS,a=.62*lid)
        if lid>0:
            tea_lid(0,-140,alt=alt,alpha=lid)
    if bare or lid<1:
        ellipse(0,-139,156,25,ice,3,.55)
        vapour(0,-133,1,1 if bare else 1-lid)
    if probe:
        box(-6,-235,12,309,grad(-6,0,6,0,"79949b",ice,"44606c"),5)
        box(-6,tea_top,12,tea_top*-1+73,"a36844",6,a=.46)
        dot(0,73,8,"ff7358")
        dot(0,71,3,"ffc8ac")
        box(-98,-300,196,84,grad(0,-302,0,-219,"e3eee9","97b8c0"),18)
        box(-88,-290,176,63,"082634",10)
        value=stamp if stamp is not None else f"{temp:.1f}"
        txt(0,-259,value+" ℃" if show else "—  —",32,mint if show else gray,b=1,maxw=156)
    if flux:
        for sign in (-1,1):
            begin=-181 if sign<0 else 288
            for j in range(3):
                cy=-72+70*j
                dx=158*flux
                arr(begin,cy,begin+sign*dx,cy,mint,4)
                u=(phase*.59+j*.20)%1
                dot(begin+sign*dx*u,cy,5,ice,a=.8*sin(u*pi))
    c.restore()


def tag(x,y,time,tint,letter,opacity=1,under=""):
    """One chronological reading. The last slot flips only after forecasts are recorded."""
    txt(x,y-99,time,32,gray,b=1)
    line(x-94,y-54,x+94,y-54,tint,3,.8)
    if opacity>0:
        txt(x,y+4,letter,55,tint,b=1,a=opacity,maxw=212)
    if under:
        txt(x,y+82,under,24,g.sub,a=opacity)


def sealed(x,y,progress=0,w=190,h=96):
    if progress>=1: return
    c=g.c
    c.save()
    c.translate(x,y-h/2)
    c.scale(1,max(.001,1-progress))
    box(-w/2,0,w,h,grad(0,0,0,h,"ffdf90","f5ae50"),8)
    poly([(w/2-21,h),(w/2,h-21),(w/2-21,h-21)],"fff0c3")
    line(-w*.34,10,w*.34,10,BROWN,1,.35)
    txt(0,h*.52,"?",min(55,h*.58),INK,b=1)
    c.restore()


def clock(x,y,r,minute,cap=10):
    dot(x,y,r,navy)
    dot(x,y,r,GLASS,3,.72)
    for j in range(60):
        t=j*pi/30-pi/2
        w=r-(15 if j%5==0 else 8)
        line(x+w*cos(t),y+w*sin(t),x+(r-4)*cos(t),y+(r-4)*sin(t),
             ice,2.6 if j%5==0 else 1,.6)
    t=2*pi*minute/cap-pi/2
    if minute>0:
        g.c.new_path()
        g.c.arc(x,y,r-19,-pi/2,t)
        finish(gold,5)
    line(x,y,x+(r-26)*cos(t),y+(r-26)*sin(t),gold,4)
    dot(x,y,6,ice)


class Chart:
    def __init__(self,x=185,y=234,w=950,h=377,end=10,low=20,high=80):
        self.x, self.y, self.w, self.h = x,y,w,h
        self.end, self.low, self.high = end,low,high

    def xy(self,t,v):
        return self.x+t/self.end*self.w, self.y+(self.high-v)/(self.high-self.low)*self.h

    def axes(self,ts=(0,5,10),ticks=(20,40,60,80),unit="茶温 / ℃",ref=True):
        x,y,w,h=self.x,self.y,self.w,self.h
        txt(x-14,y-46,unit,24,g.sub,-1,1)
        for val in ticks:
            X,Y=self.xy(0,val)
            hot=ref and val==20
            line(X,Y,X+w,Y,g.accent if hot else g.sub,2 if hot else 1,.62 if hot else .24)
            txt(X-25,Y,str(val),26,g.accent if hot else g.sub,1,b=1)
        for t in ts:
            X,Y=self.xy(t,self.low)
            if t:
                dash(X,y,X,y+h,g.sub,1.5,.38)
            txt(X,Y+36,str(t),26,g.sub,b=1)
        line(x,y-6,x,y+h,g.sub,2,.85)
        if not ref or self.low!=20:
            line(x,y+h,x+w,y+h,g.sub,2,.72)
        txt(x+w+37,y+h+37,"min",24,g.sub,-1)

    def plot(self,func,lo,hi,color,weight=5,alpha=1,dotted=False,travel=False):
        if hi<=lo: return
        n=max(2,ceil((hi-lo)*9))
        points=[self.xy(t,func(t)) for t in (lo+j*(hi-lo)/n for j in range(n+1))]
        path(points,color,weight,alpha,dotted)
        if travel:
            point(*points[-1],color,r=7)

    def mark(self,t,v,string,q=ice,side=-1,opacity=1,known=True,dy=-31):
        X,Y=self.xy(t,v)
        if opacity<=0: return
        x=X+side*18
        point(X,Y,q,known,9)
        if string:
            txt(x,Y+dy,string,32,q,-side,1,a=opacity)


def intro():
    j=g.i
    if j==1:
        mid=cue(2,1.0)
        a=cue(1,.63)
        c=cue(3,.56)
        cup(345,480,.97,mix(80,62,mid),show=mid<=0 or mid>=1)
        line(103,679,594,679,gray,2,.52)
        lead(693,229,"这杯茶，第十分钟有多烫？",gold,width=741,z=43)
        for idx,(m,t) in enumerate([("刚开始","80 ℃"),("5 分钟","62 ℃"),("10 分钟","")]):
            x=799+292*idx
            tag(x,470,m,(mint,mint,gold)[idx],t,[a,mid,c][idx])
        sealed(1383,475)
        txt(1082,649,"先把你的猜测写下来",35,ice,b=1,a=c)
        txt(342,722,"教学示例  ·  温度计读数",24,gray)
        return
    if j==2:
        p,q,r=cue(2),cue(3),cue(4)
        cup(400,483,1.0,temp=80,mixflow=.7)
        path([(408,560),(585,674),(735,674)],mint,2,.9*p,dotted=True)
        dot(400,556,23+8*sin(g.T*3),mint,3,a=p)
        txt(725,648,"探针尖端",26,mint,1,b=1,a=p)
        lead(800,229,"怎样让三次读数可比？",z=38)
        for k,(name,v,op) in enumerate([("测量","同一支探针，同一深度",p),
                                        ("室温","20 ℃，保持不变",q),
                                        ("杯盖","全程不掀开",q)]):
            y=338+k*100
            txt(818,y,name,29,gray,-1,a=op)
            txt(975,y,v,36,ice,-1,1,a=op,maxw=524)
            line(814,y+46,1484,y+46,gray,1,.29*op)
        label(1147,662,"假设读数，供演算",gold,316,27,r)
        return
    ch=Chart(160,243,870,355,20 if j==4 else 10,0 if j==4 else 20)
    if j==3:
        p,q,r,ans=cue(1,1.16),cue(2,1.64),cue(3),cue(4)
        ch.axes()
        ch.plot(A.straight,0,5*p,red,5,travel=p<1)
        ch.plot(A.straight,5,5+5*q,red,5,dotted=True,travel=q<1)
        ch.mark(0,80,"80",mint,1,dy=33)
        if p>.92: ch.mark(5,62,"62",mint,1)
        if q>.94: ch.mark(10,44,"",red,1,opacity=ans,known=False)
        txt(1276,242,"每段都减 18 ℃ ？",31,ice,b=1)
        txt(1276,342,"80 − 18 = 62",36,mint,b=1,a=p)
        txt(1276,424,"62 − 18 = ?",36,red,b=1,a=r*(1-ans))
        txt(1276,424,"62 − 18 = 44",36,red,b=1,a=ans)
        line(1099,486,1453,486,gray,2,.5)
        txt(1276,558,"44 ℃",70,red,b=1,a=ans)
        note("十分钟的第一份预测",a=ans)
    else:
        p=cue(1,2.41)
        q=cue(2)
        ch.axes([0,5,10,15,20],[0,20,40,60,80])
        ch.plot(A.straight,0,5,red)
        ch.plot(A.straight,5,10+10*p,red,dotted=True,travel=p<1)
        ch.mark(0,80,"80",mint,1,dy=34)
        ch.mark(5,62,"62",mint,1)
        ch.mark(10,44,"44",red,1,known=False)
        if p==1: ch.mark(20,8,"",red,1,known=False)
        x,y=ch.xy(0,20)
        txt(x+18,y-29,"室温 20 ℃",25,mint,-1,1,a=cue(3))
        clock(1283,274,80,10+10*p,20)
        txt(1283,415,"20 分钟",32,gray,b=1,a=q)
        txt(1283,505,"8 ℃",77,red,b=1,a=q)
        txt(1283,603,"比室温低 12 ℃ ？",32,ice,b=1,a=cue(4))
        note("只与恒温房间被动换热，忽略蒸发及其他冷源",z=27,a=cue(4))


def scale(x,y,span,current,tint,op=1.0,base=20.0,max_temp=80.0,above=False):
    # A difference scale has its zero at the ambient reading.
    c=g.c
    c.save()
    c.push_group()
    for j in range(17):
        Y=y-j/16*span
        line(x-38,Y,x+(-10 if j%4==0 else -21),Y,g.sub,2,.65)
        if j%4==0:
            txt(x-55,Y,f"{5*j}",24,g.sub,1)
    box(x,y-span-10,63,span+23,g.sub,31,a=.13)
    Y=y-span*current/max_temp
    B0=y-span*base/max_temp
    box(x+8,Y,47,y-Y+7,tint,16)
    if above:
        box(x+8,B0,47,y-B0+7,"aba795",12)
        line(x-1,B0,x+75,B0,g.ink,3)
    c.pop_group_to_source()
    c.paint_with_alpha(op)
    c.restore()
    return Y,B0


def brace(x,y,to,q,alpha=1):
    if alpha<=0:return
    line(x,to,x,mix(to,y,alpha),q,3,alpha)
    for v in (mix(to,y,alpha),to):
        line(x-12,v,x+12,v,q,3,alpha)


def grid_fraction(x,y,s,p,v):
    # Two perpendicular contractions of a square. Its area tracks excess temperature.
    L=s/10
    box(x,y,s,s,COBALT,a=.065)
    box(x,y,s*p,s,COBALT,a=.19)
    box(x,y,s*p,s*v,TEAL,a=.86)
    for k in range(11):
        a=x+k*L
        b=y+k*L
        line(a,y,a,y+s,PAPER,2.6)
        line(x,b,x+s,b,PAPER,2.6)
    box(x,y,s,s,navy,0,2.5,.84)
    line(x+s*p,y,x+s*p,y+s,COBALT,4)
    line(x,y+s*v,x+s*p,y+s*v,TEAL,4)
    line(x,y-14,x+s*p,y-14,COBALT,3)
    line(x-14,y,x-14,y+s*v,TEAL,3)
    txt(x+s*p*.5,y-41,f"{10*p:.0f} 列" if p in (1,.7) else "…",25,COBALT,b=1)
    txt(x-74,y+s*v*.5,f"{10*v:.0f} 行" if v in (1,.7) else "…",25,TEAL,b=1)


def difference():
    n=g.i
    if n==5:
        p=cue(2,3.75)
        q=cue(3,1)
        v=A.tea(5*p)
        cup(346,485,.95,v,mixflow=.74)
        Y,base=scale(844,655,441,v,gold)
        dash(837,base,1495,base,mint,2,.95)
        dash(918,Y,1093,Y,ice,2,.58)
        brace(1062,Y,base,mint,q)
        txt(989,Y-32,f"{v:.1f} ℃",31,gold,b=1)
        txt(1228,base+45,"室温   20 ℃",31,mint,-1,1)
        txt(1284,247,"茶温 − 室温",37,ice,b=1,a=q)
        txt(1284,358,"温差 θ",63,mint,b=1,a=cue(4))
        txt(1284,448,"62 − 20 = 42 K",29,gray,a=cue(4))
        return
    if n==6:
        for idx,(m,t,col0,op) in enumerate([("起点",80,RUST,cue(1)),("5 分钟",62,TEAL,cue(3))]):
            x=208+733*idx
            local(x,0)
            Y,base=scale(0,620,357,t,col0,op,above=True)
            brace(106,Y,base,col0,op)
            lead(170,245,m,col0,op,z=31)
            txt(171,351,f"{t} − 20",48,g.ink,-1,1,a=op)
            txt(169,468,f"{t-20} K",68,col0,-1,1,a=cue(2+idx*2))
            txt(167,564,"灰段是室温",25,g.sub,-1,a=op)
            g.c.restore()
        line(794,229,794,604,g.sub,1,.4)
        note("相差 1 ℃，也就是相差 1 K",z=30)
        return
    if n==7:
        p,q=cue(1),cue(2)
        for j,(t,f,c) in enumerate([("起点",1,COBALT),("5 分钟",.7,TEAL)]):
            y=273+139*j
            txt(255,y,t,29,g.sub,1,1)
            box(301,y-29,570,58,g.sub,9,a=.09)
            box(301,y-29,570*f*cue(1,.72+j*.16),58,c,9)
            for k in range(1,10):
                line(301+k*57,y-28,301+k*57,y+28,PAPER,2,.8)
            txt(338,y,f"{int(60*f)} K",31,ice,-1,1,a=p)
        dash(700,442,700,500,TEAL,2,q)
        txt(501,505,"温差剩下七成",30,TEAL,b=1,a=q)
        fraction(1105,331,"42 K","60 K",173,COBALT,39,p)
        txt(1359,331,"= 0.70",48,TEAL,b=1,a=q)
        a=cue(5,.48)
        txt(789,649,"62 ℃ × 0.70",42,g.sub,b=1,a=a)
        line(627,682,627+327*a,682-71*a,RUST,6,a)
        txt(792,573,"不能直接拿摄氏读数乘",28,RUST,b=1,a=a)
        return
    if n==8:
        p,q=cue(1,1.26),cue(3,1.54)
        grid_fraction(205,246,397,1-.3*p,1-.3*q)
        # Avoid rounding the displayed area until a contraction has finished.
        txt(395,694,"每格代表 0.6 K",26,g.sub,b=1)
        lead(759,216,"每段五分钟，温差都留七成",TEAL,cue(2),width=681,z=31)
        txt(776,319,"60 K  ×  0.70  =  42 K",41,COBALT,-1,1,a=p)
        txt(776,414,"42 K  ×  0.70",41,TEAL,-1,1,a=q)
        line(778,487,1436,487,g.sub,2,.34)
        ans=cue(5,.37)
        txt(776,566,"29.4 K",78,TEAL,-1,1,a=ans)
        txt(1128,574,"49 格 / 100 格",33,TEAL,-1,1,a=ans)
        txt(777,670,"这还是温差",27,g.sub,-1,a=ans)
        return
    p,q,r,s=cue(1,1),cue(2,.82),cue(3),cue(4)
    # The quantity at right is deliberately not shown on the probe.
    x,y,w=159,559,63
    box(x,y-20*6*q,w,120*q,mint,7)
    box(x,y-20*6*q-29.4*6*p,w,29.4*6*p,gold,7)
    line(x-20,y,x+430,y,gray,2,.65)
    txt(x+100,y-20*6*q-88,"温差  29.4 K",32,gold,-1,1,a=p)
    txt(x+100,y-58,"室温  20 ℃",32,mint,-1,1,a=q)
    txt(x+208,650,"20 + 29.4 = 49.4 ℃",39,ice,b=1,a=r)
    line(697,210,697,675,gray,2,.24)
    lead(806,233,"第十分钟，两份预测",z=39)
    for j,(lab,val,tint,op) in enumerate([("每次减 18 ℃","44 ℃",red,s),("温差留七成","49.4 ℃",gold,r)]):
        y=373+135*j
        txt(808,y,lab,34,ice,-1,1,a=op)
        txt(1480,y,val,58,tint,1,1,a=op)
    txt(1135,654,"第三格还没打开",29,gray,a=cue(5))



def law():
    j=g.i
    if j==10:
        label(800,193,"同款带盖杯  ·  相同茶量  ·  室温 20 ℃",gray,w=567)
        for i,(x,temp) in enumerate(((385,80),(1125,30))):
            p=cue(2+i,.85)
            if p==0: continue
            g.c.push_group()
            cup(x,485+35*(1-p),.77,temp,mixflow=.8,flux=(temp-20)/60 if cue(4)>.04 else 0)
            txt(x+25,694,f"温差  {temp-20} K",39,gold if i==0 else mint,b=1)
            g.c.pop_group_to_source()
            g.c.paint_with_alpha(p)
        return
    if j==11:
        a,b,d,e=cue(2,.7),cue(3),cue(4),cue(5)
        cup(419,485,.94,80,mixflow=a,flux=d if d>.15 else 0)
        lead(889,207,"先约定这杯茶的条件",gold,z=36)
        for k,(s,p) in enumerate([("茶温均匀，茶量不变",a),("暂不计杯子吸热和蒸发",b)]):
            x,y=923,311+73*k
            dot(x-23,y,6,mint,a=p)
            txt(x,y,s,33,ice,-1,a=p)
        line(886,459,1489,459,gray,2,.42*d)
        txt(884,525,"假设散热功率正比于温差",32,mint,-1,1,a=d)
        txt(881,606,"散热功率 = H θ",49,ice,-1,1,a=e)
        txt(888,690,"H 为有效散热系数",26,gray,-1,a=e)
        return
    if j==12:
        a,b,d=cue(2),cue(3,.8),cue(4,.76)
        lead(161,212,"整杯茶降温 1 K",RUST,z=34)
        txt(178,349,"C",90,RUST,-1,1,a=a)
        txt(276,346,"热容",49,g.ink,-1,1,a=a)
        txt(180,440,"单位  J / K",30,g.sub,-1,a=a)
        line(733,192,733,456,g.sub,2,.26)
        lead(849,212,"每分钟向外放热",TEAL,z=34,a=b)
        txt(864,349,"H θ",76,TEAL,-1,1,a=b)
        txt(1055,346,"散热功率",47,g.ink,-1,1,a=b)
        txt(866,440,"H 的单位  J / (min · K)",30,g.sub,-1,a=b)
        line(153,508,1444,508,g.sub,2,.34)
        txt(165,613,"热量收支",32,g.ink,-1,1,a=b)
        txt(414,613,"C",48,RUST,b=1,a=b)
        fraction(502,613,"dT","dt",83,g.ink,36,b)
        txt(686,613,"= − H θ",47,TEAL,b=1,a=b)
        if d>.1:
            arr(861,613,937,613,g.sub)
        fraction(1035,613,"dT","dt",83,g.ink,36,d)
        txt(1157,613,"= −",47,g.ink,b=1,a=d)
        fraction(1270,613,"H θ","C",89,TEAL,35,d)
        note("负号表示茶在降温",719,RUST,27,d)
        return
    if j==13:
        # Equal time spans, different slopes. A tangent approximates only a local change.
        a,b,d=cue(2),cue(3,1.65),cue(4,.8)
        chart=Chart(168,244,846,357,15,0,60)
        chart.axes((0,5,10,15),(0,15,30,45,60),"温差 θ / K",False)
        f=lambda t:A.tea(t)-A.room
        chart.plot(f,0,15,TEAL,3,.25)
        th=log(2)/A.rate
        chart.plot(f,0,mix(th*b,15,cue(5,1.31)),TEAL,6,travel=True)
        lead(1130,237,"室温不变",TEAL,a=a)
        txt(1126,303,"茶温降 1 ℃",32,g.ink,-1,1,a=a)
        txt(1126,360,"温差就少 1 K",32,g.ink,-1,1,a=a)
        for k,(t,q,p) in enumerate(((0,RUST,a),(th,COBALT,d))):
            if p<=0:continue
            # Both tangent segments cover precisely four minutes.
            X,Y=chart.xy(t,f(t)); slope=A.slope(t)
            xe,ye=chart.xy(t+4*p,f(t)+4*p*slope)
            line(X,Y,xe,ye,q,5,p)
            line(X,Y,xe,Y,q,2,p*.7)
            line(xe,Y,xe,ye,q,4,p*.85)
            chart.mark(t,f(t),"",q)
            txt(X+(143 if k==0 else 28),Y-34,f"{f(t):.0f} K",27,q,-1,1,a=p)
            txt(1134,487+k*85,f"{slope:.2f} K/min".replace("-","−"),37,q,-1,1,a=p)
        note("同一条曲线上，切线斜率表示这一刻的变化率",712,TEAL,29,a)
        return
    if j==14:
        a,b,d,e=cue(2),cue(3),cue(4,1.2),cue(5,1.15)
        lead(121,226,"当 H 和 C 都不变",TEAL,z=31)
        fraction(178,354,"dθ","dt",91,g.ink,40)
        txt(259,354,"= − k θ",51,g.ink,-1,1)
        txt(126,471,"k = H / C",40,g.sub,-1,1)
        line(122,549,633,549,g.sub,2,.32*a)
        txt(123,637,"θ(t) = θ₀ exp(−kt)",47,TEAL,-1,1,a=b)
        chart=Chart(821,242,573,324,10,0,60)
        chart.axes((0,5,10),(0,30,60),"温差 θ / K",False)
        f=lambda t:A.tea(t)-A.room
        chart.plot(f,0,10*b,TEAL,5)
        for k,p in enumerate((d,e)):
            X,Y=chart.xy(5*k,0); W=chart.w*.5
            box(X,chart.y,W*p,chart.h,COBALT if k==0 else TEAL,a=.09)
            if p>0:
                point(*chart.xy(5*k,f(5*k)),TEAL)
                point(*chart.xy(5*(k+p),f(5*(k+p))),TEAL)
                line(X+7,661,X+7+(W-14)*p,661,COBALT,3)
                txt(X+W/2,692,"温差  × q",27,COBALT,b=1,a=p)
        txt(1113,190,"q = exp(−5k)",35,COBALT,b=1,a=e)
        return
    b,d,e=cue(2),cue(3),cue(4,.92)
    cup(366,462,.9,62,alt=e>.52,lid=abs(1-2*e),show=e<.3)
    txt(390,704,"杯盖不同，散热也可能不同",28,gray,a=e)
    lead(791,227,"原盖的五分钟保留比例",mint,z=35)
    txt(792,391,"q =",64,ice,-1,1,a=b)
    fraction(1103,391,"42 K","60 K",206,ice,53,b)
    txt(1258,391,"= 0.70",59,gold,-1,1,a=d)
    line(796,514,1480,514,gray,2,.45)
    txt(794,590,"换了条件，再量一次",45,mint,-1,1,a=e)
    txt(796,676,"七成来自这组读数",31,gray,-1,a=cue(5))



def reveal():
    j=g.i
    if j==16:
        chart=Chart(168,239,867,373,10,20,80)
        chart.axes()
        a,b,d,e=cue(2),cue(3,1.18),cue(4,.97),cue(5)
        chart.plot(A.straight,0,5*b,red,6)
        chart.plot(A.tea,0,5*b,gold,5)
        chart.plot(A.straight,5,5+5*d,red,5,dotted=True)
        chart.plot(A.tea,5,5+5*d,gold,5,dotted=True)
        chart.mark(0,80,"80",mint,1,a,dy=39)
        chart.mark(5,62,"62",mint,1,b,dy=-44)
        for k,(fn,q,s) in enumerate(((A.tea,gold,"49.4 ℃"),(A.straight,red,"44 ℃"))):
            X,Y=chart.xy(10,fn(10))
            if d>.98:
                point(X,Y,q,False)
                line(X+12,Y,X+75,Y-35+70*k,q,2)
                txt(X+97,Y-36+70*k,s,47,q,-1,1)
        lead(1138,245,"第十分钟",gray,a=d,width=300)
        note("前两个点已经用过了，拿什么来检验？",q=mint,a=e)
        return
    if j in (17,18):
        # A check is kept separate, including on the page and on the record sheet.
        fold=cue(1,.71,-1.33) if j==18 else 0
        txt(811,197,"教学练习  ·  假设读数，非实测" if j==18 else "先用两格来估计，再留一格来检验",32,gold if j==18 else gray,b=1)
        for k,(time,reading,s) in enumerate([("0 分钟","80 ℃","已用"),("5 分钟","62 ℃","已用"),
                                      ("10 分钟",f"{EXAMPLE:.1f} ℃" if j==18 else "","留作核对")]):
            x=364+436*k
            tag(x,394,time,mint if k<2 else gold,reading,1 if k<2 or j==17 else fold,s)
        sealed(1236,398,fold,w=220,h=103)
        if j==17:
            op=cue(3)
            line(145,541,1455,541,gray,2,.3*op)
            txt(209,636,"两份预测",34,ice,-1,1,a=op)
            txt(689,636,"直线   44 ℃",45,red,b=1,a=op)
            txt(1217,636,"温差   49.4 ℃",45,gold,b=1,a=op)
        else:
            p=cue(3,.5)
            line(145,541,1455,541,gray,2,.3*p)
            txt(211,636,"你的第十分钟",41,ice,-1,1,a=p)
            line(746,663,1288,663,mint,3,p)
            txt(1332,631,"℃",40,mint,-1,1,a=p)
        return
    if j==19:
        lead(140,203,"偏差 = 核对值 − 预测值",g.ink,z=32)
        label(1291,208,"练习读数  50.0 ℃",TEAL,w=339,z=28)
        a,b,d=cue(1,.9),cue(2),cue(3,.82)
        # Keep a single scale to show the tenfold difference without distortion.
        x=lambda temp:219+(temp-43)*147
        y=440
        line(x(43),y,x(51),y,g.sub,2,.64)
        for m in range(81):
            X=x(43+m/10)
            line(X,y,X,y+(18 if m%10==0 else 8),g.sub,2,.64)
            if m%10==0:
                txt(X,y+48,str(43+m//10),25,g.sub,b=1)
        txt(1473,y+48,"℃",25,g.sub,b=1)
        dash(x(EXAMPLE),y-140,x(EXAMPLE),y+182,TEAL,3)
        point(x(EXAMPLE),y,TEAL)
        for k,(v,p,q,off) in enumerate([(A.straight(10),a,RUST,-87),(A.prediction,d,COBALT,126)]):
            if k==1 and b>0:
                txt(x(v)-32,y-39,"49.4",29,q,1,1,a=b)
                point(x(v),y,q,False)
            if p<=0: continue
            point(x(v),y,q,False)
            X=x(v); Y=y+off
            line(X,Y,X,y+(-12 if k==0 else 67),q,2,p*.62)
            line(X,Y,mix(X,x(EXAMPLE),p),Y,q,6,p)
            dot(X,Y,6,q,a=p)
            dot(mix(X,x(EXAMPLE),p),Y,6,q,a=p)
            msg=f"50.0 − {v:g} = +{EXAMPLE-v:g} ℃"
            txt(800 if k==0 else X-44,Y-47 if k==0 else Y,msg,38,q,0 if k==0 else 1,1,a=p)
        note("这一次，49.4 ℃ 更接近核对值",q=TEAL,z=33,a=cue(4))
        return
    p,q,r=cue(2),cue(3),cue(5)
    cup(337,483,.86,EXAMPLE)
    label(380,693,"示例读数  ·  仅供练习",gray,w=354)
    lead(761,213,"相差 0.6 ℃，先别下结论",gold,z=39)
    for k,(head,body,progress) in enumerate([("看温度计","显示到 0.1 ℃，准确度还要查说明书",p),
                                        ("看重复结果","相同条件再做几次，比较读数的波动",q),
                                        ("也看前两格","室温、起温和五分钟的读数都影响预测",r)]):
        y=326+137*k
        txt(774,y,head,34,mint,-1,1,a=progress)
        txt(775,y+56,body,28,ice,-1,a=progress,maxw=686)



def exchange(x,y,s,lift,seat):
    """Slide out the first slotted lid; slide in the second without moving the probe."""
    if lift<=0 or seat>=1:
        cup(x,y,s,62,alt=seat>=1,show=False)
        return
    cup(x,y,s,62,lid=0,show=False)
    tea_lid(x-200*s*lift,y-s*(140+92*lift),s,alpha=1-lift)
    tea_lid(x+200*s*(1-seat),y-s*(140+92*(1-seat)),s,True,alpha=seat)
    box(x-6*s,y-216*s,12*s,119*s,grad(x-6*s,y,x+6*s,y,"79949b",ice,"44606c"),4*s)


def breeze(x,y,s,p):
    if p<=0: return
    local(x,y,s)
    for j in range(3):
        phase=(g.T*.57+j*.2)%1
        X=phase*118
        Y=j*56+18
        ps=[(X+k*8,Y+6*sin(k*.33-phase*5)) for k in range(28)]
        path(ps,GLASS,4,p*sin(pi*phase))
        if phase<.91 and phase>.15:
            arr(*ps[-4],*ps[-1],GLASS,3)
    g.c.restore()


def covers():
    j=g.i
    if j==21:
        label(800,195,"教学假设  ·  同时起步  ·  室温 20 ℃",gray,w=604)
        p=cue(4,1.72,-.29)
        for i,(x,m,q,lab) in enumerate(((403,A,mint,"原盖"),(1117,B,LILAC,"新盖"))):
            alpha=1 if i==0 else cue(2,.73)
            g.c.push_group()
            cup(x,482,.76,m.tea(p*5),bool(i),show=cue(3)>.45 and p in (0,1))
            txt(x+25,684,lab,39,q,b=1)
            g.c.pop_group_to_source()
            g.c.paint_with_alpha(alpha)
        clock(794,396,81,p*5)
        txt(795,529,f"{p*5:.1f} min",27,ice,b=1)
        return
    if j==22:
        a,b,d,e=cue(2),cue(3),cue(4,.93),cue(5)
        lead(133,208,"从头就用新盖",COBALT,z=34)
        txt(1442,209,"室温 20 ℃",30,g.sub,1,1)
        line(140,506,1450,506,g.sub,2,.6)
        for k,(v,p,q) in enumerate(((60,1,g.sub),(36,a,COBALT),(21.6,d,TEAL))):
            x=283+509*k
            box(x-96,506-v*3.05*p,192,v*3.05*p,q,9,a=.87)
            txt(x,465-v*3.05*p,f"{v:g} K",41,q,b=1,a=p)
            txt(x,555,("起点","5 分钟","10 分钟 · 预测")[k],27,g.ink,b=1,a=p)
            t=b if k==0 else d
            if k<2 and t>0:
                y=391+k*67
                line(x+140,y,x+140+t*221,y,TEAL,3)
                txt(x+251,y-39,"× 0.60",32,TEAL,b=1,a=t)
        txt(142,664,"(56 − 20) / 60 = 0.60",34,COBALT,-1,1,a=b)
        txt(1448,664,"20 + 21.6 = 41.6 ℃",47,TEAL,1,1,a=e)
        return
    if j==23:
        p=cue(2,1.01)
        q=cue(2,1.02,-1.0)
        exchange(405,464,.89,p,q)
        lead(841,233,"只过了五分钟",gold,z=39)
        line(850,406,1439,406,gray,3,.76)
        line(850,406,1144,406,mint,7)
        line(1144,406,1439,406,LILAC,7,q)
        for k in range(3):
            x=850+294*k
            point(x,406,gold if k==1 else gray,k<2,10 if k==1 else 6)
            txt(x,459,str(k*5)+" min",27,ice)
        txt(999,349,"原盖",33,mint,b=1)
        txt(1291,349,"新盖",33,LILAC,b=1,a=q)
        txt(859,615,"换盖这一刻",36,ice,-1,1,a=cue(3))
        if cue(3)>.3:
            sealed(1264,614,w=165,h=90)
            txt(1371,614,"℃",40,gold,-1,1)
        return
    if j==24:
        chart=Chart(162,245,733,346,10,20,80)
        chart.axes()
        a,b,d,e=cue(1),cue(3,1.8),cue(4),cue(6)
        chart.plot(A.tea,0,5,TEAL,6)
        chart.plot(switch,5,5+5*b,COBALT,6,travel=True)
        chart.mark(0,80,"80",TEAL,1,dy=39)
        chart.mark(5,62,"62",RUST,1,a,dy=-38)
        chart.mark(10,switch(10),"45.2",COBALT,-1,e,False,dy=39)
        label(340,208,"原盖",TEAL)
        label(709,208,"新盖",COBALT,a=cue(2))
        lead(1001,233,"切换前后同温",RUST,a=cue(2),z=31)
        txt(1001,328,"62 − 20 = 42 K",35,TEAL,-1,1,a=a)
        txt(1001,408,"42 × 0.60 = 25.2 K",35,COBALT,-1,1,a=d)
        txt(1001,488,"20 + 25.2",36,g.ink,-1,1,a=cue(5))
        txt(999,580,"= 45.2 ℃",59,RUST,-1,1,a=e)
        note("假设换盖没有温度突变，新盖的散热条件和先前一样",q=g.sub,z=28,a=cue(3))
        return
    a,b,d,e=cue(1,1.22),cue(2),cue(3),cue(4)
    cup(454,494,.9,lid=1-a,show=False)
    tea_lid(454-252*a,368-a*64,.9,True,alpha=a)
    breeze(88,377,.72,b)
    txt(478,716,"揭盖和通风都可能影响散热",28,gray,a=b)
    lead(883,225,"条件变了吗？",gold,z=42)
    txt(886,317,"蒸发多了？",35,ice,-1,a=a)
    txt(886,388,"空气流动快了？",35,ice,-1,a=b)
    dash(882,460,1472,460,gray,2,.65)
    txt(886,533,"原预测   45.2 ℃",35,gray,-1,1,a=d)
    txt(885,635,"这次实测",41,mint,-1,1,a=e)
    line(1113,661,1380,661,mint,3,e)
    txt(1400,637,"℃",41,mint,-1,1,a=e)



def flask(x,y,s,warm,show):
    """Cut through the near side of a flask. The inner wall can absorb heat."""
    local(x,y,s)
    glow(0,0,353,blue,.2)
    ellipse(0,233,225,26,"031729",alpha=.7)
    box(-168,-167,336,401,grad(-168,0,168,0,"2c6778","4aa7ad","113f54","347486"),56)
    box(-147,-191,294,404,"0a2439",39)
    for sign in (-1,1):
        line(158*sign,-122,158*sign,175,ice,4,.43)
        line(131*sign,-128,131*sign,132,gray,3,.43)
    box(-136,-209,272,78,grad(-136,0,136,0,"98c5cd",ice,"7395aa"),13)
    for h in range(-196,-147,14):
        line(-139,h,139,h,"45667a",4,.7)
    box(-119,-179,238,367,grad(-119,0,119,0,"709bb9","f7ffff",blue),24)
    box(-119,-179,238,367,"f3a758",24,a=warm*.74)
    box(-103,-183,206,356,grad(-103,0,103,0,"4f7a89","153950","6f9aa2"),16)
    box(-103,-89,206,261,grad(0,-89,0,176,"e68421","7f330c","4c1b0c"),18)
    ellipse(0,-83,102,16,grad(0,-110,0,-58,"ffe58e","e7751b"))
    ellipse(0,-83,102,16,"ffe392",2.5)
    ellipse(0,-210,137,23,grad(0,-232,0,-188,"fffef5","789bad"))
    ellipse(0,-209,109,15,"0c3046")
    vapour(0,-220,.7,.56)
    txt(0,17,"茶",42,ice,b=1)
    if show>0:
        for sign in (-1,1):
            for j in range(3):
                h=-41+57*j
                arr(38*sign,h,111*sign,h,gold,3)
                u=(.82*g.T+j*.19)%1
                dot((38+73*u)*sign,h,5,ice,a=sin(u*pi))
    line(83,174,236,174,ice,2,show)
    txt(247,174,"内胆",30,gold,-1,1,a=show)
    g.c.restore()


def method():
    if g.i==26:
        p,q,r,s=cue(1,.87),cue(2),cue(3),cue(4)
        for k,(label1,label2,ink,a) in enumerate([
            ("多次观察","温差怎样变？",ice,p),("提出假设","等时留下同一比例",mint,cue(1,.66,-1.57)),
            ("写下预测","十分钟  49.4 ℃",gold,q),("独立核对","练习值  50.0 ℃",ice,r)]):
            x=251+k*365
            txt(x,384,label1,43,ink,b=1,a=a)
            txt(x,460,label2,29,gray,a=a)
            if k>0 and a>.12:
                arr(x-256,387,x-119,387,ink,4)
                txt(x-183,296,("归纳","演绎","检验")[k-1],32,ink,b=1,a=a)
        if s>0:
            g.c.new_path()
            g.c.move_to(1344,517)
            g.c.curve_to(1344,657,1206,641,1070,641)
            g.c.line_to(505,641)
            g.c.curve_to(392,641,251,656,251,517)
            finish(mint,4,s)
            arr(251,555,251,517,mint)
            txt(800,585,"检查条件，修正假设，再测一次",32,mint,b=1,a=s)
        lead(137,202,"从一杯茶到研究方法",gold,z=31)
        return
    if g.i==27:
        p,q,r=cue(2),cue(3),cue(4)
        # A diagram rather than a number on the probe keeps the user's reading blank.
        cup(352,448,.74,show=False)
        dash(352,501,602,501,TEAL,3,q)
        dot(352,501,15,RUST,4,q)
        txt(361,676,"用温水，固定探针",33,TEAL,b=1,a=p)
        txt(357,724,"不碰杯底，不贴杯壁",27,g.sub,a=q)
        lead(735,211,"同一杯，同一支温度计",TEAL,z=32)
        for k,lab in enumerate(["室温","0 分钟","5 分钟","10 分钟"]):
            y=309+k*102
            a=p if not k else r if k<3 else cue(5)
            tint=RUST if k==3 else g.ink
            txt(756,y,lab,31,tint,-1,1,a=a)
            line(950,y+19,1416,y+19,tint,2,a*.68)
            txt(1450,y,"℃",34,tint,-1,a=a)
        txt(1116,717,"先写预测，后填最后一格",30,RUST,b=1,a=cue(5))
        return
    p=cue(3)
    a=cue(4,1.76)
    flask(406,458,.92,a,a)
    lead(833,223,"下回  ·  保温杯",mint,z=36)
    txt(826,352,"外面摸着不烫，",52,ice,-1,1,a=cue(2),serif=True)
    txt(826,442,"里面怎么凉了？",56,gold,-1,1,a=p,serif=True)
    line(834,527,1481,527,gray,2,.39*a)
    txt(837,605,"先把内胆暖一暖，会怎样？",35,ice,-1,1,a=a)
    txt(841,706,"旁白采用花衫本人授权的 AI 复刻音色",25,gray,-1,a=p)


def frame(row,t):
    n=row["id"]
    draw=(intro,difference,law,reveal,covers,method)[sum(n>=j for j in (5,10,16,21,26))]
    return g.compose(row,t,TITLES[n-1],draw,paper=n in (6,7,8,12,13,14,19,22,24,27))


if __name__=="__main__":
    g.main(TITLES,frame)
