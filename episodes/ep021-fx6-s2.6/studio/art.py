"""Episode 021 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def chamber(x,y,s,f,dotted=True):
    """Magnified liquid depth. Piston travel proportional to volume gain."""
    with layer(x,y,s):
        top=-70-262*f
        box(-122,top,244,-top,blue,6,a=.11)
        if f>.05:gas(-110,top+10,220,-top-18-(1-f)*50,round(3+19*f),r=5)
        for i in [-1,1]:
            box(i*128-7,-376,14,382,sheen(i*128-7,14),6)
        liquid=(1-f)*50
        if liquid>0:
            box(-121,-liquid,242,liquid,grad(0,-liquid,0,0,'66dfdd','147393'),1)
            line(-120,-liquid,120,-liquid,GLASS,3)
        box(-134,-2,268,13,ALLOY,5)
        box(-120,top-16,240,19,grad(0,top-16,0,top,'ffffff','6c9cba'),4)
        line(-111,top-11,115,top-11,ice,3)
        box(-127,19,254,22,HOT,11)
        line(-107,28,107,28,gold,6,.72+.26*sin(5*g.T))
        if dotted:dash(-161,-70,161,-70,g.sub,2)
        return y+top*s


def both(t):
    for j,x in enumerate([248,666]):
        f=t*(1-j*.5)
        chamber(x,569,.92,f)
        tag(x,182,'≈ 100 ℃',gold,290)
        tag(x,679,['目标 1.0 g','目标 0.5 g'][j],mint,343)


def gap(answer=False):
    chamber(416,604,.91,1.)
    tag(421,183,'1 g 纯水　·　等压刚好汽化',ice,740,z=36)
    tag(423,697,'约 100 ℃　·　一标准大气压',g.sub,722,z=32)
    x,w=830,640
    for y,q,label,a in [(281,gold,'吸热　≈ 2257 J',1),(447,mint,'内能增加　≈ 2088 J',2088/2257)]:
        tag(x+w/2,y-54,label,q,w,z=44)
        bar(x,y,w,39,a,q)
    if answer:
        box(x+w*2088/2257,447,w*169/2257,39,blue,3)
        flow(1418,473,1327,558,blue)
        tag(1148,605,'对外做功　≈ 169 J',blue,669,z=46)
    else:
        bracket(x+w*2088/2257,507,x+w,507,ice)
        tag(1444,557,'?',ice,95,z=45)


def s01():
    gap()


def s02():
    gap()
    tag(1106,567,'相差约 169 J',gold,531,z=39)
    tag(1146,682,'漏了热，还是推开了什么？',ice,688,cue(2),39)


def s03():
    chamber(435,593,.96,0.)
    for j in range(3):flow(353+81*j,203,353+81*j,468,gold,cue(3))
    tag(425,697,'一克纯水　·　液层厚度放大',mint,680,z=31)
    tag(436,155,'饱和数据　·　IAPWS-IF97 近似值',gray,728,z=29)
    tag(1208,223,'水已吸收的热',ice,640,z=40)
    tag(1208,342,'封闭筒　·　活塞无摩擦',mint,630,cue(3),41)
    tag(1208,454,'一标准大气压',gold,620,cue(4),49)
    with layer(opacity=cue(2)):
        box(916,548,582,147,PAPER,11)
        tag(1207,594,'§2.6　上册第 86–87 页',navy,548,z=33)
        tag(1207,651,'焓',navy,368,z=40)


def s04():
    a=.65*during(1,3)
    chamber(374,605,.96,a,False)
    dashed_box(226,580-250*a-65,292,103+250*a,mint,3,cue(3))
    tag(680,483,'蒸气',blue,152,cue(3))
    tag(680,594,'液水',mint,151,cue(3))
    line(509,483,609,483,blue,2,cue(3))
    line(509,594,609,594,mint,2,cue(3))
    side('总质量 1 g',4,2)


def s05():
    b,c,r,p=colors()
    chamber(454,620,1.01,during(4,4))
    tag(181,617,'约 1 mL',c,201,cue(2,.3,.45))
    tag(716,292,'1.67 L',b,193,cue(5,.3,.45))
    tag(460,698,'液层厚度已放大',g.sub)
    side('先把单位统一',2,4)


def s06():
    b,c,r,p=colors()
    top=chamber(368,615,.99,during(1,2))
    bracket(554,545.7,554,top,r)
    tag(716,413,'ΔV',r,201,cue(2),48)
    tag(356,701,'只算新扫过的体积',g.sub,549)
    side('1.670 − 0.001',2,4)


def area(f):
    b,c,r,p=colors()
    xy=graph(187,567,612,302,[(0,'0'),(.8345,'0.835'),(1.669,'1.669')],[(0,'0'),(101.3,'101.3')],'体积增量 / L','外压 / kPa',0,1.74,0,116)
    vol,w,_,_=m.vapor(f)
    under(xy,lambda x:101.3,0,vol,b,opacity=.44)
    line(*xy(0,101.3),*xy(1.669,101.3),b,4)
    line(*xy(vol,0),*xy(vol,101.3),b,3)
    tag(472,686,f'面积约 {w:.1f} J',b,401,z=34)


def s07():
    area(during(1,2))
    side('全程做功　·　沿用上一集的面积',3,6,extra='1 kPa × 1 L = 1 J')


def s08():
    b,c,r,p=colors()
    chamber(437,605,.95,during(1,3))
    flow(105,586,270,586,r,cue(1))
    flow(590,316,794,316,c,cue(2))
    tag(186,521,'吸热',r,171,cue(1))
    tag(699,251,'对外功',c,185,cue(2))
    side('水向外做功',0,3)


def s09():
    b,c,r,p=colors()
    entries([('吸热量','+2257 J',r,0),('外界的功','−169 J',b,2),('内能变化','+2088 J',c,3)])
    side('ΔU = Q + W',2,4)


def s10():
    b,c,r,p=colors()
    t=during(1,1)
    for j in range(5):
        for k in range(20):
            f=clamp(7.5*t-20*j-k)
            x=137+32*k;y=281+j*54
            box(x,y,28,48,c,3)
            if f:box(x,y,28*f,48,r,3)
    tag(450,205,'全部供热 2257 J',g.ink,566)
    tag(279,638,'对外功',r,188,cue(1))
    tag(637,638,'内能增量',c,280,cue(2))
    tag(1210,264,'每小格代表 1%',mint,589,z=35)
    tag(1210,401,'169 ÷ 2257 ≈ 7.5%',gold,600,cue(2,.35,.42),54)
    tag(1210,521,'这份功已经算在供热里',ice,592,cue(4),36)


def s11():
    entries([('等容','ΔV = 0',blue,1),('体积功','W = 0',blue,2),('定容吸热','Qᵥ = ΔU',mint,3)])
    tag(1212,231,'封闭　·　只有体积功',ice,587,z=35)
    tag(1212,354,'等压　·　活塞能动',gold,590,cue(5),42)
    tag(1212,470,'Qₚ = ΔU + pΔV',gold,602,cue(5),55)
    tag(1212,601,'等压时 pΔV = Δ(pV)',ice,605,cue(6),39)


def s12():
    tag(432,209,'等压　·　pΔV = pV₂ − pV₁',blue,685,z=39)
    txt(434,446,'焓',237,gold,b=1,a=cue(-1),serif=True)
    tag(430,667,'内能加上 pV',mint,625,cue(4),36)
    side('取相同的参考态',4,-1)


def s13():
    b,c,r,p=colors()
    entries([('终态','H₂ = U₂ + pV₂',c,1),('初态','H₁ = U₁ + pV₁',b,1),('两式相减','ΔU + pΔV',r,2)])
    side('忽略整体动能和势能变化',5,4)


def s14():
    b,c,r,p=colors()
    entries([('封闭','不进出物质',c,1),('等压','pΔV = Δ(pV)',b,3),('只做体积功','无外加电功',r,4)])
    tag(1214,229,'Qₚ = ΔH 的条件',mint,599,z=37)
    tag(1214,341,'焓是状态量',gold,610,z=53)
    tag(1214,446,'额外通电呢？',ice,590,cue(6),38)
    show=ease((g.T-g.playing[-1][1]+1.53)/.27)
    tag(1214,556,'还要加上电功',mint,590,show,38)
    tag(1214,640,'ΔH = Qₚ + W电',ice,598,show,45)


def s15():
    t=.5*during(1,2)
    chamber(372,603,1.03,t)
    for j,label in enumerate(['蒸气 0.5 g','液水 0.5 g']):
        tag(672,471+j*110,label,[blue,mint][j],235,cue(4-j,.32,.43))
    tag(421,700,'液层厚度放大示意',gray)
    side('一半变成蒸气',4,5)


def s16():
    area(1-.5*during(1,2))
    side('等高，宽度减半',3,5)


def s17():
    both(during(1,3))
    side('相变时看温度还不够',1,3,extra='分子间距改变，势能也会变')


def s18():
    dish(410,630,1.1,.77,True,steam=.67)
    dashed_box(116,373,582,278,mint,3,cue(3))
    for j in range(3):flow(268+148*j,442,268+148*j,268,gold,cue(4))
    tag(423,206,'蒸气流出',gold,372,cue(4))
    side('改成固定空间',4,5)


def s19():
    b,c,r,p=colors()
    poly([(113,565),(246,351),(361,433),(582,212),(791,565)],b,a=.22)
    path([(113,565),(246,351),(361,433),(582,212),(791,565)],b,4)
    dish(214,612,.43,.74,True)
    dish(604,263,.41,.74,True)
    for j,s in enumerate(['沸点','蒸气体积','汽化焓']):
        tag(198+245*j,691,s,[b,c,r][j],205,cue(2))
    side('换到高处',2,5)


def s20():
    area(1)
    tag(1207,217,'等压　·　只有体积功',ice,600,z=34)
    tag(1207,325,'Qₚ = ΔH ≈ 2257 J',gold,629,cue(2),46)
    bar(905,413,594,48,2088/2257,mint)
    tag(1169,536,'内能增加约 2088 J',mint,570,z=40)
    with layer(opacity=cue(3,.3,.4)):
        box(905+594*2088/2257,413,594*169/2257,48,blue,3)
        tag(1208,629,'推开外界约 169 J',blue,573,z=39)


def s21():
    if cue(5,.25)<.5:
        gap(True)
    else:
        for j,x in enumerate([1018,1351]):
            piston(x-102,569,204,292,.5+j*.26*during(7,9),16,temp=['锁住','能动'][j])
        line(880,409,1152,409,gold,9)
        tag(449,242,'下一集　·　气体的热容',mint,718,z=42)
        tag(449,380,'给同样多的热',gold,658,cue(9,.3,.4),51)
        tag(449,508,'哪一边升温少？',ice,668,cue(-1),45)
        closing_note()


def poster():
    chamber(1160,701,1.23,.93)
    flow(1408,600,1408,275,gold)
    tag(1416,669,'ΔV',gold,174,z=42)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
