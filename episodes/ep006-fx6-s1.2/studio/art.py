"""Episode 006 · original vector animation. Run from the episode folder."""
from pathlib import Path
import sys
from math import atan2, cos, exp, floor, hypot, log, pi, sin, sqrt

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from gasboard import *
import model as m
import lowpressure as lp

PAPER_SHOTS = set()


def vacuum_bag(x,y,scale,folded,reveal):
    """Overlapped fabric and pleats behind a transparent storage bag."""
    local(x,y,scale)
    h=179 if folded else 64
    y0=-h
    ellipse(4,16,273,29,'000d17',a=.42)
    outline=[(-278,5),(-257,-14),(-259,-39),(-205,-h*.81),(-146,-h),
             (98,-h-7),(136,-h+6),(232,-h*.5),(243,-41),(281,4),(260,18),(-241,18)]
    if folded:
        for j in range(3):
            yy=-53*j-48
            box(-198+19*j,yy,403-38*j,56,grad(-200,yy,-164,yy+52,'7baeb9','5986a0','254b69'),25)
            for k in range(6):
                X=-173+59*k+14*j
                line(X,yy+2,X-15,yy+51,'244c61',3,.8)
        path([(-149,-127),(-142,-139),(-75,-155),(99,-155),(144,-129)],gold,5,reveal)
    else:
        box(-196,-49,392,51,grad(-202,-49,-202,2,'7596ae','284664'),24)
    poly(outline,'74dfde',0,.16)
    poly([*outline,outline[0]],'bff6ef',3.5)
    for j in range(7):
        xx=-178+62*j
        path([(xx-17,-h*.76),(xx,-h*.5),(xx-19,-24),(xx+9,7)],ice,2.7,.31)
    line(-232,9,254,9,mint,5)
    box(-203,5,53,16,'d4f3ed',4)
    line(-241,-17,-196,-h*.68,ice,4,.6)
    for j in range(2):
        ellipse(95,y0+4-10*j,32,11,'658996' if j==0 else ice)
    ellipse(95,y0-7,22,8,'1e475e')
    g.c.restore()

def bags(n):
    for j in range(2):
        x=413+j*758
        show=n==2 or (n==23)
        vacuum_bag(x,543,1.09,j,cue(3) if n==2 else float(n==23))
        Y=544-(179 if j else 64)*1.09
        path([(x+104,Y-5),(x+104,Y-43),(x+56,Y-77),(x+50,279)],gray,13)
        gauge(x-10,277,116,60,0,100,ticks=5,hidden=not show,integer=True)
        tag(x-244,251,'绝压',mint,147,z=41)
        if show:
            tag(x-270,325,'60 kPa',ice,225,z=45)
        if j and n==2:
            tag(x+217,241,'衣服的褶',gold,242,cue(3),41)
            if cue(3)>.05:arr(x+209,291,x+155,388,gold,4)
    if n==1:
        tag(804,655,'左边扁，右边鼓，哪边压强更低？',gold,1414,z=52)
        tag(804,729,'要找零压时的数，非得抽光吗？',ice,1336,cue(-2),43)
    elif n==2:
        tag(800,656,'形状不同　·　绝对压强相同',gold,1337,z=51)
        tag(800,728,'两只表都是假设读数',gray,1312,cue(2),39)
    else:
        tag(801,674,'不用抽光　·　量正压，推到零',gold,1421,cue(2),54)


