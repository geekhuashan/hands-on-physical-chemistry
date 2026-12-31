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

PAPER_SHOTS = set()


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

def rulers(n):
    # Same linear scale throughout, including the original sevenfold guess.
    vp=m.mode()
    vhe=m.mode(m.HE)
    if n==23 and cue(7)>.02:
        tag(801,165,'留下氮气　·　300 K　·　同一张快照',ice,1448,z=43)
        for j,(label,unit,stop,now,q) in enumerate((('速率','m/s',800,vp,mint),
                                                  ('平动能','zJ',10,m.K*300*1e21,gold))):
            y=303+202*j
            tag(146,y-22,label,q,214,z=46)
            tag(146,y+29,unit,ice,183,z=35)
            line(303,y,1488,y,gray,4)
            for k in range(5 if not j else 6):
                val=k*(2 if j else 200)
                x=303+1185*val/stop
                line(x,y-13,x,y+13,gray,3)
                tag(x,y+50,str(val),ice,123,z=33)
        x1=303+1185*vp/800
        x2=303+1185*m.K*300*1e21/10
        u=cue(8,1.45,.03)
        tag(x1,244,'约 422 m/s',mint,430,z=42)
        point(x1,303,mint,11)
        dash(x1,303,x2,505,gray,3,u)
        point(mix(x1,x2,u),303+202*u,gold,13)
        tag(x2-133,449,'约 4.14 zJ',gold,298,cue(8,.36,-1.15),38)
        tag(804,621,'换成动能尺　·　峰顶还是这批分子吗？',gold,1450,z=45)
        endline()
        return
    tag(801,165,'300 K　·　两种纯气体　·　麦克斯韦模型',ice,1448,z=43)
    if n==1:
        for k in range(7):
            box(201+k*28,212,21,21,mint,4,a=cue(2))
        box(310,407,21,21,GRAPE,4,a=cue(3))
    for j,q in enumerate((mint,GRAPE)):
        tag(150,307+j*202,'氮气' if not j else '氦气',q,217,z=51)
        y=309+202*j
        def at(v):return 308+v*.378
        for k in range(7):
            x=at(500*k)
            line(x,y-14,x,y+16,gray,3)
            tag(x,y+50,str(500*k),ice,165,z=33)
        line(308,y,at(3000),y,gray,3)
        if j and n!=23:
            if n==2:
                for ratio,lab in [(1,'一样'),(2.65,'两倍多'),(7,'七倍')]:
                    x=at(vp*ratio)
                    dot(x,y,13,q,4)
                    if cue(3)<.03:dot(x,y,23,q,3,.46+.42*cos(3*g.T-ratio))
                    tag(x,y-54,lab,q,158,1-cue(3),40)
            else:
                tag(865,440,'最挤的一档在哪儿？',q,996,z=48)
                for i in range(4):
                    dot(at(800+475*i),y,13,q,4,.53+.35*sin(g.T*2-i))
            continue
        v=vhe if j else vp
        if j and cue(4)<.04:
            tag(932,449,'猜的七倍，在哪儿？',q,647,z=40)
            dot(at(7*vp),y,13,gray,4)
            continue
        if j and n==23:
            t=cue(4,1.25,.3)
            if t<.99:
                x=at(7*vp)
                tag(x-80,447,'若为七倍',gray,231,1-t,35)
                dot(x,y,10,gray,3)
                dash(at(v),y-25,x,y-25,q,4,.46)
        x=at(v)
        w=61 if j else 44
        line(x-w,y,x+w,y,q,8)
        point(x,y,q,13)
        tag(x+76,y-57,f'峰约 {v:,.0f} m/s'.replace(',',' '),q,423,z=44)
    tag(1321,610,'速率 / (m/s)',gray,340,z=34) if n!=23 else tag(1367,214,'速率 / (m/s)',gray,359,z=33)
    if n==23:
        word='同温　·　先读氮气的峰'
        if cue(4)>.06:word='1 117 ÷ 422 ≈ 2.65　·　质量比开平方'
        if cue(6)>.05:word='氦气和氮气的峰速比　约 2.65'
        tag(800,620,word,gold,1450,z=45)
        endline()
    elif n==2:
        tag(761,689,'分别封好　·　没有整体流动' if cue(3)>.1 else '先挑个位置',gold,1422,z=49)
        if cue(3)>.05:
            for k,q in enumerate((mint,GRAPE)):
                x=151+453*k
                for j in range(12):
                    a=pi*j/6+g.T*.64
                    dot(x+52*cos(a),615+19*sin(a),4,q)
    else:
        tag(788,689,'氦原子质量约为氮分子的 1/7　·　峰值速率呢？',gold,1510,cue(3),44)


