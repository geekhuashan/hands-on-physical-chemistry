"""Episode 054 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def rock54(x,y,r=43):
    if r<.5:
        return
    with layer(x,y,r/48,.0):
        poly([(-47,-19),(-18,-47),(38,-37),(52,5),(18,43),(-31,32)],'c79548')
        poly([(-47,-19),(-18,-47),(38,-37),(21,2),(-12,8)],'fff8d4')
        poly([(-47,-19),(-12,8),(18,43),(-31,32)],'f5d07f')
        poly([(-12,8),(21,2),(52,5),(18,43)],'e5b04e')
        poly([(21,2),(38,-37),(52,5)],'f4cc78')
        path([(-46,-19),(-12,8),(21,2),(38,-36)],ice,2,.9)


def cup54(x,y,count=6,amount=1,drop=1,loss=0,s=1):
    with layer(x,y,s):
        box(-182,-228,364,226,blue,16,a=.28)
        ellipse(0,-228,181,12,blue,a=.53)
        for j in range(count):
            xx=-150+50*((j*5)%7)+5*sin(g.T+j)
            yy=-204+36*((j*3+2*(j//7))%4)+6*cos(g.T+j*6)
            dot(xx,yy,6,gold,a=.85)
        if amount>0:
            v=44*(max(0,amount-loss))**(1/3)
            Y=mix(-369,-7-v*.9,drop)
            rock54(0,Y,v)
            for i in range(6):
                u=clamp(6*loss-i)
                if u>.001:
                    dot((1 if i%2 else -1)*(39+u*(40+9*i)),-38-u*(28+19*i),7,gold,a=u)
        path([(-185,-315),(-185,-22),(-168,0),(169,0),(185,-22),(185,-315)],ice,5)
        ellipse(0,-315,185,13,GLASS,4)
        line(-166,-269,-166,-41,ice,6,.43)
        for k in range(5):
            line(157,-61-49*k,184,-61-49*k,ice,3)
        ellipse(0,6,195,8,navy,a=.31)


def two54(mode):
    tag(807,141,['同温同压　·　两粒一样大','回到原来的两杯　·　同温同压','另换右杯　·　晶体与饱和液共存'][mode],ice,1450,z=44)
    for j,x in enumerate((443,1156)):
        q=[blue,mint][j]
        drop=during(1,3) if mode==0 else 1
        loss=0 if mode==0 else (.23*during(3,3) if mode==1 else (1-j)*during(2,3))
        cup54(x,584,[4,27][j],1,drop,loss)
        tag(x,646,('很稀' if not j else ('快饱和' if mode<2 else '已饱和')),q,601,z=46)
        if mode==1:
            tag(x,207,['溶解推动力较大','溶解推动力较小'][j],gold,651,cue(2),39)
    txt54=['同量溶糖　·　液相自由能变化一样吗？','同量溶糖　·　右杯液相 ΔG 更高，总 G 降得更少','糖量少于左杯还能溶的量　·　等到平衡']
    tag(800,720,txt54[mode],gold if mode!=1 else ice,1488,(cue(3) if mode==1 else cue(-2)),38)


def s01():
    two54(0)


def s02():
    tag(800,151,'先分清　·　快慢和方向',ice,1470,z=45)
    stopwatch(265,416,.82,2+6*during(1,3))
    for j,x in enumerate((670,1163)):
        cup54(x,540,5,0,s=.78)
        if j:
            for i in range(3):
                rock54(x-63+63*i,508,23)
        else:
            rock54(x,501,34)
            X=x+64*sin(g.T*3)
            line(x+59,211,X,461,ice,13)
            ellipse(X,465,22,13,GLASS)
        tag(x,620,['搅拌','敲成小块'][j],mint,409,z=44)
    tag(802,720,'比较同样的溶入量',gold,1433,cue(-2),40)


def s03():
    tag(790,151,'再加一点　·　换一种响应',ice,1453,z=44)
    cup54(349,572,9,1,1,s=.85)
    tag(351,660,'溶液里的糖',mint,499,z=46)
    tag(746,346,'体积  V',blue,379,z=44)
    with layer(opacity=cue(4,.45,.4)):
        arr(746,402,746,480,ice,4)
        tag(746,563,'自由能  G',gold,415,z=47)
    box(1005,248,504,326,PAPER,14)
    tag(1257,316,'上册　§4.4',navy,471,z=48)
    tag(1257,417,'化学势',TEAL,465,z=57)
    tag(1257,511,'233–237 页',navy,460,z=42)


def s04():
    tag(803,152,'溶液这一侧　·　只让糖进入',ice,1484,z=44)
    u=during(2,-1)
    cup54(418,623,5,1,1,.8*u,1.1)
    tag(416,698,'晶体变小　·　糖进溶液',mint,726,z=41)
    for i,a in enumerate(['温度  T','压力  p','水的量']):
        y=266+94*i
        tag(1014,y,a,ice,357,z=45)
        tag(1351,y,'固定',mint,296,cue(1 if i<2 else 3,.4,.46),44)
    arr(882,596,1475,596,ice,4)
    point(882+523*u,596,gold,13)
    tag(1176,683,'溶液中新增糖量',gold,752,z=44)


def graph54(close):
    tag(798,146,'缩短加量　·　独立示意曲线',ice,1478,z=46)
    tag(466,222,'液相自由能的变化 / J',mint,757,z=37)
    xy=graph(197,562,621,293,[(0,'0'),(.05,'0.05'),(.1,'0.10')],[(0,'0'),(.1,'0.1'),(.2,'0.2'),(.3,'0.3')],xi=0,xf=.113,yi=0,yf=.34,fs=34)
    tag(506,673,'新增糖量 / mmol',ice,744,z=42)
    def fn(t):
        return 2*t+10*t*t
    h=.1*(1-during(1,2)) if close else .1*during(1,2)
    curve(xy,fn,0,.106,blue,7)
    if close:
        dash(*xy(0,0),*xy(.102,.204),mint,6)
    point(*xy(0,0),ice,11)
    if h>.0001:
        guides(xy,h,fn(h),gold)
        line(*xy(0,0),*xy(h,fn(h)),gold,5)
        point(*xy(h,fn(h)),gold,11)
    if close:
        tag(1179,307,'割线靠近切线',mint,692,z=47)
        tag(1179,438,f'{2+10*h:.2f} kJ/mol',gold,685,z=53)
        tag(1179,595,'起点斜率　·　化学势',ice,684,cue(-1),43)
    else:
        tag(1184,281,'两点间的平均斜率',ice,695,z=44)
        tag(1184,384,'0.30 J',mint,586,cue(3,.45,.49),48)
        line(994,439,1375,439,ice,4)
        tag(1184,502,'0.10 mmol',ice,626,cue(4,.5,.56),45)
        tag(1184,634,'＝ 3.00 kJ/mol',gold,686,cue(-1),46)


def s05():
    graph54(False)


def s06():
    graph54(True)


def s07():
    tag(805,157,'糖的化学势　·　B 代表糖',ice,1435,z=47)
    tag(239,408,'μ',gold,143,z=87)
    tag(292,449,'B',gold,98,z=40)
    tag(420,413,'=',ice,126,z=65)
    tag(683,339,'∂G',mint,264,z=68)
    line(533,420,834,420,ice,4)
    tag(667,497,'∂n',ice,246,z=66)
    tag(731,532,'B',ice,102,z=38)
    for i,t in enumerate(('固定温度、压力','其余组分用量不变')):
        tag(1180,340+150*i,t,ice,661,cue(i+1),46)
    tag(801,663,'偏摩尔吉布斯自由能　·　单位  J/mol',mint,1418,cue(2),44)


def dilute54(mode):
    tag(808,144,'新配两杯　·　理想稀溶液模型',ice,1455,z=46)
    for j,x in enumerate([441,1158]):
        cup54(x,542,[2,20][j],0,s=.8)
        C=[blue,mint][j]
        tag(x,219,['左杯　1 L','右杯　1 L'][j],C,560,z=44)
        if mode:
            tag(x,608,['10 mmol','100 mmol'][j],ice,612,cue(1+j,.44,.51),44)
            tag(x,692,['0.010 mol/L','0.100 mol/L'][j],C,621,cue(1+j,.44,.51),47)
    if mode:
        tag(800,436,'× 10',gold,262,cue(3,.47,.53),55)
    else:
        tag(803,635,'25 ℃　·　298.15 K',gold,1430,cue(-2),51)
        tag(805,713,'同温同压　·　近似保持体积',gray,1454,cue(-1),37)


def s08():
    dilute54(False)


def s09():
    dilute54(True)


def s10():
    tag(800,153,'理想稀溶液　·　同一标准态',ice,1462,z=45)
    for i,y in enumerate((301,430)):
        a=blue if i==0 else mint
        tag(261,y,['左杯','右杯'][i],a,326,z=46)
        tag(644,y,'标准项',ice,367,z=47)
        tag(1111,y,['＋ RT ln (c左 / c°)','＋ RT ln (c右 / c°)'][i],a,698,z=47)
        line(538,y+26,751,y-25,gold,6,cue(4,.48,.27))
    tag(801,591,'右杯减左杯　＝　RT ln (c右 / c左)',gold,1482,cue(-2),53)
    tag(800,707,'两边使用同样的浓度单位　·　比值没有单位',gray,1437,z=36)


def s11():
    tag(800,149,'理想稀溶液　·　298.15 K　·　起点化学势右减左',ice,1468,z=46)
    tag(483,299,'R  ≈  8.314 J/(mol K)',ice,774,z=48)
    tag(484,430,'T  =  298.15 K',ice,738,z=47)
    tag(492,571,'ln (0.100 / 0.010)  =  ln 10',mint,818,z=45)
    u=cue(1,1.5)
    line(1010,571,1010,571-287*u,gold,7)
    for j,Y in enumerate([571,284]):
        line(971,Y,1066,Y,ice,5)
        tag(1152,Y,['左杯','右杯'][j],[blue,mint][j],189,z=41)
    tag(1310,427,'＋ 5.71 kJ/mol',gold,459,cue(2,.5,.61),46)
    tag(801,698,'浓度乘十　·　化学势加上一段',ice,1444,cue(-1),42)


def common54(move):
    tag(796,145,'理想稀溶液　·　298.15 K　·　相对自由能变化',ice,1488,z=40)
    d=round(.1*during(1,1),3) if move else 0
    for j,x in enumerate([203,938]):
        n=[10,100][j]
        c=[blue,mint][j]
        tag(x+212,222,('右杯' if j else '左杯')+'　·　变化 / J',c,545,z=40)
        xy=graph(x,579,464,300,[(0,'0'),(.05,'0.05'),(.1,'0.10')],[(-.3,'−0.3'),(0,'0'),(.3,'0.3')],xi=0,xf=.111,yi=-.34,yf=.34,fs=32)
        line(*xy(0,0),*xy(.106,0),gray,3)
        curve(xy,lambda q:m.increment(n,q),0,.105,c,6)
        if move:
            guides(xy,d,m.increment(n,d),gold)
            point(*xy(d,m.increment(n,d)),gold,12)
        else:
            p=during(1,3)
            if p>.01:
                dash(*xy(0,0),*xy(.098*p,.098*p*m.relative(n)),gold,5)
        tag(x+230,670,(f'已添 {d:.3f} mmol' if move else ['起点 −2.854 kJ/mol','起点 +2.854 kJ/mol'][j]),ice,645,z=37)
    tag(803,728,('横轴　新增糖量 / mmol　·　目标各添 0.100 mmol' if move else '横轴　新增糖量 / mmol　·　以两杯起点化学势的平均值为参照'),ice,1468,z=34)


def s12():
    common54(False)


def s13():
    common54(True)


def s14():
    tag(808,151,'理想稀溶液　·　298.15 K　·　起点斜率估算',ice,1479,z=45)
    tag(454,228,'化学势差 / (kJ/mol)',mint,723,z=39)
    xy=graph(233,580,524,290,[(0,'0'),(.05,'0.05'),(.1,'0.10')],[(0,'0'),(5.708,'5.71')],xi=0,xf=.11,yi=0,yf=6.3,fs=34)
    amount=round(.1*during(4,4),3)
    x,y=xy(amount,5.708)
    box(234,y,x-233,580-y,gold,1,a=.33)
    dash(x,y,x,580,gold,4)
    line(233,y,x,y,gold,6)
    tag(523,680,'各添糖量 / mmol',ice,756,z=40)
    tag(1178,274,'1 kJ/mol × 1 mmol ＝ 1 J',mint,714,z=45)
    tag(1178,401,f'5.708  ×  {amount:.3f}',ice,661,z=51)
    tag(1177,542,f'≈  {5.708*amount:.3f} J',gold,675,z=61)
    tag(1179,673,'液相增量　·　右杯减左杯',ice,671,1,42)


def transfer54(balance):
    tag(802,150,'同一小份糖　·　从晶体到溶液为正',ice,1458,z=45)
    u=during(1,2) if balance else during(2,-1)
    rock54(351,408,148-15*u)
    box(1097,269,337,263,blue,12,a=.31)
    path([(1093,237),(1093,536),(1439,536),(1439,237)],ice,5)
    for i in range(10):
        dot(1125+69*(i%5)+8*sin(i+g.T),348+91*(i//5)+9*cos(i-g.T),10,blue)
    arr(568,406,1031,406,mint,6)
    for i in range(3):
        t=clamp(1.4*u-.2*i)
        dot(457+790*t,365+45*i-95*sin(3.14159*t),12,gold)
    tag(352,619,'晶体　−dn',gold,538,z=49)
    tag(1253,619,'溶液　＋dn',mint,586,z=49)
    tag(797,240,'转移',ice,283,z=41)
    if balance:
        tag(800,715,'dG总  =  (液相化学势 − 晶体化学势) × dn',ice,1474,cue(-2),42)
    else:
        tag(800,715,'溶液增加多少，晶体就少掉多少',ice,1473,cue(-1),40)


def s15():
    transfer54(False)


def s16():
    transfer54(True)


def phase54(saturate):
    tag(801,147,'同温同压　·　比较两相中糖的化学势',ice,1451,z=45)
    f=round(.5+.5*during(1,2),2) if saturate else .5
    y=304-151*m.phase(f)
    tag(349,233,'晶体中',gold,451,z=43)
    tag(1244,233,'液相中',mint,453,z=43)
    dash(159,304,1432,304,gray,3)
    line(173,304,523,304,gold,9)
    line(1065,y,1413,y,mint,9)
    eq=f>=.99999
    arr(562,325,1026,y+21,mint,6)
    if saturate:
        arr(1026,y+71,1026-464*f,y+71-(y-304)*f,gold,6)
    else:
        u=during(2,3)
        dot(562+464*u,325+(y-304)*u,14,gold)
    tag(347,502,'同一种糖晶',ice,527,z=41)
    tag(1293,627,'液相较低' if not eq else '液相与晶体相等',mint,545,z=41)
    tag(788,707,('相平衡　·　无净转移' if eq else '净溶入　·　总 G 下降'),gold,750,z=43)
    if saturate:
        tag(348,601,f'活度 / 饱和活度　{f:.2f}',ice,623,z=39)


def s17():
    phase54(False)


def s18():
    phase54(True)


def s19():
    two54(1)


def s20():
    two54(2)


def s21():
    tag(802,147,'下一集　·　总压相同，氧气占比不同',ice,1464,z=45)
    for j,x in enumerate([433,1156]):
        y=411
        box(x-227,y-71,454,185,blue,50,a=.11)
        box(x-227,y-71,454,185,ice,50,4)
        line(x,y-71,x,y-108,ice,6)
        dot(x,y-157,52,ice,4)
        line(x,y-157,x+31,y-183,gold,6)
        for i in range(20):
            X=x-174+87*(i%5)+9*sin(g.T+i)
            Y=y-40+41*(i//5)+6*cos(i+g.T)
            c=gold if (i*7)%20<4+4*j else blue
            dot(X-8,Y,10,c)
            dot(X+8,Y,10,c)
        tag(x,595,'氧气　'+['20%','40%'][j],gold,626,z=43)
    closing_note()


def poster():
    for j,x in enumerate([982,1378]):
        cup54(x,632,[4,26][j],1,1,s=.89)
        tag(x,713,['很稀','快饱和'][j],ice,351,z=40)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
