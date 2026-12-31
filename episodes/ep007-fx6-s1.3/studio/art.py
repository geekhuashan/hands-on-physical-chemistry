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

PAPER_SHOTS = set()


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
    if fast:
        g.c.save()
        g.c.rectangle(4,-44,piston_x-7,112)
        g.c.clip()
    gas(6,-37,piston_x-11,93,count,r=5.8,arrows=fast)
    if fast:g.c.restore()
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
        if n==3:
            # A short rewind, followed by an open stroke. Seal only at rest.
            stroke=cue(4,1.33,.23)
            v=mix(10,20,during(1,1))-5*j*stroke
        elif n==5:v=seal
        elif n==21:v=10-cue(2,1.38)
        else:v=10
        open_end=n==3 and j==1 and cue(1)>.95 and (stroke<1 or cue(4,.34,-1.61)<.5)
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
                box(xx-43,190,86,43,q,7,a=cue(2,.42) if n==5 else 1)
            tag(x+240,546,f'封口时 {seal} mL',q,446,cue(1))
    if n==3:
        line(90,608,1510,608,g.sub,2,.55)
        tag(422,687,'左在 20 mL 封口',mint,620,cue(2),46)
        tag(1163,687,'右边还未封口' if open_end else '右在 15 mL 封口',gold,620,cue(3),46)
    else:foot(2,-1)

def surface(n):
    """Isotherm at T/T₀=1 on a p,V,T surface. Orthographic oblique to front view."""
    a,b,o,d=colors()
    rot=cue(3,1.64) if n==9 else 0
    def pt(v,r,p):
        X,Y=152+(v-8)*32+(r-.6)*225,650-(p-40)*1.16-(r-.6)*170
        return mix(X,185+(v-8)*41,rot),mix(Y,610-(p-40)*1.58,rot)
    for values,label,dx,dy in [((23,.6,40),'V',30,5),((8,.6,335),'p',0,-38),
                               ((8,1.55,40),'T',15,-21)]:
        if label=='T':
            if rot<.86:
                arr(671,653,848,519,gray,4)
                tag(864,472,'T',ice,91,z=44)
            continue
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
        h=(.15+.85*cue(-1,1.37) if n==8 else 1-rot)
        if h>.001:
            for j in range(9,-1,-1):
                for i in range(16):
                    v0=9+.8125*i
                    strip(v0,v0+.8125,.6+.08*j,h)
    p=m.pressure(20,v,r)
    if n in (9,18):
        fade=cue(1,.94)*(1-rot)
        poly([pt(v,1,p) for v,p in ((8,40),(22,40),(22,280),(8,280))],o,a=.23*fade)
        u=cue(2,1.22) if n==9 else 1
        if u>.01:path([pt(w,1,m.pressure(20,w)) for w in (9+i*.13*u for i in range(101))],o,6)
    if n!=7 or cue(2)>.1:
        dash(*pt(v,.6,40),*pt(v,r,40),b)
        dash(*pt(8,r,40),*pt(v,r,40),b)
        dash(*pt(v,r,40),*pt(v,r,p),o)
        point(*pt(v,r,p),o,12)
    if n==8:tag(467,706,'定量气体的状态曲面',b,611,cue(-1))
    if n==18:
        tag(1179,227,'左筒　·　气量不变',mint,716,z=46)
        tag(1179,375,'固定温度　300 K',gold,681,cue(2),52)
        tag(1179,489,'等温线',ice,708,cue(3),57)
        tag(1179,659,'另外两刀怎么切？',mint,713,cue(-1),44)
        return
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
        if n==11:v=15
        else:v=15-5*(cue(1,1.03,.37) if n==12 else 1)
        for j,s in enumerate((20,15)):
            if n==11 and j:continue
            e=max(s-5,v)
            X,Y=xy(s,first(s))
            XX,YY=xy(e,first(e))
            focus=1
            if n==13:focus=(1-cue(3)) if not j else cue(3)
            box(XX,YY,X-XX,Y-YY,[a,o][j],a=.09+.36*focus)
            if n==13:
                box(XX,YY,X-XX,Y-YY,[a,o][j],1,5,.25+.75*focus)
                tag((X+XX)/2,557,'5 mL',[a,o][j],172,.32+.68*focus,34)
            dash(XX,Y,X,Y,[a,o][j])
            if Y-YY>17:arr(XX,Y,XX,YY,[a,o][j],4)
            point(X,Y,b)
    if n in (10,11,12,13):
        guides(xy,v,first(v),o,7,50)
        tag(637,224,f'{v:.1f} mL',b,289,z=41)
        tag(633,295,f'{first(v):.1f} kPa',o,337,z=41)
    elif n==16:
        v=15-5*cue(3,1.24,1.27)
        curve(xy,second,7.65,22,o,5)
        guides(xy,10,200,b,7,50)
        guides(xy,v,second(v),o,7,50)
        dash(*xy(7,100),*xy(22,100),a)



    elif n==23:
        p=m.pressure(20,10,1+.19*(cue(2,1.14)-cue(4,1.44)))
        dash(*xy(10,200),*xy(10,p),o)
        point(*xy(10,p),o,11)
        tag(633,241,'示意　·　同一体积',b,390)
    if n==13:
        tag(1188,213,'同样向里推 5 mL',mint,699,z=47)
        tag(1188,347,'5 ÷ 20 = 1/4',blue,660,1-.72*cue(3),51)
        tag(1188,485,'5 ÷ 15 = 1/3',gold,667,cue(3),53)
        tag(1188,651,'增压　33.3 → 66.7 kPa',ice,694,cue(-1),41)
        return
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
        tag(440,614,'100 000 Pa × 0.0002 m²',b,696,cue(5,.35,.17),37)
        number(440,693,'20','N',o,63,411,cue(-1,.33,.22))
        side('压强差 × 面积',1,2)
    elif n==17:
        u=cue(3,1.46)
        for j,q in enumerate([b,o]):
            p=[200,150][j];x=303-0*u;y=281+j*196
            tag(192,y,'左' if not j else '右',q,129,z=36)
            box(x,y-38,505,76,g.sub,6,a=.29-.21*u)
            tag(x+250,y,'外界 100 kPa',g.sub,390,1-u)
            box(x+505*(1-u),y-38,5.05*(p-100),76,q,7,a=.86)
            tag(x+505*(1-u)+2.525*(p-100),y,f'{p-100} kPa',navy,213,cue(3),34)
            tag(1396,y,f'{p} kPa',q,184,clamp(1-2*u),36)
            if u>.001:tag(1260,y,'减去 100 kPa',g.sub,335,clamp(2*u-1))
        foot(1,4)
    elif n==22:
        for j,seal in enumerate((20,15)):
            q=[b,o][j]
            x=437+j*723
            tag(x,214,'左边' if not j else '右边',q)
            val=m.pressure(seal,9)-m.pressure(seal,10)
            tag(x,320,f'+{floor(val*100)/100:.2f}… kPa',q,589,cue(1+j),53)
            line(x-244,406,x+244,406,g.sub,2,.55)
            tag(x,488,'× 1 000 × 0.0002',g.ink,571,cue(3),38)
        tag(802,561,'按未舍入值计算',gray,668,cue(3),35)
        foot(4,5)

