"""Episode 063 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def jar63(x,y,w,oil=10,water=14,amount=0):
    h=.615*w
    cap=h*.01*oil
    box(x-w/2,y,w,h*1.46,GLASS,17,5)
    box(x-w/2+5,y+.42*h,w-10,h,blue,0,a=.27)
    box(x-w/2+5,y+.42*h-cap,w-10,cap,gold,0,a=.65)
    line(x-w/2+4,y+.42*h,x+w/2-4,y+.42*h,mint,3)
    box(x-w/2-4,y-9,w+8,20,sheen(x-w/2-4,w+8),7)
    for i in range(14):
        a=clamp(water-i)
        if a>0:
            dot(x+(i%7-3)*w*.131+4*sin(g.T+i),y+h*(.69+i//7*.43)+4*cos(g.T+i),w*.028*sqrt(a),mint)
    for j in range(7):
        a=clamp(amount-j)
        if a>0:
            dot(x+(j-3)*w*.127+4*cos(g.T+j),y+.42*h-.5*cap,min(w*.024,cap*.39)*sqrt(a),gold)


def two63(end):
    tag(800,147,'橙香模型　·　每瓶 100 mL 水　·　油总共各 20 mL',ice,1490,z=46)
    for i,x in enumerate([422,1178]):
        left=m.left(20,i+1)
        jar63(x,224,365,0,left)
        tag(x,619,f'水中余 {left:.2f} μmol',mint,668,z=53)
        tag(x,712,['一次加完','分两轮，中途换油'][i] if end else ['一次还是两次？','一次还是两次？'][i],gold,626,z=44)
    if end:
        tag(800,355,'余量少',ice,307,cue(3),46)
        tag(800,448,f'{m.compare():.2f}%',gold,332,cue(4,.48,.52),59)
        tag(800,526,'相对左瓶',ice,307,cue(4,.48,.52),35)


def s01():
    two63(False)


def s02():
    tag(798,149,'模型　·　同一种橙香分子　·　各取 100 mL 水',ice,1493,z=46)
    for x in [328,801]:
        jar63(x,237,339,0,14)
        tag(x,607,'14 μmol',mint,441,cue(-2,.46,.68),54)
    box(1056,232,461,380,PAPER,12)
    for i,t in enumerate(['上册 §4.13','分配定律','两液相中的分配','276–279 页']):
        tag(1286,308+80*i,t,TEAL if 0<i<3 else navy,439,z=43)
    tag(805,714,'14 μmol ÷ 0.100 L ＝ 140 μmol/L',ice,1476,cue(-1,.48,.61),53)


def s03():
    tag(803,145,'同温同压　·　两层体积不变　·　忽略气相',ice,1482,z=47)
    f=cue(-1,1.63,1.81)
    jar63(438,208,490,10*f,14)
    tag(1127,291,'另取一瓶试一试',ice,701,z=47)
    tag(1127,433,'100 mL 橙皮水',blue,701,z=52)
    tag(1127,559,'＋ 10 mL 新油',gold,701,f,53)
    tag(803,721,'模型　·　不反应　·　两种液体几乎互不相溶',ice,1471,z=44)


def s04():
    tag(805,150,'模型小试　·　10 mL 油　·　100 mL 水　·　分层和平衡',ice,1468,z=46)
    u=cue(4,1.92,1.95)
    x=467
    box(210,224,514,412,GLASS,18,4)
    box(218,304,498,323,blue,5,a=.26)
    box(218,304-32*u,498,32*u,gold,1,a=.52)
    for j in range(32):
        dot(x+215*cos(2.72*j),mix(337+(j%11)*25+11*sin(j+g.T),288,u),12*(1-u),gold)
    tag(1147,319,'小油珠聚成一层',gold,706,z=49)
    tag(1147,465,'水里还剩多少？',mint,712,cue(-2),51)
    tag(1137,592,'？ μmol/L',ice,703,cue(-2),58)
    tag(801,715,'看到界面　·　能判断已达到平衡吗？',ice,1481,z=47)


def s05():
    tag(800,144,'模型小试　·　10 mL 油　·　两层浓度　μmol/L',ice,1478,z=47)
    u=cue(-2,3.1,3.36)
    w,o=m.path_to_equilibrium(10,u)
    jar63(369,253,426,10,w*.1,o*.01)
    for j,q in enumerate([w,o]):
        c=[blue,gold][j]
        y=304+186*j
        tag(790,y,['水','油'][j],c,149,z=50)
        bar(857,y-25,469,50,q/400,c)
        tag(1432,y,f'{q:.0f}',c,185,z=51)
    tag(1097,629,'平衡　·　油是水的 4 倍',mint,818,cue(-1,.47,.72),49)
    tag(804,718,'同一浓度标度　·　点的面积示意物质的量',ice,1472,z=39)


def s06():
    tag(804,151,'模型小试　·　平衡　·　浓度乘体积',ice,1468,z=48)
    for i,x in enumerate([422,1179]):
        c=[blue,gold][i]
        tag(x,270,['水层　100 μmol/L','油层　400 μmol/L'][i],c,657,z=49)
        for j in range(10 if not i else 1):
            box(x+(j-(4.5 if not i else 0))*53-23,355,46,70,c,5,a=.8)
        tag(x,518,['× 0.100 L','× 0.010 L'][i],ice,624,z=49)
        tag(x,629,['10 μmol','4 μmol'][i],c,663,cue(3+i,.49,.59),56)
    tag(807,725,'每格 10 mL　·　合计仍是 14 μmol',mint,1462,cue(-1),44)


def s07():
    tag(799,145,'过界示意　·　箭头越长，单位时间通过得越多',ice,1466,z=46)
    box(181,224,1232,202,gold,9,a=.19)
    box(181,426,1232,208,blue,9,a=.24)
    line(181,426,1413,426,mint,4)
    tag(331,316,'油',gold,151,z=58)
    tag(331,533,'水',blue,151,z=58)
    u=cue(-2,1.85,1.98)
    for i,x in enumerate([666,963]):
        d=[-1,1][i]
        q=ice
        h=126+(1-u)*[56,-67][i]
        arr(x,426-h*d,x,426+h*d,q,7)
        for j in range(3):
            y=426+(2*(((.58*g.T + (1 if not i else -1)*.29*min(g.T,8))+j/3)%1)-1)*h*d
            dot(x+64,y,10,mint)
    tag(1288,332,'双向',ice,217,z=42)
    tag(1288,521,'过界',ice,217,z=42)
    tag(800,710,'平衡　·　单位时间双向通过的量相等',mint,1480,u,46)


def s08():
    tag(805,147,'模型小试　·　定温定压　·　两条横线的高度代表化学势',ice,1468,z=46)
    u=cue(-2,3,3.2)
    # Remaining concentration in water is the common reference at equilibrium.
    w=130-30*u
    o=(140-w)*10
    for i,x in enumerate([418,1181]):
        v=log([w/100,o/400][i])
        y=344-152*v
        c=[blue,gold][i]
        tag(x,230,['水中的化学势','油中的化学势'][i],c,655,z=44)
        line(x-232,y,x+232,y,c,9)
        dot(x,y,13,c)
        tag(x,y+65,f'{[w,o][i]:.0f} μmol/L',c,645,z=43)
    dash(171,344,1422,344,ice,2)
    if u<.999:
        arr(679,344-152*log(w/100),933,344-152*log(o/400),mint,6)
    tag(804,715,'等高　·　无净转移' if u>.999 else '从水到油　·　体系自由能下降',mint,1440,z=47)


def reference63(eq):
    tag(804,144,('追到等高　·　' if eq else '等浓度对照　·　')+'水相 100 μmol/L 时化学势作零点',ice,1491,z=46)
    xy=graph(224,598,780,339,[(0,'0'),(log(4),'ln 4')],[(0,'0'),(-log(4),'−ln 4'),(log(4),'ln 4')],xi=-.41,xf=1.76,yi=-1.83,yf=1.87,fs=36)
    for i,c in enumerate([blue,gold]):
        curve(xy,lambda z:z-i*log(4),-.36,1.69,c,6)
        p=log(4)*cue(3,2.39,2.59) if eq and i else 0
        point(*xy(p,p-i*log(4)),c,13)
    tag(594,704,'ln [浓度 / (100 μmol/L)]',ice,941,z=41)
    tag(434,215,'纵轴　Δμ / RT',ice,743,z=38)
    tag(1271,237,'蓝线　水相',blue,449,z=45)
    tag(1271,339,'金线　油相',gold,449,z=45)
    if eq:
        dash(*xy(0,0),*xy(log(4),0),mint,4)
        dash(*xy(log(4),0),*xy(log(4),-1.83),gold,3)
    tag(1271,485,'水　100 μmol/L',ice,520,z=45)
    tag(1271,580,f'油　{100*exp(p):.0f} μmol/L',gold,531,z=44)
    tag(1271,697,'平衡浓度比 D ＝ 4' if eq else '图上间隔　ln 4',mint,560,cue(-2,.5,.64) if eq else cue(2),44)


def s09():
    reference63(False)


def s10():
    reference63(True)


def xy63():
    return graph(206,601,865,355,[(i,str(i)) for i in [0,40,80,120,140]],[(i,str(i)) for i in range(0,501,100)],xf=145,yf=510,fs=32)


def s11():
    tag(803,150,'模型　·　平衡浓度对　·　两轴均用 μmol/L',ice,1468,z=47)
    xy=xy63()
    tag(333,219,'油层 ↑',gold,421,z=39)
    tag(660,715,'水层 →',blue,746,z=44)
    curve(xy,lambda z:4*z,0,125*cue(-2,2,1.72),mint,6)
    for i,w in enumerate([1400/18,100]):
        if cue(1+i)>.14:
            point(*xy(w,4*w),gold,12)
    tag(1303,336,'分配线',mint,441,z=48)
    tag(1303,468,'油浓度 ＝ 4 × 水浓度',ice,493,cue(-1,.48,.6),49)
    tag(1303,584,'稀溶液模型',ice,476,z=40)


def intercept63(bigger):
    f=20 if bigger else 10
    xy=xy63()
    tag(802,149,'模型　·　两轴 μmol/L　·　100 mL 水　·　共 14 μmol',ice,1482,z=45)
    tag(350,219,'油层 ↑',gold,418,z=39)
    tag(664,715,'水层 →',blue,781,z=42)
    curve(xy,lambda w:4*w,0,125,mint,6)
    slope=lambda w:(140-w)*100/f
    if bigger:
        curve(xy,lambda w:(140-w)*10,90,140,gray,3,.68,dotted=True)
    curve(xy,slope,140-5*f,140,blue,5)
    w,o=m.path_to_equilibrium(f,cue(-2,2.73,2.87) if bigger else cue(-1,3.37,3.67))
    dash(*xy(w,0),*xy(w,o),gold,3)
    dash(*xy(0,o),*xy(w,o),gold,3)
    point(*xy(w,o),gold,13)
    tag(1315,267,f'油　{f:.0f} mL',gold,433,z=44)
    if bigger:
        tag(1305,204,'虚线　10 mL 小试',gray,496,z=36)
    tag(1315,367,'油浓度 ＝ 4 × 水浓度',mint,439,z=42)
    tag(1315,449,'总量守恒',blue,431,z=41)
    tag(1315,567,f'水浓度 {w:.1f}',ice,452,z=53)
    tag(1315,671,f'余 {w/10:.2f} μmol',mint,447,z=46)


def s12():
    intercept63(False)


def s13():
    intercept63(True)


def s14():
    tag(801,152,'模型　·　两瓶水各 100 mL　·　初始各含 14 μmol',ice,1475,z=47)
    for i,x in enumerate([416,1186]):
        v=[20,10][i]
        w,o,r,b=m.equilibrium(v)
        tag(x,237,['一次加完　20 mL','分两次　第一轮 10 mL'][i],gold,677,z=43)
        jar63(x,299,298,v,r,b)
        tag(x,617,f'{w:.1f} μmol/L × 0.1 L',blue,716,z=43)
        tag(x,712,f'余 {r:.2f} μmol',mint,657,1 if not i else cue(-2,.45,.69),53)


def s15():
    tag(804,147,'分批萃取　·　模型　·　取出旧油，再加新油',ice,1484,z=47)
    u=cue(3,1.54,.32)
    b=cue(-1,1.61,1.2)
    jar63(787,271,412,10*(1-u+b),10,4*(1-u))
    for i,x in enumerate([287,1314]):
        tag(x,261,['分出的油','下一份新油'][i],gold,390,z=43)
        box(x-119,329,238,214,GLASS,13,5)
        v=1-b if i else u
        box(x-110,533-161*v,220,161*v,gold,8,a=.57)
        if not i:
            for j in range(4):
                dot(x-74+49*j,532-80*v,11*v,mint)
        tag(x,606,f'{10*v:.0f} mL',ice,407,z=47)
        tag(x,699,f'{4*v if not i else 0:.1f} μmol',mint,381,z=50)
    if u<.99:
        arr(594,379,433,379,gold,6)
    elif b<.99:
        arr(1152,378,1007,378,gold,6)
    tag(791,714,'水里仍有 10 μmol',blue,614,z=44)


def s16():
    tag(805,149,'模型　·　D ＝ 4　·　每轮 100 mL 水配 10 mL 新油',ice,1481,z=46)
    tag(800,262,'每轮保留　100 / (100 ＋ 4 × 10) ＝ 5 / 7',gold,1470,z=51)
    for j in range(3):
        x=309+495*j
        f=1 if not j else cue(3 if j==1 else -1,.5,.61)
        tag(x,395,['起点','第一轮后','第二轮后'][j],ice,446,z=41)
        bar(x-157,482,314,56,(5/7)**j*f,mint)
        tag(x,638,['14 μmol','10 μmol','10 × 5 / 7'][j],mint,417,f,50)
        if j and f>.33:
            arr(x-311,509,x-181,509,gold,6)


def s17():
    tag(798,152,'分两轮　·　清点同一种香味分子　·　单位 μmol',ice,1483,z=46)
    values=[4,10-m.left(20,2),m.left(20,2)]
    x=163
    for i,v in enumerate(values):
        c=[gold,GRAPE,blue][i]
        w=1274*v/14
        box(x,301,w-4,109,c,4,a=.88)
        tag(x+w/2,243,['旧油','第二份油','水层'][i],c,w-12,z=42)
        tag(x+w/2,500,f'{v:.2f}',c,w-4,z=53)
        x+=w
    tag(802,659,'4.00 ＋ 2.86 ＋ 7.14 ＝ 14.00 μmol',mint,1468,cue(-2),54)


def s18():
    tag(803,145,'模型反例　·　第二份油加进原瓶　·　再次平衡',ice,1469,z=46)
    u=cue(2,2,.19)
    w=mix(10,m.left(20),cue(-2,2.04,.43))
    jar63(438,217,488,10+10*u,w,14-w)
    tag(1147,291,'旧油还在瓶里',gold,683,z=48)
    tag(1147,409,f'油量合计　{10+10*u:.0f} mL',ice,689,z=43)
    tag(1147,558,f'水中余 {w:.2f} μmol',mint,657,z=51)
    tag(798,716,'总量不变　·　最终油量相同　·　终点与一次加完相同',ice,1468,cue(-1),43)


def s19():
    two63(True)


def s20():
    tag(805,146,'模型　·　20 mL 油等分　·　每次都换新油',ice,1487,z=46)
    xy=graph(222,589,878,314,[(i,str(i)) for i in [1,2,4,6,8,10]],[(i,str(i)) for i in [6.4,6.8,7.2,7.6,8.0]],xi=.7,xf=10.5,yi=6.17,yf=8.1,fs=35)
    tag(422,213,'水中余量　μmol',mint,654,z=43)
    lim=14*exp(-.8)
    dash(*xy(.7,lim),*xy(10.5,lim),gold,3)
    for i in range(1,11):
        if 1+9*cue(-3,2.6,2.8)>=i:
            point(*xy(i,m.left(20,i)),mint,11)
    tag(1314,341,'批数再增大',ice,451,z=43)
    tag(1314,452,'趋近极限',gold,434,z=42)
    tag(1314,552,f'{lim:.2f} μmol',gold,447,z=50)
    tag(684,703,'等分批数 →',ice,838,z=43)


def s21():
    tag(797,149,'另换一种溶质　·　只比较两相中相同形态',ice,1478,z=46)
    line(798,227,798,610,GLASS,3)
    for i,x in enumerate([416,1186]):
        c=[blue,gold][i]
        tag(x,251,['水层　可能解离','有机层　可能缔合'][i],c,670,z=45)
        for j in range(3):
            dot(x-110+j*110,364,26,mint)
        dashed_box(x-211,312,422,113,mint,4)
        for s in [-1,1]:
            X=x+s*(29 if i else 101)
            dot(X,554,27,c)
            if i==0:
                tag(X,553,'＋' if s>0 else '−',navy,43,z=36)
    tag(807,696,'绿框　·　可直接比较的单体',mint,1480,z=47)


def s22():
    tag(803,150,'下一集　·　分子换个邻居，要花能量吗？',ice,1473,z=46)
    for j in range(40):
        x=421+(j%8)*108
        y=258+(j//8)*83
        if j in (19,20):
            a=pi*during(1,3)
            d=-1 if j==19 else 1
            x=799+d*54*cos(a)
            y+=d*37*sin(a)
        dot(x,y,29,blue if j%8<4 else gold)
    closing_note()


def poster():
    for i,x in enumerate([982,1386]):
        jar63(x,222,337,0,m.left(20,i+1))
        tag(x,606,['7.78 μmol','7.14 μmol'][i],mint,387,z=51)
    tag(1185,713,'哪瓶换了新油？',gold,795,z=53)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
