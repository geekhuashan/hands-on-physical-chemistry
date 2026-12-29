"""Episode 007 · original vector animation. Run from the episode folder."""
from pathlib import Path
import sys
from math import atan2, cos, exp, floor, hypot, log, pi, sin, sqrt

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from gasboard import *
import model as m

PAPER_SHOTS = {10, 11, 12, 13, 15, 16, 17, 18, 19, 20, 22}


def syringe(x,y,scale,V,count,closed=True,accent=None,fast=False):
    """Horizontal, no needle. End of barrel is zero. Piston position in mL."""
    local(x,y,scale)
    q,b,o,d=colors()
    accent=accent or b
    metal=grad(0,-82,0,82,'95b6c1','f1f8ee','7ca0ae')
    box(-56,-17,56,34,metal,7)
    if closed:
        box(-73,-31,30,62,o,8)
        line(-63,-22,-63,22,ice,3,.5)
    else:
        for j in range(3):
            u=(g.T*.67+j/3)%1
            dot(-62-81*u,(j-1)*21*u,6,b,a=1-u)
    box(-6,-84,466,168,metal,17)
    box(0,-75,454,150,PAPER if light() else '113446',11)
    for k in range(21):
        xx=k*21
        line(xx,-73,xx,-73+(28 if not k%5 else 12),g.sub,3)
        if not k%5:
            tag(xx,-112,str(k),g.ink,54,z=28)
    tag(520,-112,'mL',g.sub,76)
    piston_x=21*V
    box(6,-41,piston_x-10,102,accent,5,a=.1)
    gas(6,-37,piston_x-11,93,count,r=5.8,arrows=fast)
    box(442,-114,18,228,metal,6)
    box(piston_x+19,-16,464-piston_x+21*V*.42,32,grad(0,-16,0,16,'577788','e7fbf9','7b9baa'),6)
    box(475+21*V*.42,-68,24,136,metal,9)
    box(piston_x,-70,32,140,'2b404c',6)
    for i in range(2):
        line(piston_x+5+21*i,-66,piston_x+5+21*i,66,accent,5)
    g.c.restore()

