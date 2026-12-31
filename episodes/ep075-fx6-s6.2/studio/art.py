"""Episode 075 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def membrane75(x,y,u=0,d=0,push=False,a=1,show=True):
    """Schematic constant-area trials. Compare only initial fluxes."""
    with layer(x,y,a):
        box(-398,-153,796,306,'224761',21)
        for j in (0,1):
            mid=-192+384*j
            box(mid-184,-91,366,231,'255f74' if not j else '38678a',8)
            tag(mid,-121,'浓糖水' if not j else '淡糖水',ice,345,z=44)
            for k in range(12 if not j else 6):
                i=k%4 if not j else k%2
                h=k//4 if not j else k//2
                dot(mid-135+90*i+11*cos(g.T+k) if j==0 else mid-101+195*i+9*cos(g.T+k),[-70,-14,96][h]+9*sin(1.2*g.T+k),11,gold)
        for j in (0,1):line(-374+384*j,-91,-11+384*j,-91,ice,4)
        for i in range(9):box(-7,-144+33*i,14,25,GLASS,3)
        if d:
            line(109*d,40,-83*d,40,navy,23)
            line(109*d,40,-83*d,40,mint,12)
            poly([(-137*d,40),(-78*d,10),(-78*d,70)],navy)
            poly([(-130*d,40),(-83*d,16),(-83*d,64)],mint)
        if push:
            box(-376,-201,368,22,'c5d5e6',6)
            if u>0:
                for j in range(3):arr(-318+j*121,-213-33*u,-318+j*121,-208,red,6)
        if show:
            tag(-191,215,'水活度　0.98',gold,383,z=43)
            tag(196,215,'水活度　0.99',blue,383,z=43)


def watertrial75(i):
    tag(801,142,'教学模型　·　300 K　·　同压　·　只许水通过',ice,1456,z=46)
    d=0 if i==1 else int(cue(-1 if i==13 else 4,.48,.57)>.8)
    membrane75(520,420,d=d,a=1.01)
    tag(1305,284,'刚接通',ice,420,z=50)
    if i==1:
        tag(1291,434,'净流向？',mint,425,cue(2,.51,.68),53)
        tag(1271,595,'←　或　→',ice,434,cue(-1,.55,.73),56)
    else:
        tag(1280,411,'左侧水活度低',gold,507,cue(3,.52,.66),46)
        tag(1284,527,'水的化学势低',mint,511,cue(4,.51,.63),46)
        tag(1283,656,'水向左净流动',mint,515,cue(-1 if i==13 else 4,.49,.62),49)
    tag(519,723,'金点是糖　·　不能过膜　·　点数示意',gray,879,z=41)


def s01():
    watertrial75(1)


def s02():
    tag(802,142,'两相之间　·　能交换什么？',ice,1483,z=49)
    box(1000,229,508,461,PAPER,12)
    for j,z in enumerate(['上册 §6.2','多相系统平衡','的一般条件','359–361 页']):
        tag(1256,301+104*j,z,TEAL if j in [1,2] else navy,463,z=45)
    for i in (0,1):
        box(175+408*i,263,279,344,'275669' if not i else '2c4463',22)
        tag(314+408*i,433,'左' if not i else '右',ice,217,z=56)
    for j,(lab,q) in enumerate([('热',gold),('体积',mint),('物质',blue)]):
        tag(518,307+127*j,lab,q,137,cue(2,.73,.65-.4*j),43)
    tag(522,698,'先看隔膜允许什么',ice,826,cue(-1,.53,.61),47)


def s03():
    tag(805,143,'同一整体内部　·　先分开考察三个条件',ice,1466,z=47)
    for j,(a,b,q) in enumerate([('热量','热接触',gold),('体积','自由隔板',mint),('物质','组分通道',blue)]):
        x=359+445*j
        tag(x,269,b,q,410,z=48)
        box(x-156,355,312,137,'28415c',16)
        flow=sin(g.T*.96+j)
        if j==1:
            dx=82*flow
            box(x-150,363,150+dx,121,'235565',6)
            box(x+dx,363,150-dx,121,'2c4463',6)
            line(x+dx,355,x+dx,492,GLASS,17)
            arr(x+dx-59,421,x+dx-14,421,mint,6)
            arr(x+dx+59,421,x+dx+14,421,blue,6)
        else:
            line(x,356,x,491,GLASS,6)
            if j:dot(x+121*flow,422,17,q)
            else:arr(x-105*(1 if flow>0 else -1),422,x+105*(1 if flow>0 else -1),422,q,7)
        tag(x,576,a,q,385,z=50)
    tag(806,714,'各自条件下　·　一次只开一条路',ice,1436,cue(2,.49,.61),46)


def bottles75(i):
    tag(795,141,'换成油醋汁　·　只看传热　·　室温 293 K',ice,1490,z=46)
    for j in range(2):
        x=363+j*513
        bottle(x,605,.93,.73,True)
        box(x-90,393,180,49,gold,8,a=.83)
        tag(x,684,'283 K' if not j else '293 K',blue if not j else mint,433,z=54)
    if i==4:
        tag(1315,310,'分层静止',ice,395,z=45)
        tag(1306,443,'冷瓶差 10 K',gold,422,cue(3,.58,.67),48)
        tag(1305,570,'右瓶差 0 K',mint,411,cue(-1,.53,.65),48)
    if cue(2,.57,.71)>.56:
        arr(143,378,241,378,gold,7)
        tag(183,302,'热',gold,104,z=41)


def s04():
    bottles75(4)


def s05():
    tag(802,144,'试传入 10 J　·　小量近似　·　温度近似不变',ice,1468,z=46)
    tag(411,258,'冷瓶　283 K',blue,617,z=49)
    tag(1191,258,'房间　293 K',gold,611,z=49)
    arr(1007,363,585,363,mint,8)
    tag(797,311,'10 J',mint,329,z=45)
    for i,x in enumerate([411,1191]):
        tag(x,467,'+35.34 mJ/K' if i==0 else '−34.13 mJ/K',blue if not i else gold,680,cue(2,.51,.68),55)
        tag(x,560,'1000 × 10 ÷ 283' if not i else '−1000 × 10 ÷ 293',ice,636,cue(2,.52,.66),41)
    tag(797,708,'总熵变化　≈ +1.21 mJ/K',mint,1394,cue(-2,.52,.67),54)


def s06():
    tag(795,146,'试传热　·　小量近似　·　室温 293 K',ice,1465,z=47)
    xy=graph(215,614,690,318,[(0,'0'),(5,'5'),(10,'10')],[(0,'0'),(.6,'0.6'),(1.2,'1.2')],xi=0,xf=10,yi=-.14,yf=1.41,fs=39)
    tag(537,225,'总熵变化 / (mJ/K)',ice,725,z=43)
    tag(532,717,'试传入瓶内的热量 / J',ice,758,z=42)
    a=10*cue(1,3.0,.23)
    for j,q in enumerate([blue,mint]):
        end=m.heat(a,283+10*j)*1000
        line(*xy(0,0),*xy(a,end),q,6)
        point(*xy(a,end),q,12)
        tag(1240,304+127*j,'冷瓶 283 K' if not j else '等温瓶 293 K',q,508,z=46)
    tag(1236,575,'等温瓶　合计为零',mint,575,cue(2,.51,.67),46)
    tag(1241,706,'热平衡　左右同温',ice,652,cue(-1,.5,.64),45)


def panel75(i):
    tag(802,141,'换装置　·　等温气体　·　总容积固定　·　无摩擦无负载',ice,1502,z=44)
    same=i==9 and g.T>=g.playing[1][0]
    center=802+49*cue(1,.76,.1) if i==8 else 802
    for j in (0,1):
        start,end=(214,center-10) if j==0 else (center+10,1390)
        box(start,289,end-start,195,'235565' if not j else '2c4463',8)
        cols=5 if j or same else 6
        for k in range(4*cols):
            dot(start+(.5+k%cols)/cols*(end-start)+12*sin(k+g.T),329+(k//cols)*39+11*cos(k+g.T),9,mint if not j else blue)
    box(center-13,267,26,241,'cddbdf',6)
    if not same:
        tag(451,225,'初压 120 kPa',mint,604,z=48)
        tag(1143,225,'初压 100 kPa',blue,599,z=48)
    else:
        tag(449,225,'同压',mint,459,z=49)
        tag(1152,225,'同压',blue,459,z=49)
    if i==8:
        tag(804,220,'位移放大',gold,270,z=43)
        tag(453,560,'+1 mL　　−120 mJ',mint,630,cue(2,.52,.66),46)
        tag(1149,560,'−1 mL　　+100 mJ',blue,628,cue(3,.5,.64),46)
        tag(803,696,'合计一阶变化　ΔA ≈ −20 mJ',gold,1463,cue(-1,.46,.68),49)
    else:
        arr(center-(178 if same else 208),534,center-24,534,mint,8)
        arr(center+178,534,center+24,534,blue,8)
        tag(795,678,'松手时　隔板净受力往哪边？' if i==7 else '换成同压示意　·　隔板合力为零' if same else '看初态　·　左边推力更大',gold,1443,cue(-1,.55,.65) if i==7 else 1,49)


def s07():
    panel75(7)


def s08():
    panel75(8)


def s09():
    panel75(9)


def s10():
    tag(803,143,'恒温恒压　·　试移组分 B　·　粒子数仅作示意',ice,1476,z=47)
    transfer75(1)
    tag(804,710,'从右向左试移　dn ＞ 0',gold,1284,cue(-1,.48,.63),48)


def transfer75(sign,net=False):
    for i in range(2):
        x=409+i*787
        box(x-187,277,374,291,'265771' if i==0 else '304460',16)
        tag(x,221,'左相' if i==0 else '右相',mint if not i else blue,402,z=44)
        for j in range(12):
            dot(x-125+82*(j%4)+13*sin(j+g.T),342+80*(j//4)+16*cos(g.T+j),19,GLASS if j%3 else gold)
    if sign:
        q=mint if net else gold
        line(800+sign*162,422,800-sign*124,422,q,10)
        poly([(800-sign*163,422),(800-sign*119,402),(800-sign*119,442)],q)
    tag(801,340,'组分 B',gold,328,z=46)


def s11():
    tag(805,146,'同温同压　·　右到左　·　总自由能的一阶变化',ice,1480,z=46)
    tag(425,263,'左相收到组分 B',mint,546,z=48)
    tag(1175,263,'右相失去组分 B',blue,541,z=48)
    tag(428,409,'+ μ左 dn',mint,523,z=59)
    tag(1174,409,'− μ右 dn',blue,529,z=59)
    tag(804,562,'dG ＝ ( μ左 − μ右 ) dn',gold,1346,cue(3,.51,.69),56)
    tag(802,709,'μ　组分 B 的化学势　·　J/mol',ice,1459,cue(2,.56,.71),47)

def s12():
    tag(801,146,'恒温恒压　·　组分 B　·　换三种条件看净迁移',ice,1491,z=48)
    q=0 if g.T<g.playing[2][0] else 1 if g.T<g.playing[-2][0] else 2
    transfer75([1,-1,0][q],True)
    for j,z in enumerate((('化学势低','化学势高'),('化学势高','化学势低'),('化学势相等','化学势相等'))[q]):
        tag(408+787*j,641,z,ice,477,z=47)
    tag(795,729,['左减右为负　·　向左','左减右为正　·　向右','差值为零　·　无净迁移'][q],mint,1370,z=46)


def s13():
    watertrial75(13)


def s14():
    tag(799,142,'教学模型　·　300 K　·　同压　·　水的化学势差',ice,1471,z=46)
    tag(419,264,'左　0.98',gold,611,z=51)
    tag(1172,264,'右　0.99',blue,607,z=51)
    tag(793,379,'水活度　·　同压下比较左减右的差值',ice,1284,z=45)
    tag(798,528,'Δμ ＝ RT ln (0.98 / 0.99)',mint,1262,cue(2,.52,.59),56)
    tag(796,684,'≈ −25.32 J/mol　　水向左',gold,1327,cue(-1,.5,.67),51)


def s15():
    tag(798,142,'教学模型　·　改用承压膜　·　只透水　·　300 K',ice,1484,z=46)
    membrane75(520,464,1,push=True,a=.95)
    tag(1263,267,'给浓侧加压',gold,514,z=47)
    tag(1264,403,'固定组成',ice,473,cue(2,.51,.65),46)
    tag(1262,539,'水的化学势升高',mint,592,cue(3,.49,.61),47)
    tag(1268,684,'膜承受压力差',ice,515,cue(-1,.5,.65),46)


def pressure75(i):
    tag(802,143,'教学模型　·　300 K　·　水的偏摩尔体积近似恒定',ice,1491,z=45)
    xy=graph(223,605,702,334,[(0,'0'),(1,'1'),(2,'2')],[(v,str(v).replace('-','−')) for v in (-25,-10,0,10)],xi=0,xf=2,yi=-30,yf=14,fs=38)
    tag(479,212,'水的化学势差 / (J/mol)',ice,827,z=42)
    tag(531,714,'浓侧额外压力 / MPa',ice,792,z=43)
    line(*xy(0,0),*xy(2,0),ice,4)
    curve(xy,lambda z:m.jump(dp=z),0,2,blue,6)
    a=[1,m.stop(),2][i-16]
    x,y=xy(a,m.jump(dp=a))
    dash(x,y,x,605,gray,3)
    point(x,y,gold,14)
    if i==18:point(*xy(m.stop(),0),mint,11,True)
    tag(1252,223,'水活度 0.98 和 0.99',ice,581,z=45)
    tag(1258,319,['加 1 MPa','约 1.41 MPa','加 2 MPa'][i-16],gold,543,z=49)
    if i==16:
        tag(1254,409,'18 cm³/mol × 1 MPa',ice,581,cue(1,.41,.49),44)
        tag(1253,495,'加压增量　+18 J/mol',blue,634,cue(2,.5,.64),47)
    elif i==17:
        tag(1253,456,'按精确交点计算',ice,536,z=45)
    else:
        tag(1254,458,'糖仍被挡住',ice,537,cue(-1,.46,.64),44)
    tag(1254,584,['左减右　−7.32 J/mol','左减右　0 J/mol','左减右　+10.68 J/mol'][i-16],mint,657,cue(3 if i==16 else 2,.49,.67),46)
    tag(1258,699,['水向左　←','水无净流动','水向右　→'][i-16],mint,570,cue(-2,.49,.54),46)


def s16():
    pressure75(16)


def s17():
    pressure75(17)


def s18():
    pressure75(18)


def s19():
    tag(797,141,'回到一般条件　·　平面界面　·　无外载',ice,1498,z=46)
    for j,(s,v,q) in enumerate([('传热','各相温度相同',gold),('自由移动界面','各相压力相同',blue),('组分可自由转移','该组分化学势相同',mint)]):
        y=269+150*j
        a=cue(min(len(g.playing),[2,4,6][j]),.47,.7)
        tag(446,y,s,q,656,a,46)
        if a>.72:arr(694,y,851,y,gray,5)
        tag(1173,y,v,ice,663,a,47)
    tag(802,716,'有化学反应　·　另查反应平衡',gold,1432,cue(-1,.42,.63),43)


def s20():
    watertrial75(20)


def s21():
    tag(795,143,'下一集　·　纯水　·　三相平衡',ice,1423,z=49)
    box(187,224,509,350,'214768',24)
    box(195,401,493,166,'3c8aad',20)
    for j in range(14):dot(225+70*(j%7)+7*sin(1.6*g.T+j),258+71*(j//7)+21*cos(g.T+j),10,GLASS)
    for j in range(4):box(228+j*107,382+(j%2)*19,94,104,'bceaea',12)
    tag(440,532,'冰和水',ice,432,z=43)
    tag(1131,299,'冰　水　水蒸气',mint,621,z=51)
    tag(1134,491,'温度、压力能选几个？',gold,730,cue(-2,.51,.65),48)
    closing_note()


def poster():
    membrane75(1163,457,d=0,a=.81)
    tag(1164,709,'水往哪边走？',mint,617,z=49)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
