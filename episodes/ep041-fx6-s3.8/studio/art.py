"""Episode 041 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def basin(x,y,temp,scale=1):
    with layer(x,y,scale):
        dish(0,64,.98,.76,steam=clamp((temp-293)/18)*.47)
        line(115,0,115,-194,ice,10)
        dot(115,4,13,red)
        line(115,0,115,-44-6.5*(temp-293),red,6)
        for i in range(5):line(127,-44-i*32.5,148,-44-i*32.5,ice,3)
        display(-55,-156,f'{temp:.0f} K',237,82)


def axle(x,y,u=1,spin=True):
    with layer(x,y):
        ellipse(0,0,63,63,ALLOY,7)
        for j in range(6):
            a=pi*j/3+(g.T*1.4 if spin else 0)
            line(0,0,58*cos(a),58*sin(a),gold,7)
        dot(0,0,15,ice)
        if u>.001:
            flow(64,0,136,0,gold,u,6)


def pair(done=False):
    tag(800,165,'水各 1 kg　·　房间 293 K　·　恒热容模型',ice,1356,z=39)
    for j,(x,t) in enumerate([(412,313),(1153,303)]):
        basin(x-86,408,t,.9)
        axle(x+194,371,0,False)
        tag(x,524,f'温差 {t-293} K　·　放热 {m.limits(t)[0]:.0f} kJ',blue,640,z=40)
        tag(x,616,(f'最多做功 {m.limits(t)[1]:.2f} kJ' if done else '最多做功　？'),gold,661,z=49)
    line(791,222,791,659,gray,3)
    tag(793,714,'温差减半，最大功约剩四分之一' if done else '轴能得到的功也少一半吗？',mint,1251,1 if done else cue(-2),40)


def s01():
    pair()


def s02():
    basin(360,442,313)
    flow(591,440,671,440,gold,cue(2))
    axle(747,440,cue(3))
    tag(446,651,'趁水比屋子暖，试着带动轴',ice,698,z=39)
    side('温差做功',2,-1)
    with layer(opacity=cue(1)*(1-cue(-2))):
        box(886,594,633,107,PAPER,16)
        tag(1201,647,'§3.8　熵和能量退降　166–167 页',navy,601,z=32)


def s03():
    for x,t,c in [(279,313,gold),(622,303,mint)]:
        tag(x,178,'初温 '+str(t)+' K',c,315,z=39)
        box(x-64,246,128,373,navy,15)
        v=t-293
        box(x-57,600-16*v,114,16*v,c,6,a=.72)
        tag(x,673,'高 '+str(t-293)+' K',c,289,z=39)
        dot(x,600-16*v,12,c,cue(4 if t==313 else -1))
    line(135,602,769,602,blue,6)
    tag(465,554,'室温',blue,140,z=33)
    side('充分混匀，忽略蒸发',1,-2)


def s04():
    u=during(1,-1)
    basin(473,448,313-u,1.19)
    box(143,633,625,58,navy,13)
    box(143,633,625*u,58,gold,13,a=.79)
    tag(461,173,'313 K → 312 K',ice,610,z=51)
    side('固定热容近似',2,-2)


def s05():
    tag(457,163,'一格代表 4.2 kJ',ice,663,z=40)
    for j,(t,x,v) in enumerate([(313,285,during(1,1)),(303,636,during(4,4))]):
        count=t-293
        for i in range(count):
            box(x-99,581-19*i,198,15,gold,3,a=clamp(v*count-i))
        tag(x,651,f'{int(round(v*count))} 份',ice,250,z=39)
    line(130,610,790,610,gray,3)
    side('水交出的热',1,3)


def stage(t):
    tank(441,206,638,112,gold,f'水　{t:.1f} K')
    tank(441,657,638,111,blue,'房间　293 K')
    axle(340,425,1 if t>293 else 0,spin=t>293)
    if t>293:
        flow(340,264,340,358,gold,1,9)
        flow(340,492,340,595,blue,1,8)
    tag(628,357,'理想热机',mint,253,z=37)
    display(629,470,f'{100*(1-293/t):.2f}%',309,97)


def s06():
    stage(313-9*during(2,-1))
    side('可逆极限，表显效率',1,-2)


def s07():
    stage(313)
    side('回到起温　·　温度用 K',1,-2)


def s08():
    v=clamp((g.T-g.playing[2][0]+1.49)/1.42)
    t=303-10*v
    stage(t)
    tag(1194,241,'卡诺上限　·　从 303 K 看起',mint,645,z=35)
    tag(1199,396,'303 K 时约 3.30%',ice,628,z=51)
    tag(1199,543,'293 K 时为零',gold,587,cue(3),48)


def area(start=313,end=293,idle=False):
    xy=lambda t:(187+27*(t-293),628-5800*(1-293/t))
    arr(156,628,796,628,ice,4)
    arr(156,628,156,177,ice,4)
    for t in [293,303,313]:
        x,y=xy(t)
        line(x,628,x,640,gray,4)
        tag(x,667,str(t),ice,105,z=32)
    tag(692,720,'水温 T / K',ice,233,z=32)
    tag(155,143,'效率',ice,157,z=34)
    for v in [3,6]:
        y=628-58*v
        tag(107,y,str(v)+'%',ice,83,z=29)
        dash(156,y,751,y,gray,2)
    for i in range(100):
        t=293+i*.2
        if t<start and t+.1>=end:
            x,y=xy(t+.1)
            box(x-2.7,y,5.7,628-y,(red if idle else gold) if t>=303 else mint,0,a=.65)
    path([xy(293+.1*j) for j in range(201)],ice,5)
    for t in [303,313]:
        x,y=xy(t)
        dash(x,y,x,628,gray,3)
    dot(*xy(end),11,gold)
    tag(381,213,'房间 293 K',blue,357,z=37)


def s09():
    t=313-20*during(1,-1)
    area(313,t)
    side('从高温端向左累积',1,-2)
    tag(1212,644,f'累计 {m.limits(313)[1]-m.limits(t)[1]:.2f} kJ',mint,525,z=40)


def s10():
    area(303+10*during(-2,-2))
    side('各降到室温　·　1 kg 水',1,-1)
    tag(1215,650,'合计含青、金两块',ice,615,cue(-2),37)


def s11():
    for j,(t,q) in enumerate([(313,gold),(303,mint)]):
        w=m.limits(t)[1]
        y=282+224*j
        tag(453,y-76,f'{t} K 起步　·　最多 {w:.2f} kJ',q,673,z=40)
        box(153,y,219*w,80,q,7)
    tag(454,672,'0.70 ÷ 2.74 ≈ 26%',ice,651,z=45)
    side('水盆与恒温热库要分开',3,-2)

def relay(mode):
    tank(449,191,678,89,gold,'热库 A　313 K')
    tank(449,675,678,91,blue,'热库 C　293 K')
    tank(644,388,321,85,mint,'B　303 K')
    if mode in (0,1,3):
        flow(197,240,197,353,gold,1,7)
        tag(312,286,'42 kJ',gold,204,z=35)
        axle(197,424)
        flow(197,497,197,627,blue,1,7)
        tag(395,379,'W₁',gold,91,z=35)
        tag(331,559,'39.32 kJ' if mode!=0 else 'Q − W₁',blue,219,z=34)
    if mode in (2,3):
        box(535,237,79,107,ALLOY,5,a=.45)
        flow(574,242,574,340,gold,1,7)
        tag(700,273,'42 kJ',gold,174,z=36)
        tag(701,318,'导热',gray,142,z=30)
        with layer(opacity=1 if mode==3 else cue(3)):
            flow(574,433,574,469,mint,1,6)
            tag(702,458,'42 kJ',mint,177,z=31)
            with layer(166,144,.71):axle(574,524)
            tag(737,522,'W₂',gold,96,z=36)
            flow(574,566,574,628,blue,1,6)
            tag(711,593,'40.61 kJ',blue,182,z=34)


def s12():
    relay(0)
    side('只选一条路　·　图 3.9',1,-2)


def s13():
    relay(1)
    side('第一种　·　理想热机',1,-2)


def s14():
    relay(2)
    side('第二种　·　多一次导热',1,-2)


def s15():
    relay(3)
    tag(1209,174,'图 3.9　两种方案',ice,589,z=42)
    tag(1209,286,'W₁ ≈ 2.68 kJ',gold,563,z=46)
    tag(1209,383,'W₂ ≈ 1.39 kJ',mint,563,z=46)
    tag(1209,494,'功差约 1.30 kJ',ice,582,z=48)
    tag(1209,587,'由未舍入的数相减',gray,578,z=34)
    tag(1209,685,'比较同样的 42 kJ',blue,590,z=40)


def s16():
    tank(435,211,632,112,gold,'A　313 K')
    tank(435,644,632,112,mint,'B　303 K')
    flow(435,272,435,579,gold,1,7)
    tag(258,430,'42 kJ',ice,238,z=43)
    tag(638,345,'−134.19 J/K',gold,295,z=37)
    tag(638,506,'+138.61 J/K',mint,295,cue(2),37)
    side('按未舍入值相减',2,-2)


def s17():
    tag(457,152,'直接传热的熵增约 4.43 J/K',ice,714,z=38)
    for j,(s,q) in enumerate([('两条路的功差',gold),('环境温度 × 总熵增',mint)]):
        y=313+246*j
        tag(456,y-83,s,q,664,z=40)
        box(143,y,618*(1 if not j else during(1,3)),76,q,9)
        if j:tag(454,y+38,'293 K × 4.43 J/K',ice if g.T<g.playing[1][1] else navy,572,cue(2),39)
        else:tag(454,y+38,'约 1300 J',navy,586,z=41)
    side('恒温冷端　·　热库算例',3,-3)


def s18():
    t=313-10*during(2,3)
    area(313,t,True)
    side('红色　·　面积乘 C 是错过的功',1,4)
    tag(1216,671,f'水温 {t:.1f} K',red,572,z=42)


def s19():
    basin(457,410,303)
    tag(455,155,'1 kg 水，C = 4.2 kJ/K',ice,696,z=41)
    tag(452,583,'293 K × 6.97 J/K',mint,625,z=44)
    tag(452,672,'2042 J ≈ 2.04 kJ',gold,610,z=47)
    side('现在是水盆的前十度',1,-3)


def s20():
    if g.T<g.playing[-4][0]:
        pair(True)
        return
    tag(449,237,'下一集　·　四颗珠子',mint,666,z=46)
    tag(448,389,'全在同一边',ice,697,z=52)
    tag(450,537,'能有多常见？',gold,642,z=51)
    box(910,234,550,316,blue,10,6)
    dash(1185,234,1185,550,gray,3)
    for j,q in enumerate([mint,blue,red,gold]):
        x,y=982+124*(j%2),324+134*(j//2)
        dot(x,y,47,q)
        tag(x,y,str(j+1),navy,66,z=43)
    closing_note()


def poster():
    with layer(828,29,.97):
        basin(372,466,303,1.2)
        tag(385,660,'同一间屋子　·　293 K',mint,657,z=45)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