def two(n):
    a,b,o,d=colors()
    for j,seal in enumerate((20,15)):
        x=171+719*j
        q=(b,o)[j]
        if n==3:v=mix(10,20,during(1,1))-5*j*during(3,4)
        elif n==5:v=seal
        elif n==21:v=10-cue(2,1.38)
        else:v=10
        open_end=n==3 and j==1 and cue(1)>.95 and cue(-1)<.86
        syringe(x,423,.89,v,round(seal if not open_end else v),not open_end,q)
        if n in (1,2):
            tag(x+216,545,'10 mL',q,313,cue(1))
            show=0 if n==1 else cue(2,1.23)
            box(x+60,172,310,94,'335366',17)
            tag(x+216,218,f'{m.load(seal,10):.0f} N',q,265,clamp(2*show-1),51)
            if show<1:
                box(x+62,174,306*(1-show),90,'466679',15)
                tag(x+216,218,'？',ice,125,clamp(1-2*show),47)
        elif n==3:
            tag(x+225,218,'还开着' if open_end else '封住',q,441,cue(2),36)
            tag(x+220,543,f'{v:.1f} mL',q,351,z=34)
        else:
            for k in range(seal//5):
                xx=x+67+105*k
                box(xx-43,190,86,43,q,7,a=cue(k//2+1))
            tag(x+240,546,f'封口时 {seal} mL',q,446,cue(1))
    foot(2,-1)

def surface(n):
    """Isotherm at T/T₀=1 on a p,V,T surface. Orthographic oblique to front view."""
    a,b,o,d=colors()
    rot=cue(3,1.7) if n==9 else 0
    def pt(v,r,p):
        X,Y=152+(v-8)*32+(r-.6)*225,650-(p-40)*1.16-(r-.6)*170
        return mix(X,185+(v-8)*41,rot),mix(Y,610-(p-40)*1.58,rot)
    for values,label,dx,dy in [((23,.6,40),'V',30,5),((8,.6,335),'p',0,-38),
                               ((8,1.55,40),'T',15,-21)]:
        if label=='T' and rot>.89:continue
        x,y=pt(*values)
        arr(*pt(8,.6,40),x,y,g.sub,3)
        tag(x+dx,y+dy,label,g.ink)
    v=15+3*sin(g.T*.51) if n==8 else 15
    r=1+.12*cos(g.T*.64) if n==8 else 1
    def strip(v0,v1,t,opacity):
        def p(v,r):return pt(v,r,m.pressure(20,v,r))
        pts=[p(v0,t),p(v1,t),p(v1,t+.08),p(v0,t+.08)]
        poly(pts,a,a=.26*opacity)
        poly([*pts,pts[0]],b,1.85,.61*opacity)
    if n>7:
        h=(cue(-1,1.37) if n==8 else 1-rot)
        if h>.001:
            for j in range(9,-1,-1):
                for i in range(16):
                    v0=9+.8125*i
                    strip(v0,v0+.8125,.6+.08*j,h)
    p=m.pressure(20,v,r)
    if n==9:
        fade=cue(1,.94)*(1-rot)
        poly([pt(v,1,p) for v,p in ((8,40),(22,40),(22,280),(8,280))],o,a=.23*fade)
        path([pt(v,1,m.pressure(20,v)) for v in (9+i*.13*cue(2,1.22) for i in range(101))],o,6)
    if n!=7 or cue(3)>.1:
        dash(*pt(v,.6,40),*pt(v,r,40),b)
        dash(*pt(8,r,40),*pt(v,r,40),b)
        dash(*pt(v,r,40),*pt(v,r,p),o)
        point(*pt(v,r,p),o,12)
    if n==8:tag(467,706,'定量气体的状态曲面',b,611,cue(-1))
    side(('给这份气拍张照','能落在哪里？','固定温度')[n-7],2,-1)

def diagram(n):
    a,b,o,d=colors()
    xy=graph(198,603,605,366,[(x,x) for x in (10,15,20)],[(p,p) for p in (100,150,200,250)],
             '体积 / mL','绝对压强 / kPa',7,22,50,270)
    first=lambda v:m.pressure(20,v)
    second=lambda v:m.pressure(15,v)
    curve(xy,first,7.65,22,b,4.8)
    v=20
    if n in (11,12,13):
        if n==11:v=20-5*cue(1,1.27)
        else:v=15-5*(cue(1,1.26) if n==12 else 1)
        for j,s in enumerate((20,15)):
            if n==11 and j:continue
            e=max(s-5,v)
            X,Y=xy(s,first(s))
            XX,YY=xy(e,first(e))
            box(XX,YY,X-XX,Y-YY,[a,o][j],a=.15)
            dash(XX,Y,X,Y,[a,o][j])
            if Y-YY>17:arr(XX,Y,XX,YY,[a,o][j],4)
            point(X,Y,b)
    if n in (10,11,12,13):
        guides(xy,v,first(v),o,7,50)
        tag(631,227,f'{v:.1f} mL',b,263)
        tag(631,278,f'{first(v):.1f} kPa',o,286)
    elif n==16:
        v=15-5*cue(3,1.45)
        curve(xy,second,7.65,22,o,5)
        guides(xy,10,200,b,7,50)
        guides(xy,v,second(v),o,7,50)
        dash(*xy(7,100),*xy(22,100),a)
    elif n in (18,19,20):
        for j,u in enumerate((20,10)):
            q=[a,o][j]
            point(*xy(u,first(u)),q)
            if n==18:
                e=mix(u-2.2,u-.17,cue(-2,1.2))
                dash(*xy(u,first(u)),*xy(e,first(u)),q)
                dash(*xy(e,first(e)),*xy(e,first(u)),q)
                point(*xy(e,first(e)),q,7)
            if n!=20 or cue(-2)>.1:
                curve(xy,lambda x:first(u)+m.slope(20,u)*(x-u),u-2.23,u+2,q,4.5)
            else:
                dash(*xy(u,first(u)),*xy(15,first(u)),q)
                bracket(*xy(15,first(u)),*xy(15,first(15)),q,4,9)
            if n==19:
                tag(628,209+j*53,f'{u} mL　斜率 {m.slope(20,u):.0f}',q,313,cue(2+j),28)
                tag(625,322,'单位　kPa/mL',g.sub,302,cue(3),23)
            if n==20:
                tag(628,215,'整段增量比　2 ∶ 1',a,395,cue(2),28)
                tag(628,274,'局部斜率比　4 ∶ 1',o,395,cue(4),28)
    elif n==23:
        p=m.pressure(20,10,1+.19*(cue(2,1.14)-cue(4,1.44)))
        dash(*xy(10,200),*xy(10,p),o)
        point(*xy(10,p),o,11)
        tag(633,241,'示意　·　同一体积',b,390)
    side({10:'左边封口时',11:'20 → 15 mL',12:'15 → 10 mL',13:'一次少四分之一，一次少三分之一',
          16:'右边封得晚',18:'每次只走一点点',19:'沿同一条等温线',20:'5 mL 和一小步',23:'手感不能代替读数'}[n],
          1 if n in (13,18,20) else 2,-1,extra='只做屏幕练习，不要大力推压' if n==23 else '')

def force(n):
    a,b,o,d=colors()
    if n==14:
        syringe(171,380,1,10,20)
        line(381,461,381,592,g.sub,3)
        if cue(2)>.05:arr(385,556,682,556,b,7)
        if cue(3)>.05:arr(377,556,229,556,o,7)
        tag(541,609,'200 kPa',b,257,cue(2))
        tag(278,609,'100 kPa',o,221,cue(3))
        side('活塞两面',3,4)
    elif n==15:
        ellipse(384,398,145,145,grad(244,345,524,457,'b6d9ce','70aab8','2a6379'))
        dot(384,398,145,b,5)
        dot(384,398,124,ice,3,.65)
        tag(384,398,'2 cm²',navy,218,1,51)
        tag(440,614,'100 000 Pa × 0.0002 m²',b,696,cue(3),37)
        number(440,693,'20','N',o,63,411,cue(4))
        side('压强差 × 面积',1,2)
    elif n==17:
        u=cue(3,1.46)
        for j,q in enumerate([b,o]):
            p=[200,150][j];x=303-0*u;y=281+j*196
            tag(192,y,'左' if not j else '右',q,129,z=36)
            box(x,y-38,505,76,g.sub,6,a=.29-.21*u)
            tag(x+250,y,'外界 100 kPa',g.sub,390,1-u)
            box(x+505*(1-u),y-38,5.05*(p-100),76,q,7,a=.86)
            tag(x+505*(1-u)+2.525*(p-100),y,f'{p-100} kPa',ice,213,cue(3),34)
            tag(1396,y,f'{p} kPa',q,184,clamp(1-2*u),36)
            if u>.001:tag(1260,y,'减去 100 kPa',g.sub,335,clamp(2*u-1))
        foot(1,4)
    elif n==22:
        for j,seal in enumerate((20,15)):
            q=[b,o][j]
            x=437+j*723
            tag(x,214,'左边' if not j else '右边',q)
            val=m.pressure(seal,9)-m.pressure(seal,10)
            tag(x,320,f'+{val:.1f} kPa',q,564,cue(1+j),55)
            line(x-244,406,x+244,406,g.sub,2,.55)
            tag(x,488,'× 1 000 × 0.0002',g.ink,571,cue(3),38)
        foot(4,5)

def scene(n):
    a,b,o,d=colors()
    if n in (1,2,3,5,21):two(n)
    elif n in (4,6):
        t=cue(1,1.44)
        v=20-5*t
        syringe(204,409,1.01,v,round(v) if n==4 else 20,n==6 or late()>.64)
        if n==4:
            tag(458,607,'封住时　15 mL',b,524,late())
            side('右边这一支',1,3)
        else:
            box(136,591,643,75,b,12,a=.16)
            waterline(136,591,643,b)
            f=t-cue(2,1.61)
            tag(255,630,'温度',g.ink,165)
            bar(352,617,344,26,.54+.39*f,o)
            line(538,598,538,661,ice,4)
            tag(533,702,'室温',b)
            side('等一等，再读数',2,-1)
    elif 7<=n<=9:surface(n)
    elif n in (14,15,17,22):force(n)
    else:diagram(n)

def closing():
    for j,q in enumerate((mint,gold)):
        syringe(1013,303+j*197,.72,10,20-5*j,True,q,True)

def poster():
    for j,q in enumerate((mint,gold)):
        y=354+j*258
        syringe(947,y,.89,10,20-5*j,True,q)
        arr(1437,y+123,1437-222/(j+1),y+123,q,7)
        tag(1060,y+123,'20 N' if not j else '10 N',q,198,1,43)
    dash(1134,284,1134,664,ice,2,.5)


def frame(row,t,burn=True):
    return compose(row,t,scene,PAPER_SHOTS,closing,burn)

if __name__=='__main__':
    g.main(TITLES,frame)
