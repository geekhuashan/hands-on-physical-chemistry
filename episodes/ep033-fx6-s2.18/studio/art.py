"""Episode 033 · original animation. Render from the episode folder."""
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

PAPER_SHOTS = set()


def graph(*a,fs=30,**k):
    """Shared axes, with tick labels large enough to read on a phone."""
    return gasboard.graph(*a,fs=max(30,fs),**k)


def therm(x,y,h,level,lo=0,hi=100,q=None,ticks=5,labels=True):
    """Shared thermometer, with larger tick labels."""
    thermal.therm(x,y,h,level,lo,hi,q,ticks,False)
    for k in range(ticks+1) if labels else ():
        txt(x+48,y-h*k/ticks,f'{mix(lo,hi,k/ticks):g}',30,g.sub,-1)


def kettle(x,y,s=1,temp='',power=''):
    with layer(x,y,s):
        ellipse(0,6,183,15,navy,a=.36)
        path([(101,-255),(202,-255),(239,-226),(228,-118),(109,-55)],'23364c',39)
        path([(111,-260),(204,-260),(240,-227),(229,-120),(128,-61)],'617688',7)
        poly([(-125,-210),(-235,-290),(-178,-288),(-76,-252)],ALLOY)
        box(-145,-281,286,262,grad(-145,0,145,0,'668293','bcdef0','325c7c'),41,a=.33)
        box(-136,-178,268,150,grad(0,-182,0,-22,'7cdad8','276789'),27,a=.84)
        ellipse(-2,-167,133,18,ice,a=.5)
        if not temp:line(-116,-100,-81,-100,ice,4)
        line(-116,-143,-94,-143,ice,4)
        line(-116,-185,-81,-185,ice,4)
        line(98,-252,98,-51,ice,5,.58)
        box(-161,-45,321,52,sheen(-161,321),19)
        box(-167,-13,335,27,'385265',8)
        box(-159,-304,315,38,sheen(-159,315),20)
        box(-48,-328,95,28,'273b52',7)
        if temp:tag(0,-111,temp,ice,201,1,42)
        if power:tag(0,93,power,g.ink,378,1,42)


def two(answer=False):
    for j,x in enumerate((428,1172)):
        col=(blue,gold)[j]
        kettle(x,491,.79,'约 22 ℃' if answer else '初温 20 ℃')
        tag(x,187,f'{j+1} kW',col,503,z=43)
        tag(x,569,(('4.184','2.092')[j]+' 秒' if answer else ('约 4.2 秒','约 2.1 秒')[j]),col,601,z=55)
    line(801,185,801,585,gray,2,.48)
    tag(801,655,'只加热各 0.50 kg 水，等量输入，温升都约 2 K' if answer else '插座各送一大卡  ·  恒定功率',mint,1257,z=38)
    tag(800,735,'功率翻倍，时间减半' if answer else '哪壶水更热？',ice,934,1 if answer else cue(4),42)


def s01():
    two()


def s02():
    for j,x in enumerate([245,643]):
        kettle(x,566,.79,'20 ℃',f'{j+1}000 W')
    tag(454,181,'每壶 0.50 kg',mint,647,cue(1))
    tag(1209,221,'输入功率恒定',gold,581,z=45)
    tag(1209,309,'两壶都从 20 ℃ 起步',ice,644,z=39)
    with layer(opacity=cue(-2)):
        box(892,434,641,185,PAPER,13)
        tag(1212,488,'§2.18　上册第 132–134 页',navy,575,z=32)
        tag(1212,554,'关于以 J（焦耳）作为能量单位的说明',navy,609,z=35)


def s03():
    kettle(562,619,1.04,'20 ℃')
    box(130,444,117,180,ALLOY,19)
    line(176,495,176,541,navy,13)
    line(212,495,212,541,navy,13)
    cable(193,561,408,624,gold)
    dashed_box(95,401,197,288,gold,4,cue(2))
    tag(453,179,'停表看插座这一边',g.ink,632,cue(2))
    side('先说清楚怎么算够',3,5)


def s04():
    b,c,r,p=colors()
    box(109,153,166,76,'f4c369',10)
    for j in (0,1):dot(145+37*j,192,26,'b5752d')
    tag(231,190,'kcal',navy,67,z=29)
    tag(557,195,'每行 50 格  ·  一共 20 行',g.sub,458)
    for j in range(20):
        for k in range(50):
            f=clamp(during(1,2)*1000-(50*j+k))
            box(123+13*k,258+17*j,11,15,c if j%2 else b,2,a=.22+.78*f)
    tag(450,673,'每小格 1 cal  ·  共 1000 格',g.ink,624)
    side('一千倍',1,2)


def s05():
    b,c,r,p=colors()
    for j,x in enumerate([213,589]):
        therm(x,612,344,14.5+5*j+during(1,3),10,25,[b,r][j],3)
        tag(x+78,711,['14.5 → 15.5 ℃','19.5 → 20.5 ℃'][j],[b,r][j],311)
    tag(449,159,'水的比热容随温度略变',g.sub)
    side('选定能量单位',3,4)


def s06():
    b,c,r,p=colors()
    compare([('千卡','1 kcal',1,b,0),('焦耳','4184 J',1,c,0)],'同一份能量')
    side('用热化学卡换算',0,4)


def s07():
    kettle(522,527,.98)
    flow(119,500,338,500,gold,cue(1))
    tag(209,420,'电功',gold,172)
    for i in range(3):
        flow(445+73*i,472,445+73*i,369,mint,cue(2))
    tag(461,654,'壶底向水传热',mint,655,cue(2))
    side('两处不同的边界',1,2)


def axes(full=5):
    return graph(178,616,596,363,[(i,i)for i in range(full+1)],[(0,0),(2000,2000),(4000,4000)],
                 '通电时间  /  s','输入能量  /  J',0,full,0,4550)


