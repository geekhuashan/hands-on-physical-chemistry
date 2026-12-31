"""Episode 061 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def flask61(x,y,w,b,pressure=True):
    h=.68*w
    q=[mint,GRAPE][b]
    box(x-w*.5,y,w,h,GLASS,21,5)
    box(x-w*.5+6,y+h*.44,w-12,h*.56-8,q,12,a=.26)
    line(x-w*.5,y+h*.44,x+w*.5,y+h*.44,q,4)
    box(x-w*.5-3,y-9,w+6,27,sheen(x-w*.5-3,w+6),9)
    for j in range(40):
        u=sin(g.T+j)
        X=x+w*.044*((j%20)-9.5)
        dot(X+3*u,y+h*(.589+.252*(j//20))+.018*w*cos(g.T+j),w*.016,q)
    for j in range(4+4*b):
        dot(x+w*.108*((j+.5)-(4+4*b)/2)+4*sin(g.T+j),y+.241*h+12*cos(g.T+j),10,gold)
    for j in [0,1]:
        dot(x+w*(j-.5)*.44,y+h*(.448+.148*sin(g.T*2+j*3.14159265)),9,gold)
    if pressure:
        tag(x,y-64,f'{1+b:.1f} Pa',gold,411,z=53)
    tag(x,y+h+53,['基底甲','基底乙'][b]+'　·　香料 1%',q,624,z=45)


def duo61(state):
    tag(809,150,['298 K　·　同种香料　·　平衡分压　·　局部模型','298 K　·　局部模型　·　气液平衡与双向交换','298 K　·　纯香料 100 Pa　·　局部教学模型'][state],ice,1432,z=43)
    for i,x in enumerate([416,1188]):
        flask61(x,294,403,i)
        if state==2:tag(x,700,'活度因子　'+str(i+1),gold,564,z=47)
    if state<2:
        tag(808,709,'液相摩尔分数相同　·　分压为什么差一倍？' if not state else '双向穿过液面　·　无净传递　·　气相点数示意',ice,1475,z=43)


def s01():
    duo61(0)


def grid61(x,y,w,q):
    for j in range(20):
        for i in range(50):
            X=x+w*(i-24.5)/50
            Y=y+j*w/50
            dot(X,Y,3,q)
    for i in range(10):
        j=(2*i+1)
        X=x+w*((11*i+16)%50-24.5)/50
        Y=y+j*w/50
        dot(X,Y,6,gold)
        if i<10*during(2,2):
            dot(X,Y,10 if w<600 else 13,ice,2)


def s02():
    tag(800,143,'只数平衡后的液体　·　金色代表香料',ice,1448,z=46)
    for i,x in enumerate([358,997]):
        grid61(x,297,566,[mint,GRAPE][i])
        tag(x,584,'10 ÷ 1000 ＝ 1%',gold,572,cue(3,.51,.59),43)
    box(1306,232,274,347,PAPER,13)
    for i,t in enumerate(['上册 §4.11','活度与','活度因子','267–273 页']):
        tag(1442,298+71*i,t,navy if i in (0,3) else TEAL,252,z=37)
    tag(813,706,'左边基底甲　·　右边基底乙　·　同种香料',ice,1447,cue(-1),40)


def s03():
    tag(802,146,'同温同组成　·　先按理想预测，再看两瓶',ice,1469,z=45)
    for j,q in enumerate([mint,GRAPE]):
        Y=317+165*j
        v=1+j*during(3,3)
        tag(244,Y,['甲','乙'][j],q,264,z=51)
        box(378,Y-36,436*v,72,q,9)
        tag(1403,Y,f'{v:.2f} Pa',q,338,z=45)
    dash(814,235,814,579,ice,3)
    tag(815,631,'理想值　1 Pa',ice,629,z=43)
    tag(796,713,'两组教学模型　·　同一种香料，换底液',gray,1430,z=39)


def s04():
    duo61(1)


def s05():
    tag(802,143,'分子近邻示意　·　同种香料，周围液体不同',ice,1461,z=45)
    for j,x in enumerate([420,1179]):
        q=[mint,GRAPE][j]
        for i in range(6):
            a=i*3.14159265/3+.19*sin(g.T*.72)
            h=147+13*sin(g.T*1.6+i)
            X,Y=x+h*cos(a),405+h*sin(a)
            dash(x,405,X,Y,q,4)
            dot(X,Y,37,q)
        dot(x,405,44,gold)
        tag(x,665,['基底甲','基底乙'][j],q,488,z=47)
    tag(810,738,'相互作用和可用排布都能影响化学势',ice,1476,z=35)


def level61(ask):
    tag(804,151,'298 K　·　两瓶模型　·　各自平衡　·　理想蒸气',ice,1467,z=44)
    for j,x in enumerate([410,1182]):
        q=[mint,GRAPE][j]
        tag(x,237,['甲　1 Pa','乙　2 Pa'][j],q,602,z=46)
        Y=319-46.25*m.log((1+j)/100)
        if ask and cue(-1)>.04:dash(x-283,319,x+283,319,ice,3)
        emphasis=cue(2) if ask else cue(3)
        high=cue(1) if ask else cue(-2)
        line(x-285,Y,x-19,Y,q,4+5*emphasis)
        line(x+19,Y,x+285,Y,q,4+5*high)
        if ask and cue(-1)>.9:
            dash(x-135,Y-4,x-135,323,q,2)
        if not ask and j:
            if cue(-2)>.35:arr(x+180,Y+41,x+180,Y+8,gold,3)
        tag(x-155,598,'液相',q,274,z=40)
        tag(x+155,598,'气相',q,274,z=40)
    if ask:tag(795,327,'纯液',ice,152,cue(-1),36)
    tag(804,706,'以同温纯液为参照　·　化学势高度按对数比画' if ask else '高度示意化学势　·　同瓶两边一样高',ice,1450,z=45)


def s06():
    level61(False)


def s07():
    level61(True)


def s08():
    tag(808,150,'298 K　·　假设同温纯香料分压为 100 Pa',ice,1464,z=45)
    tag(810,288,'拉乌尔定律　·　理想预测',mint,1427,z=49)
    tag(801,403,'香料的摩尔分数  ×  纯液蒸气压',ice,1458,z=49)
    tag(805,544,'0.010 × 100 Pa ＝ 1.00 Pa',gold,1472,cue(-2,.45,.54),58)
    tag(811,696,'两瓶预测相同　·　液相香料都是 1%',gray,1437,z=41)


def matrix61(kind):
    tag(801,145,['活度 a　·　同温纯香料作参照','活度因子 γ　·　活度除以摩尔分数','两瓶模型　·　化学势相对纯液的差值'][kind],ice,1440,z=46)
    for j,x in enumerate([433,1165]):
        q=[mint,GRAPE][j]
        p,a,v,d=m.bottle(.010,1+j)
        tag(x,262,['基底甲','基底乙'][j],q,622,z=47)
        tag(x,384,[f'{p:.0f} Pa ÷ 100 Pa',f'{a:.3f} ÷ 0.010',f'RT ln {a:.3f}'][kind],ice,649,z=47)
        reveal=cue([4+j,3+j,1][kind],.47,.59)
        tag(x,502,[f'≈ {a:.3f}',f'＝ {j+1}',f'{v:.2f} kJ/mol'.replace('-','−')][kind],q,675,reveal,57)
    tag(806,644,['局部模型　·　理想蒸气　·　忽略液体压力修正','局部模型　·　理想分压乘以 γ','乙减甲　·　RT ln 2 ≈ +1.72 kJ/mol'][kind],gold,1451,cue(-1,.5,.59) if kind==2 else cue(-2,.44,.57),44)
    tag(801,729,'298 K　·　同种香料　·　纯液蒸气压 100 Pa',gray,1419,z=35)


def s09():
    matrix61(0)


def s10():
    matrix61(1)


def s11():
    tag(802,142,'乙瓶　·　局部模型　·　只数液相',ice,1446,z=44)
    grid61(620,268,862,GRAPE)
    tag(1305,343,'10 个香料分子',gold,538,cue(3,.45,.54),42)
    tag(1305,469,'1000 个分子',ice,503,z=42)
    line(1105,400,1507,400,ice,3)
    tag(1308,575,'仍占 1%',mint,468,z=50)
    tag(801,709,'组成 x ＝ 0.010　·　活度 a ＝ 0.020',ice,1439,z=45)


def s12():
    tag(801,151,'路易斯　·　把对数里的 x 换成 a',ice,1461,z=46)
    for j,y in enumerate([300,483]):
        q=[blue,mint][j]
        tag(294,y,['理想','非理想'][j],q,363,z=45)
        tag(934,y,'化学势 ＝ 纯液参照值 ＋ RT ln '+['x','a'][j],ice,1082,cue(2) if j else 1,47)
        if j and cue(2)>.3:
            arr(1348,343,1348,445,mint,4)
    tag(810,645,'a ＝ γ x　·　活度为正且无量纲',gold,1412,cue(2),46)
    tag(810,733,'同温同压　·　纯液作参照',gray,1440,z=35)


def s13():
    matrix61(2)


def s14():
    tag(801,143,'298 K　·　理想气体　·　1 Pa 为图上零点',ice,1420,z=44)
    xy=graph(164,593,751,329,[],[],grid=False)
    tag(387,217,'化学势增量 / (kJ/mol)',ice,648,z=37)
    tag(704,710,'分压 / Pa',ice,542,z=41)
    f=lambda p:m.RT*m.log(p)/4
    curve(xy,lambda u:f(u*4.2),1/4.2,4/4.2,mint,6)
    for v in [0,1,2,3]:
        tag(102,xy(0,v/4)[1],str(v),ice,85,z=35)
    for i in [1,2,3,4]:
        X,Y=xy(i/4.2,f(i))
        dash(X,Y,X,593,ice,2)
        tag(X,639,str(i),ice,115,z=37)
        point(X,Y,gold)
    for j,(u,v) in enumerate([(1,2),(2,4),(2,3)]):
        val=m.RT*m.log(v/u)
        tag(1222,316+119*j,f'{u} → {v}　 +{val:.2f} kJ/mol',gold if j<2 else blue,628,cue([2,3,-1][j],.5,.3),42)
    if g.T>=g.playing[-2][0]:
        p=2+during(-2,-1)
        tag(1226,673,'从 2 Pa 重来　·　只加 1 Pa',blue,638,z=36)
    else:
        p=1+during(2,2)+2*during(3,3)
    point(*xy(p/4.2,f(p)),ice,12)


def reference61(which):
    tag(801,147,['另设完整组成模型　·　纯液参照','同一示例模型　·　从无限稀端外推'][which],ice,1464,z=45)
    xy=graph(124,599,795,348,[],[],grid=False)
    tag(225,210,'分压 / Pa',ice,416,z=39)
    for j,p in enumerate([0,100,200]):
        tag(76,xy(0,p/222)[1],str(p),ice,99,z=34)
    for x in [0,.5,1]:
        tag(xy(x,0)[0],642,str(x),ice,143,z=36)
    tag(572,711,'液相摩尔分数',ice,761,z=38)
    f=lambda x:100*x*m.exp(m.log(2)*(1-x)**2)/222
    curve(xy,f,0,1,mint,6)
    dash(*xy(0,0),*xy(1,100/222),blue,4)
    if which:
        ext=.087+.913*during(2,2)
        dash(*xy(0,0),*xy(ext,200*ext/222),gold,5)
        point(*xy(ext,200*ext/222),gold)
    pos=.5+.5*during(1,-2) if not which else .215-.2149*during(3,-1)
    guides(xy,pos,f(pos),mint)
    point(*xy(pos,f(pos)),mint)
    tag(1226,280,['纯液 100 Pa','亨利斜率 200 Pa'][which],blue if not which else gold,623,z=44)
    tag(1226,366,'拉乌尔直线',blue,601,z=39)
    tag(1226,450,'绿色　·　示例分压',mint,601,z=39)
    tag(1226,536,['接近纯液','趋向无限稀'][which],ice,632,z=43)
    tag(1226,652,'活度因子趋近 1',mint,634,cue(-2),47)


def s15():
    reference61(0)


def s16():
    reference61(1)


def s17():
    tag(804,149,'溶质活度　·　不同标度，各用各的因子',ice,1449,z=45)
    for i,y in enumerate([266,405,543]):
        q=[mint,blue,gold][i]
        tag(294,y,['摩尔分数','每千克溶剂','每升溶液'][i],q,452,z=43)
        tag(772,y,['x','m / m°','c / c°'][i],ice,444,1 if not i else cue(i,.4,.49),51)
        tag(1228,y,['本身无量纲','m° ＝ 1 mol/kg','c° ＝ 1 mol/L'][i],q,631,1 if not i else cue(i,.4,.52),44)
    tag(798,690,'最后乘上对应的活度因子',ice,1438,cue(-1),45)


def s18():
    tag(806,142,'同一模型　·　298 K　·　纯液标准项设为零点',ice,1480,z=44)
    tag(814,251,'回到摩尔分数　·　200 Pa ÷ 100 Pa ＝ 2',gray,1388,z=39)
    for j,y in enumerate([395,544]):
        q=[blue,gold][j]
        tag(279,y,['纯液标度','亨利标度'][j],q,393,z=45)
        tag(963,y,['0 ＋ RT ln a','RT ln 2 ＋ RT ln(a / 2)'][j],ice,936,cue(2) if j else 1,47)
        if j and cue(3)>.4:
            line(698,y+36,885,y+36,gold,4)
            line(1122,y+36,1253,y+36,mint,4)
    tag(805,701,'同一个化学势　·　a 表示纯液标度的活度',mint,1450,cue(-2),45)


def s19():
    tag(801,147,'另换水溶液　·　从溶剂求活度',ice,1444,z=45)
    for j,x in enumerate([428,1169]):
        q=[blue,mint][j]
        tag(x,245,['同温蒸气压法','定压初冻点法'][j],q,682,z=46)
        box(x-191,351,382,187,GLASS,16,4)
        box(x-181,449,362,80,blue,9,a=.36)
        if not j:
            for i in range(9):
                dot(x-137+33*i,400+11*sin(i+g.T),9,blue)
        else:
            for i in range(10):
                dot(x-141+31*i,431,14,ice,a=cue(-2))
        tag(x,641,['量水蒸气的分压','只析出纯冰'][j],q,673,z=45)
    tag(805,735,'两种方法都看同一种溶剂',gray,1447,z=36)


def s20():
    tag(804,145,'等温等压　·　双液系　·　借用上一集的关系',ice,1444,z=43)
    xy=graph(142,588,756,331,[],[],grid=False)
    tag(354,206,'活度因子的对数',ice,607,z=38)
    end=.08+.92*during(1,-2)
    for i,q in enumerate([blue,mint]):
        f=lambda x:.82*(x if i else 1-x)**2
        curve(xy,f,0,end,q,6)
        point(*xy(end,f(end)),q)
        tag(1232,288+i*96,['蓝色　·　香料','绿色　·　基底'][i],q,626,z=43)
    tag(1252,514,'需要沿途数据',ice,594,z=46)
    tag(1251,618,'还要边界值',gold,590,z=46)
    tag(543,652,'香料摩尔分数　·　0 → 1',ice,672,z=42)
    tag(795,734,'两线取自完整组成模型　·　各自纯端归一',gray,1468,z=36)


def s21():
    duo61(2)


def s22():
    tag(806,144,'下一集　·　水的活度因子靠近 1 就够了吗？',ice,1443,z=46)
    for j,x in enumerate([426,1172]):
        box(x-206,308,412,208,GLASS,17,5)
        box(x-196,405,392,103,blue,9,a=.38)
        if j:
            for i in range(21):
                dot(x-153+52*(i%7)+5*sin(i+g.T),426+32*(i//7)+4*cos(i+g.T),11,gold)
        tag(x,240,['同温纯水','糖浆'][j],mint,526,z=44)
        tag(x,598,['1','接近 1'][j],ice,498,z=48)
    closing_note()


def poster():
    for j,x in enumerate([978,1380]):
        flask61(x,311,348,j)
    tag(1194,684,'分压读数　·　教学模型',ice,648,z=40)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
