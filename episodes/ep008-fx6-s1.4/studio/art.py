"""Episode 008 · original vector animation. Run from the episode folder."""
from pathlib import Path
import sys
from math import atan2, cos, exp, floor, hypot, log, pi, sin, sqrt

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from gasboard import *
import model as m

PAPER_SHOTS = {4, 5, 6, 7, 12, 13, 14, 15, 16, 17, 20}


def velocity_shell(x,y,r,spinning=.16,extent=1,tail=1):
    """Circular wireframe paths projected after an oblique rotation in velocity space."""
    local(x,y,r/200)
    a,b,o,d=colors()
    tilt=.44
    def project(u,v,w):
        c,s=cos(spinning*g.T),sin(spinning*g.T)
        X,Y=u*c-v*s,u*s+v*c
        return (X*200,(Y*sin(tilt)-w*cos(tilt))*200,Y*cos(tilt)+w*sin(tilt))
    def xyz(angle,t):
        return project(cos(t)*cos(angle),cos(t)*sin(angle),sin(t))
    dot(0,0,200,b,a=.085*extent)
    dot(0,0,200,b,3,.79*extent)
    for j in range(13):
        points=[xyz(i*pi/36,j*pi/8-3*pi/8) if j<7 else xyz((j-7)*pi/6,i*pi/36)
                for i in range(73)]
        path([v[:2] for v in points],b,1.65,.49*extent)
    points=sorted([xyz(j*2.4,.9*sin(j*1.38)) for j in range(17)],key=lambda p:p[2])
    for j,(X,Y,Z) in enumerate(points):
        u,v=(1-tail)*X*.6,(1-tail)*Y*.6
        q=o if j%6==0 else a
        if not light() and Z<0:q=gray
        line(u,v,X+u,Y+v,q,3.6 if j%6==0 else 2.4,.87 if Z>0 else .61)
        dot(X+u,Y+v,6.7 if j%6==0 else 4.2,q)
    point(0,0,o,8)
    g.c.restore()

def start(n):
    a,b,o,d=colors()
    if n==1:
        frozen=g.playing[2][0]+.08
        specimen(451,440,1.24,clock=min(g.T,frozen),arrows=cue(3),highlight=True)
        flash=clamp(1-abs(g.T-frozen)*7)
        if flash>0:box(86,144,741,563,ice,14,a=.42*flash)
        side('按下快门',2,3)
    elif n==2:
        for j,s in enumerate(('N₂','He')):
            specimen(437+730*j,365,1,s,arrows=cue(3))
        foot(2,3)
    elif n==3:
        for j,label in enumerate(('氮气','氦气')):
            y=302+j*203
            tag(152,y,label,[b,d][j],123)
            line(241,y,814,y,g.sub,3)
            for i in range(0,6):
                x=241+i*112
                line(x,y,x,y-17,g.sub,3)
                tag(x,y+38,str(i*600),g.sub,99,z=22)
            if j:tag(508,y-78,'？',d,146,1,63)
            else:point(241+560*m.mode()/3000,y,b,11)
        tag(518,644,'速率 / (m/s)',g.sub)
        side('质量相差约 7 倍',3,5)
    else:
        t=cue(3,1.33)
        for j,q in enumerate((a,b)):
            y=305+196*j
            x=294 if j else mix(614,294,t)
            angle=pi*(1-t) if not j else 0.
            arr(x,y,x+320*cos(angle),y-147*sin(angle),q,7)
            point(x,y,q,17)
        for x in (294,614):dash(x,311,x,575,g.sub,2,t)
        bracket(294,594,614,594,o)
        tag(455,655,'长度相等',o,451,t)
        side('方向可以相反',1,4)

