"""Episode 035 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def rotor(x,y,r,angle):
    with layer(x,y,r/100):
        dot(0,0,99,'203e54')
        for i in range(4):
            with layer(turn=i*pi/2+angle):
                ellipse(49,-7,43,22,blue if i%2 else mint)
                if i==0:dot(78,-8,8,ice)
                line(10,0,49,-7,navy,3,.42)
        dot(0,0,22,gold)
        dot(0,0,10,ALLOY)
        ellipse(0,0,101,101,ALLOY,3)


def cup(x,y,temp,warm):
    with layer(x,y):
        box(-125,-154,250,162,sheen(-125,250),24)
        box(-111,-111,222,108,gold if warm else blue,17,a=.82)
        box(-136,-162,272,30,sheen(-136,272),12)
        box(-61,-200,122,43,ALLOY,9)
        tag(0,-58,temp,navy,199,z=44)


def pair(answer=False):
    tag(801,178,'同一间屋　·　空气 300 K　·　转动示意',ice,1255,z=36)
    for j,x in enumerate([416,1184]):
        line(x,396,x,464,ALLOY,10)
        if answer:
            start,stop,_=g.playing[4]
            temp=round(330-30*during(5,5)) if j else 300
            dt=clamp((g.T-stop)/1.15)
            angle=2.7*j*(min(g.T,stop)+1.15*(dt-dt*dt+dt**3/3))
            message=('有温差，能暂时供功' if temp>300 else '已同温，停止供功') if j else '没有持续动力'
        else:
            temp=300+30*j
            angle=g.T*2*pi
            message='起转 60 转/分'
        rotor(x,317,99,angle)
        cup(x,617,f'{temp} K',temp>300)
        tag(x,685,message,gold if temp>300 else mint,663,z=42)


    line(800,212,800,684,gray,2,.42)


def s01():
    pair()
    tag(802,731,'松手以后，哪一杯还能给扇轴送功？',ice,1294,z=34)


def s02():
    cup(451,657,'330 K',True)
    rotor(451,260,91,g.T*2.31)
    flow(451,465,451,362,gold,cue(2))
    flow(521,479,682,479,blue,cue(-1))
    tag(731,418,'空气',blue,222,cue(-1),38)
    tag(734,552,'300 K',blue,218,cue(-1),35)
    tag(191,487,'热机',ice,240,z=37)
    line(247,481,379,481,gray,2.6)
    tag(212,304,'轴功',gold,193,cue(-2),39)
    side('一杯水和室内空气',1,-1)


def s03():
    v=clamp(g.T/7)
    rotor(443,422,185,2*pi*7*(v-v*v+v**3/3))
    tag(445,163,'初速 60 转/分　·　滑行示意',ice,693,z=36)
    tag(450,686,'白点跟着扇叶走',g.sub,698,z=37)
    side('有阻力，手已经松开',1,-2)


def gear(u,extension):
    with layer(262,423,1,2*pi*u):
        for i in range(12):
            with layer(turn=i*pi/6):
                box(-16,-152,32,50,ALLOY,7)
        dot(0,0,130,'537c94')
        dot(0,0,99,navy)
        for i in range(6):
            a=i*pi/3
            line(0,0,100*cos(a),100*sin(a),ALLOY,15)
        dot(0,0,31,ALLOY)
        dot(0,-117,13,gold)
    dash(262,201,262,263,gold,3)
    X=654+132*extension
    path([(438+(X-438)*j/18,414+(0 if j in [0,18] else 44*(-1)**j))for j in range(19)],mint,6)
    line(437,356,437,475,ALLOY,9)
    line(X,356,X,475,ALLOY,9)
    bracket(438,551,X,551,mint,4)
    tag(601,626,'弹簧长度',mint,394,z=38)


def s04():
    u=during(1,2)
    gear(u,1-.93*u)
    tag(446,169,'标记转过一周',gold,640,cue(3),38)
    side('先找隐藏的动力',3,-2)


def s05():
    u=during(1,3)
    gear(u,sin(pi*u)**2)
    tag(455,168,'这一回，弹簧也复位' if u==1 else '看齿轮，也看弹簧',ice,671,z=37)
    side('飞轮速度、工质也要还原',4,-1)


def one_source(q,bad=True):
    box(123,194,676,86,HOT,12,a=.24)
    tag(463,236,'单一热源',gold,630,z=43)
    flow(286,292,286,410,gold,1)
    tag(437,354,f'{q} J',gold,240,z=43)
    dot(284,514,91,ALLOY)
    tag(282,509,'循环',navy,162,z=37)
    flow(393,515,626,515,mint,1)
    tag(517,447,f'{q} J 功',mint,260,z=37)
    brass(705,560,.74)
    tag(464,686,'不可能同时满足' if bad else '只作假设，尚未判断',red if bad else gray,711,z=39)


def s06():
    one_source(3,False)
    side('假设　·　装置已复原',2,-2)


def s07():
    one_source(3)
    side('开尔文表述',1,-3)


def s08():
    v=during(2,4)-during(-2,-1)
    X=470+266*v
    tag(446,183,'理想气体　·　温度固定',ice,642,z=37)
    box(124,323,618,229,blue,11,a=.16)
    gas(136,333,X-152,209,33,r=6)
    line(X,321,X,555,ALLOY,17)
    dash(470,270,470,576,g.sub,3)
    if g.T<g.playing[-2][0]:
        flow(236,689,236,571,gold,1)
        flow(X,294,X+92,294,mint,1)
        tag(503,651,'吸热　·　对外做功',mint,436,z=33)
    else:
        flow(236,571,236,689,gold,1)
        flow(X+92,294,X,294,mint,1)
        tag(518,651,'放热　·　外界做功',mint,472,z=33)
    if g.T<g.playing[-2][0]:
        side('还要查体积',2,5)
    else:
        tag(1208,221,'等温压回去',mint,670,z=37)
        tag(1208,373,'复位也要输入功',gold,646,z=48)
        tag(1208,533,'复位后净输出不能为正',ice,636,z=38)


def sinks(x=426,w=620,high='600 K',low='300 K'):
    for y,q,name in [(199,gold,'高温端　'+high),(665,blue,'低温端　'+low)]:
        box(x-w/2,y-40,w,80,q,12,a=.23)
        tag(x,y,name,q,w-32,z=40)


def s09():
    sinks(446,615,'室内','冷藏室')
    flow(367,613,367,499,blue,cue(1))
    tag(644,561,'有外界输入',mint,304,cue(-2),33)
    dot(367,429,69,ALLOY)
    tag(367,429,'冰箱',navy,118,z=33)
    flow(367,353,367,249,gold,cue(1))
    flow(704,429,457,429,mint,cue(-2))
    tag(601,379,'电功',mint,252,cue(-2),38)
    tag(1216,238,'克劳修斯表述',gold,658,z=47)
    tag(1211,337,'把热从冷处送到热处',ice,651,z=38)
    tag(1212,412,'不能没有别的影响',mint,640,cue(3),39)
    with layer(opacity=cue(-3)):
        box(909,493,604,168,PAPER,9)
        tag(1208,540,'§3.2　上册第 148–150 页',navy,557,z=34)
        tag(1208,604,'热力学第二定律',navy,531,z=33)


def machine(recovery=False,intro=False):
    sinks(443,654)
    dot(455,422,67,ALLOY)
    tag(455,422,'热机',navy,126,z=33)
    flow(455,247,455,350,gold,cue(1))
    tag(585,302,'600 J',gold,186,z=39)
    if intro:return
    flow(455,496,455,618,blue,1)
    tag(585,551,'400 J',blue,187,z=39)
    flow(533,422,723,422,mint,1)
    tag(686,370,'200 J 功',mint,236,z=36)
    if recovery:
        flow(221,618,221,246,red,cue(1))
        tag(306,447,'400 J',red,148,z=37)
        tag(306,361,'假设',red,145,z=35)
    else:
        y=580-76*during(2,-2)
        line(752,420,752,y-65,gray,3)
        brass(752,y,.78)


def s10():
    machine(intro=True)
    side('图 3.1　·　两热库，数字自拟',2,3)


def s11():
    machine()
    side('每个量取正的大小',2,-2)


def s12():
    machine(True)
    side('假想回路　·　红色向上',1,2)


def s13():
    machine(True)
    side('图 3.1　·　只看热库',2,-3)
    tag(1212,665,'重物仍得到 200 J',mint,632,cue(-1),38)


def s14():
    one_source(200)
    side('不可能　·　反证第一步',1,-2)


def reverse(active=True):
    sinks(441,679)
    for x,s in [(241,'假想机'),(636,'制冷机')]:
        dot(x,424,86,'aa5250' if x<400 else '275878')
        tag(x,424,s,ice,149,z=35)
    flow(241,253,241,332,red,1)
    tag(351,295,'200 J',red,178,z=37)
    flow(337,424,540,424,mint,1)
    tag(438,486,'功 200 J',mint,228,z=36)
    if active:
        flow(636,617,636,518,blue,1)
        flow(636,327,636,249,gold,1)
        tag(529,294,'300 J',gold,178,z=37)
        tag(528,563,'100 J',blue,187,z=37)


def s15():
    reverse(False)
    side('第二种假设　·　红色装置',1,-2)


def s16():
    reverse()
    side('只看右侧制冷机',1,3)


def s17():
    sinks(453,633)
    flow(452,614,452,251,red,1)
    tag(303,422,'100 J',red,235,z=44)
    tag(631,431,'外功 0 J',mint,241,z=37)
    side('假设的净效果　·　不可能',1,1)
    tag(1212,661,'两种说法等效',mint,522,cue(-2),41)


def s18():
    cup(438,537,f'{330-during(3,3):.1f} K',True)
    tag(443,182,'100 g 水　·　空气 300 K',ice,671,z=39)
    tag(445,250,'比热容约 4.2 J/(g·K)',mint,642,z=34)
    tag(444,666,'420 J/K × 1 K ≈ 420 J',gold,678,cue(4),39)
    side('降满 1 K 时',4,4)


def s19():
    q,c,w=m.bound(330,300,420)
    tag(452,180,'按初温 330 K 估上界',mint,639,z=41)
    tag(445,280,'水放出 420 J',ice,582,z=46)
    box(109,374,666*c/q,87,blue,5)
    box(109+666*c/q,374,666*w/q,87,gold,5)
    line(744,474,704,513,gold,3)
    tag(622,557,'轴功 ≤ 38.2 J',gold,382,z=38)
    tag(274,557,'排热 ≥ 381.8 J',blue,325,z=37)
    tag(444,687,'实际水温在降，最大值更低',ice,673,z=35)
    side('可逆热机，热库 330 K 与 300 K',1,-2)


def s20():
    if g.T<next(c[0] for c in g.playing if '换台' in c[2]):
        pair(True)
        return
    with layer(120,2,.90):sinks(1190,568,'320 K','300 K')
    for j,x in enumerate([1036,1351]):
        dot(x,412,65,ALLOY)
        tag(x,412,'甲乙'[j],navy,103,z=43)
        flow(x,249,x,337,gold,1)
        flow(x,492,x,556,blue,1)
    tag(459,205,'下一集　·　卡诺定理',mint,704,z=38)
    tag(454,362,'换一种工质',ice,676,z=54)
    tag(457,495,'能突破效率上限吗？',gold,708,z=47)
    closing_note()


def poster():
    line(1207,411,1207,492,ALLOY,15)
    rotor(1207,322,171,.45)
    cup(1207,697,'300 K',False)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
