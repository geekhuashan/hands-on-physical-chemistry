"""Two equilibrium gauges, one quantity of nitrogen. Plate coordinates are 1600 × 900."""
from functools import lru_cache
from pathlib import Path
import sys
from math import cos, sin, pi

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from gasboard import *
import model as m

PAPER_SHOTS = set()
p1,p2=m.pressure(1),m.pressure(.5)


def dial(x,y,r,pressure=None,goal=False):
    """The hollow marker shows a proposed target. No fake live readout below it."""
    local(x,y,r/150)
    dot(0,6,157,'031926',a=.65)
    dot(0,0,153,grad(-108,-157,100,148,'cef2f3','4c7283','bbdadd'))
    dot(0,0,143,'0e263a')
    dot(0,0,132,'81aeba',1.8,.66)
    def angle(v):return pi*(.78+.24*v)
    for j in range(25):
        c=cos(angle(j/4));s=sin(angle(j/4));major=j%4==0
        u=104 if major else 116
        line(u*c,u*s,126*c,126*s,ice if major else gray,4 if major else 2)
        if major:txt(83*c,83*s,str(j//4),22,ice,b=1)
    if goal:
        a=angle(2*p1)
        dot(132*cos(a),132*sin(a),10,gold,4)
    if pressure is None:
        txt(0,3,'?',70,gold,b=1)
    else:
        c=cos(angle(pressure));s=sin(angle(pressure))
        poly([(116*c,116*s),(-14*c-7*s,-14*s+7*c),(-14*c+7*s,-14*s-7*c)],mint)
        dot(0,0,12,ice);dot(0,0,6,mint)
    txt(0,76,'MPa',25,gray,b=1)
    g.c.restore()


def pair(n):
    tag(800,177,'范德华模型　·　纯氮　300 K　·　气体量相同',mint,1300,z=47)
    for j,v in enumerate((1,.5)):
        x=438+724*j
        p=p1 if not j else p2 if n==21 else None
        piston(x-277,531,162,231,.94*v,21)
        line(x-112,492,x+9,492,gray,6)
        dial(x+90,400,164,p,j and (n==21 or n==2 and cue(2)>.2))
        tag(x-189,603,f'{v:.2f} L/mol',ice,290,z=42)
        tag(x+100,603,'? MPa' if p is None else f'{p:.3f} MPa',gold if j else mint,323,z=46)
    if n==1:tag(800,700,'体积减半，压强会翻倍吗？',gold,1250,1,58)
    if n==2:tag(800,700,'空心圈　初压 × 2 ≈ 4.92 MPa',gold,1300,cue(2,.38),50)
    if n==21:
        if cue(-3)<.01:
            tag(800,704,'4.859 ÷ 2.458 ≈ 1.98　　没到两倍',gold,1370,1,52)
        else:
            tag(800,702,'比初态的两倍多加 0.218，多扣 0.274 MPa',gold,1430,1,44)


def controls(n):
    if n==3:
        for j in range(2):
            dial(277+366*j,401,157,p1 if j==0 else None)
            tag(277+366*j,621,['1.00','0.50'][j]+' L/mol',ice,330,z=46)
        box(857,161,648,494,PAPER,17)
        tag(1180,257,'§ 1.8　实际气体',TEAL,593,z=62)
        tag(1180,366,'第 44–51 页',navy,602,z=47)
        for j,w in enumerate((511,468,506,355)):
            line(918,469+36*j,918+w,469+36*j,'a8a59b',7,.69)
        tag(1180,712,'范德华方程',gold,646,cue(3),49)
    else:
        for j in range(2):
            x=422+756*j
            piston(x-154,584,308,300,.92/(1+j),30,bath=True)
            tag(x,172,'300 K　纯氮',mint,502,z=47)
            tag(x,692,['1.00','0.50'][j]+' L/mol',ice,402,z=55)
        tag(801,405,'等温',gold,217,cue(2),41)
        if cue(3)>.05:arr(714,463,890,463,gold,6)


def label(top,mid,low,when=1,last=-1):
    tag(1217,266,top,mint,621,z=43)
    tag(1217,401,mid,gold,643,cue(when),51)
    line(960,481,1480,481,gray,2,.52)
    tag(1217,565,low,ice,648,cue(last),41)


def exclusion(n):
    if n==6:
        t=cue(2,2.35)
        r=24+87*t
        for j,q in enumerate((blue,mint)):
            x=449+(2*j-1)*(r+112*(1-t))
            dot(x,415,r,q,a=.22)
            dot(x,415,r,q,5)
            point(x,415,q,8)
        if t>.96:
            bracket(338,586,560,586,gold)
            tag(449,655,'最小距离　d',gold,548,z=43)
        label('先看大小','两颗硬球','球心至少相隔一个直径',2,3)
        if t<.93:tag(448,214,'放大两颗分子',ice,620,z=44)
    elif n==9:
        for j,v in enumerate((1,.5)):
            y=286+j*193
            w=870*v
            tag(198,y,f'{v:.2f} L/mol',ice,273,z=41)
            box(367,y-39,w,78,blue,5,a=.61)
            box(367+w-870*m.B,y-39,870*m.B,78,gold,2)
            tag(367+w+132,y,f'{100*m.B/v:.2f}%',gold,221,cue(1+j),43)
            if j and cue(3)>.02:
                bracket(367+w-870*m.B,401,367+w,401,gold,3,10)
        tag(800,164,'每摩尔扣去同一段　b = 0.0387 L/mol',mint,1294,z=44)
        tag(800,674,'总长减半，金色所占比例加倍',gold,1298,cue(3),54)
    else:
        piston(173,626,374,356,.96,29)
        height=350*.96
        box(636,620-height,52,height,blue,4,a=.52)
        box(636,620-height*m.B,52,height*m.B,gold,2)
        arr(807,613,699,613,gold,4)
        tag(847,607,'b',gold,68,z=48)
        tag(437,706,'同一摩尔　1.00 L/mol',g.sub,770,z=42)
        if n==8:label('氮气练习参数','Vₘ − b','b = 0.0387 L/mol',2,3)
        else:label('金色带子只作标记','体积修正参数 b','气体仍能到达筒底',1,2)


def pull(n):
    if n==14:
        for j,f in enumerate((1,2)):
            x=404+768*j
            q=[blue,mint][j]
            tag(x,178,['原密度','两倍密度'][j],q,426,z=48)
            for i in range(f):
                for k in range(f):
                    X=x+(i-.5*j)*143;Y=387+(k-.5*j)*143
                    t=1 if not j or not (i+k) else cue(2+k,.48,.33)
                    box(X-68,Y-68,136,136,q,6,a=.19+.68*t)
                    tag(X,Y,'1 份',navy,127,t,38)
            tag(x,585,['扣 0.137 MPa','扣 0.548 MPa'][j],q,615,cue(1+4*j,.25,.26),43)
        tag(800,183,'范德华模型',ice,365,z=42)
        tag(800,242,'纯氮　300 K',gray,385,z=38)
        tag(798,389,'× 4',gold,192,cue(4),70)
        tag(420,698,'同一薄层的分子数 × 2',ice,717,cue(2,.4,.29),43)
        tag(1177,698,'每颗的平均回拉 × 2',ice,726,cue(3,.4,.29),43)
        return
    t=cue(4,1.39) if n==12 else 1
    x=435+263*t
    box(94,225,692,385,g.sub,6,3)
    line(786,222,786,614,gold,9)
    tag(731,176,'右壁',gold,191,z=43)
    for j in range(14):
        phi=j*2*pi/14+.048*sin(g.T*2.3+j)
        X=x+236*cos(phi);Y=418+161*sin(phi)
        if X<761:
            g.ball(X,Y,18,GLASS)
            if cue(2)>.1 and j%2==0:arr(x,418,mix(x,X,.5),mix(418,Y,.5),blue,4)
    if t>.95 and cue(2)>.1:arr(x-20,418,x-198,418,gold,8)
    g.ball(x,418,22,gold)
    tag(435,686,'邻居的吸引　·　示意',g.sub,750,z=42)
    if n==7:label('再看吸引','邻居往回拉','两种修正的方向相反',3,-2)
    if n==12:label('平均来看','中间左右对称','靠墙时，内侧邻居更多',2,4)
    if n==13:
        if cue(4)<.01:
            label('靠墙的分子','平均作用向内','墙收到的推力变小',2,3)
        else:
            tag(1196,176,'范德华模型　·　300 K',mint,645,z=44)
            tag(1196,278,'只改体积的压强',blue,625,z=42)
            line(913,345,1479,345,blue,7)
            if cue(5,.23,.26)>.01:
                arr(1007,369,1007,527,gold,6)
                tag(1260,447,'减去 a / Vₘ²',gold,437,z=46)
                line(913,551,1479,551,mint,7)
                tag(1196,627,'两项都算后的压强',mint,645,z=43)

def plot(n):
    before=n!=19
    if before:
        lo,hi,height=.4,1.1,7
        xs=[.5,.75,1];ys=[0,2,4,6]
    else:
        lo,hi,height=.091,.29,34
        xs=[.1,.15,.2,.25];ys=[0,10,20,30]
    xy=graph(164,606,688,380,[(x,f'{x:.2f}') for x in xs],[(x,x)for x in ys],
             '','',lo,hi,0,height,fs=32)
    tag(273,170,'压强 / MPa',ice,500,z=40)
    tag(560,708,'Vₘ / (L/mol)',ice,545,z=41)
    curve(xy,m.ideal,lo,hi,gray,4,.96,140,True)
    if before:
        v=mix(1,.5,cue(2,1.9))
        if n==5:
            f=m.ideal
            label('理想气体　300 K','p = RT / Vₘ','2.494 → 4.988 MPa',1,3)
            point(*xy(1,f(1)),ice,8)
            tag(1192,693,'虚线　理想等温线',gray,604,cue(-2),40)
            if cue(-2)>.03:curve(xy,m.ideal,.5,1,ice,5,cue(-2),140,True)
        else:
            def f(v):return m.terms(v)[0]
            curve(xy,f,lo,hi,blue,5)
            label('只改体积　300 K','RT / (Vₘ − b)','蓝线在理想虚线上方',1,2)
            tag(1192,693,'半升　5.407 MPa',blue,620,cue(3),42)
            if cue(4)>.02:curve(xy,f,.5,1,blue,8,cue(4))
        guides(xy,v,f(v),mint,lo)
    else:
        v=mix(.27,.1,cue(2,2.6))
        curve(xy,m.pressure,lo,hi,mint,5)
        dash(*xy(v,0),*xy(v,max(m.ideal(v),m.pressure(v))),gray)
        for f,q in [(m.ideal,gold),(m.pressure,mint)]:
            point(*xy(v,f(v)),q,8)
        tag(1205,207,'纯氮　300 K',ice,611,z=47)
        tag(1205,315,'改到 0.10 L/mol',gold,630,cue(2),50)
        tag(1205,450,'范德华　26.99 MPa',mint,630,cue(3,.2),48)
        tag(1205,552,'理想　　24.94 MPa',gold,630,cue(4,.2),48)
        tag(1205,685,'体积修正压过吸引' if cue(4,1.0)>.97 else '虚线为理想气体',gray,634,z=41)


@lru_cache(maxsize=320)
def at_273(p,a,b):
    """Two gases at 273 K, table 1.3. Both curves are calculated."""
    lo,hi=0.,1/b
    if not p:return 1.
    for _ in range(50):
        density=.5*(lo+hi)
        if m.pressure(1/density,273,a,b)<p:lo=density
        else:hi=density
    return p/(density*m.R*.273)


def compare_gases():
    xy=graph(180,632,748,397,[(x,x)for x in (0,5,10,15,20)],
             [(z,f'{z:.2f}') for z in (.95,1.,1.10,1.20)],'','',0,20,.92,1.22,fs=34)
    tag(266,166,'压缩因子 Z',ice,479,z=44)
    tag(642,716,'压强 / MPa',ice,452,z=41)
    dash(*xy(0,1),*xy(20,1),ice,3)
    for j,(a,b,q) in enumerate(((.02420,.0265,mint),(.1352,.0387,gold))):
        curve(xy,lambda x:at_273(x,a,b),0,20,q,5)
        p=.15+19.5*during(1,2)
        point(*xy(p,at_273(p,a,b)),q,7)
        tag(1150+218*j,501,['氢气','氮气'][j],q,190,z=47)
    tag(1253,217,'同温　273 K',ice,527,z=47)
    tag(1253,350,'Z = p / p理想',ice,553,z=53)
    tag(1247,641,'范德华模型　·　表 1.3',gray,599,z=39)


def zplot():
    if g.T<g.playing[2][0]:
        compare_gases()
        return
    xy=graph(186,650,784,414,[(x,x) for x in (0,10,20,30)],
             [(z,f'{z:.1f}') for z in (.9,1,1.1)],'','',0,30,.84,1.165,fs=34)
    tag(251,176,'压缩因子 Z',ice,403,z=46)
    tag(729,727,'压强 / MPa',ice,479,z=41)
    dash(*xy(0,1),*xy(30,1),ice,4,1)
    for j,(T,q) in enumerate(((300,gold),(235,blue),(500,mint))):
        pts=[xy(p,m.z_factor(p,T)) for p in (i*.25 for i in range(121))]
        if not j:
            path(pts,q,5)
            # dZ/d(1/Vm) = b/(1−b/Vm)² − a/(RT). Use the turning point, then the crossing.
            rt=.001*m.R*m.T
            valley=m.pressure(m.B/(1-(m.B*rt/m.A)**.5))
            crossing=m.pressure(m.B/(1-m.B*rt/m.A))
            p=.35+(valley-.35)*during(5,6)+(crossing-valley)*cue(7,1.12)+(m.pressure(.1)-crossing)*cue(7,1.05,-1.09)
            point(*xy(p,m.z_factor(p,T)),q,9)
        elif cue(7,1.3,-.76)>.01:
            path(pts,q,4,cue(7,1.3,-.76))
        tag(1110+182*j,617,f'{T} K',q,177,1 if not j else cue(7,1.3,-.76),39)
    tag(1275,194,'换回练习　·　范德华模型',mint,613,z=38)
    tag(1275,318,'Z = p / p理想',ice,541,z=54)
    tag(1275,432,'虚线　Z = 1',gray,518,cue(2),43)
    tag(1275,715,'纯氮　·　改变温度',ice,569,z=38)


def evaluate(n):
    if n==15:
        tag(800,188,'纯气体　·　每摩尔形式',mint,1074,z=46)
        tag(212,383,'p  =',ice,181,z=77)
        tag(620,383,'RT / (Vₘ − b)',blue,622,z=81)
        tag(1176,383,'− a / Vₘ²',gold,473,z=81)
        for x,q,t in [(620,blue,'先减体积'),(1176,gold,'再扣压强')]:
            line(x-176,479,x+176,479,q,4,.2+.8*cue(2 if x==620 else 3))
            tag(x,577,t,q,552,cue(-2 if x==620 else -1),57)
        tag(800,714,'Vₘ > b　·　均匀气相的模型',gray,1233,z=42)
    elif n in (16,17):
        v=1 if n==16 else .5
        up,down=m.terms(v)
        q=cue(-3 if n==17 else -2,.26,.29)
        tag(790,170,f'范德华模型　·　纯氮 300 K　·　{v:.2f} L/mol',ice,1380,z=46)
        for j in range(7):
            x=166+j*211
            line(x,424,x,438,gray,3)
            tag(x,483,str(j),gray,147,z=35)
        line(166,424,1432,424,gray,3)
        barw=211*up
        box(166,335,barw,80,blue,4)
        if q>.03:
            for j in range(round(down/m.A)):
                box(166+barw-211*m.A*(j+1),335,211*m.A-2,80,gold,1,a=q)
        tag(166+barw*.5,269,f'{up:.3f} MPa',blue,426,z=46)
        tag(440,612,f'{up:.3f}',blue,349,z=66)
        tag(810,612,f'− {down:.3f}',gold,350,q,66)
        tag(1262,612,f'≈ {up-down:.3f} MPa',mint,528,cue(-1,.15,.28),57)
        tag(800,727,'从蓝条中减去金色部分　·　每个金色格 0.137 MPa',g.sub,1370,q,39)
    else:
        tag(800,169,'纯氮 300 K　·　三条压强标记',ice,1230,z=49)
        line(701,242,701,697,gray,5)
        for j in range(10):
            y=697-j*48
            tag(563,y,f'{4.82+.02*j:.2f}',g.sub,202,z=32)
            line(684,y,717,y,g.sub,3)
        tag(299,444,'压强',ice,274,z=49)
        tag(299,514,'MPa',gray,254,z=50)
        for k,(val,label,q) in enumerate(((p2,'范德华　4.859',mint),(2*p1,'初压 × 2　约 4.92',gold),(m.ideal(.5),'理想　4.988',blue))):
            alpha=[1,cue(3,.34),cue(-3,.18,.25)][k]
            if alpha>.01:
                y=697-(val-4.82)*2400
                line(701,y,842,y,q,5,alpha)
                tag(1163,y,label,q,647,alpha,51)
                dot(701,y,10,q,a=alpha)


def closing():
    for j in range(2):
        x=963+322*j
        u=during(3,5)
        piston(x,546,165,171,.94-.48*u,17,bath=True,liquid=(.34*cue(5,1.9) if j else 0))
        # The gauges compare needle motion, without inventing a pressure scale.
        X=x+82;Y=217
        dot(X,Y,83,gray,5)
        for k in range(9):
            a=pi*(.77+.18*k)
            line(X+62*cos(a),Y+62*sin(a),X+73*cos(a),Y+73*sin(a),gray,3)
        a=pi*(.93+1.05*(.4*cue(3,2.2) if j else u))
        arr(X,Y,X+60*cos(a),Y+60*sin(a),gold,5)
        dot(X,Y,8,ice)
        tag(x+82,620,'较冷' if j else '较热',mint,263,z=39)
    tag(468,605,'纯氮　·　表针运动示意',gray,735,z=40)
    tag(468,254,'下一集　§1.9　气液相变',mint,755,z=49)
    tag(468,397,'继续压，压力表',ice,734,cue(3),62)
    tag(468,526,'却停住了？',gold,734,cue(-2),65)
    endline()


def scene(n):
    if n in (1,2,21):pair(n)
    elif n in (3,4):controls(n)
    elif n in (5,10,19):plot(n)
    elif n in (6,8,9,11):exclusion(n)
    elif n in (7,12,13,14):pull(n)
    elif n==20:zplot()
    elif n==22:closing()
    else:evaluate(n)


def poster():
    for j in range(2):
        x=1046+330*j
        dial(x,432,151,p1 if not j else None)
        tag(x,660,['1.00','0.50'][j]+' L/mol',mint if not j else gold,298,z=46)


def frame(row,t,burn=True):
    n=row['id']
    return g.compose(row,t,TITLES[n-1],lambda:scene(n),paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