def bins(n):
    a,b,o,d=colors()
    if n==6:
        heights=[100*m.fraction(i,i+50) for i in (350,400,450)]
        h=heights[1]+heights[2]
        t=cue(1,1.39)
        for j,z in enumerate(heights[:2]):
            X=264+j*328
            height=(z if not j else mix(z,h,t))*17
            width=265 if not j else 265+265*t
            box(X,550-height,width,height,b if not j else o,6,a=.81)
            tag(X+width/2,510-height,f'{height/17:.1f}%',b if not j else o,233,1,35)
        if t<1:
            box(888,550-17*heights[2],254,17*heights[2],o,6,a=.82*(1-t))
        line(159,550,1450,550,g.sub,3)
        tag(396,585,'350 至 400 m/s',b,323,z=24)
        tag(857,585,'400 至 500 m/s' if t>.65 else '400 至 450 m/s',o,416,z=24)
        tag(1333,297,'人数占比',g.ink,251)
        tag(1333,379,'还没除以格宽',g.sub,324,cue(2))
        foot(1,-1)
        return
    ratio=n==5
    ymax=12 if ratio else 2.4
    xy=graph(213,609,613,380,[(x,x) for x in (0,400,800,1200)],
             [(x,x) for x in ((0,5,10) if ratio else (0,1,2))],
             'v / (m/s)','人数占比 / %' if ratio else '概率密度 / (10⁻³ s/m)',0,1200,0,ymax)
    db=50 if ratio else [50,25,10][min(2,int(during(2,3)*3))]
    for v in range(0,1200,db):
        frac=m.fraction(v,v+db)
        h=100*frac if ratio else 1000*frac/db
        u=clamp((during(2,4)*1480-v)/142) if ratio else 1
        x,y=xy(v,h*u);X,Y=xy(v+db,0)
        box(x+1,y,X-x-1.32,Y-y,o if 400<=v<450 else b,
            a=.85 if ratio else (.85 if 400<=v<450 else .55-.34*cue(3)))
    if not ratio:
        curve(xy,lambda v:1000*m.density(v),0,1200*cue(3,2.15),a,4.5)
    side('先用等宽的格子' if ratio else '每单位速率的占比',1,-1)

def shell(n):
    a,b,o,d=colors()
    if n==8:
        u=1-.9*during(2,-1)
        for j,(x,y,s) in enumerate(((758,448,'x'),(430,186,'y'),(174,612,'z'))):
            arr(430,448,x,y,g.sub,3)
            tag(x+28,y-18,s,g.ink)
            if cue(3)>.1:arr(430,448,mix(430,x,u),mix(448,y,u),[b,o,d][j],6)
        dot(430,448,193*u,b,3)
        point(430,448,b)
        tag(466,684,'箭头的三个分量',b,442,cue(3))
        side('把镜头移到 v = 0',2,5)
    elif n in (9,10):
        if n==9:
            velocity_shell(447,431,189,extent=cue(4),tail=cue(2,1.3))
        else:
            t=cue(2,1.52)
            velocity_shell(443,417,111*(1+t))
            if t>.1:dot(443,417,111,g.sub,3,.77*t)
            tag(438,694,'半径 × 2　·　面积 × 4',b,614,cue(3))
        side('速度空间里的球壳',1 if n==9 else 2,-1)
    else:
        for j,(q,label) in enumerate(((a,'方向和半径'),(d,'能量权重'),(o,'两项相乘'))):
            x=134+488*j
            xy=graph(x,531,338,261,[],[],'速率 v',label,0,2.4,0,1.13)
            fn=[lambda x:(x/2.4)**2,lambda x:exp(-x*x),lambda x:x*x*exp(1-x*x)][j]
            curve(xy,fn,0,2.4*cue(1+2*j,1.2),q,5)
        number(554,402,'×',size=46,appear=cue(3))
        number(1043,402,'=',size=46,appear=cue(5))
        foot(2,4)