def sign():
    if cue(4)<.1:
        for j,name in enumerate(('绝压　·　从真空算起','表压　·　从外界气压算起')):
            x=157+518*j
            y=351+230*j
            q=(mint,gold)[j]
            tag(x+294,y-101,name,q,645,z=47)
            for i in range(0,5-2*j):
                xx=x+259*i
                line(xx,y,xx,y-29,q,5)
                tag(xx,y+53,str(i*50),ice,148,z=42)
            line(x,y,1193,y,gray,3)
        dash(675,332,675,598,blue,4)
        tag(1384,420,'kPa',ice,225,z=48)
        if cue(3)>.05:dot(157,351,24,mint,6,cue(2))
        return
    box(862,172,629,493,'f4ebd7',9)
    tag(1186,269,'§1.2',navy,501,z=53)
    tag(1186,349,'摩尔气体常数',navy,570,z=48)
    tag(1186,434,'第 23 页',navy,489,z=42)
    for i,w in enumerate((481,504,395,242)):line(927,499+33*i,927+w,499+33*i,'b2ac9b',6)
    line(232,573,767,573,ice,4)
    line(232,573,232,194,ice,4)
    tag(205,623,'0',ice,157,z=42)
    tag(503,661,'绝对压强',ice,399,z=41)
    for j in range(2):point(459+j*216,351+73*j,mint,13)
    line(459,351,675,424,mint,5)
    u=cue(-2,1.31)
    if u>.01:dash(459,351,459-227*u,351-77*u,gold,4)
    tag(151,268,'？',gold,133,cue(-1),64)
    tag(766,731,'找左端的高度　·　零压截距',gold,1321,cue(-1),45)


def family():
    # The two axes have the same numerical scales and meet the same low-pressure limit.
    tag(800,156,'范德华低压一阶近似　·　y = pVₘ / T　·　J/(mol·K)',ice,1440,z=42)
    for j in (0,1):
        x=197+733*j
        tag(x+222,234,('同为 CO₂，温度不同','同为 300 K，气体不同')[j],mint,673,z=41)
        graphxy=graph(x,542,498,252,[(x,x) for x in (0,250,500)],
                      [(y,f'{y:.2f}') for y in (8.15,8.25,8.35)],'','',0,500,8.12,8.38,fs=30)
        dash(*graphxy(0,m.R),*graphxy(500,m.R),gray,3)
        start=cue(2+j*2,1.4,.65)
        recover=cue(-6,3.3,.55)
        for i,q in enumerate((gold,blue,mint)):
            key=('CO₂','N₂','H₂')[i] if j else 'CO₂'
            t=300 if j else lp.TEMPERATURES[i]
            label=key if j else str(t)+' K'
            def val(p):return lp.low(key,t,p)
            curve(graphxy,val,0,500,q,4,.27+.71*start)
            tag(x+39+i*188,634,label,q,183,z=37)
            if start>.02:
                p=500*(1-recover)
                point(*graphxy(p,val(p)),q,8)
        if recover>.98:point(*graphxy(0,m.R),gold,12,True)
        tag(x+382,575,'p / kPa',ice,151,z=32)
    tag(800,722,'共同截距　R ≈ 8.314 J/(mol·K)',gold,1457,cue(-2,.34,.4),49)


def back():
    if cue(4)<.16:
        bags(23)
        return
    xy=graph(198,588,594,338,[(p,p) for p in (0,20,40,80)],
             [(y,f'{y:.2f}') for y in (8.2,8.3,8.35)],'','',0,86,8.18,8.36,fs=35)
    tag(418,166,'y  /  J·mol⁻¹·K⁻¹',ice,625,z=42)
    tag(461,698,'绝对压强　/　kPa',ice,674,z=39)
    for p,v in m.POINTS:point(*xy(p,m.y(p,v)),mint,11)
    for j,q in enumerate((blue,gold)):
        pair=m.POINTS[j+1]
        h=m.intercept(m.POINTS[0],pair)
        line(*xy(20,8.31),*xy(pair[0],m.y(*pair)),q,4)
        if cue(-3)>.01:dash(*xy(20,8.31),*xy(0,h),q,4,cue(-3))
        if cue(-3)>.9:point(*xy(0,h),q,11,True)
    tag(1192,221,'只量正压　·　向左外推',mint,704,z=41)
    tag(1192,357,'两点估计　8.320',blue,660,cue(-3),48)
    tag(1192,461,'换点估计　8.347',gold,654,cue(-2),48)
    tag(1192,630,'常数　R ≈ 8.314',ice,689,cue(-1),46)


