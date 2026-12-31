"""Episode 059 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def two59(state):
    counted=state>=2
    matched=state==3
    mass=1.80 if matched else 3.42
    tag(807,142,['同温平衡　·　每杯 180 g 水　·　各加 3.42 g 糖','与同温纯水比　·　水的平衡分压少多少？','点数表示糖量　·　每点 1 mmol','25 ℃　·　右杯重配　·　两边都是 10 mmol','25 ℃　·　各 180 g 水　·　理想稀溶液'][state],ice,1452,z=45)
    for i,x in enumerate([416,1184]):
        q=GRAPE if not i else gold
        tag(x,232,['蔗糖','无水葡萄糖'][i],q,651,z=47)
        box(x-217,307,434,205,GLASS,23,4)
        box(x-212,385,424,120,blue,19,a=.26)
        line(x-214,385,x+214,385,mint,3)
        box(x-221,291,442,25,sheen(x-221,442),8)
        for j in range(7):
            dot(x-171+57*j+7*sin(g.T+j),350+13*cos(g.T+j),8,blue)
        for j in range((19 if i and not matched else 10) if counted else 0):
            dot(x-178+39.5*(j%10)+4*cos(j+g.T),422+53*(j//10)+3*sin(j+g.T),11,q)
        if state==1:label=['约 3.17 Pa','约 6.01 Pa'][i]
        elif state==2:label=['10 mmol','19 mmol'][i]
        elif state==3:label='低约 3.17 Pa'
        elif state==4:label=['低约 3.17 Pa','低约 6.01 Pa'][i]
        else:label='蒸气压　？'
        tag(x,583,f'{mass if i else 3.42:.2f} g',ice,536,z=49)
        show=cue(-4+i,.42,.57) if state==1 else cue(2+i,.42,.57) if state==2 else cue(-1,.44,.61) if state==3 else 1
        tag(x,663,label,q,567,show,51)
    tag(808,738,['25 ℃　·　哪杯水蒸气压更低？','25 ℃　·　稀溶液模型估算','右杯比左杯多 9 mmol','拉乌尔定律估算　·　两杯相对纯水的降幅接近','右杯比左杯再低约 2.84 Pa'][state],mint,1490,cue(-1,.48,.54) if state in (2,3) else 1,37)


def s01():
    two59(0)


def s02():
    tag(802,157,'同温　·　每杯 180 g 水　·　均按理想稀溶液估算',ice,1476,z=44)
    for j,x in enumerate([298,722]):
        box(x-171,281,342,216,GLASS,16,4)
        box(x-166,354,332,138,blue,16,a=.28)
        for i in range(19 if j else 10):
            dot(x-134+30*(i%10),405+52*(i//10)+6*sin(i+g.T),10,gold if j else GRAPE)
        tag(x,558,'水 180 g',ice,382,z=43)
    box(983,236,540,349,PAPER,14)
    for i,t in enumerate(['上册　§4.9','稀溶液的依数性','253–262 页']):
        tag(1251,315+95*i,t,TEAL if i==1 else navy,505,z=47)
    tag(812,687,'25 ℃　·　糖已溶解　·　不挥发　·　不解离',mint,1466,z=43)


def s03():
    two59(1)


def s04():
    tag(815,154,'每杯都加了 3.42 g 糖',ice,1424,z=47)
    for j,x in enumerate([443,1151]):
        q=gold if j else GRAPE
        tag(x,261,['蔗糖','无水葡萄糖'][j],q,653,z=46)
        box(x-172,394,344,95,GLASS,17,5)
        box(x-237,366,474,26,ice,8)
        for i in range(15):
            dot(x-146+i*21,342+4*sin(i),12,q)
        display(x,441,'3.42 g',254,73)
        tag(x,576,['342 g/mol','180 g/mol'][j],q,640,cue(-2+j,.45,.54),50)
    tag(800,698,'物质的量 ＝ 质量 ÷ 摩尔质量',mint,1399,z=44)


def s05():
    two59(2)


def s06():
    two59(3)


def s07():
    tag(819,148,'同一种溶剂　·　溶剂用量一样　·　足够稀',ice,1451,z=43)
    for i,y in enumerate([314,467]):
        tag(286,y,['蔗糖','无水葡萄糖'][i],GRAPE if not i else gold,423,z=46)
        for j in range(10):
            dot(566+57*j,y+6*sin(i+j+g.T),18,GRAPE if not i else gold)
        tag(1298,y,'10 mmol',ice,359,z=43)
    tag(804,645,'溶质粒子数相同　·　依数性',mint,1373,cue(1),57)


def s08():
    tag(803,146,'各加 3.42 g 糖　·　以同温纯水为参照',ice,1476,z=43)
    tag(838,227,'水的化学势　·　相对纯水',gray,1158,z=40)
    u=cue(3)
    y=354+173*u
    for j,x in enumerate([452,1156]):
        Y=y if not j else 354+173*cue(-1)
        dash(x-251,354,x+251,354,gray)
        line(x-262,Y,x+262,Y,blue if not j else GRAPE,7)
        if Y>384:arr(x,369,x,Y-16,mint,5)
        tag(x,632,['液相　·　水的摩尔分数降低','气相　·　水的分压降低'][j],ice,687,z=43)
    tag(788,718,'同一种水　·　平衡后两相相等　·　示意',mint,1425,cue(-1),38)


def s09():
    tag(800,151,'同一种水　·　气液平衡　·　蒸气近似理想',ice,1452,z=44)
    tag(277,267,'液相',blue,295,z=43)
    tag(277,393,'气相',GRAPE,295,z=43)
    tag(895,267,'水的化学势变化 ≈ RT ln x',blue,1016,z=52)
    tag(895,393,'水的化学势变化 ＝ RT ln(p / p*)',GRAPE,1119,z=50)
    tag(801,563,'p ≈ p* × x',gold,1361,cue(-2),68)
    tag(811,698,'p* 为纯水蒸气压　·　x 为液相水的摩尔分数',mint,1445,z=39)


def s10():
    tag(800,149,'求相对降幅　·　同温　·　纯水蒸气压记为 p*',ice,1448,z=44)
    for i,y in enumerate([295,440]):
        tag(267,y,['纯水','糖水'][i],ice,340,z=47)
        box(483,y-31,934,62,blue,5)
        if i:box(1211,y-31,206,62,gold,5)
    tag(819,585,'(p* − p) / p* ≈ 1 − 水的份额 ＝ 糖的份额',ice,1475,cue(2),47)
    tag(804,701,'液相按物质的量计　·　金色缺口放大示意',gold,1446,z=40)


def s11():
    tag(808,147,'25 ℃　·　纯水分压约 3170 Pa　·　每杯水约 10 mol',ice,1468,z=43)
    for j,x in enumerate([433,1166]):
        q=gold if j else GRAPE
        N=[.010,.019][j]
        tag(x,274,['蔗糖','无水葡萄糖'][j],q,632,z=45)
        tag(x,391,f'{N:.3f} / {10+N:.3f}',ice,662,z=47)
        tag(x,479,'× 3170 Pa',ice,649,z=46)
        tag(x,612,['≈ 3.17 Pa','≈ 6.01 Pa'][j],q,636,cue(-2),54)
    tag(789,713,'拉乌尔定律估算　·　糖的摩尔分数 × 纯水分压',mint,1455,z=37)


def temperature59(mode):
    melt=mode==3
    boil=mode in (0,1)
    mu=mode==2
    tag(800,149,['升温　·　纯水和糖水','图 4.8　·　定外压　·　沸点升高','液相水和冰的化学势　·　定压','图 4.9　·　定压　·　凝固点降低'][mode],ice,1449,z=46)
    xy=graph(151,600,782,352,[],[],fs=33,grid=False)
    tag(286,206,'化学势' if mu else '蒸气压',ice,448,z=39)
    tag(835,693,'温度升高 →',ice,385,z=40)
    if boil:
        pure=lambda x:.18+.31*x+.48*x*x
        sol=lambda x:pure(x)-.1792
        level=pure(.45)
        y=.45
        b=(-.31+(.31**2+1.92*(level+.1792-.18))**.5)/.96
        dash(*xy(0,level),*xy(1,level),mint,4)
        tag(1145,463,'同一外压',mint,332,z=40)
    elif mu:
        pure=lambda x:.95-.7*x
        sol=lambda x:pure(x)-.096
        solid=lambda x:pure(.63)-.38*(x-.63)
        y=.63
        b=.33
    else:
        pure=lambda x:.22+.42*x+.13*x*x
        sol=lambda x:pure(x)-.102
        solid=lambda x:pure(x)+.34*(x-.63)
        y=.63
        b=.33
    curve(xy,pure,.04,.97,blue,6)
    curve(xy,sol,.04,.97,gold,6)
    if not boil:
        curve(xy,solid,.04,.97,mint,6)
        tag(1183,480,'纯冰',mint,385,z=44)
    if mode==0:
        pos=.055+.343*during(2,5)
    elif mode==1:
        pos=.12+(y-.12)*during(1,1)+(b-y)*during(4,5)
    elif mode==2:
        pos=.86+(.63-.86)*during(1,2)+(.33-.63)*during(3,5)
    else:
        pos=.9+(.63-.9)*during(1,1)+(.33-.63)*during(2,2)
    # One temperature pointer for both phases. Leave each equilibrium marked.
    dash(*xy(pos,0),*xy(pos,.97),ice,2)
    if not boil:
        point(*xy(pos,solid(pos)),mint,8)
    for i,q in enumerate([blue,gold]):
        tag(1212,253+109*i,['纯水','糖水'][i],q,463,z=45)
        x=[y,b][i]
        f=[pure,sol][i]
        point(*xy(pos,f(pos)),q,9)
        if mode>0 and (pos>=x-.0001 if boil else pos<=x+.0001):
            X,Y=xy(x,f(x))
            dash(X,Y,X,600,q,3)
            point(X,Y,q,10)
            tag(X,642,['纯水','糖水'][i],q,179,z=36)
    tag(1220,588,['哪个先沸腾？','糖水要更热','糖水要更冷','糖水初冻点更低'][mode],ice,556,1 if mode==0 else cue(-1),43)
    tag(820,733,'示意曲线　·　放大温差，不能按图读数',gray,1458,z=36)


def s12():
    temperature59(0)


def s13():
    temperature59(1)


def s14():
    tag(804,145,'定压降温　·　只析出纯冰　·　初冻',ice,1464,z=46)
    box(249,265,1084,311,GLASS,22,5)
    box(256,412,1070,157,blue,13,a=.34)
    for i in range(22):
        X=305+48*(i%21)
        dot(X,500+34*sin(i+g.T),12,gold if i%5==1 else blue)
    for i in range(60):
        dot(310+51*(i%20),300+43*(i//20),13,ice)
    for j in range(3):
        arr(560+j*207,375,560+j*207,453,mint,4)
        arr(616+j*207,453,616+j*207,375,mint,4)
    tag(793,671,'上方是冰　·　下方糖水　·　糖留在液相',mint,1459,z=43)


def s15():
    temperature59(2)


def s16():
    temperature59(3)


def s17():
    tag(805,146,'表 4.3　·　原右杯无水葡萄糖　·　每千克水',ice,1455,z=45)
    tag(804,258,'0.019 mol ÷ 0.180 kg ≈ 0.106 mol/kg',mint,1401,cue(2,.42,.54),47)
    for i,y in enumerate([422,570]):
        q=blue if i==0 else gold
        tag(294,y,['沸点升高','凝固点降低'][i],q,391,z=48)
        tag(804,y,['0.51 × 0.10556','1.86 × 0.10556'][i],ice,580,z=47)
        tag(1287,y,['≈ 0.054 K','≈ 0.196 K'][i],q,418,cue(-2+i,.46,.59),47)
    tag(801,706,'常数单位 K·kg/mol　·　计算保留 0.10556 mol/kg',gray,1452,z=37)


def membrane59(state):
    title=['图 4.10　·　同温　·　两侧等压','水净流向糖水侧　·　逐渐给右侧加压','平衡　·　两侧水的化学势相等','反渗透　·　水的净流动反向'][state]
    tag(804,145,title,ice,1457,z=46)
    f=[0,.86*cue(-1),1,1+.42*during(1,2)][state]
    for i,x in enumerate([427,1173]):
        v=0 if not i else f
        q=gold if i else blue
        tag(x,231,['纯水','稀糖水'][i],q,505,z=43)
        box(x-167,326,334,250,GLASS,19,a=.34)
        box(x-17,263,34,66,ice,5)
        box(x-169,312,338,24,sheen(x-169,338),8)
        arr(x+84,298-35*v,x+84,311,q,5)
        for j in range(12):
            dot(x-121+80*(j%4)+7*sin(i+j+g.T),373+68*(j//4)+5*cos(j+g.T),13,gold if i and j in [2,4,10] else blue)
    box(579,465,442,92,GLASS,6,a=.34)
    for j in range(7):
        box(792,463+14*j,16,9,mint,2)
    # Same exchange in both directions at equilibrium. Counts are schematic.
    if state:
        rightward=[2,3,2,1][state]
        for i in range(4):
            d=1 if i<rightward else -1
            x=800+d*((g.T*126+122*i)%378-189)
            dot(x,479+21*i,9,blue)
    if state in (1,3) and abs(1-f)>.004:
        d=1 if state==1 else -1
        arr(800-156*d,358,800+156*d,358,mint,8)
        tag(800,290,'水的净流向',mint,347,z=38)
    elif state==2:
        tag(800,322,'水仍双向穿膜',mint,366,z=40)
        tag(800,399,'净流量为零',ice,333,z=38)
    else:
        tag(800,358,'水往哪走？',mint,382,z=43)
    tag(796,605,'只让水通过' if state==0 else '水双向穿膜　·　点数只示意方向差',mint,1226,z=37)
    msg=['膜处　·　右侧压强 − 左侧压强 ＝ 0','0 ≤ 压差 ＜ 渗透压','压差 ＝ 渗透压　Π','压差 ＞ 渗透压　Π'][state]
    tag(799,701,msg,ice,1471,z=49)


def s18():
    membrane59(0)


def s19():
    membrane59(1)


def s20():
    membrane59(2)


def s21():
    tag(805,148,'另配一份稀糖水　·　25 ℃',ice,1467,z=46)
    tag(809,258,'10 mmol 糖　·　溶液共 1 L　·　理想稀溶液',mint,1479,z=49)
    tag(807,367,'浓度 c ＝ 10 mol/m³',gold,1412,z=51)
    tag(802,493,'Π ≈ cRT',ice,1347,cue(3),67)
    tag(814,610,'10 × 8.314 × 298.15 Pa ≈ 24.8 kPa',gold,1488,cue(-1,.45,.61),51)
    tag(814,720,'气体常数 R 取 8.314 J/(mol·K)　·　体积用立方米',mint,1436,z=39)


def s22():
    membrane59(3)


def s23():
    tag(803,143,'反求未知物的摩尔质量　·　测水的蒸气压',ice,1462,z=46)
    for i,(t,v) in enumerate([('已知','180 g 水　·　溶质 3.42 g'),('设降幅为','约 3.17 Pa　·　纯水约 3170 Pa'),('未知物的量','约 0.010 mol'),('质量 ÷ 物质的量','约 342 g/mol')]):
        y=258+112*i
        tag(357,y,t,mint,546,z=43)
        tag(1025,y,v,gold if i>1 else ice,913,1 if i<2 else cue(-4+i),47)
    tag(803,718,'25 ℃　·　非挥发、无缔合和解离　·　拉乌尔定律估算',gray,1461,z=38)


def s24():
    two59(4)


def s25():
    tag(800,150,'下一集　·　两种液体都能挥发',ice,1459,z=46)
    box(355,268,890,248,GLASS,17,5)
    box(362,393,876,115,GLASS,12,a=.35)
    for i in range(47):
        x=399+56*(i%15)+9*sin(g.T+i)
        y=(427+47*(i//15) if i<30 else 315+40*((i-30)//12))+9*cos(i+g.T)
        dot(x,y,13,gold if i%2 else blue)
    tag(482,582,'蓝色分压变了',blue,574,z=44)
    tag(1124,582,'金色分压呢？',gold,579,z=44)
    closing_note()


def poster():
    for i,x in enumerate([983,1381]):
        q=GRAPE if not i else gold
        box(x-172,294,344,306,GLASS,23,5)
        box(x-165,411,330,182,blue,18,a=.29)
        box(x-173,280,346,32,sheen(x-173,346),7)
        for j in range(19 if i else 10):
            dot(x-138+31*(j%10),474+63*(j//10),11,q)
        tag(x,657,'3.42 g',q,360,z=48)
        tag(x,351,'？',ice,213,z=58)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
