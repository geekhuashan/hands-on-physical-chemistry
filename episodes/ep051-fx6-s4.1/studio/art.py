"""Episode 051 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


LATTE='bf8658'
MILK='ffe9c5'


def mug51(x,y,r=1,t=0,q=LATTE):
    with layer(x,y,r):
        ellipse(0,133,165,16,navy,0,.72)
        ellipse(147,0,62,66,GLASS,13,.73)
        poly([(-174,-157),(-125,119),(125,119),(174,-157)],GLASS,0,.078)
        h=-38-51*t
        w=122+(113-h)*49/276
        poly([(-w,h),(-121,114),(121,114),(w,h)],q,0,.93)
        ellipse(0,h,w,13,MILK if q!=blue else GLASS,0,.97)
        ellipse(0,h-2,w*.91,7,q,0,.82)
        path([(-174,-157),(-125,119),(125,119),(174,-157)],ice,6)
        ellipse(0,-157,174,12,GLASS,4,.84)
        line(-152,-127,-112,86,ice,7,.41)
        if q!=blue:
            dash(-206,-38,203,-38,ice,3,.8)
        desk(9,132,499)


def spoon51(x,y,q,r=1,t=0):
    with layer(x,y,r,.79*t):
        handle=-121 if r==.75 else -264
        line(handle,-7,-41,-2,navy,27)
        line(handle,-7,-41,-2,sheen(handle,-handle),20)
        ellipse(0,0,74,31,'809ead')
        ellipse(0,-5,76,27,GLASS)
        ellipse(0,-5,68,21,DARK)
        if t<.99:
            ellipse(31*t,-6,66*(1-t*.53),20*(1-t),q)


def pair51(result=False):
    tag(796,149,'两杯拿铁　·　同温同压　·　配方都变吗？' if not result else '同温同压　·　配料比例决定答案',ice,1384,z=43)
    for j,x in enumerate((437,1148)):
        u=during(4+j,4+j) if not result else 1
        color=MILK if j else LATTE
        mug51(x,511,.84,u,'d09c6e' if j and u>.5 else LATTE)
        if not result:
            with layer(opacity=1-cue(6)):
                spoon51(x-21,320,color,.75,u)
        if .01<u<.99:
            p=sin(pi*u)**.4
            line(x+27,321+34*u,x+34,480-45*u,color,13,p)
        tag(x,211,'加一勺牛奶' if j else '加一勺原配方',gold if j else mint,681,z=38)
        if result:
            tag(x,691,['配方不变','奶的份额上升'][j],gold if j else mint,630,cue(4+2*j,.51,.55),45)
        else:
            tag(x,691,'原液面　┄　　配方 ？',ice,652,z=40)


def s01():
    pair51()


def s02():
    tag(800,164,'各取一份　·　先看配料',ice,1393,z=45)
    for i,x in enumerate((437,1154)):
        col=[LATTE,MILK][i]
        spoon51(x+134,321,col,1.58,.07*sin(1.6*g.T))
        tag(x,446,['原配方','牛奶'][i],col,625,z=48)
        with layer(opacity=cue(2 if i==0 else -2,.52,.52)):
            for j in range(2):
                box(x-270+270*j,532,260,112,[LATTE,MILK][j],13,a=.11 if i and j==0 else .99)
                tag(x-140+270*j,588,['无咖啡' if i else '咖啡','牛奶'][j],ice if i and j==0 else navy,254,z=42)
    tag(800,710,'配料清单　·　色块不表示用量',gray,1359,z=35)


def s03():
    tag(800,164,'牛奶中的脂肪滴　·　局部放大',ice,1402,z=42)
    mug51(336,453,1.14,.73,MILK)
    dot(356,453,33,navy,4)
    for d in (-1,1):
        dash(373,453+d*30,881,429+d*204,GLASS)
    dot(1018,423,227,'173951')
    dot(1018,423,227,GLASS,4)
    for i in range(9):
        a=i*2*pi/9
        dot(1018+164*cos(a)+5*sin(i+g.T),423+160*sin(a),20+6*(i%3),MILK)
    dot(1018,423,42,MILK)
    flow(669,423,968,423,gold,cue(3),6)
    with layer(opacity=cue(4)):
        for i in (-1,0,1):
            flow(1056,423+32*i,1404,423+i*173,gold,1,4,4)
    tag(799,700,'同一束入射光　·　向不同方向散射',gold,1389,cue(4),43)


def s04():
    tag(433,169,'改用透明糖水',mint,701,z=47)
    for j,x in enumerate([245,608]):
        mug51(x,452,.8,.43,blue if cue(3)>.5 else LATTE)
    tag(434,671,'水 ＋ 蔗糖',ice,626,cue(3),49)
    box(870,258,629,297,PAPER,14)
    tag(1181,333,'上册　§4.1',navy,557,z=44)
    tag(1181,412,'引言',TEAL,529,z=59)
    tag(1181,494,'223–224 页',navy,545,z=39)


def sample51(x,y,w,rows=3):
    box(x,y,w,70*rows,blue,12,a=.16)
    for r in range(rows):
        for i in range(6):
            a=(r*7+i)*1.31+g.T
            X=x+(i+.5)*w/6+5*cos(a)
            Y=y+35+r*70+4*sin(a)
            dot(X,Y,15 if (i+2*r)%6 else 19,blue if (i+2*r)%6 else gold)


def s05():
    tag(815,160,'恒温恒压　·　糖已完全溶解　·　混匀',ice,1392,z=42)
    sample51(127,279,476,5)
    path([(117,230),(117,640),(613,640),(613,230)],GLASS,6)
    for i,y in enumerate((280,560)):
        with layer(opacity=cue(3+i,.45,.53)):
            dashed_box(127,y,476,70,ice,3)
            Y=322+i*193
            flow(635,y+32,844,Y+28,mint)
            sample51(888,Y,486,1)
            tag(1135,Y-44,'上层样品' if i==0 else '下层样品',mint,561,z=42)
    tag(811,705,'组成相同　·　排布示意，粒数未按实际比例',ice,1470,cue(-1),37)


def s06():
    tag(418,171,'数相　·　找均匀区域',ice,701,z=46)
    sample51(162,255,501,5)
    dashed_box(149,242,527,376,mint,4)
    tag(414,690,'一个液相',mint,628,cue(1),48)
    tag(1169,166,'数组分　·　看独立物质',ice,759,z=43)
    for j,txt51 in enumerate(['水','蔗糖']):
        y=322+184*j
        q=[blue,gold][j]
        with layer(opacity=cue(2,.42,.48-.08*j)):
            dot(1025,y,39,q)
            tag(1250,y,txt51,q,359,z=56)
    tag(1169,690,'两种组分',gold,651,cue(2),48)


def table51(mode):
    tag(800,154,'水与蔗糖　·　各自的物质的量',ice,1411,z=46)
    for j,x in enumerate([761,1259]):
        tag(x,253,['水','蔗糖'][j],[blue,gold][j],441,z=43)
    for i,item in enumerate([('每杯原有','5000','10'),('左勺','500','1'),('右勺','500','5')]):
        y=358+i*140
        if not mode and i:
            continue
        with layer(opacity=1 if i==0 else cue(1 if i==1 else -2,.45,.51)):
            line(99,y-62,1488,y-62,gray,2,.5)
            tag(291,y,item[0],ice,407,z=43)
            for j,x in enumerate([761,1259]):
                txt51=item[j+1]+' mmol'
                if not mode and not j and cue(3,.43,.51)<.5:
                    txt51='5 mol'
                tag(x,y,txt51,[blue,gold][j],448,z=48)
    if not mode:
        tag(798,516,'5000 mmol ÷ 10 mmol',ice,1437,cue(3,.5,.54),55)
        tag(798,657,'水的量是糖的 500 倍',gold,1411,cue(4,.45,.48),52)


def s07():
    table51(0)


def s08():
    table51(1)


def s09():
    tag(806,165,'固定的是哪一个量？',ice,1491,z=49)
    for i,x in enumerate([429,1162]):
        spoon51(x+111,307,blue,1.24,.12*sin(g.T))
        tag(x,421,['左勺　·　糖 1 mmol','右勺　·　糖 5 mmol'][i],gold,682,z=39)
        tag(x,528,'水 500 mmol',blue,605,cue(2,.5,.53),50)
        tag(x,655,'体积未知',ice,617,cue(3),48)


def s10():
    tag(809,159,'原杯　·　用相同单位相除',ice,1440,z=46)
    tag(248,429,'糖的摩尔分数',gold,397,z=45)
    tag(475,429,'=',ice,59,z=49)
    for i,x in enumerate((736,1233)):
        with layer(opacity=1 if not i else cue(3,.48,.56)):
            tag(x,338,['糖','10 mmol'][i],gold,451,z=53)
            line(x-193,426,x+193,426,ice,5)
            tag(x,510,['水 ＋ 糖','5010 mmol'][i],ice,454,z=51)
    tag(985,429,'=',ice,56,cue(3,.5,.5),47)
    tag(798,677,'约 1.996‰　·　分母包含糖',mint,1419,cue(-1),48)


def plot51(right):
    tag(821,152,'二元模型　·　水与蔗糖，恒温恒压',ice,1411,z=41)
    tag(440,211,'糖的摩尔分数 / ‰',gold,705,z=36)
    xy=graph(231,592,727,336,[(5.01,'5.010'),(5.26,'5.260'),(5.51,'5.510')],
        [(2,'2.0'),(2.4,'2.4'),(2.8,'2.8')],xi=4.976,xf=5.565,yi=1.87,yf=2.92,fs=33)
    tag(625,706,'总物质的量 / mol',ice,801,z=40)
    for i in range(1+int(right)):
        end=(during(1,2) if i else (1 if right else during(-2,-1)))
        def spot(t):
            a,b=m.mix(500,5 if i else 1,t)
            return xy(a/1000,b)
        q=mint if right and not i else gold
        path([spot(end*j/45) for j in range(46)],q,7)
        X,Y=spot(end)
        dash(X,Y,X,591,q,2)
        point(X,Y,q,12)
    tag(1255,276,'右勺　·　更多糖' if right else '左勺　·　原配方',gold,526,z=42)
    n,x=m.mix(500,5 if right else 1,end)
    tag(1255,389,f'{n/1000:.3f} mol',ice,530,z=56)
    tag(1255,492,f'{x:.3f}‰',gold,530,z=59)
    if right:
        tag(1255,610,'左勺末点 1.996‰',mint,545,z=38)
        tag(1244,696,'糖 10 → 15 mmol　水 × 1.1',ice,614,cue(4,.47,.51),34)
    else:
        with layer(opacity=cue(2)*(1-cue(4))):
            flow(301,584,876,584,blue,1,5,4)
        with layer(opacity=cue(4)*(1-cue(-2))):
            flow(234,545,234,280,mint,1,6,3)


def s11():
    plot51(False)


def s12():
    tag(800,159,'同配方　·　物质的量单位均为 mmol',ice,1439,z=44)
    for j,x in enumerate([379,1214]):
        with layer(opacity=1 if not j else cue(1,.48,.5)):
            tag(x,320,['10','11'][j],gold,516,z=76)
            line(x-178,407,x+178,407,ice,5)
            tag(x,488,['5010','5511'][j],ice,488,z=73)
            tag(x,662,'1.996‰',mint,520,cue(-2),52)
    for i,y in enumerate((320,494)):
        with layer(opacity=cue(1+i,.6,.5)):
            arr(606,y+16,984,y+16,[gold,ice][i],6)
            tag(792,y-35,'× 1.1',[gold,ice][i],363,z=44)
    tag(795,658,'=',mint,421,cue(-2),54)


def s13():
    plot51(True)


def convention51(solution):
    tag(798,158,'原杯　·　加料前　·　换记法',ice,1323,z=44)
    mug51(788,457,1.03,0,blue)
    for i,x in enumerate([300,1291]):
        q=[blue,gold][i]
        tag(x,274,['水','蔗糖'][i],q,479,z=53)
        tag(x,397,['5000 mmol','10 mmol'][i],ice,458,z=49)
        with layer(opacity=cue(2+i,.52,.56)):
            box(x-217,489,434,104,q,12,a=.16)
            tag(x,539,(['溶剂 A','溶质 B'] if solution else ['组分 A','组分 B'])[i],q,405,z=47)
    tag(802,693,'溶液　·　区分溶剂、溶质' if solution else '混合物　·　对等处理',mint,1411,cue(5 if solution else 4,.52,.53),49)


def s14():
    convention51(False)


def s15():
    convention51(True)


def s16():
    tag(799,157,'稀糖水　·　比较的起点不同',ice,1403,z=47)
    for j,x in enumerate((452,1147)):
        tag(x,235,['看水','看糖'][j],ice,612,z=40)
        dot(x,445,165,blue,0,.09)
        for i in range(18):
            a=i*pi/(6 if i<12 else 3)+.058*g.T
            r=131 if i<12 else 70
            dot(x+r*cos(a),445+r*sin(a),17,blue)
        dot(x,445,27,gold if j else blue)
        tag(x,687,['接近纯水','糖周围通常是水'][j],[blue,gold][j],629,cue(3+2*j),43)


def s17():
    tag(801,153,'稀释模型　·　糖固定为 10 mmol',ice,1397,z=46)
    tag(429,236,'糖的摩尔分数 / ‰',gold,638,z=37)
    xy=graph(198,591,783,316,[(a,str(a)) for a in [0,10,20,30,40]],
        [(a,str(a)) for a in [0,1,2]],xi=0,xf=40,yi=0,yf=2.15,fs=33)
    tag(644,701,'另加水的量 / mol',ice,756,z=39)
    u=40*during(2,4)
    def read51(v):
        return m.mix(1000*v,0)[1]
    curve(xy,read51,0,u,gold,7)
    point(*xy(u,read51(u)),gold,11)
    tag(1251,303,'糖始终还在',gold,510,z=45)
    tag(1251,435,f'{read51(u):.3f}‰',ice,512,z=59)
    tag(1251,591,'份额 → 0',mint,514,cue(-2),48)


def s18():
    tag(417,169,'氮气和氧气　·　已混匀',ice,707,z=41)
    box(153,236,541,311,GLASS,34,6)
    for i in range(24):
        x=202+89*(i%6)+11*sin(i*4.1+.82*g.T)
        y=280+74*(i//6)+13*cos(i*2.3+.91*g.T)
        a=i+g.T
        for s in (-1,1):
            dot(x+s*10*cos(a),y+s*10*sin(a),13,blue if (i*7+i//6)%5<3 else gold)
    tag(421,663,'一个气相，两种组分',mint,764,cue(2,.52,.54),42)
    tag(423,586,'蓝　氮气　　　金　氧气',ice,582,z=34)
    tag(1182,186,'本书的约定',ice,670,z=40)
    for j,y in enumerate((352,587)):
        with layer(opacity=cue(-3 if not j else -2,.52,.56)):
            tag(1199,y-47,['混合物','溶液'][j],[blue,gold][j],617,z=47)
            tag(1199,y+49,['气相　液相　固相','液相　固相'][j],ice,688,z=49)


def s19():
    pair51(True)


def s20():
    tag(803,163,'哪杯的糖质量分数是 10%？',gold,1380,z=51)
    for j,x in enumerate((440,1156)):
        tag(x,240,'糖 10 g',ice,599,z=47)
        mug51(x,423,.65,.67 if not j else .45,blue)
        box(x-173,516,366,41,ALLOY,9)
        line(x-146,524,x+165,524,GLASS,4)
        tag(x+8,536,'质量比较　·　杯形示意',navy,335,z=29)
        tag(x,598,['加进 100 g 水','配成 100 g 糖水'][j],mint,703,cue(3+2*j,.51,.58),42)
    closing_note()


def poster():
    for i,x in enumerate((1017,1357)):
        mug51(x,512,.665,.55,[LATTE,'d09c6e'][i])
        spoon51(x+37,326,[LATTE,MILK][i],.68,.25)
        tag(x,697,['原配方','牛奶'][i],mint if not i else gold,322,z=46)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
