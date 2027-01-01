"""Episode 019 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import gasboard
import thermal
import model as m




def graph(*a,fs=30,**k):
    """Shared axes, with tick labels large enough to read on a phone."""
    return gasboard.graph(*a,fs=max(30,fs),**k)


def therm(x,y,h,level,lo=0,hi=100,q=None,ticks=5,labels=True):
    """Shared thermometer, with larger tick labels."""
    thermal.therm(x,y,h,level,lo,hi,q,ticks,False)
    for k in range(ticks+1) if labels else ():
        txt(x+48,y-h*k/ticks,f'{mix(lo,hi,k/ticks):g}',30,g.sub,-1)


def two_pots(t,labels=True):
    desk(454,589,799)
    for i,x in enumerate([243,665]):
        heat,loss,energy,rise=m.account(t,8-4*i)
        cooker(x,588,.81,f'+{rise:.1f} ℃' if labels else '600 W',i,t/60)
        display(x,205,f'{heat:.1f} kJ',238,88,.84)
        tag(x,657,'加厚保温' if i else '普通外壳',mint if i else gold,327)


def s01():
    two_pots(60)
    tag(448,727,'整锅等热容模型　·　温升示例',gray,731,z=34)
    tag(1214,221,'初温相同　·　加热一分钟',mint,624,z=39)
    tag(1214,338,'各用电 36 kJ',ice,600,cue(2,.3,.4),55)
    tag(1214,463,'左升 7 ℃　右升 8 ℃',gold,640,cue(3,.4,.4),51)
    tag(1214,604,'为什么差一度？',mint,589,cue(5),45)


def s02():
    two_pots(60)
    tag(448,727,'整锅等热容模型　·　温升示例',gray,731,z=34)
    tag(1215,263,'这一度从哪儿来？',ice,599,z=45)
    tag(1215,394,'右边多输入了电？',blue,610,cue(2),45)
    tag(1215,522,'左边多散出了热？',gold,610,cue(3),45)
    tag(1215,647,'先选一个',gray,539,cue(4),36)


def s03():
    two_pots(0,False)
    tag(448,727,'整锅等热容模型',gray,617,z=34)
    tag(1212,222,'初温、米量、水量分别相同',ice,616,cue(2),40)
    tag(1212,336,'每台 600 W',gold,599,cue(5),52)
    tag(1212,447,'右边只改散热，热容不变',mint,620,cue(6),38)
    with layer(opacity=cue(3)):
        box(909,535,597,162,PAPER,13)
        tag(1207,586,'§2.4　上册第 79–81 页',navy,551,z=32)
        tag(1207,648,'热力学第一定律',navy,558,z=37)


def shell(inner=0):
    cable(320,549,833,456)
    cooker(386,619,1.01,'600 W',heat=1,cut=True)
    dashed_box(137+inner*101,218+inner*196,501-inner*208,430-inner*294,mint)
    tag(736,419,'电线',blue,129)


def s04():
    shell()
    tag(407,158,'封闭系统',mint,341,cue(5),33)
    tag(405,706,'外壳、加热盘、内锅、米和水',g.ink,650,cue(3))
    side('在整机外面画线',3,5)


def s05():
    shell()
    flow(802,510,585,510,blue,cue(1))
    flow(355,568,355,441,gold,cue(2))
    flow(419,568,419,441,gold,cue(2))
    tag(382,702,'加热盘  →  内锅',gold,558,cue(2))
    side('只记跨界那一次',1,4)


def s06():
    a=during(1,2)
    shell(a)
    flow(386,568,386,432,gold,cue(3))
    tag(394,698,'换一条边界',mint,620,cue(1))
    side('系统变了',1,3)


def s07():
    b,c,r,p=colors()
    entries([('内能的变化','ΔU',c,4),('吸收的净热量','Q',r,5),('外界做的净功','W',b,6)],gap=141)
    note(458,692,'整体动能、势能的变化忽略')
    side('封闭系统',5,6)


def s08():
    b,c,r,p=colors()
    cooker(459,596,.70,'整锅',heat=1)
    dashed_box(266,302,385,310,c)
    flow(82,501,290,501,b,cue(2))
    flow(611,411,815,411,r,cue(4))
    tag(167,421,'电功',b,216,cue(2),35)
    tag(167,471,'+36 kJ',b,208,cue(2),38)
    tag(739,338,'Q < 0',r,185,cue(4),36)
    tag(1213,260,'以锅为系统',mint,566,z=40)
    tag(1213,394,'电功正，散热负',gold,602,cue(3),53)
    tag(1213,528,'W = +36 kJ，Q = −8 kJ',ice,643,cue(6,.3,.4),40)


def s09():
    b,c,r,p=colors()
    ledger([('电功输入',36,b,0),('散热项',-8,r,0),('内能增加',28,c,0)],unit='kJ')
    note(451,684,'长度比较绝对值，方向看符号')
    side('U 是状态函数',2,4)


def s10():
    b,c,r,p=colors()
    t=during(2,4)*60
    display(454,305,f'{t*600:,.0f} J',402,117)
    track(144,518,622,[(0,'0'),(15,'15'),(30,'30'),(45,'45'),(60,'60 s')],0,60,t,b)
    tag(453,661,'600 W　·　每秒输入 600 J',c,727,cue(3,.33,.4),39)
    side('功率 × 时间',4,5)


def s11():
    b,c,r,p=colors()
    cooker(336,605,1.04,cut=True,heat=cue(1))
    therm(686,539,291,during(2,4),0,1,r,2)
    tag(721,192,'温升 / ℃',g.ink,213)
    tag(403,686,'升 1 ℃ 需多留 4 kJ',c,632,cue(5,.32,.4),38)
    tag(1212,265,'有效热容',mint,610,z=40)
    tag(1212,394,'整锅 C = 4 kJ/K',gold,621,cue(5,.32,.40),51)
    tag(1212,531,'温度接近，忽略明显相变',ice,626,cue(3),39)


def strips(thick):
    b,c,r,p=colors()
    a=cue(2)
    W,Q,U,T=m.account(60,4 if thick else 8)
    ledger([('电功输入',W,b,0),('散热项',Q,r,0),('内能增加',U,c,0)],unit='kJ')
    blocks(182,667,round(T),c,cue(4),47,26,7)
    tag(745,678,'一格 4 kJ',ice,199,cue(4),30)


def s12():
    strips(False)
    side('普通锅',2,5)


def s13():
    strips(True)
    side('加厚保温',3,4)


def loss_area(t):
    b,c,r,p=colors()
    xy=graph(181,591,599,317,[(0,'0'),(30,'30'),(60,'60')],[(0,'0'),(400/3,'133.3'),(800/3,'266.7')],'时间 / s','散热功率 / W',0,60,0,300)
    fn=lambda x:80*x/18
    with layer(opacity=1):
        u=60*(.25+.75*during(5,8)) if g.i==14 else 60
        under(xy,fn,0,u,r,opacity=.13)
        curve(xy,fn,0,u,r)
        if g.i==15:
            under(xy,fn,0,t,r,opacity=.52)
            curve(xy,lambda x:fn(x)/2,0,60,c,5)
            point(*xy(t,fn(t)*.5),c)
            tag(594,706,'保温锅 1 kJ' if cue(7,.32,.4)>.3 else '保温锅',c,287,1,34)
            guides(xy,t,fn(t),r)
        elif u>=30:
            dash(*xy(30,0),*xy(30,fn(30)),gold,3)
    tag(464,166,'假设功率均匀上升　·　面积是散热量',g.sub,739,z=32)


def s14():
    if g.T<g.playing[4][0]:
        two_pots(30,False)
        tag(451,726,'整锅等热容模型　·　各 4 kJ/K',gray,747,z=34)
    else:
        loss_area(30)
    tag(1213,241,'半分钟　·　各输入 18 kJ',mint,615,z=41)
    tag(1213,389,'已经差半度了吗？',gold,612,cue(3,.38,.44),53)
    tag(1213,530,'先看普通锅的瞬时功率',ice,630,cue(5),40)


def s15():
    loss_area(30)
    tag(269,706,'普通锅 2 kJ' if cue(6,.32,.4)>.3 else '普通锅',gold,287,1,34)
    side('面积只剩 ¼',3,6)


def s16():
    b,c,r,p=colors()
    t=30+30*during(5,5)
    xy=graph(161,573,620,304,[(0,'0'),(30,'30'),(60,'60')],[(j,str(j)) for j in (0,9,18,27,36)],'时间 / s','能量 / kJ',0,60,0,38)
    for j,(label,loss,q) in enumerate([('输入',0,b),('普通锅净增',8,r),('保温锅净增',4,c)]):
        fn=lambda x:m.account(x,loss)[2]
        curve(xy,fn,0,t,q,5)
        point(*xy(t,fn(t)),q,8)
        tag(198+j*252,709,label,q,222,z=25)
    tag(1214,233,'30 s　内能增加',mint,609,z=38)
    tag(1214,300,'普通锅 16 kJ　保温锅 17 kJ',ice,646,cue(2,.32,.4),38)
    tag(1214,377,'30 s　差 0.25 ℃',gold,625,cue(3,.45,.5),50)
    tag(1214,503,'60 s　差 1 ℃',ice,616,cue(6,.22,.13),50)
    tag(1214,644,'只在给定的散热模型下',gray,609,cue(6),35)


def s17():
    b,c,r,p=colors()
    xy=graph(154,579,622,294,[(0,'起点'),(1,'终点')],[],'时间（示意）','保温时的温度',0,1,-1.7,1.7)
    dash(*xy(0,-1),*xy(1,-1),mint)
    t=during(1,4)
    fn=lambda x:1-2*abs(2*x-1)
    curve(xy,fn,0,t,gold,5)
    point(*xy(t,fn(t)),mint)
    tag(285,672,'通电',gold,171,cue(2))
    tag(517,672,'断电',gray,164,cue(2))
    side('温控器开开停停',3,5)


def s18():
    b,c,r,p=colors()
    entries([('电线送入','+4 kJ',b,1),('向外散热','−4 kJ',r,2),('相加','0 kJ',c,3)])
    note(442,692,'假设回到原来的状态')
    side('看完整一个周期',3,4)


def s19():
    b,c,r,p=colors()
    for j,q in enumerate([b,c]):
        Y=317+183*j
        tag(241,Y-59,['普通锅','保温锅'][j],q,271)
        bar(135,Y,660,30,0,q)
        for k in range(4):
            bar(135+k*165,Y,113-j*47,30,cue(1+j),q,False)
    note(454,643,'亮色段为通电时间，长度仅作示意')
    side('相同加热功率',1,5)


def s20():
    cooker(413,632,1.04,heat=1,cut=True)
    vapour(518,326,.88,.81)
    flow(531,301,715,191,red,cue(2))
    tag(414,693,'物质也会跨过边界',gold,538,cue(3))
    side('实际煮饭',3,5)


def s21():
    if g.T<g.playing[5][0]:
        two_pots(60)
        tag(448,727,'模型　·　两锅热容均为 4 kJ/K',gray,731,z=34)
        tag(1212,227,'同样的 36 kJ 电功',ice,610,z=44)
        tag(1212,356,'普通锅散 8 kJ',gold,590,cue(3),46)
        tag(1212,460,'保温锅散 4 kJ',mint,597,cue(4,.35,.43),46)
        tag(1212,596,'少散 4 kJ，多升 1 ℃',ice,625,cue(5,.35,.43),47)
    else:
        v=1+during(6,7)
        load_piston(1180,566,.76,v,100,bath=False,temp=f'{v:.1f} L')
        tag(458,264,'下一集　·　让气体推砝码',mint,740,z=41)
        tag(458,382,'同样从 1 L 到 2 L',gold,749,cue(7),50)
        tag(458,511,'分几次卸，做功一样多吗？',ice,760,cue(8),46)
        closing_note()


def poster():
    cooker(1160,728,1.21,heat=.7,cut=True)
    cable(1324,648,1451,483)
    display(1391,433,'36 kJ',233,104,.96)
    flow(984,437,927,306,red)
    flow(1044,363,998,247,red)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
