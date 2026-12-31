"""Episode 043 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def rig(x,y,v,brake=0,air=False):
    # Positive displacement pays rope out on the horizontal branch
    # when it moves away from the pulley at the left.
    with layer(x,y):
        k=240+155*v
        box(181,-14,434,194,blue,22,a=.19)
        line(203,-12,605,-12,blue,4)
        box(232,13,344,141,navy,9)
        gas(247,25,k-262,113,26,r=6)
        box(240,18,k-240,132,mint,10,3)
        box(k,14,18,143,sheen(k,18),3)
        if air:
            for j in range(21):
                px=431+(j%7)*29+4*cos(g.T*2+j)
                if px>k+23:dot(px,39+j//7*38+5*sin(g.T*3+j),5,blue,.92)
            for yy in [61,116]:
                arr(590,yy,647,yy,blue,4)
        line(236,13,589,13,ALLOY,6)
        line(237,154,587,154,ALLOY,6)
        line(236,15,236,153,ALLOY,6)
        line(k+8,15,k+8,-105,ALLOY,9)
        if brake:
            box(k-11,-65,37,33,red,5)
            line(373,-76,589,-76,red,8)
        line(94,-105,k+8,-105,ice,4)
        ellipse(94,-71,34,34,ALLOY,8)
        line(94-30*cos(v*4.56),-71-30*sin(v*4.56),94+30*cos(v*4.56),-71+30*sin(v*4.56),gray,4)
        yb=168-155*(v-1)
        line(60,-71,60,yb,ice,4)
        path([(19,yb+44),(60,yb),(101,yb+44)],gray,3)
        box(4,yb+43,112,17,ALLOY,7)
        mload=m.C/v-brake-(100 if air else 0)
        for j in range(5):
            f=clamp(mload/50-j)
            if f>.001:box(21,yb+40-12*(j+1),78*f,10,gold,3)
        for j in [0,1,2]:
            xx=240+155*j
            line(xx,154,xx,186,ice,3)
            tag(xx,216,str(j),ice,67,z=34)
        tag(620,216,'L',gray,72,z=34)
        tag(420,-151,'膜与活塞导向示意' if not air else '活塞背面接大气',mint,450,z=36)


def two(done=False):
    tag(801,154,'理想气体　·　300 K　·　1 L → 2 L　·　背面真空',ice,1380,z=38)
    for j,x in enumerate([112,849]):
        rig(x,362,2,j*30)
        tag(x+325,640,['无摩擦','内有摩擦'][j],mint if not j else red,608,z=37)
        tag(x+326,703,f'负载所得约 {m.split(2,0,j*30)[1]:.0f} J',gold,656,z=46)
    if done:tag(802,245,'少了 30 J',gold,280,z=41)


def s01():
    two()


def s02():
    rig(113,408,1+.30*during(2,-1))
    dashed_box(281,203,527,427,mint,3)
    tag(445,164,'虚线内为系统　·　不计弹性',ice,711,z=38)
    tag(456,701,'负载是可调的',gold,676,z=39)
    side('水浴在系统外',2,-1)


def s03():
    brake=g.T>=g.playing[3][0]
    u=during(4,5) if brake else during(2,3)
    rig(126,387,1+u,30 if brake else 0)
    tag(448,675,'重回 1 L　·　从头就有摩擦' if brake else '第一次　·　光滑导轨',red if brake else mint,682,z=39)
    tag(1198,262,'0.100 mol　·　理想气体',mint,655,z=40)
    tag(1198,411,'第二次　·　有摩擦' if brake else '第一次　·　无摩擦',ice,589,z=48)
    tag(1198,553,'负载调轻' if brake else '取可逆极限',gold,545,z=44)


def s04():
    rig(139,383,2,30)
    tag(459,690,'恒温水浴　300 K',mint,685,z=41)
    side('整体内能改变了吗？',1,-2)
    with layer(opacity=cue(1)*(1-cue(-2))):
        box(894,605,613,99,PAPER,13)
        tag(1200,655,'§3.10　两种自由能　172–175 页',navy,581,z=32)


def s05():
    v=1+during(1,-1)
    q=m.split(v,0,0)[1]
    tag(445,177,'从 1 L 到 2 L　·　无摩擦',ice,674,z=40)
    for j,(k,t) in enumerate([('热浴净供热',blue),('负载得功',gold)]):
        y=329+j*180
        tag(300,y-56,k,t,319,z=41)
        tag(650,y-56,f'{q:.1f} J',t,251,z=41)
        box(166,y,q*3.42,69,t,7)
    tag(454,684,'理想气体　·　300 K',mint,683,z=37)
    side('从系统向外算功',1,-2)


def entropies(u):
    q=m.C*log(2)
    s=q/300
    tag(456,168,'同样终点，比较两条路　·　J/K',ice,720,z=37)
    for j,(k,v,c) in enumerate([('系统',s,mint),('水浴',-s*u,blue)]):
        y=318+j*176
        tag(247,y-52,k,c,219,z=40)
        tag(664,y-52,f'{v:+.3f}',c,229,z=41)
        box(152,y,abs(v)*1021,71,c,7)
    dash(152+s*1021,253,152+s*1021,594,ice)
    tag(454,665,f'合计约 {round(s,3)-round(s*u,3):+.3f} J/K',gold,670,z=43)


def s06():
    entropies(.70+.13*during(2,-1))
    side('净热 Q 流向气体',1,-2)


def s07():
    entropies(.83+.17*during(1,5))
    side('总熵变的下限为零',1,-2)


def s08():
    tag(448,199,'从第一定律出发',mint,648,z=40)
    tag(442,342,'W出 = Q − ΔU',ice,694,z=54)
    tag(443,472,'W出 ≤ T ΔS − ΔU',ice,694,cue(2),52)
    tag(449,617,'= −Δ(U − TS)',gold,665,cue(3),52)
    side('两端温度都等于浴温',2,-2)


def s09():
    total=m.C*log(2)
    loss=30*during(-2,-1)
    tag(451,172,'1 L → 2 L　·　理想气体 300 K',mint,733,z=36)
    tag(451,277,f'总功上限 {total:.1f} J',ice,712,z=44)
    box(147,352,610,101,red,5)
    box(147,352,610*(1-loss/total),101,gold,4)
    tag(451,528,f'交给负载 {total-loss:.1f} J',gold,696,z=46)
    tag(451,660,f'系统内耗散 {loss:.1f} J',red,662,z=38)
    side('给定初态和终态',1,-2)


def s10():
    tag(460,163,'理想气体　·　0.100 mol',ice,722,z=39)
    arr(160,614,808,614,gray,4)
    arr(160,614,160,211,gray,4)
    tag(178,185,'kPa',gray,118,z=32)
    tag(807,689,'L',gray,71,z=34)
    at=lambda v,p:(258+457*(v-1),614-1.41*p)
    u=cue(-2,.85,1.02)*30
    for j in range(101):
        v=1+.01*j
        x,y=at(v,m.C/v)
        box(x,y,4.95,614-y,mint,0,a=.55)
        if u>0:box(x,y,4.95,1.41*u,red,0)
    path([at(1+j*.01,m.C/(1+j*.01)) for j in range(101)],ice,4)
    tag(258,659,'1',ice,63,z=35)
    tag(715,659,'2',ice,65,z=35)
    tag(474,518,f'负载得 {m.C*log(2)-u:.1f} J',ice,406,z=37)
    tag(453,721,'ΔS ≈ 0.576 J/K',gold,578,z=39)
    side('红色　·　摩擦耗散',1,2)

def s11():
    v=1+during(1,3)
    rig(109,386,v,air=True)
    tag(446,694,f'空气已得 {100*(v-1):.1f} J',gold,719,z=39)
    side('背面敞开　·　空气 100 kPa',2,-2)


def s12():
    a,w,air,weight=m.split(2,100,0)
    tag(452,169,'两笔相加　·　均为体积功',ice,706,z=39)
    box(154,346,air*3.5,121,blue,8)
    box(154+air*3.5,346,weight*3.5,121,gold,8)
    tag(326,273,'空气',blue,207,z=41)
    tag(631,273,'砝码',gold,207,z=41)
    tag(326,409,'100 J',navy,270,z=43)
    tag(631,409,'72.9 J',navy,222,z=43)
    tag(450,594,'可逆　·　不计摩擦',mint,639,z=40)
    side('1 L → 2 L　·　300 K',1,-2)


def s13():
    rig(129,367,1+during(2,3),air=True)
    tag(469,673,f'内压 {m.C/(1+during(2,3)):.1f} kPa',ice,684,z=41)
    side('空气 100 kPa，负载可调',1,-3)
    tag(1206,674,'0.100 mol 理想气体　·　300 K',mint,654,z=33)


def cell(x,y,joined=False):
    with layer(x,y):
        for i,t in enumerate(['锌','铜']):
            a=0 if not joined else i*343
            if i==0 or joined:
                box(a,124,276,183,blue,10,a=.23)
                path([(a,85),(a,310),(a+276,310),(a+276,85)],ice,6)
            if i and not joined:break
            left=a+67 if i==0 else a+154
            box(left,65,61,160,ALLOY if not i else HOT,7)
            tag(left+31,145,t,navy,54,z=35)
            tag(a+138,266,'锌离子' if not i and joined else '铜离子',blue,223,z=35)
        if not joined:
            for j in range(6):
                dot(130+5*(j%2),158+j*10,7,HOT)
            return
        path([(220,195),(220,80),(390,80),(390,193)],mint,16)
        tag(302,38,'盐桥',mint,116,z=32)
        path([(98,64),(98,-42),(531,-42),(531,66)],ice,5)
        box(244,-76,144,69,gold,8)
        tag(316,-42,'负载',navy,118,z=32)
        flow(113,-42,230,-42,gold,1,5)
        flow(396,-42,522,-42,gold,1,5)


def s14():
    tag(454,184,'改用封闭的反应电池',ice,693,z=39)
    for j,(t,q) in enumerate([('恒温、恒外压',mint),('体积功　p ΔV',blue),('电功　走外电路',gold)]):
        y=329+j*149
        tank(446,y,615,107,q,t)
    side('允许改变体积',2,-2)


def s15():
    tag(445,182,'扣掉全部体积功',ice,683,z=42)
    tag(462,332,'W非膨胀，出 ≤ −ΔA − pΔV',gold,727,z=45)
    tag(456,473,'G = A + pV',mint,682,z=51)
    tag(456,624,'= U + pV − TS',ice,714,z=49)
    side('温度和压强都固定',1,-2)


def s16():
    cell(132,330,True)
    tag(446,160,'导线把电功交给外部负载',gold,722,z=40)
    tag(441,711,'锌负极　·　电子从锌流向铜',ice,700,z=37)
    side('恒温恒压　·　只取电功',1,-2)


def s17():
    tag(814,170,'锌 + 铜离子 → 锌离子 + 铜　·　恒温恒压',ice,1428,z=42)
    cell(275,314)
    cell(861,314,True)
    tag(421,702,'直接反应　·　无外电功',blue,652,z=39)
    tag(1168,702,'闭合电路　·　负载得功',gold,652,z=39)
    line(768,239,768,691,gray,3)


def s18():
    u=during(2,-2)
    tag(454,178,'反向电压趋近电动势',mint,698,z=42)
    for j,(k,r,q) in enumerate([('反向电压',.51+.49*u,gold),('电流',.49*(1-u),blue)]):
        y=322+j*187
        tag(305,y-61,k,q,324,z=38)
        box(157,y,571*r,68,q,6)
    dash(728,268,728,584,ice)
    tag(767,342,'E',ice,57,z=35)
    tag(454,670,'示意　·　趋近零电流',gray,650,z=35)
    side('锌与铜离子　·　每摩尔反应',1,-2)


def s19():
    if g.T<g.playing[1][0]:
        two()
        return
    entropies(1-30/(m.C*log(2)))
    tag(1194,220,'摩擦生热　·　传回水浴',red,673,z=40)
    tag(1194,362,'水浴净供热少了 30 J',gold,680,z=46)
    tag(1194,516,'300 K × 0.100 J/K',ice,667,cue(-3,.49,.57),43)
    tag(1194,652,'= 30 J',mint,618,cue(-2),53)


def s20():
    if g.T<g.playing[-2][0]:
        tag(825,178,'封闭系统　·　最大输出',ice,1368,z=47)
        for j,(h,l,v) in enumerate([('恒温','总功','−ΔA'),('恒温恒压','非膨胀功','−ΔG')]):
            x=467+j*652
            tag(x,299,h,mint,563,z=45)
            tag(x,426,l,ice,610,z=59)
            tag(x,586,v,gold,530,z=72)
        line(790,257,790,628,gray,4)
        return
    tag(467,244,'下一集　·　自发方向',mint,688,z=46)
    tag(470,424,'硬盒和软袋',ice,690,z=62)
    box(905,250,216,222,ALLOY,9,8)
    gas(917,263,193,196,24)
    ellipse(1348,362,136,106,blue,4)
    gas(1260,301,168,113,24)
    closing_note()


def poster():
    with layer(836,30,1):
        rig(36,401,1.74,30)
        tag(381,711,'300 K 水浴　·　负载可调',mint,639,z=41)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
