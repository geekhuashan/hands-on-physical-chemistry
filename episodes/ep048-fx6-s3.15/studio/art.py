"""Episode 048 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def panels48(end=False):
    tag(791,151,'假想冷却器　·　每轮减半　·　整轮读表' if end else '假想冷却器　·　每轮减半，有哪一轮能到 0 K？',ice,1375,z=43)
    for j,x in enumerate([448,1142]):
        q=mint if not j else gold
        goal=35-j
        k=(3+j if end else min(3,int(3*cue(1,2.4)+.07)))
        temp=280/2**k
        label=f'{temp:g} K'
        tag(x,242,f'目标　{goal} K',q,610,z=45)
        box(x-273,309,546,253,ALLOY,26,5)
        box(x-234,338,344,115,blue,14,a=.14)
        tag(x-56,392,label,ice,324,z=62)
        dot(x+186,391,36,mint if goal>=temp else ALLOY)
        tag(x-56,506,f'第 {k} 轮' if k else '起点',q,295,z=36)
        if temp<=goal:
            tag(x+188,505,'停',mint,102,z=40)
        if k>=3 and (not end or not cue(-2,.38,.36)):
            tag(x,656,'停在第三轮' if not j else ('第四轮才停' if end else '也停吗？'),q,611,z=46)
    if not end or not cue(-2,.38,.36):
        tag(783,736,'起点相同　·　280 K',gray,1336,z=34)


def s01():
    panels48()


def halves(t):
    tag(440,166,'温度 / K　·　只在整轮比较',mint,722,z=38)
    arr(166,615,166,206,gray,4)
    arr(166,615,854,615,gray,4)
    tag(772,712,'轮数',ice,186,z=37)
    xy=lambda n:(166+154*n,615-342*.5**n)
    path([xy(n/40) for n in range(161)],ALLOY,5)
    for i in range(5):
        x,y=xy(i)
        tag(x,659,str(i),ice,94,z=34)
        if i<=t+.001:
            dot(x,y,11,gold)
            tag(x+38 if i==0 else x+19,y-41,f'{280*.5**i:g}',gold,142,z=36)
    x,y=xy(t)
    dash(x,y,x,615,mint,3)
    dot(x,y,14,mint)


def s02():
    halves(4*during(1,-2))
    side('轮内曲线只连接读数',2,-1)


def s03():
    tag(447,156,'目标 34 K　·　放大第三轮读数',mint,741,z=39)
    for j in range(4):
        x=231+149*j
        line(x,281,x,499,gray,3,.55)
        tag(x,543,str(33+j),ice,105,z=39)
    line(185,488,756,488,ice,4)
    tag(756,544,'K',ice,67,z=36)
    for x,y,label,q in [(380,306,'目标 34',gold),(529,412,'读数 35',mint)]:
        line(186,y,x,y,q,7)
        dot(x,y,13,q)
        tag(x+114,y,label,q,194,z=34)
    tag(438,667,'高出 1 K，不能停',gold,635,cue(1),44)
    tag(1196,248,'目标 35 K 的已经停机',mint,646,z=44)
    tag(1196,389,'目标 34 K 的再跑一轮',gold,651,cue(3),46)
    tag(1196,534,'第四轮　17.5 K',ice,629,cue(4,.45,.48),56)


def s04():
    tag(438,169,'换一杯水　·　同一支温度计',mint,716,z=37)
    for j,t in enumerate([20,10]):
        y=277+241*j
        tag(285,y,f'{t} ℃',ice,273,z=46)
        tag(605,y,f'{t+273.15} K',gold,353,z=46)
    arr(285,348,285,437,ice,5)
    arr(607,348,607,437,gold,5)
    tag(452,672,'少 10 K，占 293.15 K 的多少？',gray,705,z=35)
    tag(1202,265,'倍数要从绝对零度算',mint,627,z=42)
    tag(1207,411,'20 ℃ → 10 ℃',gold,624,cue(3,.51,.53),50)
    tag(1209,562,'绝对温度约降 3.4%',ice,633,cue(-1,.52,.55),42)


def strip48(x,y,f,q,label,w=1138):
    dashed_box(x,y,w,59,gray,3,.54,6)
    box(x,y,w*f,59,q,6,a=.84)
    tag(x+w+137,y+27,label,q,220,z=42)


def s05():
    tag(800,164,'只把剩下的那段再平分',ice,1338,z=44)
    strip48(137,256,1,ice,'280 K')
    with layer(opacity=cue(2,.47,.46)):
        strip48(137,422,.5,blue,'140 K')
        dash(706,231,706,530,blue,4)
    with layer(opacity=cue(-2,.46,.61)):
        strip48(137,583,.25,gold,'70 K')
        dash(422,406,422,682,gold,4)
    tag(792,719,'同一把尺　·　从 0 K 量起',gray,1249,z=35)


def s06():
    tag(436,169,'纸带的分法',mint,694,z=42)
    for i in range(5):
        with layer(opacity=cue(1,.42,.3-i*.31)):
            strip48(132,232+97*i,2**(-i),gold if i==4 else blue,f'{280*2**(-i):g} K',425)
    side('有限轮数　·　n 为非负整数',1,2,size=47)


def cylinder48(u,title,book=False):
    x=434
    tag(x,168,title,ice,673,z=39)
    box(183,358,503,277,ALLOY,21,17,.86)
    for i in range(9):
        line(194,374+27*i,214,357+27*i,ice,4)
        line(661,374+27*i,681,357+27*i,ice,4)
    y=412-76*u
    box(219,y,432,202+76*u,blue,2,a=.23)
    for i in range(7):
        for j in range(5):
            xx=251+61*i+3*sin(i*81+5*j+2*g.T)
            yy=y+(j+.5)*(204+76*u)/5+3*cos(i*81+17*j+2*g.T)
            dot(xx,yy,11,ice)
    path([(219,288),(219,616),(651,616),(651,288)],ice,6)
    box(218,y-18,434,25,blue,6)
    for i in range(5):
        box(254+71*i,y-54,64,36,gold,6,a=1 if i<3 else 1-u)
    tag(431,714,'控制外压　·　位移示意',gray,671,z=34)
    if book:
        box(919,288,600,243,PAPER,16)
        tag(1214,347,'上册 §3.15　197–198 页',navy,565,z=33)
        tag(1216,423,'绝对零度不能达到原理',navy,570,z=41)
        line(986,484,1448,484,ALLOY,4)


def s07():
    cylinder48(0,'封闭样品　·　绝热外套',cue(4)==0)
    with layer(opacity=cue(4)):
        tag(1214,356,'隔热　·　可调外压',mint,612,z=44)
        tag(1214,486,'熵会变吗？',gold,558,z=50)


def s08():
    cylinder48(during(2,-2),'绝热　·　可逆极限')
    tag(1188,284,'无摩擦　·　无其他耗散',mint,608,z=41)
    tag(1194,432,'调节压力',ice,602,z=54)
    tag(1201,572,'熵怎么变？',gold,615,cue(-1),55)


def s09():
    arr(188,632,188,167,gray)
    arr(188,632,810,632,gray)
    tag(149,156,'S',ice,89,z=41)
    tag(782,700,'压力',ice,183,z=37)
    a=cue(4,1.4)
    line(706,390,706-411*a,390,mint,6)
    for j,x in enumerate([706,295]):
        with layer(opacity=cue(4,.49,-1.17) if j else 1):
            dot(x,390,14,gold if j else blue)
            dash(x,390,x,632,gray,3)
            tag(x,321,'乙' if j else '甲',gold if j else blue,139,z=44)
    tag(451,212,'等熵路径',mint,392,z=43)
    side('绝热可逆',3,-1)


def s10():
    tag(804,156,'同一物质　·　两个压力下的熵',mint,1349,z=43)
    for i,x in enumerate([451,1148]):
        q=gold if i else blue
        tag(x,248,['甲','乙'][i],q,513,z=47)
        with layer(opacity=.43+.57*cue(2)):
            box(x-246,540,492,76,ALLOY,6)
            tag(x,578,'零点 S₀',navy,406,z=36)
        with layer(opacity=.24+.76*cue(4)):
            box(x-246,326,492,214,q,6,a=.24)
            tag(x,414,'从零开始的积分',q,484,z=41)
            tag(x,484,['积到 T₁','积到 T₂'][i],ice,345,z=37)
    tag(789,704,'底座只代表相同的起算值　·　不表示熵一定非零',gray,1365,z=34)

def compare48(phase):
    u=max(.14,during(2,-2)) if phase==1 else 1
    cut=1 if phase<3 else 1-cue(4,.93,.98)
    if phase==1:
        tag(793,156,'绝热可逆　·　两端的熵相等',mint,1372,z=43)
    elif phase==2:
        tag(796,154,'低温示例　·　同一温度下乙的纵坐标是甲的 8 倍',ice,1428,z=42)
    else:
        tag(787,154,'反过来试　·　假设乙能到达 0 K',gold,1394,z=44)
    for j,x in enumerate([192,926]):
        q=gold if j else blue
        f=8 if j else 1
        end=(4*cut if j else 8)
        xy=lambda t:(x+62*t,593-2.29*f*t*t)
        arr(x,593,x+577,593,gray)
        arr(x,593,x,235,gray)
        tag(x-54,216,'Cₚ / T',ice,138,z=33)
        tag(x+534,665,'T / K',ice,133,z=32)
        tag(x+238,242,['甲','乙'][j],q,229,z=43)
        for t in [0,4,8]:
            line(x+t*62,593,x+t*62,604,gray,3)
            tag(x+t*62,628,str(t),ice,72,z=32)
        path([xy((4 if j else 8)*i/96) for i in range(97)],q,6)
        st=u*end
        if st>.01:
            poly([xy(st*i/96) for i in range(97)]+[(xy(st)[0],593)],q,0,.49)
            line(*xy(st),xy(st)[0],593,q,4)
            dot(*xy(st),10,q)
        if phase==2:
            with layer(opacity=cue(2)*(1-cue(-3))):
                tx,ty=xy(4)
                dash(tx,272,tx,593,mint,4)
                dot(tx,ty,12,mint)
                tag(x+103,402 if j else 458,'8 份' if j else '1 份',mint,178,z=37)
        if phase==1:
            tag(x+237,712,'扣去同一个 S₀',q,589,z=38)
        else:
            label=f'积到 {end:g} K'
            if phase==3:
                label=('面积为零' if not cut else '把上限推向零') if j else '正面积'
            tag(x+228,711,label,q,548,z=42)
    if phase<3 or cut>=1 or cut<=0:
        tag(797,478,'＝' if cut>=1 else '≠',mint if cut>=1 else gold,116,z=58)


def s11():
    compare48(1)


def s12():
    compare48(2)


def s13():
    compare48(3)


def s14():
    tag(789,164,'绝对零度不能达到原理',mint,1372,z=55)
    tag(803,274,'从正温度开始，最后一步和第一步一样',ice,1344,z=43)
    for j in range(4):
        x=241+j*363
        with layer(opacity=cue([1,3,-2,-1][j],.8,.4) if j else 1):
            box(x-128,359,256,126,blue,14,4)
            tag(x,420,'T > 0',ice,218,z=49)
            if j:
                arr(x-214,422,x-150,422,gold,5)
            tag(x,552,['初态','一步之后','再走一步','最后一步'][j],gray,295,z=35)
    tag(799,695,'有限次物理操作，到不了 0 K',gold,1433,cue(-2),50)


def carnot48(trial):
    tag(447,160,'假设冷端是零' if trial else '先有两个正温热源',gold if trial else mint,692,z=42)
    for i,y in enumerate([243,645]):
        q=blue if i else gold
        box(129,y-44,630,88,q,14,a=.32)
        tag(443,y,'高温热源　T热 > 0' if i==0 else ('冷端　0 K ？' if trial else '低温热源　T冷 > 0'),ice,563,z=40)
    box(255,383,298,119,ALLOY,32,6)
    tag(404,444,'卡诺循环',ice,257,z=40)
    arr(403,298,403,370,gold,6)
    arr(403,517,403,587,blue,6)
    arr(567,440,732,440,mint,6)
    tag(662,390,'做功',mint,159,z=37)
    tag(1198,287,'η = 1 − T冷 / T热',ice,636,z=52)
    if trial:
        tag(1199,457,'100% ？',gold,639,cue(-1,.59,.62),67)
        tag(1192,610,'只做形式代入',gray,605,cue(-2),39)
    else:
        tag(1200,434,'可以取极限',mint,628,cue(2),48)
        tag(1195,570,'能假设 0 K 的冷源吗？',gold,629,cue(-2,.57,.59),43)


def s15():
    carnot48(True)


def s16():
    carnot48(False)


def s17():
    panels48(True)
    tag(788,682,'换成目标 0 K　·　没有有限解',gold,1326,cue(-2,.36,.36),49)


def s18():
    tag(459,219,'每轮减半',ice,652,z=47)
    tag(456,366,'正目标总能达到或越过',mint,741,z=42)
    tag(452,507,'有限次到不了零',gold,700,z=49)
    with layer(182,17,.81,opacity=cue(3)):
        for i,q in enumerate([gold,blue]):
            box(886+i*354,216,276,413,q,7,a=.16)
            tag(1015+i*360,282,'屋内' if not i else '屋外',q,236,z=40)
        box(1161,188,80,463,ice,6,a=.55)
        for i in range(3):
            y=368+82*i
            arr(962,y,1436,y,gold,6)
            dot(988+(427*(.32*g.T+i/3))%427,y,11,ice)
        tag(1194,708,'下一集　·　玻璃还在产生熵吗？',mint,781,z=43)
    closing_note()


def poster():
    with layer(1182,449,.95):
        tag(0,-256,'每轮减半　·　整轮读表',mint,739,z=42)
        for j in range(4):
            y=-123+103*j
            dashed_box(-328,y,457,57,gray,3,.67,9)
            box(-328,y,457*2**(-j),57,gold if j==3 else blue,8)
            tag(242,y+26,f'{280/2**j:g} K',ice,218,z=43)
        tag(0,337,'下一个目标　34 K',gold,666,z=50)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