def page():
    box(82,182,503,482,'f7ebd2',14)
    tag(333,250,'§1.4　第 31 页',navy,445,z=38)
    tag(333,340,'图 1.8',navy,445,z=55)
    tag(333,425,'先按速率排队',navy,453,z=42)
    tag(333,525,'课本对照用氢气 H₂',navy,455,z=37)
    tag(333,594,'本集算例用氦气 He',navy,453,z=37)
    xy=graph(708,612,793,390,[(i,i) for i in (0,500,1000,1500,2000)],
              [(i,i) for i in (0,1,2,3)],'','',0,2100,0,4.,fs=31)
    tag(1094,158,'速率分布密度 / (10⁻³ s/m)',ice,810,z=37)
    tag(1095,714,'速率 / (m/s)',ice,621,z=35)
    for j,(mass,T,q) in enumerate(((m.N2,100,mint),(m.N2,300,gold),
                                   (m.N2/14,100,mint),(m.N2/14,300,gold))):
        def f(x):return 1000*m.density(x,mass,T)
        v=m.mode(mass,T)
        u=clamp(.27+g.T*.42-.13*j)
        curve(xy,f,0,2100*u,q,4.4)
        x,y=xy(v,f(v))
        tx,ty=[(955,240),(1026,358),(1141,463),(1392,504)][j]
        if v<2100*u:
            point(x,y,q,7)
            line(x+4,y-6,tx-62,ty+18,q,2)
            tag(tx,ty,('N₂' if j<2 else 'H₂')+f'  {T} K',q,202,z=33)
    line(165,464,165+332*during(2,-1),464,'a68a62',4)


def warming():
    xy=graph(209,598,649,348,[(i,i) for i in (0,400,800,1200,1600)],
             [(v,v) for v in (0,1,2)],'','',0,1600,0,2.43,fs=32)
    tag(523,189,'麦克斯韦密度 / (10⁻³ s/m)',ice,805,z=40)
    tag(527,705,'速率 / (m/s)',ice,616,z=41)
    tag(1226,187,'只看氮气',mint,605,z=46)
    u=during(3,4)
    for j,q in enumerate((mint,gold)):
        T=300 if not j else round(300+300*u)
        if j and u==0:continue
        v=m.mode(m.N2,T)
        def f(x):return 1000*m.density(x,m.N2,T)
        curve(xy,f,0,1600,q,5)
        guides(xy,v,f(v),q)
        tag(1224,300+119*j,f'{T} K　约 {v:.0f} m/s',q,665,z=44)
    tag(1223,565,'速率比　√2 ≈ 1.41',gold,686,cue(-2),47)
    tag(1223,689,'vₚ = √(2kT / m)',ice,655,cue(-1),47)


def direction():
    a,b,o,d=colors()
    t=cue(3,1.33)
    for j,q in enumerate((a,b)):
        y=305+196*j
        x=454-160*(1 if j else cos(pi*(1-t)))
        angle=pi*(1-t) if not j else 0.
        arr(x,y+160*sin(angle),x+320*cos(angle),y-160*sin(angle),q,7)
        point(x,y+160*sin(angle),q,17)
    for x in (294,614):dash(x,311,x,575,g.sub,2,t)
    bracket(294,594,614,594,o)
    tag(455,655,'长度相等',o,451,t,45)
    side('方向可以相反',1,4)


