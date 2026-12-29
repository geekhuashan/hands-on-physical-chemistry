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

PAPER_SHOTS = {7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21}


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
    a,b,o,_=colors()
    for j in range(2):
        x=413+j*758
        show=0 if n==1 else cue(1)
        vacuum_bag(x,536,1.09,j,cue(2))
        Y=538-(179 if j else 64)*1.09
        path([(x+104,Y-5),(x+104,Y-43),(x+56,Y-77),(x+50,291)],gray,13)
        gauge(x-44,290,115,60,0,100,ticks=5,hidden=show<.32,integer=True)
        if j and n==2:
            tag(x+223,273,'衣服的褶',o,220,cue(2))
            if cue(2)>.1:arr(x+211,308,x+155,379,o,3)
    foot(1 if n==2 else 2,-1)

def zero():
    a,b,o,_=colors()
    for j,name in enumerate(('从真空起算','从外界气压起算')):
        left=139+j*326*cue(2,1.3)
        y=308+229*j
        tag(left+110,y-85,name,b if not j else o,413)
        for i in range(-10*j,11 if j else 21):
            xx=left+32.6*i
            if xx<132:continue
            line(xx,y,xx,y-(22 if i%5==0 else 11),g.sub,2.3)
            if i%5==0:tag(xx,y+39,str(i*10).replace('-','−'),g.sub,84,z=27)
        line(139,y,791,y,g.sub,3)
        point(left,y,[b,o][j],11)
    dash(465,302,465,539,o,3)
    tag(464,651,'示意刻度　/　kPa')
    if late()>.1:dot(139,308,24,b,4,late())
    side('两把尺子',4,-1)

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
        gauge(668,375,121,25/f,0,100,ticks=5)
        tag(676,628,'绝对压强',b,321)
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
        for i in range(10):
            for j in range(10):
                x,y=229+j*42,215+i*42
                h=1 if (i==0 and j==0) else cue(2+i//5,.94)
                if h>0:
                    box(x,y,36,36,o if not (i or j) else b,6,a=h*(1 if not (i or j) else .59))
        tag(432,688,'100 份 × 0.0100 mol = 1 mol',b,675,cue(3))
        side('保持压强和温度相同',2,-1)

def axes(n):
    a,b,o,d=colors()
    xy=graph(196,610,601,355,[(0,'0')],[(m.R,'R')] if n!=9 else [],
             '绝对压强 p', 'pVₘ / T' if n!=9 else 'y',0,90,8.115,8.505)
    if n==9:
        for j,s in enumerate(('p × Vₘ','T','y')):
            z=cue(1+j)
            tag(454,372+85*j if j<2 else 535,s,[b,a,o][j],394,z,48)
        line(344,412,562,412,b,3,cue(2))
        if cue(3)>.1:arr(352,518,228,355,o,4)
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
    wide=16<=n<=20
    xmax,ymin,ymax=(88,8.18,8.365) if wide else (50,8.28,8.337)
    xs=[0,20,40,60,80] if wide else [0,20,40]
    ys=[8.20,8.25,8.30,8.35] if wide else [8.29,8.30,8.31,8.32]
    xy=graph(213,603,622,372,[(x,x) for x in xs],[(y,f'{y:.2f}') for y in ys],
             'p / kPa','y　/　J·mol⁻¹·K⁻¹',0,xmax,ymin,ymax,fs=25)
    A,B,C=m.POINTS
    def pt(pair):return pair[0],m.y(*pair)
    def extend(pair,q,t,u=1,weight=4,alpha=1,show=True):
        p,y=pt(pair)
        curve(xy,lambda x:mix(8.31,y,(x-20)/(p-20)),20,mix(20,p,u),q,weight,alpha)
        top=m.intercept(A,pair)
        if t>0:
            curve(xy,lambda x:mix(top,8.31,x/20),20,20*(1-t),q,weight,alpha,11,True)
            if t>.985 and show:point(*xy(0,top),q,10,True)
    if n in (14,15,16,17,18,19,23):
        extend(B,b,during(3,-1) if n==14 else 1,cue(1,1.2) if n==14 else 1,
               3.2 if wide else 5,.75 if wide else 1,show=n!=14)
    if n in (17,18,19):
        extend(C,o,during(3,-1) if n==17 else 1,show=n!=17)
        if n==17:
            for i in (0,1,2,3):
                X,Y=xy(i*20,8.19)
                bracket(X+5,Y,X+136,Y,o if i==0 else b,3,7)
    if n in (19,20):
        curve(xy,m.demo,0,80*cue(1,1.5),d,4.8)
        for p in ([8,13,27,35,52,65,74] if n==20 else []):
            X,Y=xy(p,m.demo(p))
            alpha=1 if p<40 else 1-.84*cue(3,1.23)
            dot(X,Y,6,d,a=alpha)
            line(X,Y-13,X,Y+13,d,2.5,alpha)
            for z in (-13,13):line(X-6,Y+z,X+6,Y+z,d,2,alpha)
        if n==20:
            readings=[(p,m.demo(p)) for p in (8,13,20,27,35,40,52,65,74,80)]
            def fit(data):
                mx=sum(x for x,y in data)/len(data)
                my=sum(y for x,y in data)/len(data)
                slope=sum((x-mx)*(y-my) for x,y in data)/sum((x-mx)**2 for x,y in data)
                return lambda p:my+slope*(p-mx)
            full,part=fit(readings),fit(readings[:5])
            u=cue(3,1.23)
            if cue(2)>.1:
                f=lambda p:mix(full(p),part(p),u)
                curve(xy,f,0,mix(80,35,u)*cue(2,1),a,4)
                point(*xy(0,f(0)),a,9,True)
    if n==12 and cue(3)>.02:
        guides(xy,20,8.31,b,0,ymin)
    for j,pair in enumerate(m.POINTS):
        if j==0 and n==12 and cue(3)<.02:continue
        if j==1 and (n==12 or (n==13 and cue(2)<.1)):continue
        if j==2 and (not wide or (n==16 and cue(2)<.1)):continue
        if n!=20 or j==0:point(*xy(*pt(pair)),[a,b,o][j],10)
    if n==23:
        cover_width=166*(1-cue(2,1.45))
        if cover_width>3:
            box(111,186,cover_width,485,'f9efdd',4)
            line(111+cover_width,187,111+cover_width,670,BRASS,3)
    k={12:'20 × 1.2465 = 24.93',13:'再算一回',14:'沿直线退回去',15:'把这一步叫作外推',
       16:'把 40 换成 80',17:'原来走三步',18:'空圈升高了',19:'示意曲线　·　非实测',
       20:'误差棒为示意',23:'拿纸遮住纵轴'}
    side(k[n],1 if n in (12,15,19,23) else 2,-1,extra='nT = 0.0100 × 300 = 3' if n==12 else '')

def scene(n):
    a,b,o,d=colors()
    if n<=2:bags(n)
    elif n==3:zero()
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
    elif n in (9,10,22):axes(n)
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
        v=mix(20-5*j,10,cue(2,1.05))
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
        if j:tag(1170,y+86,'10 mL',q,198,cue(2,1.2),26)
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
