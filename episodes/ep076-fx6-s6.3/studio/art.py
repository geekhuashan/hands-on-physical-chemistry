"""Episode 076 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def tank76(x,y,s=1,ice_g=30,heat=0):
    """Piston displacement qualitative. Ice patch tracks the condensed mass."""
    with layer(x,y,s):
        box(-208,-152,416,310,'20415a',18)
        box(-196,2,392,144,'3882a8',10)
        for i in range(14):
            cx=-163+54*(i%7)+10*sin(i+1.5*g.T)
            cy=-98+53*(i//7)+13*cos(2.2*g.T+i)
            dot(cx,cy,8,GLASS)
        line(-197,2,197,2,'93dce5',4)
        box(-203,-165,406,27,'b6c9cf',7)
        box(-27,-194,54,31,'c6d4df',4)
        if ice_g>0:
            z=(ice_g/30)**.5
            with layer(-19,2,z):
                box(-101,-10,202,103,'cbf0fc',11)
                for j in range(5):
                    for i in range(2):
                        dot(-74+j*37,20+41*i,8,'80b9d5')
        if heat:
            for j in (-1,0,1):flow(78*j,214,78*j,164,gold,heat,5,2)


def s01():
    tag(799,146,'同温同压起步　·　密闭纯水　·　没有空气',ice,1484,z=47)
    for j in range(2):
        x=438+727*j
        tank76(x,431,.94,0 if j else 30,cue(5,.78,.76))
        tag(x,687,'冰、液态水、水蒸气' if not j else '液态水、水蒸气',mint if not j else gold,685,z=47)
    tag(798,370,'哪一缸',ice,305,cue(-1,.47,.77),47)
    tag(798,451,'能升温？',gold,311,cue(-1,.47,.77),47)


def s02():
    tag(800,145,'同一个起点　·　缸顶活塞可调',ice,1445,z=49)
    box(963,231,491,409,PAPER,16)
    for j,k in enumerate(('上册　§6.3','相　律','361–365 页')):
        tag(1209,315+121*j,k,TEAL if j==1 else navy,420,z=53 if j==1 else 45)
    tank76(496,430,1.06,30)
    tag(494,698,'有冰时，温度和压力都能变吗？',gold,854,cue(2,.49,.67),47)


def s03():
    tag(798,147,'普通水　·　调节外压　·　忽略重力和界面弯曲',ice,1495,z=45)
    for j in (0,1):
        x=432+j*742
        tank76(x,423,.87,0 if j else 30)
        tag(x,647,'0.01 ℃　　约 612 Pa',mint if not j else gold,658,z=49)
    tag(803,732,'IAPWS 饱和压力式　·　各取平衡态　·　供热量不必相同',ice,1481,z=42)


def plot76(t=None,show=False,track=False):
    xy=graph(225,594,661,311,[(.01,'0.01'),(5,'5'),(10,'10')],[(600,'600'),(900,'900'),(1200,'1200')],xi=-.55,xf=10.65,yi=535,yf=1300,fs=38)
    tag(457,216,'纯水　压力 / Pa',ice,743,z=43)
    tag(566,703,'温度 / ℃',ice,657,z=43)
    if show:curve(xy,m.psat,.01,10,blue,6)
    if t is not None:
        tx,px=m.right(t)
        x,y=xy(tx,px)
        dash(x,y,x,594,gray,3)
        dash(225,y,x,y,gray,3)
        point(x,y,gold,13)
    if track:point(*xy(.01,m.psat(.01)),mint,13)


def s04():
    tag(806,142,'左缸三相　·　蒸气质量固定　·　质量为假设值',ice,1480,z=46)
    a=cue(2,2.51,.05)
    n,water,t,p=m.left(a)
    tank76(453,427,1.0,n,1-a)
    tag(445,694,'冰 %d g　 液体 %d g'%(round(n),100-round(n)),mint,708,z=47)
    tag(1144,253,'普通水　·　三相点',mint,698,z=48)
    tag(1144,327,'IAPWS 饱和压力式',gray,673,z=41)
    tag(1142,425,'0.01 ℃',ice,564,z=66)
    tag(1143,532,'约 612 Pa',gold,649,z=62)
    tag(1139,686,'冰 30 g → 10 g',ice,683,cue(2,.48,.67),46)


def s05():
    tag(803,144,'放大看冰晶边缘　·　水分子位置示意',ice,1482,z=47)
    box(176,245,510,355,'21536b',14)
    box(920,245,510,355,'284368',14)
    for j in range(12):
        x=246+119*(j%4)
        y=294+109*(j//4)
        a=clamp((cue(2,5.3,.65)*1.39-.096*(j//4))) if j%4>1 else 0
        xx=1000+(j%4-2)*85+21*cos(g.T+j)
        yy=y+19*sin(g.T*1.4+j)
        dot(mix(x,xx,a),mix(y,yy,a),24,mint)
    for j in range(6):
        dot(1227+99*(j%2)+20*cos(g.T+j),308+111*(j//2)+22*sin(1.3*g.T+j),24,blue)
    tag(418,693,'有序的冰晶',ice,579,z=49)
    tag(1173,693,'流动的水',blue,552,z=49)


def s06():
    tag(802,143,'右缸液气共存　·　从 0.01 ℃ 升到 10 ℃',ice,1460,z=46)
    t=cue(2,1.61,.21)
    plot76(t,True)
    c,p=m.right(t)
    tag(1238,269,f'{c:.2f} ℃',gold,592,z=49)
    if g.T>=g.playing[2][0]:
        line(1063,325,1413,325,gold,4,1-cue(4,.48,.55))
    tag(1239,397,f'约 {p:.0f} Pa',ice,606,z=54)
    if cue(4,.67,.66)>.5:line(1063,446,1413,446,gold,4)
    tag(1240,537,'液体与蒸气平衡',blue,581,z=45)
    tag(1237,695,'IAPWS　饱和压力式',gray,648,z=40)


def s07():
    tag(803,143,'两缸叠在同一张图　·　都是平衡状态',ice,1468,z=46)
    t=cue(3,2.64,.8)
    plot76(t if t>.035 else None,True,True)
    tag(1243,269,'左缸　三相共存',mint,625,z=46)
    tag(1245,378,'只能停在一个点',ice,601,z=46)
    tag(1242,509,'右缸　液气共存',gold,642,cue(3,.51,.69),46)
    tag(1245,610,'沿共存线走',ice,618,cue(3,.52,.67),46)
    tag(1244,713,'IAPWS　饱和压力式',gray,638,z=39)


def s08():
    tag(801,140,'一般体系　·　候选变量未必都能独立调节',ice,1470,z=49)
    for j,(z,q) in enumerate([('温度',gold),('压力',blue),('组成',mint)]):
        x=367+436*j
        box(x-168,261,336,179,'26435c',18)
        tag(x,346,z,q,321,z=59)
        line(x-123,517,x+123,517,gray,7)
        dot(x+94*sin(pi*(g.T-3*j)/2.95) if 3*j<g.T<3*j+2.95 else x,517,17,q)
    tag(800,699,'自由度　·　保持相平衡时独立可调的强度变量数',ice,1475,cue(1,.44,.68),45)


def s09():
    tag(798,145,'第一步　·　先数变量　·　只看纯水',ice,1467,z=47)
    for j,v in enumerate(('冰','液态水','水蒸气')):
        yy=286+133*j
        tag(342,yy,v,ice,372,z=49)
        line(495,yy,611,yy,gray,4)
    line(611,286,611,552,gray,4)
    for k,q in enumerate((gold,mint)):
        y=337+167*k
        line(611,y,773,y,q,4)
        box(776,y-63,563,126,'264462',14)
        tag(1058,y,'一个公共温度' if not k else '一个公共压力',q,525,z=49)
    tag(795,708,'合起来　·　温度和压力只占 2 格',ice,1434,cue(-1,.48,.6),49)


def s10():
    tag(802,145,'每一相　·　摩尔分数之和等于 1',ice,1443,z=48)
    pure=g.T>=g.playing[-2][0]
    tag(804,272,'换回纯水　·　每相只有一种物质' if pure else '先假设两种物质混成一相',mint if pure else ice,1390,z=49)
    box(224,375,1152,142,'238779',15)
    if not pure:
        box(224,375,345.6,142,'ad692f',15)
        tag(391,443,'甲　0.30',ice,317,z=47)
        tag(966,443,'乙　0.70',ice,602,z=47)
    else:tag(802,443,'水　1.00',ice,664,z=51)
    tag(801,673,'每相组成　·　独立填 0 格' if pure else '这一相　·　独立填 1 格',ice,1298,z=49)

def compare76(i):
    tag(804,144,'纯水　·　每条实线表示一条独立等式',ice,1479,z=47)
    for j,(x,y,w,q) in enumerate([(392,300,'冰',mint),(802,562,'液态水',ice),(1210,300,'水蒸气',blue)]):
        box(x-164,y-60,328,120,'254462',17)
        tag(x,y,'μ　'+w,q,306,z=50)
    a=1 if i==12 else cue(-2,.61,.78)
    b=1 if i==12 else cue(-1,.61,.78)
    if a>.01:line(456,371,453+257*a,370+119*a,mint,7)
    if b>.01:line(1137,371,1141-257*b,370+119*b,blue,7)
    if i==12:
        if g.T>=g.playing[2][0]:
            dash(571,300,1033,300,gold,5)
            tag(807,244,'自动相等',gold,389,z=44)
        else:
            tag(807,278,'还要再比吗？',gold,404,z=46)
    tag(801,713,'第三条可以推出　·　仍是两条' if i==12 and g.T>=g.playing[2][0] else 'μ 表示水在该相的化学势',ice,1377,z=48)


def s11():
    compare76(11)


def s12():
    compare76(12)


def s13():
    tag(804,144,'纯水　·　变量个数减去独立等式数',ice,1467,z=48)
    for j,(label,q,eq) in enumerate([('冰、水、水蒸气',mint,2),('只有水和蒸气',gold,1)]):
        y=381+195*j
        a=1 if not j else cue(-3,.44,.62)
        tag(380,y,label,q,545,a,49)
        for x,k in zip([806,927,1053,1171,1289],['2','−',str(eq),'＝',str(2-eq)]):
            tag(x,y,k,q,99,a,58)
    for x,l in ((806,'变量'),(1053,'等式'),(1289,'自由度')):
        tag(x,249,l,ice,259,z=41)
    line(139,478,1459,478,gray,2)
    tag(804,716,'多一个相　·　多一个独立等式',ice,1424,cue(-1,.53,.69),45)


def s14():
    tag(799,142,'换到纯水单液相区　·　局部示意　·　远离相界',ice,1479,z=44)
    box(260,263,675,343,'224f64',11)
    arr(260,606,969,606,ice,5)
    arr(260,606,260,209,ice,5)
    tag(164,241,'压力',ice,183,z=45)
    tag(856,669,'温度',ice,234,z=46)
    tag(431,338,'液态水',blue,299,z=49)
    x=484+265*cue(2,1.62,.1)
    y=521-176*cue(3,1.53,.1)
    line(484,521,x,521,gold,6)
    if y<520.8:line(749,521,749,y,mint,6)
    point(x,y,ice,14)
    tag(1261,320,'先改温度',gold,452,cue(2,.48,.67),48)
    tag(1261,476,'再改压力',mint,452,cue(3,.47,.68),48)
    tag(1257,646,'自由度　2',ice,469,cue(-1,.46,.64),51)


def s15():
    tag(805,144,'纯水　·　组分数相同　·　温压图局部示意',ice,1490,z=45)
    for j,(q,z) in enumerate([(mint,'三相 · 点'),(gold,'两相 · 线'),(blue,'单相 · 面')]):
        x=359+444*j
        tag(x,262,z,q,418,z=47)
        arr(x-155,544,x+160,544,gray,4)
        arr(x-155,544,x-155,332,gray,4)
        if not j:point(x,432,q,18)
        elif j==1:path([(x-119+248*u,514-119*u-40*u*u) for u in [k/56 for k in range(57)]],q,7)
        else:box(x-132,354,267,169,'226190',10)
        tag(x,628,'自由度　'+str(j),q,411,cue(2,.58,.67),45)
    tag(806,724,'横轴温度　·　纵轴压力',gray,1405,z=41)


def s16():
    tag(804,142,'吉布斯相律　·　外界因素只有温度和压力',ice,1469,z=47)
    for x,v,n,q,j in [(234,'f','自由度',mint,2),(631,'C','独立组分数',gold,2),(1009,'Φ','相数',blue,3),(1370,'2','温度与压力',ice,4)]:
        bright=cue(j+1,.49,.61)
        tag(x,364,v,q if bright>.48 else ice,210,z=86)
        tag(x,512,n,q,355,.54+.46*bright,46)
    for x,v,j in [(428,'＝',2),(815,'−',3),(1197,'＋',4)]:
        tag(x,363,v,ice,121,z=65)
    tag(801,697,'温度和压力提供 2 项　·　相律只给出数目',ice,1486,cue(-1,.52,.61),44)


def sweet76(i):
    tag(803,144,'糖水和糖晶　·　不计气相　·　无反应　·　同一晶型',ice,1482,z=44)
    beaker(457,607,1.26,.85,0,'51a6c3')
    for j in range(3):
        sugar(379+j*76,567,.31)
    tag(450,707,'饱和糖水和纯糖',ice,647,z=48)
    if i==17:
        tag(1137,279,'水与糖　　C ＝ 2',gold,689,cue(3,.52,.71),49)
        tag(1139,453,'固和液　　Φ ＝ 2',blue,692,cue(4,.53,.69),49)
        tag(1133,646,'f ＝ 2 − 2 ＋ 2 ＝ 2',mint,813,cue(-1,.52,.72),52)
    else:
        tag(1141,250,'已定压力　还剩 1 个',ice,754,z=47)
        tag(1145,381,'再定温度　还剩 0 个',ice,746,cue(3,.49,.61),47)
        tag(1141,510,'饱和浓度固定',blue,705,cue(4,.49,.61),49)
        t=cue(-2,1.27,.65)
        if t>0:
            sugar(455,mix(249,529,t),.31)
            tag(1137,654,'改变晶体的量',gold,695,cue(-1,.54,.67),48)


def s17():
    sweet76(17)


def s18():
    sweet76(18)


def s19():
    tag(798,144,'回到两缸纯水　·　各自平衡　·　外压可调',ice,1493,z=46)
    for j in range(2):
        x=430+j*737
        tank76(x,390,.74,0 if j else 10)
        tag(x,578,'冰、水、蒸气都在' if not j else '只有水和蒸气',mint if not j else gold,676,z=46)
        tag(x,694,'一个也不能选' if not j else '沿共存线任选一个',ice,703,cue(-2 if not j else 3,.54,.7),48)


def s20():
    tag(805,143,'下一集　·　纯水的固液平衡',ice,1478,z=49)
    box(189,340,498,227,'27658a',17)
    box(329,355,196,175,'bce6ef',22)
    tag(430,445,'冰',navy,131,z=57)
    box(187,303,502,28,GLASS,8)
    for x in (267,437,609):arr(x,209,x,290,gold,7)
    tag(1132,318,'压力增大',gold,561,z=54)
    tag(1134,479,'熔点升高还是降低？',ice,748,cue(3,.53,.66),50)
    closing_note()


def poster():
    tank76(1153,424,1.15,30)
    tag(1151,692,'三相共存　·　没有空气',mint,717,z=46)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