def bins(n):
    a,b,o,d=colors()
    tag(800,162,'氮气　·　300 K　·　麦克斯韦分布',ice,1170,z=39)
    if n==5:
        # Give both spoken intervals ticks on a local ruler before filling the rest.
        for i,k in enumerate(range(300,551,50)):
            x=111+175*i
            line(x,546,x,573,g.sub,3)
            tag(x,611,str(k),ice,139,z=40)
        line(111,546,986,546,g.sub,4)
        for i,l in enumerate(range(300,550,50)):
            x=111+175*i
            p=100*m.fraction(l,l+50)
            q=(b,o)[l==400]
            c=cue({350:2,400:3}.get(l,4),.85,.16)
            h=p*24*c
            box(x+2,546-h,171,h,q,3,a=.8*c)
            tag(x+88,506-h,f'{p:.1f}%',q,169,c,37)
            if c>.01 and c<.99:
                dot(x+88,209+325*c-h,9,gold)
        tag(549,695,'速率 / (m/s)　·　局部放大',ice,900,z=38)
        tag(1276,286,'每格宽 50 m/s',ice,445,cue(1),46)
        for j,q in enumerate((b,o)):
            tag(1276,405+j*92,('350–400','400–450')[j],q,460,cue(j+2),48)
        tag(1276,636,'柱高表示人数占比',gray,497,cue(4),37)
        return
    if n==6 or cue(3)<.07:
        bound=round(450+50*cue(1,1.87)) if n==6 else 500
        u=0. if n==6 else cue(1,1.42)
        for j,(l,r,q) in enumerate(((350,400,b),(400,bound,o))):
            x=159 if not j else 550
            w=4.7*(r-l)
            p=m.fraction(l,r)
            rho=1000*p/(r-l)
            h=mix(1430*p,142*rho,u)
            box(x,564-h,w,h,q,4,a=.79)
            value=f'{100*p:.1f}%' if u<.02 else (f'{rho:.2f}' if u>.98 else '÷ '+str(r-l))
            tag(x+w/2,519-h,value,q,275,z=44)
            tag(x+w/2,607,f'{l}–{r} m/s',q,390,z=37)
        line(98,564,1076,564,g.sub,3)
        if not u:
            tag(1306,327,'人数占比',ice,432,z=49)
            tag(1306,421,'尚未除以格宽',gray,457,cue(2),39)
            tag(1306,527,f'金色格宽 {bound-400} m/s',gold,490,z=39)
            tag(803,704,'人数占比 ÷ 格宽' if n==7 or cue(-1)>.03 else '人数多　·　也可能只是格子更宽',gold,1418,z=44)
        else:
            tag(1292,272,'平均概率密度',ice,484,z=44)
            tag(1292,356,'单位　10⁻³ s/m',ice,484,z=39)
            tag(1292,461,'9.56% ÷ 50',b,448,z=43)
            tag(1292,550,'19.34% ÷ 100',o,488,z=43)
            tag(802,702,'除过格宽　·　两边几乎一样高',gold,1418,cue(2),44)
        return
    xy=graph(213,600,613,351,[(x,x) for x in (0,400,800,1200)],
             [(x,x) for x in (0,1,2)],'v / (m/s)','概率密度 / (10⁻³ s/m)',0,1200,0,2.4,fs=30)
    db=[50,25,10][min(2,int(during(4,4)*3))]
    for v in range(0,1200,db):
        h=1000*m.fraction(v,v+db)/db
        x,y=xy(v,h);X,Y=xy(v+db,0)
        box(x+1,y,X-x-1.32,Y-y,b,a=.64-.43*cue(5))
    curve(xy,lambda v:1000*m.density(v),0,1200*cue(5,2.1),a,5.5)
    under(xy,lambda v:1000*m.density(v),400,400+50*cue(-2,1.22),o,opacity=.86)
    side(f'回到等宽格　·　{db} m/s',3,-1)
    tag(1209,649,'400–450 m/s　约 9.8%',o,683,cue(-1),44)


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
            velocity_shell(447,409,187,extent=cue(3),tail=cue(1,1.54))
            tag(445,703,'同一半径附近　·　约 400 m/s',ice,756,cue(2),39)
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
        number(1043,402,'∝',size=46,appear=cue(5))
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
             [(x,x) for x in (0,1,2)],'速率 / (m/s)','概率密度 / (10⁻³ s/m)',0,xx,0,2.39,fs=31)
    tag(485,157,'麦克斯韦分布　·　300 K',ice,721,z=39)
    if n==19:
        for j,(q,F) in enumerate(((b,f),(d,he_f))):
            under(xy,F,0,xx*during(3,-1),q,opacity=.32)
    if n in (15,16,20):
        l,r=400,450
        if n==20:
            u=during(2,5);l=mix(400,peak,u);r=mix(450,peak,u)
        else:u=cue(-1,1.31) if n==15 else 1.;r=mix(l,r,u)
        under(xy,f,l,r,o,opacity=.86)
        if n==20:
            tag(680,310,f'格宽 {r-l:.1f} m/s',o,331,z=36)
            prop=100*m.fraction(l,r) if l<r else 0.
            tag(680,374,f'占比 {prop:.2f}%',g.ink,308,z=36)
    curve(xy,f,0,xx,b,4.4)
    if n==12:
        v=mix(0,905,during(1,4))-(905-peak)*during(5,-1)
        guides(xy,v,f(v),o)
    elif n==13:
        x=during(2,2)
        v=166+((peak-166)*min(1,x*3)+276*clamp((x-.58)/.42))-276*cue(3,1.1)
        slope=f(v)*(2/v-2*v/(peak*peak))
        curve(xy,lambda x:f(v)+(x-v)*slope,v-126,v+126,o,6)
        guides(xy,v,f(v),o)
    elif n in (15,16,18,19,20):
        flag(xy,peak,f(peak),'N₂',b,offset=-12,z=36)
        if wide:
            t=cue(1,2.4) if n==18 else 1
            curve(xy,he_f,0,xx*t,d,5.4)
            if t>.32:flag(xy,he,he_f(he),'He',d,offset=41,z=37)
            if n==18:
                tag(1195,665,'峰速之比　≈ 2.65',gold,611,cue(-2),46)
                v=mix(peak,he,cue(1,2.18))
                bracket(*xy(peak,.32),*xy(v,.32),gold,4)
        if n==16:
            for j in range(100):
                active=j<10
                dot(617+(j%10)*19,265+(j//10)*15,5.4,o if active else a,a=cue(3)*(.96 if active else .53))
    elif n==21:
        # A tracer changes bins at collisions. Do not move the equilibrium curve.
        j=int(cue(2)>.5)+int(cue(4)>.5)
        v=(425,635,263)[j]
        h=50*(v//50)
        under(xy,f,h,h+50,o,opacity=.65)
        guides(xy,v,f(v),o)
        X,Y=xy(v,f(v))
        dot(X,Y,19+7*sin(3*g.T),o,3,.75)
        tag(692,299,['碰撞前','第一次碰撞后','第二次碰撞后'][j],o,339,z=35)
        tag(688,361,f'{v:.0f} m/s',g.ink,306,z=37)


    elif n==22:
        def oxygen(x):return 1000*m.density(x,m.N2*32/28)
        curve(xy,oxygen,0,xx*cue(2,1.22),d,4)
        if cue(3)>.02:
            curve(xy,lambda x:.79*f(x)+.21*oxygen(x),0,xx*cue(3,1.6),o,4,1,100,True)
        for j,(s,q) in enumerate((('氮气',b),('氧气',d),('两者混合示意',o))):
            tag(685,260+j*49,s,q,287,cue(j+1),25)
    if n==22:
        tag(1205,189,'只取氮气和氧气　·　混合示例',ice,692,z=39)
        tag(1203,339,'0.79 f氮 + 0.21 f氧',gold,686,cue(3),49)
        tag(1203,469,'按粒子数占比相加',ice,656,cue(3),41)
        tag(1203,624,'实际空气还有别的组分',gray,712,cue(-1),38)
        return
    if n==16:
        tag(1211,251,'速率　400–450 m/s',ice,689,z=47)
        tag(1211,380,'约 9.8%',gold,607,cue(2,.32,.35),69)
        tag(1211,493,'100 颗里平均约 10 颗',ice,633,cue(3),44)
        tag(1211,625,'最常见的一档也不到一半',mint,699,cue(4),39)
        return
    if n==13:
        rising='上翘' if slope>1e-5 else '下斜' if slope< -1e-5 else '放平'
        tag(1191,258,'直尺　·　'+rising,ice,619,z=45)
        tag(1191,396,'峰顶的斜率等于零',gold,671,cue(3,.45,-.88),47)
        tag(1191,556,'最概然速率 vₚ',ice,622,cue(4),41)
        return
    if n==18:
        tag(1194,260,'相同温度和纵轴尺度',ice,680,z=40)
        tag(1194,382,'氦气约 1 117 m/s',d,652,cue(2,.33,.36),51)
        tag(1194,523,'氮气约 422 m/s',b,630,z=46)
        return
    side({12:'先上坡，再下坡',15:'回到 300 K　·　氮气',
          19:'总面积包含右侧长尾',20:'峰的位置没动',21:'跟踪一颗，示意',22:'按分子数占比相加'}[n],
         2 if n in (12,20,21) else 3,-1)

def compare(n):
    a,b,o,d=colors()
    for j,(q,s,w) in enumerate(((b,'N₂',7),(d,'He',1))):
        y=283+213*j
        tag(175,y,s,q,125,z=46)
        for i in range(w):
            box(297+i*72,y-32,65,65,q,9,a=cue(1+j))
        tag(561,y+88,('4.65 × 10⁻²⁶ kg','6.64 × 10⁻²⁷ kg')[j],g.ink,506,cue(2),38)
    tag(1183,213,'同为 300 K　·　麦克斯韦分布',ice,685,z=38)
    tag(1183,350,'vₚ = √(2kT / m)',mint,671,cue(3),49)
    tag(1183,483,'质量　氮 / 氦 ≈ 7',ice,648,cue(4),43)
    tag(1183,594,'峰速　氦 / 氮 ≈ √7',gold,681,cue(6),46)
    tag(1183,688,'约 2.65 倍',gold,591,cue(7,.35,.4),45)


def scene(n):
    if n<3:rulers(n)
    elif n==3:page()
    elif n==4:direction()
    elif n<8:bins(n)
    elif n<12:shell(n)
    elif n==14:warming()
    elif n==17:compare(n)
    else:distribution(n)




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
    if row['id']==23:
        return g.compose(row,t,TITLES[-1],lambda:rulers(23),paper=False,burn=burn)
    return compose(row,t,scene,PAPER_SHOTS,None,burn)

if __name__=='__main__':
    g.main(TITLES,frame)