def charge(p,t):
    b,c,r,v=colors()
    xy=axes()
    dash(*xy(0,4184),*xy(5,4184),c,3)
    for j in range(p):
        target=m.KCAL/((1+j)*1000)
        line(*xy(0,0),*xy(target,4184),[b,v][j],4,.38)
    sec=round(t*4.184/p,3)
    x,y=xy(sec,1000*p*sec)
    line(*xy(0,0),x,y,[b,v][p-1],6)
    dash(x,y,x,616,r,3)
    point(x,y,r,10)
    tag(463,162,f'{sec:.3f} s    ·    {1000*p*sec:.0f} J',r,648,1,37)


def s08():
    charge(1,during(2,4)/4.184)
    side('功率是输入速率',1,4)


def s09():
    progress=1+int(g.T>=g.playing[2][0])+2*int(g.T>=g.playing[4][0])
    charge(1,progress/4.184)
    side('目标 4184 J',5,7)


def s10():
    u=during(1,3)
    stopwatch(454,425,1.09,.184*u,1)
    tag(457,682,f'{.184*u:.3f} s    ·    补入 {u*184:.0f} J',g.ink,687,1,37)
    tag(447,156,'一圈 1 秒  ·  第四秒之后',g.sub)
    side('放大末尾的部分',2,4)


def s11():
    charge(1,1)
    side('用能量除以功率',3,4)
    tag(1216,662,'4184 J ÷ (1000 J/s) = 4.184 s',mint,674,cue(5),38)


def s12():
    kettle(456,629,1.32)
    tag(456,168,'理想情况  ·  能量全部进入水',mint,716,cue(4))
    tag(445,705,'0.50 kg 水',g.ink,684)
    side('四秒多以后',4,5)


def s13():
    b,c,r,p=colors()
    compare([('1.00 kg 水','4184 J',1,b,0),('0.50 kg 水','2092 J',.5,c,0)],'升温 1 K 需要的能量')
    side('室温附近的近似值',0,3)


def s14():
    b,c,r,p=colors()
    u=during(1,3)
    therm(220,608,359,20+2*u,19,23,b,4)
    for j in range(2):
        y=515-156*j
        bar(454,y,331,40,clamp(u*2-j),c)
        tag(614,y-42,'2092 J',g.ink,312,1)
    tag(492,701,'摄氏温标  ·  温升 2 ℃',g.sub)
    side('同样大的两份',2,4)


def s15():
    charge(2,during(1,4))
    tag(456,227,'目标 4184 J',mint,414,z=35)
    tag(1222,683,'浅蓝 1 kW  ·  紫线 2 kW',mint,653,z=34)
    side('功率翻倍',0,5)


def s16():
    b,c,r,p=colors()
    u=1
    for j,x in enumerate([263,645]):
        v=4.184/(j+1)
        stopwatch(x,404,.85,v*u)
        tag(x,177,f'{1000*(j+1)} W',[b,c][j],255)
        tag(x,649,f'{v*u:.3f} s',[b,c][j],300,1,37)
    side('两次都送入 4184 J',2,5)


def s17():
    b,c,r,p=colors()
    tag(460,236,'插座  ·  4184 J',g.ink,601)
    box(126,354,660,88,c,5)
    box(654,354,132,88,r,5,a=cue(3))
    tag(391,511,'水  ·  80%',c,421,cue(3),39)
    tag(724,511,'其他',r,145,cue(3),34)
    tag(450,651,'水收到 3347.2 J',g.ink,662,cue(5))
    side('先假设一个效率',3,5)


def s18():
    b,c,r,p=colors()
    entries([('水要收到','4184 J',c,0),('插座需送出','5230 J',b,2),('1000 W 用时','5.230 s',r,4)])
    tag(460,185,'效率仍为 80%',g.ink,605,z=41)
    tag(459,669,'4184 J ÷ 0.80 = 5230 J',mint,668,cue(3),41)
    side('变的是停表条件',1,5)


def s19():
    b,c,r,p=colors()
    xy=graph(179,612,573,334,[(j,j) for j in range(5)],[(0,0),(500,500),(1000,1000)],
             '时间  /  s','功率  /  W',0,4,0,1210)
    for j,v in enumerate([1000,700,880,450]):
        x,y=xy(j,v)
        box(x,y,140,612-y,c,2,a=.36*clamp(during(1,4)*4-j))
        line(x,y,x+141,y,b,5)
    tag(456,169,'分段功率示意　·　每段 1 s',g.ink)
    tag(1220,665,'(1000 + 700 + 880 + 450) J = 3030 J',mint,660,cue(-2,.32,.41),37)
    side('每段功率乘时长',3,5)


def s20():
    dish(244,334,.61)
    cooker(612,381,.56,value='600 W')
    load_piston(456,676,.67,1.69,bath=False)
    dashed_box(309,372,303,345,gold,3,cue(4))
    side('忽略整体动能、位能变化',3,4)


def s21():
    if g.T<next(v[0] for v in g.playing if '汤' in v[2]):
        two(True)
        return
    dish(1189,562,1.05,.71,True,steam=1-during(-4,-1))
    for j in range(3):
        flow(1046+148*j,303,1046+148*j,213,gold,1)
    tag(450,223,'下一章　·　热力学第二定律',mint,700,z=38)
    tag(450,343,'汤凉了',ice,654,z=55)
    tag(450,492,'怎么不自己热回去？',gold,714,cue(-2),47)
    closing_note()


def poster():
    kettle(1254,600,1.02,'20 ℃')
    stopwatch(1029,642,.84,4.184)
    tag(1324,751,'1000 W',mint,340,1,49)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