def scene(n):
    a,b,o,d=colors()
    if n==2:opening()
    elif n==18:surface(n)
    elif n in (19,20):sections(n)
    elif n in (1,3,5,21):two(n)
    elif n in (4,6):
        t=cue(1,1.44)
        v=20-5*t
        syringe(204,409,1.01,v,round(v) if n==4 else 20,n==6 or late()>.64)
        if n==4:
            closed=late()>.64
            tag(458,607,'封住时　15 mL' if closed else f'{v:.1f} mL',b,524,1,42)
            tag(1206,224,'右边这一支',b,565,z=42)
            tag(1206,360,'封口　·　气量固定' if closed else '敞口慢推',gold,675,z=51)
            tag(1206,497,'筒内外都约 100 kPa',ice,670,cue(3),42)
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

def opening():
    for j,q in enumerate((mint,gold)):
        x=163+j*713
        center=x+233
        syringe(x,371,.89,10,20-5*j,True,q)
        tag(center,177,['左　20 N','右　10 N'][j],q,452,z=58)
        tag(center,533,'10 mL',ice,364,z=49)
    if cue(3)>.05:
        box(111,607,803,114,'f6ebd6',9)
        tag(514,663,'§1.3　理想气体的状态图　　23–24 页',navy,746,z=42)
        tag(1227,634,'理想气体　·　等温',mint,622,1,42)
        tag(1227,705,'忽略摩擦和尖嘴余量',ice,606,cue(4),38)
    else:
        tag(800,657,'理想气体　·　等温　·　忽略摩擦',mint,1415,z=45)


