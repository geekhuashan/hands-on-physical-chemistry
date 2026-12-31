"""Episode 058 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def compare58(done=False):
    tag(803,143,'298.15 K　·　理想稀糖水　·　每轮补回 1 L',ice,1455,z=45)
    for j,x in enumerate([420,1178]):
        tag(x,239,['第一次抽半升','第二次抽半升'][j],mint,651,z=43)
        box(x-272,322,538,158,blue,28,a=.2)
        box(x-273,318,546,166,GLASS,27,5)
        for i in range(16//(1+j)):
            dot(x-226+63*(i%8)+8*sin(i+g.T*1.2),369+63*(i//8)+32*j+7*sin(g.T+i),13,gold)
        tag(x,562,['抽走 0.50 mmol 糖','抽走 0.25 mmol 糖'][j],gold,658,z=44)
        tag(x,663,'约 −1.72 kJ/mol' if done else '化学势变化　？',mint,682,cue(2) if done else 1,49)
    tag(803,733,'同温同压每次减半　·　模型内无有限下限' if done else '浓度再减半　·　化学势会降到头吗？',gray,1441,z=36)


def s01():
    compare58()


def cup58(x,n,v):
    path([(x-215,242),(x-215,561),(x+215,561),(x+215,242)],GLASS,5)
    y=557-v*265
    box(x-211,y,422,v*265,blue,3,a=.28)
    line(x-212,y,x+212,y,mint,4)
    for i in range(32):
        w=clamp(n*32-((i*13)%32))
        if w:
            dot(x-172+49*(i%8)+4*sin(i+g.T),y+v*(33+65*(i//8))+2*sin(i+g.T),9,gold,a=w)
    for i in range(11):
        line(x+218,557-26.5*i,x+247+(0 if i%5 else 13),557-26.5*i,ice,3)
    dash(x-237,292,x+274,292,ice)
    tag(x+296,266,'1 L',ice,139,z=36)


def s02():
    tag(805,147,'稀蔗糖水　·　同温同压　·　先混匀',ice,1442,z=45)
    cup58(466,1,1)
    tag(466,657,'起点　·　1 L　·　1 mmol 糖',gold,758,z=47)
    box(940,238,570,342,PAPER,12)
    for j,s in enumerate(['上册　§4.8','理想稀溶液中','任一组分的化学势','251–253 页']):
        tag(1224,299+j*76,s,navy if j in (0,3) else TEAL,532,z=43)
    tag(1210,661,'操作预告　·　抽半升再补水',mint,654,z=42)


def s03():
    tag(795,150,'体积由 1 L 减至 0.5 L　·　糖量用 mmol',ice,1462,z=44)
    for i,x in enumerate([261,606,970,1328]):
        tag(x,286,['轮次','开始','抽出','余下'][i],gray,324,z=42)
    line(121,344,1468,344,gray,3)
    for j in (0,1):
        for i,x in enumerate([261,606,970,1328]):
            tag(x,421+138*j,[['一','1.00','0.50','0.50'],['二','0.50','0.25','0.25']][j][i],gold if i==2 else ice,318,cue(0 if not j else 2,.52,.59),51)
    tag(798,697,'抽出的量不同　·　补回水后都只留一半',mint,1461,cue(3),43)


def drain58(n,d,r,t):
    amount,v,c=m.round58(n,.5,d,r)
    if r==0:v=round(v/(.004 if n<1 else .002))*(.004 if n<1 else .002)
    else:v=round(v,3)
    amount=n*v if r==0 else n/2
    c=amount/v
    tag(801,149,t,ice,1457,z=45)
    cup58(444,amount,v)
    tag(445,662,'黄色点数表示糖量',gold,688,z=41)
    for j,(q,val,unit,msg) in enumerate([(gold,amount,'mmol','余糖'),(mint,v,'L','体积'),(blue,c,'mmol/L','浓度')]):
        y=243+158*j
        tag(946,y,msg,ice,243,z=43)
        tag(1272,y,f'{val:.3f} {unit}',q,486,z=44)
        box(865,y+42,583,37,q,4,a=.14)
        box(865,y+42,583*val,37,q,5)
    tag(1158,707,'浓度 ＝ 糖量 ÷ 溶液体积',ice,729,z=40)


def s04():
    drain58(1,round(during(1,1),3),0,'第一轮　·　只抽混匀的糖水')


def s05():
    # Keep the final readings static throughout each numerical caption.
    start=g.playing[4][0]-.08
    span=g.playing[5][0]-start-.19
    if g.T>=start:
        p=clamp((g.T-start)/span)
        d=ease(p/.45)
        r=ease((p-.49)/.51)
        drain58(.5,d,r,'第二轮　·　先抽糖水再补水')
    else:
        drain58(1,1,during(1,2),'第一轮　·　只补清水')


def s06():
    tag(802,151,'另做一次　·　定温定压　·　固定水量',ice,1448,z=45)
    xy=graph(157,600,627,359,[(.38,'当前')],[],fs=36)
    tag(233,200,'吉布斯自由能',ice,433,z=40)
    tag(449,699,'糖的物质的量',ice,637,z=42)
    def y(v):return .13+.2*v+.51*v*v
    curve(xy,y,0,1,blue,6)
    x=.38
    v=.4-.385*during(1,3)
    b=(y(x+v)-y(x))/v
    line(*xy(.11,y(x)-b*.27),*xy(1,y(x)+b*.62),gold,5)
    for X in (x,x+v):point(*xy(X,y(X)),gold)
    tag(1163,290,'糖量增量趋于零',ice,694,z=45)
    tag(1163,411,'切线斜率',gold,642,z=55)
    tag(1163,532,'糖的化学势',mint,642,z=48)
    tag(1163,674,'只示斜率的含义',gray,635,z=37)


def vapor58(c):
    tag(798,144,'另换挥发性溶质 B　·　同温　·　气相近似理想',ice,1488,z=43)
    box(125,248,641,323,GLASS,25,4)
    box(130,409,631,157,blue,17,a=.26)
    line(126,409,767,409,GLASS,4)
    for j in range(2):
        for i in range(24):
            dot(175+76*(i%8)+6*cos(g.T+i),282+161*j+44*(i//8)+7*sin(g.T*1.5+i),10,blue if j else GRAPE,a=clamp(12*c-((7*i)%24)))
    tag(440,671,'气相空间相同　·　平衡后再读',ice,743,z=39)
    tag(1175,246,'B 的平衡分压',GRAPE,685,z=44)
    tag(1175,338,f'{m.pressure(c):.2f} Pa',GRAPE,677,z=53)
    tag(1175,471,'液相浓度',blue,619,z=43)
    tag(1175,555,f'{c:.2f} mmol/L',blue,672,z=51)
    tag(1182,664,'浓度标度　k ＝ 1000 Pa·L/mol',gray,718,z=38)


def s07():
    vapor58(2)


def s08():
    vapor58(round(2-during(1,2),2))


def s09():
    tag(802,152,'气液平衡　·　p(B) 为 B 的分压　·　k 是浓度标度的亨利常数',ice,1453,z=45)
    for i,(s,q) in enumerate([('液相化学势 ＝ 气相化学势',ice),('气相标准值 ＋ RT ln(p(B) / p°)',GRAPE),('亨利定律　p(B) ＝ k c',mint),('气相标准值 ＋ RT ln(k c / p°)',gold)]):
        tag(802,273+132*i,s,q,1432,cue([0,2,3,-1][i],.49,.56),52)


def s10():
    tag(799,156,'浓度标度　·　k 为亨利常数　·　c 与 c° 同单位',ice,1457,z=45)
    tag(801,281,'溶质化学势 ＝ 标准项 ＋ RT ln(c / c°)',ice,1455,z=53)
    box(139,383,617,248,GRAPE,22,4)
    box(839,383,617,248,gold,22,4)
    for j,(q,a,b) in enumerate([(GRAPE,'气相标准值','＋ RT ln(k c° / p°)'),(gold,'随浓度改变','RT ln(c / c°)')]):
        tag(445+700*j,452,a,q,582,z=44)
        tag(445+700*j,555,b,q,576,z=48)
    tag(800,713,'参考浓度 c° ＝ 1 mol/L',mint,1381,z=39)


def henry58(mode):
    tag(798,145,'图 4.6　·　换用液相摩尔分数　·　同温同压示意',ice,1473,z=44)
    xy=graph(189,589,693,364,[(0,'0'),(.5,'0.5'),(1,'1')],[(0,'0')],yi=0,yf=2.07,fs=35,grid=False)
    tag(195,200,'B 分压',GRAPE,295,z=38)
    tag(535,681,'溶质摩尔分数',ice,688,z=41)
    tag(178,689,'纯 A',ice,144,z=38)
    tag(865,689,'纯 B',ice,153,z=38)
    t=.21 if not mode else .21+.79*during(1,1) if mode==1 else 1
    a=.21 if mode<2 else 1
    curve(xy,lambda v:2*v,0,t,gold,6,dotted=True)
    curve(xy,m.actual,0,a,blue,6)
    if mode==0:
        j=.21*during(1,-1)
        point(*xy(j,m.actual(j)),blue,11)
    if mode:
        dash(*xy(1,0),*xy(1,2),gold)
        point(*xy(t,2*t),gold)
        tag(942,239,'R',gold,86,cue(2,.46,.56) if mode==1 else 1,44)
    if mode==2:
        point(*xy(1,1),blue)
        tag(942,417,'W',blue,89,z=43)
        dash(*xy(0,1),*xy(1,1),blue)
        curve(xy,lambda v:v,0,1,gray,3,.62,dotted=True)
    tag(1253,277,['稀端　·　亨利直线','R　·　外推至右端','R　·　假想标准态'][mode],gold,551,z=41)
    tag(1253,423,['实际曲线','实际曲线只画稀端','W　·　实际纯液'][mode],blue,568,z=42)
    tag(1253,578,['斜率接近','参照点的摩尔分数为 1','本例 R 高于 W'][mode],ice,538,z=44)
    if mode==2:tag(1250,671,'灰虚线为纯液端切线',gray,540,z=35)


def s11():
    henry58(0)


def s12():
    henry58(1)


def s13():
    henry58(2)


def s14():
    tag(799,144,'图 4.7　·　换标度要换参照　·　示意',ice,1464,z=45)
    for j,x in enumerate([166,927]):
        xy=graph(x,543,517,283,[(0,'0'),(1,'1')],[(0,'0')],xf=1.48,yi=0,yf=1.42,grid=False,fs=35)
        tag(x+237,209,['每千克溶剂','每升溶液'][j],mint,674,z=43)
        tag(x-65,303,'分压',ice,104,z=33)
        z=.93-.1*j
        curve(xy,lambda v:z*v/(1+.37*v),0,1.47,blue,6)
        curve(xy,lambda v:z*v,0,1.44,gold,5,dotted=True)
        guides(xy,1,z,gold)
        if cue(j+2)>.05:dot(*xy(1,z),16,gold,4,cue(j+2))
        tag(x+263,637,['m / (mol/kg)','c / (mol/L)'][j],ice,642,z=43)
    tag(800,726,'金点是亨利直线上的参照　·　蓝线为实际趋势',gold,1476,z=38)


def s15():
    tag(809,148,'回到蔗糖水　·　同温同压　·　浓度标度不变',ice,1454,z=44)
    for j,y in enumerate((287,422)):
        q=blue if j==0 else mint
        tag(312,y,['末态','初态'][j],q,361,z=48)
        tag(654,y,'标准项',ice,262,z=47)
        tag(1075,y,['＋ RT ln(c₂ / c°)','＋ RT ln(c₁ / c°)'][j],q,635,z=50)
        line(543,y+35,772,y-35,gold,6,cue(3))
    tag(794,613,'本轮末减初　·　Δμ ＝ RT ln(c₂ / c₁)',gold,1409,cue(-2,.5,.58),53)
    tag(800,712,'只比较糖　·　理想稀溶液',gray,1412,z=37)


def s16():
    tag(797,147,'同一杯蔗糖水　·　每轮补回 1 L',ice,1427,z=47)
    for i,x in enumerate([287,795,1303]):
        with layer(x,49,.69):cup58(0,.5**i,1)
        tag(x,559,['1 mmol/L','0.5 mmol/L','0.25 mmol/L'][i],ice,469,z=46)
        if i<2:
            arr(x+160,500,x+340,500,mint,5)
            tag(x+251,645,'× 0.5',mint,251,cue(1+i*2,.45,.5),45)
    tag(798,720,'末浓度 ÷ 本轮初浓度',gray,1413,z=38)


def log58(mode):
    fraction=.5 if mode==0 else .1
    c=[1.,fraction,fraction**2]
    h=4.2 if mode==0 else 13.
    tag(795,145,['回到两轮减半　·　298.15 K','另换抽法　·　每次抽九成　·　纵轴改量程','向稀端走　·　只画正浓度'][mode],ice,1445,z=45)
    yy=[m.delta(1,a)/1000 for a in c]
    left=.25 if mode==0 else .01
    xy=graph(201,591,689,312,[(v,f'{v:g}') for v in c] if mode==0 else [(0,'0'),(.1,'0.1'),(1,'1')],[(v,(f'{v:.2f}' if v else '0').replace('-','−')) for v in yy],yi=-h,yf=0,fs=34)
    tag(453,210,'累计化学势差 / (kJ/mol)',mint,783,z=38)
    tag(545,694,'糖浓度 / (mmol/L)',ice,724,z=41)
    curve(xy,lambda v:m.delta(1,v)/1000,left,1,blue,6)
    for j,v in enumerate(c):
        if j==2 and mode>0:
            X,Y=xy(v,yy[j])
            if mode==1:
                dot(X,Y,6,gold)
                line(X+7,Y,X+120,Y-48,gold,3)
                tag(X+304,Y-47,'0.010 mmol/L',gold,349,z=38)
            else:
                line(X+7,Y,X+110,Y-30,blue,3)
                tag(X+314,Y-32,'0.010 ＞ 0',blue,340,z=41)
        else:
            guides(xy,v,yy[j],gold)
    if mode==2:
        x=.01**during(1,2)
        dot(*xy(x,m.delta(1,x)/1000),10,ice,a=1-cue(3,.5,.51))
        arr(*xy(.0105,-11.25),*xy(.006,-12.83),blue,5)
        tag(1214,327,'浓度从正侧趋近 0',ice,607,z=45)
        tag(1214,467,'对数趋向负无穷',gold,598,z=46)
        tag(1214,620,'零浓度处没有取值',mint,602,z=41)
    else:
        for j in (1,2):
            X=937
            a=xy(0,yy[j-1])[1]
            b=xy(0,yy[j])[1]
            arr(X,a+8,X,b-8,mint,5)
            tag(1232,(a+b)/2,'约 −%.2f kJ/mol'%abs(yy[1]),mint,525,z=43)
        tag(1218,642,['两次各留一半','两次各留一成'][mode],gold,585,z=43)
        tag(1218,719,['末浓度 0.25 mmol/L','末浓度 0.010 mmol/L'][mode],ice,592,z=38)


def s17():
    log58(0)


def s18():
    log58(1)


def s19():
    log58(2)


def s20():
    compare58(True)


def s21():
    tag(791,147,'下一集　·　同温比较水的蒸气压',ice,1466,z=45)
    for j,x in enumerate([439,1164]):
        box(x-231,213,462,282,GLASS,14,4)
        box(x-224,359,448,129,blue,12,a=.31)
        for i in range(24):
            dot(x-186+53*(i%8),390+37*(i//8)+5*sin(i+g.T),11,gold if j and i==7 else blue)
        tag(x,282,'？',ice,181,z=67)
        tag(x,566,['纯水','稀糖水'][j],mint,573,z=45)
    closing_note()


def poster():
    with layer(1179,16,1.11):
        cup58(0,.5,1)
    tag(1192,718,'0.50 → 0.25 mmol/L',gold,624,z=46)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
