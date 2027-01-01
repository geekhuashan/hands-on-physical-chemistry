"""Episode 077 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def spoon77(x,y,q,wet,up=0,s=1):
    with layer(x,y,s):
        box(-240,42,480,92,'7cc7e4',14)
        poly([(-240,52),(-149,-10),(284,-10),(239,54)],GLASS)
        for j in range(5):line(-193+79*j,108,-178+79*j,113,'b8e7fc',3,.68)
        ellipse(0,21,94+wet*94,22+9*wet,'3788bc',a=.94)
        with layer(0,5-up):
            poly([(73,-32),(93,-11),(298,-124),(277,-161)],'c0cccb')
            line(97,-24,279,-135,ice,6)
            ellipse(0,-19,115,32,'7e9aa9')
            ellipse(0,-28,115,27,'cedee5')
            ellipse(0,-29,87,18,q,a=.72)
            if up<5:arr(-5,-142,-5,-73,gold,7)


def spoons77(answer=False):
    tag(796,143,'假设对照　·　同样用力　·　按同样久',ice,1448,z=47)
    for j in (0,1):
        x=421+j*720
        tag(x,239,'冷勺' if not j else '室温勺',blue if not j else gold,519,z=50)
        t=cue(1 if answer else 3,1.72,.14)
        spoon77(x,475,blue if not j else gold,(.18 if not j else .93)*t,46*cue(3 if not answer else 1,1.2,-1.26),.99)
    if answer:
        tag(799,651,'普通冰熔化时体积减小　·　加压使熔点略降',mint,1492,z=46)
        tag(801,725,'同样用力　水印还受接触面积和传热影响',ice,1442,cue(-2,.5,.68),41)
    else:
        tag(796,694,'只看压力　·　冰的熔点会变吗？',mint,1440,1,50)


def s01():
    spoons77()


def cell77(x,y,control=False,force=0):
    box(x-215,y-241,430,255,'b1ddea',14)
    box(x-204,y-235,408,239,'8b6241' if control else '346993',8)
    for j in range(3):
        h=y-112 if control else y-218+j%2*16
        box(x-171+119*j,h,105,98,'f7ca87' if control else 'b1e7f4',12)
    box(x-222,y-265,444,28,'c2d1df',6)
    if force>0:
        for j in (-1,0,1):arr(x+120*j,y-289-62*force,x+120*j,y-274,gold,7)


def s02():
    tag(800,143,'两个活塞　·　各从固液平衡出发　·　均匀加压',ice,1495,z=46)
    for j in (0,1):
        x=438+j*726
        cell77(x,620,j,cue(-2,.72,.45))
        tag(x,214,'普通冰　＋　水' if not j else '对照材料　固液共存',ice,648,z=47)
        tag(x,711,'熔化时体积　？' if not j else '熔化时体积变大',blue if not j else gold,713,z=48)


def s03():
    tag(800,149,'候选熔化线　·　只比较倾斜方向',ice,1476,z=47)
    arr(254,630,924,630,gold if 7.45<g.T<8.9 else ice,6)
    arr(254,630,254,233,gold if 8.9<g.T<10.28 else ice,6)
    tag(161,234,'压力',ice,201,z=45)
    tag(822,705,'温度',ice,322,z=48)
    for j,q in enumerate([mint,gold]):
        line(555,546,393+j*329,287,q,7,cue(2,1.5,.2))
        tag(392+331*j,237,'？',q,198,cue(3,.43,.62),55)
    point(555,546,ice,14)
    box(994,223,509,457,PAPER,14)
    for j,u in enumerate(['上册　§6.4','单组分系统','的相平衡','365–373 页']):
        tag(1246,302+99*j,u,TEAL if j in (1,2) else navy,485,z=47)


def volume77(i):
    tag(798,144,'例 6.1　·　近常压熔点　·　同一千克　·　截面相同',ice,1501,z=44)
    z=0 if i==4 else 1
    for j in (0,1):
        x=438+j*723
        tag(x,220,'普通冰' if not j else '液态水',mint if not j else blue,625,z=50)
        if j and i==4:
            dashed_box(x-225,315,450,258,GLASS)
            tag(x,451,'？',gold,390,z=78)
            tag(x,693,'体积是多少？',gold,593,z=49)
            continue
        v=mix(1.e6/m.ICE,1.e6/m.WATER,z*j)
        h=.258*v
        box(x-202,294,404,305,'244a68',11)
        box(x-192,593-h,384,h,'4698c6' if j else 'a7e1ea',8)
        box(x-209,567-h,418,26,'d4dadb',7)
        if i==5 and j:
            top=567-.258e6/m.ICE
            dash(x-231,top,x+226,top,gold,4)
            u=cue(3,2.3,.23)
            if u>0:
                box(x-209,top+(567-h-top)*u,418,26,'f6cb7d',7,a=.73)
                arr(x+255,top-25,x+255,top+32*u,gold,6)
        if i==4:
            tag(x,681,'约 1091 cm³',mint,638,cue(3,.48,.62),51)
            tag(x,461,'1 kg',navy,527,cue(2,.52,.66),59)
        else:
            tag(x,688,'约 1000 cm³' if j else '约 1091 cm³',blue if j else mint,638,z=51)
    if i==5:
        tag(798,427,'约少',gold,203,cue(2,.46,.65),44)
        tag(798,509,'91 cm³',gold,251,cue(2,.46,.68),46)


def s04():
    volume77(4)


def s05():
    volume77(5)


def s06():
    tag(801,147,'分子排列示意　·　不表示真实配位数',ice,1493,z=49)
    for j in (0,1):
        x=424+741*j
        tag(x,247,'普通冰' if not j else '液态水',mint if not j else blue,540,z=50)
        sites=[]
        for k in range(12):
            u=k%6*pi/3
            r=115
            a=x-146+292*(k//6)+r*cos(u)
            b=441+r*sin(u)
            if j:
                a=x-138+92*(k%4)+11*sin(g.T+k)
                b=348+86*(k//4)+17*cos(g.T+k)
            sites.append((a,b))
        for k,(a,b) in enumerate(sites):
            if not j:line(a,b,*sites[6*(k//6)+(k+1)%6],GLASS,4,.74)
            elif k%4!=3:dash(a,b,*sites[k+1],gray,4)
        for a,b in sites:dot(a,b,22,mint if not j else blue)
        tag(x,691,'氢键骨架　空隙大' if not j else '仍有氢键　平均更密',ice,711,cue(2,.51,.73),46)


def mu77(i):
    other=i==10
    tag(801,144,'换成熔化膨胀的对照材料　·　示意' if other else '普通冰与水　·　化学势变化示意　·　同一摩尔基准',ice,1490,z=44)
    if other:
        a=cue(3,1.85,.24)
        b=cue(-2,2.11,.16)
    else:
        a=cue(4,1.92,.22) if i==7 else 1
        b=cue(2,3.46,.23) if i==9 else 0
    h1=103+(163 if not other else 113)*a+(57 if not other else -57)*b
    h2=103+(113 if not other else 163)*a+(107 if not other else -107)*b
    line(163,628,869,628,ice,4)
    for j,(x,q,h) in enumerate([(353,mint,h1),(681,blue,h2)]):
        box(x-90,628-h,180,h,q,12)
        tag(x,699,'对照固体' if other and not j else '对照液体' if other else '普通冰' if not j else '液态水',q,315,z=47)
    tag(516,225,'化学势　·　柱高只比高低',ice,651,z=44)
    if i==7:
        tag(1211,286,'起点　化学势相等',ice,609,z=47)
        tag(1214,461,'定温　提高压力',gold,646,cue(4,.51,.68),49)
        tag(1216,652,'冰的摩尔体积大',mint,609,cue(-2,.49,.66),45)
    if i==8:
        tag(1205,295,'水的化学势较低',blue,645,z=47)
        tag(1208,463,'熔化有利',ice,589,cue(2,.49,.67),52)
        tag(1210,648,'调热　还是调冷？',gold,629,cue(-1,.44,.62),48)
    if i==9:
        tag(1207,305,'维持高压　降温',gold,642,z=47)
        tag(1209,472,'水的摩尔熵更大',blue,599,cue(4,.51,.67),45)
        tag(1209,646,'两边重新相等',ice,618,1 if b==1 else 0,49)
    if i==10:
        tag(1204,275,'液体摩尔体积大',blue,628,z=46)
        tag(1202,423,'加压　液体升得多',ice,632,cue(3,.51,.66),45)
        tag(1200,573,'升温　液体降得多',gold,632,cue(-2,.49,.6),45)
        tag(1201,699,'重新相等',mint,625,1 if b==1 else 0,45)


def s07():
    mu77(7)


def s08():
    mu77(8)


def s09():
    mu77(9)


def s10():
    mu77(10)


def s11():
    tag(800,145,'克拉佩龙方程　·　沿固液共存线',ice,1476,z=49)
    tag(802,256,'Δ 表示液体减固体　·　均按一摩尔',ice,1439,z=45)
    tag(805,385,'ΔV dp ＝ ΔS dT',gold,1265,z=61)
    tag(805,522,'ΔS ＝ ΔH / T',mint,1282,cue(2,.53,.66),55)
    tag(800,678,'dp / dT ＝ ΔH / (T ΔV)',ice,1340,cue(3,.57,.7),59)

def s12():
    tag(798,146,'知道压差　·　求熔点改变多少',ice,1423,z=49)
    tag(805,291,'dp / dT ＝ ΔH / (T ΔV)',gray,1371,z=50)
    arr(801,351,801,419,gold,6)
    tag(798,494,'dT / dp ＝ T Δv / Δh',mint,1349,z=64)
    tag(793,657,'例 6.1　比容差 Δv　·　比焓差 Δh',ice,1457,cue(2,.46,.67),46)
    tag(797,726,'T 用 K　·　Δv 用 m³/kg　·　Δh 用 J/kg',ice,1377,cue(3,.46,.67),41)


def s13():
    tag(801,144,'例 6.1　·　普通冰　·　近常压共存点的切线近似',ice,1492,z=45)
    tag(431,278,'T ＝ 273.2 K',ice,669,z=53)
    tag(429,426,'Δv ≈ −90.67 cm³/kg',mint,694,z=49)
    tag(429,579,'Δh ＝ 333.4 kJ/kg',gold,682,z=49)
    line(805,227,805,665,gray,3)
    tag(1184,305,'压力增加 1 MPa',ice,627,cue(2,.49,.61),53)
    tag(1184,456,'熔点约降 0.074 ℃',mint,645,cue(3,.52,.68),48)
    tag(1186,637,'只看附近的小变化',ice,656,cue(-1,.46,.62),43)


def s14():
    tag(803,144,'普通冰　·　近常压切线近似　·　活塞面积 1 cm²',ice,1482,z=44)
    xy=graph(255,596,635,302,[(-3,'−3'),(-2,'−2'),(-1,'−1'),(0,'0')],[(0,'0'),(20,'20'),(40,'40')],xi=-3.33,xf=.33,yi=-4,yf=44,fs=38)
    tag(458,226,'新增压强 / kPa',ice,754,z=45)
    tag(541,706,'熔点变化 / mK',ice,692,z=44)
    curve(xy,lambda x:x/1.e6/m.SLOPE,1000*m.shift(),0,mint,6)
    for f,q in ((2,gray),(4,gold)):
        a,b=1000*m.shift(f),m.load(f)/1000
        x,y=xy(a,b)
        dash(x,y,x,596,gray,3)
        dash(255,y,x,y,gray,3)
        point(x,y,q,13)
        if f==2:tag(x+139,y-58,'2 N',ice,188,z=41)
        else:tag(x+144,y-27,'4 N',gold,192,z=41)
    tag(1229,249,'4 N　/　1 cm²',gold,582,z=51)
    tag(1234,373,'40 000 Pa',ice,587,cue(2,.49,.69),54)
    tag(1234,503,'约 −2.972 mK',mint,579,cue(3,.49,.68),50)
    tag(1236,640,'约降 0.003 ℃',mint,623,cue(-2,.5,.67),50)


def axes77(width=757):
    arr(215,645,215+width,645,ice,4)
    arr(215,645,215,223,ice,4)
    tag(141,237,'压力',ice,158,z=44)
    tag(851,710,'温度',ice,258,z=45)


def plane77(i):
    co=i==20
    tag(801,142,'换成二氧化碳　·　图 6.3 示意' if co else '普通水　·　图 6.1 示意　·　不含高压冰相',ice,1466,z=46)
    axes77()
    o=(475,511)
    c=(796,339)
    sub=[(256+219*t,607-47*t-49*t*t) for t in [k/54 for k in range(55)]]
    vap=[(475+321*t,511-89*t-83*t*t) for t in [k/54 for k in range(55)]]
    melt=(549 if co else 416,237)
    if i>=17:
        box(796,231,145,108,'346981',9)
        dash(796,234,796,339,GLASS,2)
        dash(796,339,941,339,GLASS,2)
    path(sub,blue if i==16 else ice,6)
    line(*o,*melt,mint,7)
    path(vap,gold if i in [16,17] else ice,6)
    point(*o,gold,12)
    point(*c,gold,11)
    tag(342,366,'固' if co else '冰',mint,165,z=46)
    tag(653,299,'液体',ice,189,z=46)
    tag(689,564,'气体' if co else '水蒸气',ice,275,z=46)
    tag(344,474,'三相点',gold,190,z=39)
    line(421,487,457,505,gold,3)
    if i>=17:tag(862,390,'临界点',gold,197,z=39)
    if i==15:
        tag(1253,284,'三条线交于一点',ice,564,z=46)
        tag(1253,440,'固液线往左偏',mint,535,cue(3,.51,.65),49)
        tag(1252,602,'斜率为负',mint,612,cue(-1,.5,.67),53)
    if i==16:
        tag(1248,279,'冰到蒸气　升华',blue,598,z=45)
        tag(1248,443,'水到蒸气　汽化',gold,590,cue(3,.5,.65),45)
        tag(1248,619,'吸热　·　体积增加',ice,621,cue(-2,.55,.65),45)
    if i==17:
        tag(1241,259,'临界点是液气线终点',gold,577,z=43)
        tag(1246,392,'两相密度趋同',ice,584,cue(2,.48,.6),47)
        tag(1245,548,'右上方　超临界区',blue,592,cue(-2,.48,.68),44)
        tag(1248,698,'虚线是参考线',gray,519,z=41)
    if i==20:
        tag(1247,284,'熔化线右倾',mint,621,z=49)
        tag(1248,438,'温度、压力都超临界值',ice,623,cue(-2,.47,.69),47)
        tag(1247,589,'右上方　超临界区',blue,584,cue(-1,.47,.64),45)
        tag(1248,698,'虚线是参考线',gray,519,z=41)


def s15():
    plane77(15)


def s16():
    plane77(16)


def s17():
    plane77(17)


def sulfur77(i):
    tag(798,144,'换成硫　·　图 6.2 示意　·　只画稳定分界',ice,1486,z=48)
    axes77()
    B,C,E=(397,542),(682,500),(717,261)
    A,D,F=(238,592),(917,400),(754,197)
    for v,u in [(A,B),(B,C),(C,D),(B,E),(C,E),(E,F)]:
        line(*v,*u,GLASS,5)
    tag(373,337,'正交硫',mint,261,z=44)
    tag(597,447,'单斜硫',mint,162,z=41)
    tag(848,312,'液硫',ice,221,z=45)
    tag(746,590,'气态硫',blue,248,z=44)
    for j,((x,y),name,text_,q) in enumerate(zip((B,C,E),'BCE',('正交　单斜　气','单斜　液　气','正交　单斜　液'),(gold,blue,mint))):
        if i==19 and j==(0 if g.T<2.84 else 1 if g.T<5.62 else 2):
            dot(x,y,26,q,4)
            box(948,245+125*j,565,97,'264961',12)
        point(x,y,q,13)
        tag(x+[-27,57,-70][j],y+[47,29,-11][j],name,q,80,z=43)
        tag(1231,296+125*j,name+'　'+text_,q,560,1 if i==19 else cue(3,.55,.62-j*1.52),43)
    if i==19:
        tag(1234,692,'每一组　f ＝ 0',gold,578,cue(-1,.46,.68),50)
    else:tag(1232,689,'三个稳定三相点',ice,588,cue(-1,.46,.62),45)


def s18():
    sulfur77(18)


def s19():
    sulfur77(19)


def s20():
    plane77(20)


def s21():
    tag(801,143,'应用　·　超临界二氧化碳萃取示意',ice,1437,z=48)
    for j in (0,1):
        x=414+797*j
        box(x-215,251,430,331,'224862',29)
        for q in range(8):
            a=x-130+q%4*85
            b=333+137*(q//4)
            if not j:
                ellipse(a,b,33,48,'a76e42')
                line(a,b-36,a-5,b+34,'553934',5)
            else:dot(a,b,17,gold,a=cue(2,2,.12))
        tag(x,687,'咖啡豆' if not j else '分离咖啡因',ice,657,z=48)
    flow(649,413,975,413,gold,cue(2,.7,.65),7,5)
    tag(810,320,'萃取',gold,262,cue(2,.53,.72),44)
    tag(810,516,'再调压',mint,262,cue(3,.51,.72),44)


def s22():
    spoons77(True)


def s23():
    tag(799,144,'下一集　·　两种能混在一起的液体',ice,1442,z=48)
    beaker(458,581,1.28,.87,0,'498aa2')
    for j in range(14):
        dot(360+65*(j%4)+4*sin(j+g.T),407+46*(j//4)+4*cos(g.T+j),10,gold if j%3 else GLASS)
    dot(488,385-72*cue(3,3.4,.48),31,GLASS,4)
    tag(1118,318,'第一泡蒸气',mint,639,cue(2,.48,.66),54)
    tag(1124,491,'和液体的组成一样吗？',ice,760,cue(-2,.49,.7),47)
    closing_note()


def poster():
    spoon77(1139,459,blue,.75,27,1.15)
    tag(1154,691,'压力　·　传热',mint,613,z=50)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