def small_plot(x,y,w,h,index,pct=1,t=1):
    # All three sections pass through one state of the left syringe.
    q=(gold,mint,blue)[index]
    if index==0:
        conv=graph(x,y,w,h,[(v,v) for v in (10,15,20)],[(v,str(v)) for v in (100,200)],'','',8,22,60,256,fs=32)
        curve(conv,lambda v:m.pressure(20,v),8.2,21.8,q,5,pct)
        u=15
        v=m.pressure(20,u)
    else:
        hi=23 if index==1 else 205
        tick=15 if index==1 else m.pressure(20,15)
        conv=graph(x,y,w,h,[(0,0),(300,300)],[(tick,'15' if index==1 else '133.3')],'','',0,432,0,hi,fs=31)
        line(*conv(0,0),*conv(200,tick*2/3),q,3,.48*pct)
        line(*conv(200,tick*2/3),*conv(411,tick*411/300),q,6,pct)
        u=300*t
        v=tick*t
    W,H=conv(u,v)
    dash(W,H,W,y,q,3,pct)
    dash(x,H,W,H,q,3,pct)
    point(W,H,q,11)
    tag(x+41,y-h-44,('p / kPa','V / mL','p / kPa')[index],ice,250,z=37)
    focus=0
    if g.i==20:
        focus=cue(3 if not index else 4)-cue(4 if not index else 5)
        if index:
            dot(x,y,21,q,4,(cue(5)-cue(7))*.94)
    tag(x+w*.59,y+93,'V / mL' if not index else 'T / K',q if focus>.2 else ice,290,z=38+6*max(0,focus))


def sections(n):
    if n==19:
        j=2 if cue(5,.27)>.06 else 1
        t=round(300+90*during(7 if j==2 else 3,-1 if j==2 else 4))/300
        q=blue if j==2 else mint
        tag(457,166,'等容　15 mL' if j==2 else '等压　约 133.3 kPa',q,786,z=47)
        small_plot(223,582,541,313,j,1,t)
        tag(1176,189,'活塞锁住' if j==2 else '压强保持不变',q,683,z=46)
        syringe(960,387,.81,15 if j==2 else 15*t,20,True,q)
        tag(1174,567,f'{t*300:.0f} K',ice,592,z=58)
        tag(1174,688,f'{m.pressure(20,15,t):.1f} kPa' if j==2 else f'{15*t:.2f} mL',q,701,z=53)
    else:
        tag(801,157,'左筒　·　同一份气　·　同一个起点',ice,1454,z=45)
        for j,q in enumerate((gold,mint,blue)):
            x=165+494*j
            pct=1-.66*cue(-1) if j else 1
            tag(x+143,241,('等温　T 固定','等压　p 固定','等容　V 固定')[j],q,465,pct,42)
            small_plot(x,550,327,199,j,pct)
        tag(791,723,'从同一个点出发　·　看第一张等温线' if cue(-1)>.05 else '300 K　·　15 mL　·　约 133.3 kPa',gold,1476,z=44)


def answer():
    for j,q in enumerate((mint,gold)):
        x=192+742*j
        fast=cue(-2)>.1
        syringe(x,411,.91,10,20-5*j,True,q,fast)
        tag(x+222,185,'20 mL 封口' if not j else '15 mL 封口',q,531,z=47)
        tag(x+222,566,'10 mL',ice,315,z=41)
        tag(x+490,552,'20 N' if not j else '10 N',q,257,z=63)
    if cue(-3)>.06:
        tag(800,652,'下一集　·　同温，分子一样快吗？',gold,1472,z=45)
    else:
        tag(800,652,'外压相同　·　封得早，留下的气多',ice,1407,z=45)
    tag(800,727,'旁白采用花衫本人授权的 AI 复刻音色',gray,1218,z=30)


def poster():
    for j,q in enumerate((mint,gold)):
        y=354+j*258
        syringe(947,y,.89,10,20-5*j,True,q)
        arr(1437,y+123,1437-222/(j+1),y+123,q,7)
        tag(1060,y+123,'20 N' if not j else '10 N',q,198,1,43)
    dash(1134,284,1134,664,ice,2,.5)


def frame(row,t,burn=True):
    return g.compose(row,t,TITLES[row['id']-1],lambda: answer() if row['id']==24 else scene(row['id']),paper=False,burn=burn)

if __name__=='__main__':
    g.main(TITLES,frame)