def distribution(n):
    a,b,o,d=colors()
    peak=m.mode()
    he=m.mode(m.HE)
    wide=n in (18,19)
    xx=3500 if wide else 1200
    def f(x):return 1000*m.density(x)
    def he_f(x):return 1000*m.density(x,m.HE)
    xy=graph(184,610,657,357,[(x,x) for x in ([0,1000,2000,3000] if wide else [0,400,800,1200])],
             [(x,x) for x in (0,1,2)],'速率 / (m/s)','概率密度 / (10⁻³ s/m)',0,xx,0,2.39)
    if n==19:
        for j,(q,F) in enumerate(((b,f),(d,he_f))):
            under(xy,F,0,xx*during(3,-1),q,opacity=.32)
    if n in (15,16,20):
        l,r=400,450
        if n==20:
            u=during(2,5);l=mix(370,peak,u);r=mix(474,peak,u)
        else:u=cue(-1 if n==15 else 1,1.31);r=mix(l,r,u)
        under(xy,f,l,r,o,opacity=.86)
        if n==20:
            tag(680,310,f'格宽 {r-l:.1f} m/s',o,300)
            prop=100*m.fraction(l,r) if l<r else 0.
            tag(680,374,f'占比 {prop:.2f}%',g.ink,251)
    curve(xy,f,0,xx,b,4.4)
    if n==12:
        v=mix(0,905,during(1,4))-483*during(5,5)
        guides(xy,v,f(v),o)
    elif n==13:
        v=166+(peak-166)*during(1,1)+276*cue(2,1.85)-276*cue(3,1.1)
        slope=f(v)*(2/v-2*v/(peak*peak))
        curve(xy,lambda x:f(v)+(x-v)*slope,v-126,v+126,o,6)
        guides(xy,v,f(v),o)
    elif n in (15,16,18,19,20):
        flag(xy,peak,f(peak),'N₂',b,offset=-12)
        if wide:
            t=cue(1,2.4) if n==18 else 1
            curve(xy,he_f,0,xx*t,d,5.4)
            if t>.32:flag(xy,he,he_f(he),'He',d,offset=34)
        if n==16:
            for j in range(100):
                active=j<10
                dot(617+(j%10)*19,265+(j//10)*15,5.4,o if active else a,a=cue(3)*(.96 if active else .53))
    elif n==21:
        t=cue(2,.74)
        v=425+213*t
        guides(xy,v,f(v),o)
        tag(685,299,'新的一次快照' if t>.8 else '碰撞前',o,314)
        tag(685,354,f'{v:.0f} m/s',g.ink,306)
    elif n==22:
        def oxygen(x):return 1000*m.density(x,m.N2*32/28)
        curve(xy,oxygen,0,xx*cue(2,1.22),d,4)
        if cue(3)>.02:
            curve(xy,lambda x:.79*f(x)+.21*oxygen(x),0,xx*cue(3,1.6),o,4,1,100,True)
        for j,(s,q) in enumerate((('氮气',b),('氧气',d),('两者混合示意',o))):
            tag(685,260+j*49,s,q,287,cue(j+1),25)
    side({12:'先上坡，再下坡',13:'用尺子找峰',15:'只看氮气　·　300 K',16:'看这条窄窄的色带',
          18:'相同温度和纵轴尺度',19:'总面积包含右侧长尾',20:'峰的位置没动',21:'跟踪一颗，示意',22:'按分子数占比相加'}[n],
         2 if n in (12,13,16,18,20,21,22) else 3,-1,extra='示意只取 79% 氮和 21% 氧' if n==22 else '')

def compare(n):
    a,b,o,d=colors()
    if n==14:
        xy=graph(185,597,619,374,[(0,'0'),(1,'1'),(2,'2')],[], '速率 / vₚ','对数导数两项的大小',0,2.3,0,2.72)
        t=cue(2,1.49)
        curve(xy,lambda u:1/u,.375,mix(.375,2.28,t),b,5)
        curve(xy,lambda u:u,0,2.28*t,o,5)
        tag(387,279,'2/v',b,223,cue(2),34)
        tag(633,222,'mv / kT',o,280,cue(2),32)
        if t>.79:guides(xy,1,1,d)
        side('2/v = mv / kT',3,-1,extra='k 为玻尔兹曼常数')
    elif n==17:
        for j,(q,s,w) in enumerate(((b,'N₂',7),(d,'He',1))):
            y=283+213*j
            tag(175,y,s,q,125,z=41)
            for i in range(w):
                box(297+i*72,y-32,65,65,q,9,a=cue(1+j))
            tag(561,y+88,('4.65 × 10⁻²⁶ kg','6.64 × 10⁻²⁷ kg')[j],g.ink,506,cue(2))
        side('氮分子质量约为氦原子的 7 倍',4,-1,extra='单粒子质量　·　近似值')

def scene(n):
    if n<5:start(n)
    elif n<8:bins(n)
    elif n<12:shell(n)
    elif n in (14,17):compare(n)
    else:distribution(n)

def closing():
    # Keep the molecule sample fixed. Only the ruler changes.
    specimen(1230,271,.55,clock=0,arrows=1,highlight=True)
    for j,q in enumerate((mint,gold)):
        if j and g.T<g.playing[2][0]:
            continue
        y=432+131*j
        tag(965,y,'E' if j else 'v',q,z=36)
        line(1025,y,1476,y,q,3)
        for i in range(5):
            x=1025+436*(i/4)**(j+1)
            line(x,y,x,y-17,q,3)
            if not j:dash(x,y+10,1025+436*(i/4)**2,y+109,gray,2,.56*cue(3))
        point(1025+436*(.75)**(j+1),y,q,10)

def poster():
    xy=graph(932,705,563,324,[(0,'0'),(1000,'1000'),(2000,'2000')],[],'v / (m/s)','',0,2550,0,2.2)
    for j,(mass,q,s) in enumerate(((m.N2,mint,'N₂'),(m.HE,gold,'He'))):
        def f(v):return m.density(v,mass)*1000
        peak=m.mode(mass)
        under(xy,f,0,2550,q,opacity=.23)
        curve(xy,f,0,2550,q,6)
        flag(xy,peak,f(peak),s,q,z=40)
    velocity_shell(1368,357,129)


def frame(row,t,burn=True):
    return compose(row,t,scene,PAPER_SHOTS,closing,burn)

if __name__=='__main__':
    g.main(TITLES,frame)
