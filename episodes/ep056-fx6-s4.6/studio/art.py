"""Episode 056 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def soda56(x,amount,stage,read=False,more=0):
    box(x-215,320,430,264,blue,28,a=.09)
    box(x-215,443,430,141,blue,27,a=.38)
    line(x-215,443,x+215,443,GLASS,4)
    box(x-217,318,434,268,ice,32,5)
    line(x,318,x,295,GLASS,16)
    for i in range(16):
        a=i%8
        b=i//8
        X=x-171+49*a+6*cos(i+g.T*1.4)
        Y=348+64*b+8*sin(i+g.T*1.4)
        dot(X,Y,11,GRAPE if (i*5)%16<amount else blue)
    for j in range(more):
        dot(x-189+25*j,380+5*sin(g.T+j),8,blue)
    if stage==0:
        tag(x,510,'？',ice,143,z=62)
    elif stage==1:
        for i in range(amount):
            dot(x-167+47*((i*3)%8)+5*sin(i+g.T),481+56*(i%2)+6*cos(g.T-i),10,GRAPE)
    if read:
        tag(x,514,read,ice,419,z=43)


def two56(mode):
    tag(798,144,'同温　·　同配方　·　液体等体积',ice,1459,z=45)
    for j,x in enumerate((435,1159)):
        soda56(x,[8,4][j],0 if mode<2 else 2,['33 mmol/L','16.5 mmol/L'][j] if mode==2 else False)
        display(x,249,'200 kPa',287,85)
        tag(x-243,249,'绝压',ice,149,z=40)
        if mode:
            tag(x,652,['CO₂ 占 50%','CO₂ 占 25%'][j]+(['　·　100 kPa','　·　50 kPa'][j] if mode==2 else ''),GRAPE,646,z=42)
    if mode==1:
        for x in [435,1159]:
            path([(x+144,249),(x+249,249),(x+249,354),(x+223,354)],mint,6)
            arr(x+249,256,x+249,315,mint,5)
    tag(799,727,['紫色 CO₂　·　蓝色氮气　·　哪瓶能留住更多 CO₂？','气路稳压　·　忽略水蒸气　·　瓶顶配比固定','同温同配方　·　右瓶分子态 CO₂ 约为左瓶的一半'][mode],mint,1448,z=38)


def s01():
    two56(0)


def s02():
    two56(1)


def s03():
    tag(805,144,'从氧气换到二氧化碳　·　气相近似理想　·　略去水蒸气',ice,1433,z=44)
    soda56(438,8,0)
    tag(442,238,'总绝压　200 kPa',ice,673,z=46)
    tag(447,672,'占 50%　·　100 kPa',GRAPE,671,cue(2),44)
    box(912,253,603,347,PAPER,13)
    tag(1210,317,'上册　§4.6',navy,587,z=44)
    tag(1210,397,'稀溶液中的',TEAL,535,z=45)
    tag(1210,465,'两个经验定律',TEAL,538,z=47)
    tag(1210,547,'244–246 页',navy,535,z=39)


def s04():
    tag(795,149,'CO₂ 分压　＝　总绝压 × 气相摩尔分数',ice,1457,z=47)
    for i,y in enumerate([309,528]):
        tag(220,y,['左瓶','右瓶'][i],ice,228,z=47)
        box(417,y-36,992,72,blue,9,a=.68)
        f=.5 if not i else .25
        box(417,y-36,992*f,72,GRAPE,7)
        tag(882,y+95,f'200 × {f:.2f} ＝ {200*f:.0f} kPa',GRAPE,917,cue(1+2*i,.49,.58),48)
    tag(813,718,'两边总绝压一样　·　右瓶紫色段减半',mint,1438,cue(-1),38)


def surface56(mode):
    tag(804,146,['放大液面　·　分子往返','右瓶换气　·　先看刚换完的一刻','右瓶逐步放气　·　浓度下降','新平衡　·　仍有分子进出'][mode],ice,1471,z=45)
    f=0 if mode==0 else cue(2,.43) if mode==1 else 1
    u=0 if mode<2 else during(3,-1) if mode==2 else 1
    box(115,424,662,230,blue,5,a=.27)
    path([(112,227),(112,657),(779,657),(779,227)],GLASS,5)
    line(112,424,780,424,ice,5)
    for i in range(16):
        X=166+77*(i%8)+5*cos(g.T+i)
        a=1 if i%2==0 else 1-f
        dot(X,266+67*(i//8)+8*sin(g.T+i),10,GRAPE,a=a)
        dot(X,529+66*(i//8)+7*cos(g.T+i),10,GRAPE,a=(1 if i%2==0 else 1-u))
    for j in range(2):
        x=313+253*j
        # Integrated crossing count. Changing either rate changes the
        # frequency, without making a molecule turn against its arrow.
        def integrated(a,span):
            dt=g.T-a
            h=clamp(dt/span)
            return span*(h**3-.5*h**4)+max(0,dt-span)
        deficit=0
        if j==0:
            deficit=integrated(g.playing[1][0]-.04,.43) if mode==1 else (g.T if mode>=2 else 0)
        elif mode==2:
            a=g.playing[2][0]
            deficit=integrated(a-.05,max(.35,g.playing[-1][1]-a-.22))
        elif mode==3:
            deficit=g.T
        phase=(1.22*(g.T-.5*deficit)+.14+.2*j)%1
        arr(x-47,369+110*j,x-47,479-110*j,gold if j else mint,5)
        dot(x,365+118*(1-phase if j else phase),12,GRAPE,a=clamp(min(phase,1-phase)*8))


    tag(436,712,'上方气体　·　下方液体',gray,721,z=36)
    for i,Y in enumerate([297,448]):
        q=gold if i else mint
        tag(965,Y,['进入','逸出'][i],q,207,z=43)
        box(1098,Y-29,392,58,q,4,a=.12)
        box(1098,Y-29,392*(1-.5*(u if i else f)),58,q,4,a=.9)
    tag(1186,565,'穿越频率和条长表示相对速率',gray,674,z=38)
    if f-u>.015:
        arr(952,710,952,710-(f-u)*94,GRAPE,6)
        tag(1262,670,'液体净放气',GRAPE,491,z=47)
    else:
        tag(1186,664,'平衡　·　净转移为零',ice,692,z=43)


def s05():
    surface56(0)


def s06():
    surface56(1)


def s07():
    surface56(2)


def s08():
    surface56(3)


def line56(mode):
    tag(800,145,'分子态 CO₂　·　约 25 ℃　·　稀水溶液',ice,1475,z=44)
    tag(465,222,'平衡浓度 / (mmol/L)',mint,742,z=39)
    xy=graph(218,589,572,311,[(0,'0'),(50,'50'),(100,'100')],[(0,'0'),(16.5,'16.5'),(33,'33')],xi=0,xf=110,yi=0,yf=38,fs=34)
    tag(509,689,'CO₂ 分压 / kPa',ice,711,z=41)
    u=during(1,2) if mode==0 else 1
    curve(xy,lambda p:.33*p,0,109*u,GRAPE,6)
    for j,p in enumerate([100,50]):
        if p<=109*u:
            guides(xy,p,.33*p,gold if j==0 else mint)
    if mode==0:
        tag(1172,288,'亨利定律',gold,673,cue(-1),51)
        tag(1172,449,'平衡浓度 ≈ 常数 × 分压',ice,703,z=40)
        tag(1172,603,'同温　·　同配方　·　够稀',mint,695,z=40)
    elif mode==1:
        tag(1173,269,'局部放大　·　同一条线',ice,707,z=41)
        line(939,498,1338,334,GRAPE,6)
        line(939,498,1338,498,ice,4)
        line(1338,498,1338,334,gold,5)
        tag(1139,554,'＋ 1 kPa',ice,507,z=45)
        tag(1172,684,'＋ 0.33 mmol/L',gold,694,cue(-2,.48,.61),48)
    elif mode==2:
        for j,y in enumerate([318,519]):
            q=mint if j else gold
            tag(1189,y,['左瓶　100 kPa','右瓶　50 kPa'][j],ice,631,z=43)
            tag(1189,y+94,['≈ 33 mmol/L','≈ 16.5 mmol/L'][j],q,619,cue(1 if not j else 3,.52,.63),48)
    else:
        tag(1193,255,'总绝压 200 → 400 kPa',ice,690,z=41)
        tag(1193,381,'CO₂ 分压仍为 100 kPa',gold,690,z=41)
        tag(1193,511,'约 33 mmol/L',gold,684,z=51)
        tag(1193,673,'再接通液面　·　同温稀溶液',mint,693,z=39)


def s09():
    line56(0)


def s10():
    line56(1)


def s11():
    line56(2)


def supply56(before):
    tag(797,144,'另做一次　·　回到左瓶　·　瓶顶同温同容积',ice,1490,z=42)
    r=0 if before else clamp(during(1,2))
    p=round(200+200*r)
    y=100/p
    soda56(428,8,1,False,round(16*r))
    tag(428,240,'只补氮气　·　蓝色',blue,653,z=45)
    line(210,443,646,443,ice,10)
    tag(428,673,'暂隔液面　·　瓶顶 CO₂ 量不变',GRAPE,679,z=42)
    if before:
        arr(687,236,687,376,blue,6)
        tag(1171,309,'关原气路　·　暂隔液面',ice,645,z=50)
        tag(1171,470,'初始总绝压 200 kPa',ice,671,z=46)
        tag(1171,627,'初始 CO₂ 占 50%',GRAPE,673,z=43)
    else:
        tag(1174,239,'补氮终点　400 kPa　·　25%',gray,666,z=38)
        tag(1171,341,f'总绝压  {p} kPa',ice,674,z=47)
        tag(1171,470,f'CO₂ 占 {100*y:.2f}%',GRAPE,685,z=46)
        tag(1171,609,'分压  100 kPa',gold,669,z=54)
        tag(1171,710,'总绝压 × 占比',gray,619,z=36)


def s12():
    supply56(True)


def s13():
    supply56(False)


def s14():
    line56(3)


def water56(mode):
    tag(796,152,'换成水和稀糖水　·　同温下只看水蒸气',ice,1463,z=44)
    for j,x in enumerate([441,1156]):
        box(x-219,242,438,313,GLASS,21,4)
        box(x-213,411,426,138,blue,14,a=.39)
        for i in range(15):
            X=x-166+83*(i%5)+5*cos(g.T+2*i)
            Y=437+41*(i//5)+4*sin(g.T+i)
            dot(X,Y,9,gold if j and i==3 else blue)
        for i in range(7-j):
            dot(x-179+56*i+13*sin(1.5*g.T+i),291+63*(i%2)+11*cos(2*g.T+i),10,blue)
        if mode:
            for i in (0,1):
                sign=2*i-1
                a=x+sign*41
                arr(a,411-sign*60,a,411+sign*60,mint,7-2*j)
        tag(x,615,['纯水','稀糖水'][j],ice,610,z=45)
    tag(793,705,['粒子仅示意　·　水的平衡蒸气压一样吗？','接近理想　·　同侧进出平衡　·　粒子仅示意'][mode],mint,1464,z=40)


def s15():
    water56(0)


def s16():
    tag(804,152,'水是溶剂 A　·　同温　·　稀糖水',ice,1474,z=44)
    for i,(x,t,q) in enumerate([(313,'水的平衡分压',blue),(837,'纯水蒸气压',ice),(1323,'水的摩尔分数',mint)]):
        opacity=1 if not i else cue(2,.4,.46)
        tag(x,308,t,q,464,opacity,44)
        tag(x,440,['p','p*','x'][i],q,205,opacity,72)
        tag(x+48,477,'A',q,81,opacity,36)
    tag(573,442,'≈',ice,123,cue(2,.4,.46),62)
    tag(1074,442,'×',ice,107,cue(2,.4,.46),58)
    tag(804,631,'液相里水占的份额',mint,1414,cue(3),42)
    tag(804,713,'拉乌尔定律',gold,1364,cue(-1),39)


def s17():
    tag(802,145,'液相按分子数比较　·　每点表示相同份数',ice,1472,z=43)
    for i in range(100):
        dot(203+50*(i%10),232+45*(i//10),13,gold if i==99 else blue)
    tag(427,705,'蓝色是水　·　金色是糖',ice,733,z=41)
    for j,(value,q) in enumerate([('水　99 份',blue),('糖　1 份',gold),('水蒸气压约为纯水的 99%',mint)]):
        tag(1150,277+130*j,value,q,739,cue(2+j,.54,.67),45)
    tag(1156,676,'相对降低约 1%',ice,733,cue(-1),45)


def s18():
    water56(1)


def s19():
    tag(798,151,'同一份稀溶液　·　同温　·　气液平衡',ice,1472,z=44)
    for i,x in enumerate((432,1152)):
        q=(blue,GRAPE)[i]
        tag(x,254,['溶剂 A　·　拉乌尔','稀溶质 B　·　亨利'][i],q,668,z=42)
        a=1 if not i else cue(3,.48,.61)
        tag(x,373,['水的摩尔分数接近 1','气体的液相摩尔分数接近 0'][i],ice,692,a,38)
        tag(x,507,['水分压 ≈ 纯水蒸气压 × 水的份额','B 分压 ≈ kₓ × B 的份额'][i],q,690,a,38)
        tag(x,627,['斜率　纯水蒸气压','斜率　kₓ　·　单位为压强'][i],ice,674,a,43)
    tag(800,718,'换用液相摩尔分数　·　两条斜率都有压强单位',gray,1423,z=36)


def s20():
    two56(2)


def s21():
    tag(803,149,'下一集　·　两种挥发性液体',ice,1466,z=46)
    u=during(1,3)
    box(359,328,879,186,blue,8,a=.23)
    path([(352,249),(352,521),(1245,521),(1245,249)],GLASS,5)
    for j in range(6):
        for i in range(12):
            k=i+12*j
            color=[blue,GRAPE][i//6]
            q=mix(i,2*(i%6)+(i//6+j)%2,clamp((u-.16)/.68))
            dot(395+73*q,346+30*j+7.5*(1-2*(i//6))*clamp(u*6)*clamp((1-u)*6)+.5*sin(g.T+k),6,color)
    line(797,209,797,519-287*clamp(u*6),ice,6,1-clamp(u*6-.9))
    tag(798,596,'混合焓为零　·　混合体积为零',mint,1402,z=41)
    closing_note()


def poster():
    for j,x in enumerate([998,1361]):
        with layer(x,141,.73):
            soda56(0,8 if not j else 4,0)
            tag(0,245,'200 kPa',ice,454,z=56)
            tag(0,684,['50%','25%'][j],GRAPE,502,z=57)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
