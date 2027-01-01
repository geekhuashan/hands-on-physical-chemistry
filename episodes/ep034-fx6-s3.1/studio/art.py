"""Episode 034 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import thermal
import model as m

PAPER_SHOTS = set()


def therm(x,y,h,level,lo=0,hi=100,q=None,ticks=5,labels=True):
    """Shared thermometer, with larger tick labels."""
    thermal.therm(x,y,h,level,lo,hi,q,ticks,False)
    for k in range(ticks+1) if labels else ():
        txt(x+48,y-h*k/ticks,f'{mix(lo,hi,k/ticks):g}',30,g.sub,-1)


def soup(x,y,s,temp,plug=False):
    with layer(x,y,s):
        ellipse(0,19,303,26,navy,a=.3)
        if plug:
            box(-212,-6,424,51,sheen(-212,424),18)
            for j in range(5):box(-119+49*j,4,38,10,HOT,2)
            dot(162,19,8,gold)
        dish(0,0,1,.72,True)
        ellipse(0,-207,234,26,'7eaec1',a=.38)
        ellipse(0,-207,234,26,'d1e3e8',4)
        box(-40,-259,80,31,sheen(-40,80),12)
        line(0,-233,0,-210,ALLOY,14)
        probe(-105,-121,.92,f'{temp:.0f} ℃')


def replay(answer=False):
    t=during(1,3) if not answer else 1.
    for j,x in enumerate([417,1185]):
        col=(mint,gold)[j]
        soup(x+41,520,.67,20+60*(t if j else 1-t))
        tag(x,596,('80 ℃  →  20 ℃','20 ℃  →  80 ℃')[j],col,582,z=48)
        tag(x+51,165,('自然冷却','倒放')[j] if answer else ('甲','乙')[j],col,550,z=36)
    line(800,163,800,620,gray,2,.4)
    tag(800,665,'20 ℃ 房间，汤不会自己热回 80 ℃' if answer else '室温 20 ℃　·　不通电　·　哪段是倒放？',ice,1346,z=47)
    if answer:tag(800,726,'汤能复温，周围不能一起复原',mint,1200,z=36)


def s01():
    replay()


def s02():
    v=during(2,-2)
    soup(425,598,.88,20+60*(1-v)**3)
    therm(748,567,321,20,0,100,mint,5)
    tag(751,174,'室温 20 ℃',mint,272,z=35)
    tag(462,695,'带盖汤碗　·　冷却过程示意',g.sub,664,z=34)
    side('等到热平衡',1,-2)


def s03():
    rev=int(g.T>=g.playing[4][0])
    hot=round(80-40*during(1,4))
    for j,x in enumerate([175,631]):
        therm(x,570,342,[hot,20][j],0,80,[gold,mint][j],4)
        tag(x+45,681,[f'汤　{hot} ℃','室内　20 ℃'][j],[gold,mint][j],319,z=35)
    flow(311,419,562,419,gold,1-rev,3+(hot-40)*.15)
    flow(562,419,311,419,red,rev)
    tag(460,158,'倒放　·　假想逆向' if rev>.5 else '传热途中的一刻',red if rev>.5 else ice,647,z=40)
    side('其余传热条件不变',0,5)


def s04():
    soup(378,602,.87,80-during(-3,-1))
    tag(379,688,'0.200 kg 清汤',gold,536,z=39)
    tag(446,159,'忽略碗和蒸发　·　热容取常数',mint,684,z=34)
    side('近似值',2,-3)


def s05():
    v=during(1,1)
    tag(457,167,'温降 60 K　·　能量变化 / kJ',g.ink,678,z=35)
    for j,(name,col) in enumerate([('汤',gold),('房间',mint)]):
        y=318+j*213
        tag(182,y-41,name,col,168,z=38)
        hidden=j and g.T<g.playing[-1][0]
        tag(646,y-41,'？' if hidden else ('−' if j==0 else '+')+f'{m.LIFT*v:.2f}',col,296,z=45)
        bar(126,y,660,64,0 if hidden else v,col)
    side('836 J/K × 60 K',3,-1)


def s06():
    tag(465,175,'两段影片　·　能量变化 / kJ',ice,683,z=36)
    for j,(label,col) in enumerate([('',''),('汤',gold),('房间',mint),('合计',ice)]):
        for i,x in enumerate([196,472,715]):
            value=[['','正放','倒放？'],['汤','−50.16','+50.16'],['房间','+50.16','−50.16'],['合计','0','0']][j][i]
            if value:tag(x,278+j*119,value,col or ice,238,z=46 if j else 37)
        if j<3:line(119,334+119*j,793,334+119*j,gray,2,.32)
    side('两边相加',1,-2)


def electric(x,y,f):
    soup(x,y,.80,20+60*f,True)
    cable(x+178,y+18,x+282,y-28,gold)
    box(x+274,y-106,80,146,ALLOY,13)
    box(x+277,y-69,53,74,navy,7)
    flow(x+269,y-5,x+214,y-5,gold,1,4,2)


def s07():
    electric(399,572,during(3,-2))
    tag(458,165,'电加热　·　示意',gold,541,z=37)
    tag(445,705,'电源接通',mint,511,z=38)
    side('允许外界帮忙',2,-2)


def s08():
    f=during(2,-2)
    electric(386,572,f)
    tag(443,158,'同一碗汤，理想电热',mint,706,z=37)
    tag(448,692,f'电源累计送出　{m.LIFT*f:.2f} kJ',gold,719,z=41)
    side('只给汤加热',0,-1)


def balances(work,delay=0):
    source=5 if delay else 0
    tag(462,171,'冷却 + 复温　·　净变化',ice,649,z=38)
    entries([('汤','0 kJ',blue,0),('房间',f'+{work:.2f} kJ',mint,delay),('电源',f'−{work:.2f} kJ',gold,source)])
    tag(458,688,'三项相加　0 kJ',g.sub,536,cue(source),36)


def s09():
    balances(m.LIFT,3)
    side('先把汤的前后抵消',1,5)


def s10():
    for j in range(3):
        box(166,337+j*79,567,78,['497589','267397','125783'][j],3)
    for j in range(6):
        ellipse(212+j*93,333,50,11,'86cfda',a=.6)
    tag(453,432,'20 ℃',ice,540,z=67)
    tag(455,531,'大热库',ice,479,z=42)
    flow(445,182,445,305,gold,1)
    tag(651,229,'+50.16 kJ',gold,282,z=35)
    tag(454,675,'收到热量，全由热库保留',mint,689,z=34)
    side('冷却阶段',0,-3)


def s11():
    tag(425,198,'电热复温后',mint,623,z=41)
    for i,(word,state,q) in enumerate([('汤','已复原',mint),('周围','有变化',gold)]):
        y=344+190*i
        tag(225,y,word,ice,210,z=43)
        tag(594,y,state,q,331,z=52)
        line(122,y+75,761,y+75,g.sub,2,.4)
    tag(1201,225,'不可逆',gold,630,z=61)
    tag(1201,337,'全部还原，不留其他变化？',ice,668,z=42)
    with layer(opacity=1-cue(-1,.5,-.31)):
        box(894,440,624,219,PAPER,10)
        tag(1206,499,'§3.1　上册第 147–148 页',navy,557,z=34)
        tag(1206,587,'自发变化的共同特征——不可逆性',navy,581,z=34)


def s12():
    tag(451,176,'重新加热　·　另一种方法',mint,696,z=36)
    for x,q,s in [(192,blue,'房间'),(705,gold,'汤')]:
        box(x-90,315,180,164,q,17,a=.32)
        tag(x,396,s,q,173,z=43)
    dot(449,397,79,ALLOY)
    tag(449,397,'热泵',navy,141,z=36)
    flow(288,397,362,397,blue,cue(1))
    flow(532,397,605,397,gold,cue(2))
    flow(449,612,449,486,mint,cue(-2))
    tag(451,662,'电功',mint,413,cue(-2),42)
    side('给加热器换个办法',1,-2)


def s13():
    tag(457,165,'本次复温　·　假设的热泵收支',mint,694,z=36)
    tag(455,267,'给汤 50.16 kJ',gold,606,z=49)
    f=m.PUMP_HEAT/m.LIFT
    box(125,343,660*f,86,blue,4)
    box(125+660*f,343,660*(1-f),86,mint,4)
    tag(364,483,'房间 40.00 kJ',blue,457,z=40)
    tag(717,483,'功 10.16 kJ',mint,248,z=35)
    tag(448,649,'之前房间收了 50.16 kJ',g.ink,660,z=39)
    side('另一次试验',2,-2)


def s14():
    balances(m.PUMP_WORK)
    side('冷却之后用热泵复温',0,-3)
    tag(1210,658,'还要机器回原态，不留其他影响',mint,680,cue(-2),34)


def spread(opened=False):
    x,y,w,h=123,283,658,293
    tag(456,171,'隔热刚性盒　·　微粒只作示意',mint,690,z=35)
    box(x,y,w,h,'436781',8,a=.31)
    cut=0 if opened else g.playing[-2][0]
    freely=opened or g.T>=cut
    for j in range(40):
        a=j*2.399963+.46
        v=(90+(j*47)%115)
        dx=v*cos(a)
        X0=11+(j*.618033%1)*(w/2-22)
        Y0=12+(j*.43322%1)*(h-24)
        # Reflect up to the instant the partition disappears. After that,
        # the same position and velocity extend to the full box.
        b=(X0-8+dx*min(g.T,cut))/(w/2-16)
        X=8+(w/2-16)*fold(b)
        if freely:
            X=8+(w-16)*fold((X-8+dx*(1 if b%2<1 else -1)*(g.T-cut+(5 if opened else 0)))/(w-16))
        Y=9+(h-18)*fold((Y0-9+v*sin(a)*g.T)/(h-18))
        dot(x+X,y+Y,6.1,mint if j%3 else blue)
    if not freely:
        line(452,271,452,580,ALLOY,10)
        tag(619,424,'真空',gray,234,z=38)
    else:
        dash(452,283,452,575,gray,3)
    tag(455,674,'原体积的两倍' if freely else '左侧有气体，右侧无气体',ice,699,z=36)


def s15():
    spread()
    side('解除体积限制',1,-2)


def s16():
    spread(True)
    side('宏观气体',0,2)


def s17():
    f=during(1,3)
    tag(455,163,'换成恒温条件　·　缓慢推回',mint,649,z=37)
    box(110,312,676,239,blue,7,a=.11)
    gas(119,320,645-321*f,218,38,r=6)
    line(768-321*f,311,768-321*f,544,ice,19)
    flow(815,414,753-321*f,414,gold,1,5)
    flow(287,553,287,660,mint,1,5)
    tag(296,704,'放热',mint,229,z=37)
    tag(602,241,'外界做功',gold,330,z=37)
    side('理想气体，温度不变',1,-2)


def s18():
    soup(352,605,.7,80-40*during(1,5))
    box(878,324,557,234,blue,8,a=.17)
    f=during(2,4)
    if f<.01:line(1156,320,1156,562,ice,7)
    else:dash(1156,320,1156,562,gray,2)
    gas(889,335,253+281*f,214,39,r=6)
    tag(379,221,'室温低，汤会冷却',mint,650,z=41)
    tag(1160,221,'有真空，气体会散开',mint,632,z=41)
    tag(810,686,'能自发进行　·　需要多久？',ice,1246,z=45)


def s19():
    u=during(-2,-1)
    soup(465,615,.82,30+10*u)
    tag(454,164,'暖房 40 ℃',gold,599,z=45)
    active=round(30+10*u)<40
    tag(452,711,'温差换了方向' if active else '达到热平衡　·　净传热停止',ice,713,cue(-3),37)
    for j in [-1,1]:
        flow(441+j*330,297,441+j*211,429,gold,cue(-2) if active else 0)
    side('哪一边更热？',0,-3)


def s20():
    if g.T<next(c[0] for c in g.playing if '下一回' in c[2]):
        replay(True)
        return
    dish(1184,594,.89,.72)
    dot(1168,282,35,ALLOY)
    for j in range(4):
        with layer(1168,282,1,pi*j/2+g.T*.65):
            ellipse(68,0,58,26,mint,a=.8)
    dot(1168,282,21,gold)
    tag(474,207,'下一集　·　热力学第二定律',mint,704,z=38)
    tag(465,381,'一盆室温水',ice,650,z=54)
    tag(456,495,'能让风扇一直转吗？',gold,720,z=48)
    closing_note()


def poster():
    soup(1210,637,1.09,20)
    tag(1165,749,'室温 20 ℃',mint,540,z=42)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