def chamber(n):
    q,b,o,d=colors()
    f=.41 if n==4 else (.41+.49*during(1,2) if n==5 else mix(.90,1,during()))
    piston(209,613,271,353,f,22,bath=True,temp='300 K')
    line(480,555,668,555,g.sub,16)
    line(480,555,668,555,navy,8)
    if n==4:
        box(584,537,54,35,g.sub,6)
        line(611,513,611,539,g.sub,8)
        local(611,510)
        g.c.rotate(1.57*cue(2,1))
        line(-39,0,39,0,gold,12)
        g.c.restore()
        tag(696,436,'封住这份气',b,321,cue(2))
    else:
        line(668,554,668,461,g.sub,15)
        gauge(668,375,121,m.N*m.R*m.T/f,0,100,ticks=5)
        tag(1190,657,'理想气体示意　·　300 K',mint,689,z=40)
        tag(663,693,f'{f:.3f} L',gold,366,z=41)
        tag(676,628,'绝压 / kPa',b,321)
        if n==6:
            for j in range(3):
                arr(270+j*73,213,270+j*73,167,o,4)
    side(('关上阀门','拉开活塞','理想气体')[n-4],1 if n==4 else 2,-1)

def rectangles(n):
    a,b,o,_=colors()
    if n==7:
        for j,q in enumerate((b,o)):
            x=228+637*j
            f=1+cue(4,1.42)*j
            w,h=246*f,247/f
            box(x,526-h,w,h,q,6,a=.19)
            box(x,526-h,w,h,q,6,4)
            tag(x+w/2,568,'2V' if j and f>1.9 else 'V',q)
            tag(x-58,526-h/2,'p/2' if j and f>1.9 else 'p',q)
            tag(x+w/2,526-h/2,'pV',q,z=47)
            line(x,526,x+510,526,g.sub,3)
            line(x,526,x,218,g.sub,3)
        number(800,343,'=',size=63,appear=cue(5))
        foot(4,5)
    else:
        tag(467,166,'每格 0.0100 mol',mint,639,z=44)
        for i in range(10):
            for j in range(10):
                x,y=229+j*42,215+i*42
                h=1 if (i==0 and j==0) else .14+.86*cue(2+i//5,.94)
                if h>0:
                    box(x,y,36,36,o if not (i or j) else b,6,a=h*(1 if not (i or j) else .59))
        tag(432,688,'100 份 × 0.0100 mol = 1 mol',b,675,cue(3))
        side('保持压强和温度相同',2,-1)

def axes(n):
    a,b,o,d=colors()
    xy=graph(196,610,601,355,[(0,'0')],[(m.R,'R')] if n!=9 else [],
             '绝对压强 p', 'pVₘ / T' if n!=9 else 'y',0,90,8.115,8.505)
    if n==9:
        tag(354,178,'每次都算同一个量',ice,556,z=42)
        for j,s in enumerate(('p × Vₘ','T','')):
            z=cue(1+j)
            tag(454,372+85*j if j<2 else 535,s,[b,a,o][j],394,z,48)
        line(344,412,562,412,b,3,cue(2))
        if cue(3)>.1:arr(334,477,227,345,o,4)
    else:
        line(*xy(0,m.R),*xy(90*cue(1,1.29),m.R),o,3.5)
        for j,q in enumerate((a,b,d)):
            u=during(1 if n==22 else 3,-1)
            fn=[lambda p:m.R+.00171*p,lambda p:m.R-.0008*p-.000012*p*p,
                lambda p:m.R+.00049*p+.000006*p*p][j]
            x1=84*(1-u) if n==22 else 0
            x2=84 if n==22 else 84*u
            curve(xy,fn,x1,x2,q,4)
            point(*xy(x1 if n==22 else x2,fn(x1 if n==22 else x2)),q,8)
        point(*xy(0,m.R),o,10,True)
        tag(488,706,'多种气体　·　示意',g.sub,562)
    side({9:'同一份气，每次都算',10:'理想线和实际曲线',22:'从不同方向靠近'}[n],2,-1)

def work(n):
    a,b,o,d=colors()
    if n==11:
        tag(425,228,'教学数据　·　保留四位小数',a,713,z=31)
        for j,values in enumerate((('p / kPa','V / L','y'),('20','1.2465','？'))):
            for i,word in enumerate(values):
                tag([202,445,695][i],363+j*121,word,g.sub if not j else [a,b,o][i],196,
                    1 if j==0 else cue(2 if not i else 3),35 if not j else 45)
        line(107,419,804,419,g.sub,2)
        line(107,543,804,543,g.sub,2)
        side('第一笔读数',3,-1,extra='n = 0.0100 mol　·　T = 300 K')
        return
    estimate(n)


def estimate(n):
    a,b,o,d=colors()
    wide=16<=n<=20
    xmax,ymin,ymax=(87,8.18,8.37) if wide else (50,8.285,8.335)
    xs=[0,20,40,60,80] if wide else [0,20,40]
    ys=[8.20,8.25,8.30,8.35] if wide else [8.29,8.30,8.31,8.32]
    xy=graph(217,584,625,352,[(x,x) for x in xs],[(y,f'{y:.2f}') for y in ys],
             '','',0,xmax,ymin,ymax,fs=34)
    tag(471,168,'y  /  J·mol⁻¹·K⁻¹',ice,734,z=43)
    tag(527,705,'绝对压强　/　kPa',ice,639,z=42)
    A,B,C=m.POINTS
    def pt(pair):return pair[0],m.y(*pair)
    def extend(pair,q,t=1,grow=1,width=5,alpha=1,ring=True):
        h=m.intercept(A,pair)
        if grow>.01:line(*xy(*pt(A)),*xy(mix(20,pair[0],grow),mix(8.31,m.y(*pair),grow)),q,width,alpha)
        if t>.01:dash(*xy(*pt(A)),*xy(20-20*t,mix(8.31,h,t)),q,width,alpha)
        if t>.99 and ring:point(*xy(0,h),q,11,True)
    if n==14:
        extend(B,b,0,cue(1,1.63))
        X,Y=xy(20,8.31)
        U,V=xy(40,8.30)
        f=cue(2,1.07)
        if f>.03:
            dash(X,Y,mix(X,U,f),Y,ice,3)
            dash(U,Y,U,mix(Y,V,f),ice,3)
        if cue(3)>.01:
            bracket(mix(X-5,217,cue(3,1.77)),523,X,523,gold,4)
    elif n==15:
        extend(B,b,cue(1,2.08))
    elif n in (16,17,18,19):
        extend(B,b,width=4,alpha=.94-.57*cue(1,1.2) if n==16 else .75)
        if n>=17:
            extend(C,o,cue(3,2.25) if n==17 else 1,ring=n!=17)
            if n==17:
                for k in range(4):
                    X,Y=xy(k*20,8.193)
                    if k==0 and cue(3)<.1:continue
                    bracket(X+6,Y,X+136,Y,o if k==0 else b,3,7)
    if n==19:
        u=cue(1,2.2)
        if u>.01:curve(xy,m.demo,0,80*u,mint,4.6)
        if cue(-1)>.05:
            x=20*(1-cue(-1,2.03))
            point(*xy(x,m.demo(x)),mint,11)
    if n==20:
        readings=[(p,m.demo(p)) for p in (8,13,20,27,35,40,52,65,74,80)]
        f=cue(3,1.28)
        for x,y in readings:
            X,Y=xy(x,y)
            alpha=1 if x!=80 else 1-.86*f
            dot(X,Y,7,mint,a=alpha)
            line(X,Y-14,X,Y+14,mint,2.8,alpha)
            for z in (-14,14):line(X-7,Y+z,X+7,Y+z,mint,2.8,alpha)
        for j,q in enumerate((blue,gold)):
            h,s=lp.fit(readings[:-1] if j else readings)
            if cue(2+j)>.01:
                curve(xy,lambda p:h+s*p,0,(74 if j else 80)*cue(2+j,1),q,4)
                point(*xy(0,h),q,9,True)
            tag(1191,369+117*j,['十点','九点'][j]+f'　{h:.3f}',q,614,cue(2+j),54)
        tag(1191,194,'模拟数据　·　等权直线拟合',mint,701,z=41)
        tag(1191,267,'只拿掉 80 kPa',ice,633,cue(3),41)
        tag(1191,632,'误差棒为示意',gray,644,1,41)
        return
    for j,pair in enumerate(m.POINTS):
        if j==0 and n==12 and cue(3,.25,.25)<.1:continue
        if j==1 and (n==12 or (n==13 and cue(3,.3,.32)<.1)):continue
        if j==2 and (not wide or (n==16 and cue(3,.3,.32)<.1)):continue
        if j==1 and n==16 and cue(1)>.2:
            dot(*xy(*pt(pair)),8,gray,3,.65)
        else:
            point(*xy(*pt(pair)),[mint,b,o][j],11)
    if n in (13,16):
        target=B if n==13 else C
        X,Y=xy(*pt(target))
        f=cue(2,1.5)
        if f>.01:dash(X,584,X,mix(584,Y,f),o if n==16 else b,3)
        if cue(3,.3,.32)>.1:
            dot(X,Y,13+18*during(3,-1),o if n==16 else b,3,.82)
            dash(X,Y,mix(X,217,cue(3,1.4)),Y,ice,3)
        if n==16:tag(1189,661,'灰圈　·　换掉的旧点',gray,670,cue(1),36)
    if n==17:
        X,Y=xy(*pt(C))
        U,V=xy(*pt(A))
        dash(U,V,mix(U,X,cue(1,1.51)),V,ice,3)
        if cue(2)>.01:dash(X,V,X,mix(V,Y,cue(2,1.34)),gold,4)
        tag(1207,198,'横向　80 − 20 = 60',ice,663,cue(1),43)
        tag(1207,327,'落差　8.31 − 8.20 = 0.11',gold,665,cue(2),44)
        tag(1207,459,'60 ÷ 20 = 3',mint,664,cue(3),52)
        tag(1207,594,'补回落差的三分之一',gold,666,cue(4),43)
        return
    if n==12:
        tag(1181,194,'给定 20 kPa　1.2465 L',mint,694,z=41)
        tag(1181,317,'20 × 1.2465' if cue(1,.25,-1.29)<.1 else '20 × 1.2465 = 24.93 J',ice,686,z=47)
        tag(1181,436,'0.0100 × 300' if cue(2,.3,-2.9)<.1 else '0.0100 × 300 = 3 mol·K',blue,668,cue(2,.4,.03),46)
        tag(1181,557,'24.93 ÷ 3 = 8.31',gold,690,cue(3,.4,.4),54)
        if cue(3,.3,.32)>.05:guides(xy,20,8.31,mint,0,ymin)
        return
    if n in (14,15):
        u=0 if n==14 else cue(1,1.16)
        if u<.99:
            x=61-252*u
            box(x,204,217,297,'f6ecd5',7)
            tag(x+109,345,'？',navy,203,z=61)
        tag(1199,212,'两点外推　·　练习',mint,633,z=42)
        if n==14:
            tag(1199,342,'向右 20 kPa',ice,613,cue(2),47)
            tag(1199,434,'高度减 0.01',blue,623,cue(2,.51,-1.13),47)
            tag(1199,591,'向左 20 呢？',gold,608,cue(3),56)
            tag(1199,695,'上升　还是　下降？',ice,641,cue(-1),43)
        else:
            tag(1199,334,'向左　补 0.01',blue,673,z=47)
            tag(1199,467,'估计　8.320',gold,661,cue(2,.29,.32),58)
            tag(1199,588,'空圈　零压截距',ice,655,cue(3),43)
            if cue(4)>.02:
                x=20*(1-cue(4,1.84))
                dot(*xy(x,8.32-.0005*x),17,gold,4)
            tag(1199,690,'外推',mint,607,cue(-1),47)
        return
    if n==18:
        tag(1190,201,'换点之后的截距',mint,631,z=44)
        tag(1190,344,'8.310 + 0.110 ÷ 3',ice,662,z=49)
        tag(1190,477,'约 8.347',gold,675,cue(2,.28,.28),58)
        tag(1190,628,'原来估计 8.320',blue,648,cue(3),46)
        return
    if n==13:
        tag(1189,245,'再算一回',mint,620,z=39)
        tag(1189,376,'40 kPa　0.6225 L',gold,678,cue(2,.33,.43),53)
        tag(1189,534,'y = 8.30',ice,632,cue(3,.48,.12),46)
        return
    side({16:'把 40 换成 80',19:'夸大弯曲　·　示意'}[n],
         1 if n==19 else 2,3 if n==16 else -1)


def scene(n):
    a,b,o,d=colors()
    if n<=2:bags(n)
    elif n==3:sign()
    elif n<=5:chamber(n)
    elif n==6:
        xy=graph(202,601,624,377,[(x,x) for x in (0,1,2,3,4,5,6)],
                 [(y,y) for y in (0,20,40,60,80)],'体积 V / L','绝对压强 p / kPa',0,6,0,85)
        v=.9+5.05*during(1,-1)
        K=m.N*m.R*m.T
        curve(xy,lambda x:K/x,.31,v,b,5)
        guides(xy,v,K/v,o)
        tag(611,264,'pV ≈ 24.94 J',o,397,1,33)
        tag(611,336,f'{v:.2f} L　·　{K/v:.2f} kPa',b,407)
        side('如果始终理想',2,-1)
    elif n in (7,8):rectangles(n)
    elif n in (9,10):axes(n)
    elif n==22:family()
    elif n==23:back()
    elif n==21:
        for j,p in enumerate((100,20)):
            q=[a,o][j];w=1010*p/100
            y=292+j*181
            tag(212,y,str(p)+' kPa',q,212,z=35)
            bar(372,y-25,1010,50,p*.01,q)
            box(372+w-10.1,y-26,10.1,52,BRASS)
            bracket(372+w-10.1,y-38,372+w,y-38,BRASS)
            tag(372+w-38,y-78,'1 kPa',BRASS,195,cue(2))
            tag(372+w+66,y,'1%' if not j else '5%',q,111,cue(j+3),32)
        foot(2,-1)
    else:work(n)

def closing():
    # Two barrels end at the same volume. Their starting volumes and amount of gas differ.
    for j,q in enumerate((mint,gold)):
        y=290+215*j
        v=mix(20-5*j,10,cue(3,.91,.95))
        tag(1206,y-99,'先装 20 mL' if not j else '先装 15 mL',q,420,1,29)
        metal=grad(0,y-60,0,y+60,'8dbace','f5faf2','7297a4')
        box(964,y-12,57,24,metal,5)
        box(952,y-22,24,44,q,5)
        box(1002,y-56,353,112,metal,9)
        box(1008,y-50,339,100,navy,6)
        for k in range(21):
            x=1010+16*k
            line(x,y-49,x,y-(30 if k%5==0 else 41),gray,2)
        x=1010+16*v
        gas(1015,y-27,x-1022,66,20-5*j,r=4.5)
        box(x,y-10,208,20,metal,4)
        box(x+196,y-40,17,80,metal,6)
        box(x,y-47,21,94,q,6)
        if j:tag(1170,y+96,'10 mL',q,218,cue(3,.3,.35),38)
        line(1170,y-65,1170,y-29,q,4)
    dash(1170,349,1170,383,gray,2)

def poster():
    vacuum_bag(1179,777,1.04,1,1)
    xy=graph(944,462,478,195,[(0,'0'),(20,'20'),(40,'40')],[], 'p', 'pVₘ / T',0,47,8.285,8.337)
    for t in (20,40):point(*xy(t,8.32-.0005*t),mint,10)
    curve(xy,lambda p:8.32-.0005*p,20,40,mint,6)
    curve(xy,lambda p:8.32-.0005*p,0,20,gold,5,steps=10,dotted=True)
    point(*xy(0,8.32),gold,13,True)
    tag(1177,252,'R ≈ ?',gold,194,z=38)


def frame(row,t,burn=True):
    return compose(row,t,scene,PAPER_SHOTS,closing,burn)

if __name__=='__main__':
    g.main(TITLES,frame)
