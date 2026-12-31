"""Episode 039 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def syringe(x,y,v):
    piston=73+7.7*v
    with layer(x,y):
        box(53,-93,536,190,blue,17,a=.18)
        box(52,-79,29,164,ALLOY,6)
        box(26,-27,46,57,ALLOY,10)
        gas(85,-65,piston-103,128,43,r=6)
        box(piston-13,-87,27,174,sheen(piston-13,27),5)
        box(piston+11,-11,632-piston,22,ALLOY,4)
        box(630,-61,22,125,ALLOY,6)
        line(65,-92,584,-92,ice,4)
        line(65,93,584,93,ice,4)
        for j in range(7):
            u=73+77*j
            line(u,94,u,116,ice,3)
            if j in [0,2,4,5,6]:tag(u,147,str(10*j),gray,78,z=30)
        tag(633,146,'mL',gray,98,z=32)
        dash(458,-121,458,115,gold,2)
        tag(piston,-155,f'{v:.0f} mL',gold,223,z=35)


def result(answer=False):
    tag(810,151,'理想气体　·　初态 60 mL、300 K，两次终温均为 300 K',ice,1407,z=36)
    for j,x in enumerate([98,835]):
        u=1
        syringe(x,391,60-10*u)
        tag(x+324,602,(['可逆，按面积读热','不可逆，另算实际热'] if answer else ['等温慢推','一次加到 120 kPa'])[j],mint if not j else blue,611,z=39)
        tag(x+324,678,['热浴共得热约 1.09 J','热浴共得热 1.20 J'][j],gold,596,z=43)
    line(796,213,796,711,gray,3)



def s01():
    result()


def s02():
    syringe(113,418,60)
    tag(462,182,'封闭系统　·　理想气体',mint,640,z=40)
    tag(460,677,'外面是 300 K 热浴',blue,623,z=41)
    side('固定气量和组成',1,-1)


def s03():
    tag(806,170,'两次初态相同　·　理想气体，外有 300 K 热浴',ice,1366,z=39)
    for j,x in enumerate([98,835]):
        v=60-10*(during(1,2) if not j else during(3,-2))
        syringe(x,400,v)
        tag(x+325,614,['等温慢推','一次加压'][j],mint if not j else blue,623,z=40)
        tag(x+325,681,f'外压 {6000/v if not j else (100 if g.T<g.playing[2][0] else 120):.0f} kPa',gold,603,z=38)
    line(796,213,796,711,gray,3)


def pv(mode):
    def xy(v,p):
        return (222+43*(v-50),611-2.91*p)
    arr(170,611,790,611,gray,4)
    arr(170,611,170,181,gray,4)
    tag(294,162,'外压 / kPa',ice,298,z=37)
    tag(711,708,'V / mL',ice,218,z=35)
    for p in [0,100,120]:
        y=xy(50,p)[1]
        tag(115,y,str(p),ice,86,z=32)
        dash(170,y,689,y,gray,2)
    for v in [50,55,60]:
        x=xy(v,0)[0]
        tag(x,653,str(v),ice,109,z=32)
        line(x,612,x,625,ice,4)
    a=60-10*during(5,-1) if mode==0 else 50
    for j in range(50):
        v=50+j*.2
        x,y=xy(v,120 if mode==1 else 6000/v)
        if v+.2>a:box(x,y,8.8,611-y,blue if mode==1 else mint,0,a=.67)
    path([xy(50+.1*i,6000/(50+.1*i)) for i in range(101)],mint,5)
    if mode:
        line(*xy(50,120),*xy(60,120),blue,6)
    else:
        x,y=xy(a,6000/a)
        box(x,y,15,611-y,gold,1,a=.85)
        if cue(5)>.1:tag(444,233,'这一格　·　外压 × 体积减小量',gold,570,z=32)
    flow(622,536,273,536,ice,1,4)
    tag(438,470,'向左压缩',ice,375,z=38)


def s04():
    pv(0)
    side('从 60 mL 到 50 mL',1,-2)


def s05():
    pv(1)
    side('恒定外压　·　蓝色矩形',1,2)


def s06():
    pv(2)
    side('可逆等温　·　青色曲线',1,-2)


def s07():
    tag(450,171,'气体的收支　·　单位 J',ice,681,z=41)
    for j,(k,x) in enumerate([('走法',185),('功',385),('热',565),('ΔU',735)]):
        tag(x,286,k,mint,163,z=39)
        for i,a in enumerate([['慢推','+1.09','−1.09','0'],['一次加压','+1.20','−1.20','0']]):
            tag(x,397+120*i,a[j],ice if i else gold,163,z=39)
    line(124,338,815,338,gray,3)
    tag(445,667,'理想气体，两端同温',blue,679,z=37)
    side('ΔU = Q + W',1,-2)


def s08():
    v=50+10*during(1,2)
    syringe(116,425,v)
    tag(449,182,'换成可逆膨胀　·　dV > 0',mint,695,z=41)
    tag(451,663,'气体对外做功 +p dV',gold,630,z=39)
    tag(1199,220,'只做体积功　·　可逆',mint,678,z=38)
    tag(1199,354,'外界对气体做功 −p dV',ice,642,cue(4),43)
    tag(1199,512,'气体吸热 T dS',gold,623,cue(-2),49)


def s09():
    tag(449,218,'沿可逆过程',mint,587,z=41)
    tag(446,350,'dU = δQ可逆 + δW可逆',ice,694,z=47)
    tag(446,494,'dU = T dS − p dV',gold,687,z=55)
    tag(452,648,'相邻平衡态之间的关系',ice,650,z=38)
    tag(1185,239,'简单可压缩封闭系统',mint,660,z=40)
    tag(1185,358,'固定组成，只做体积功',ice,667,z=40)
    with layer(opacity=cue(1)*(1-cue(-1))):
        box(879,466,620,191,PAPER,15)
        tag(1188,517,'§3.6　上册第 159–161 页',navy,589,z=35)
        tag(1188,590,'热力学基本方程与温熵图',navy,597,z=36)

def scales(rangeS=False):
    arr(157,647,805,647,gray,4)
    arr(157,647,157,176,gray,4)
    tag(165,146,'T / K',ice,179,z=33)
    tag(738,722,'S / (J/K)' if not rangeS else 'S / (mJ/K)',ice,245,z=32)
    tag(127,654,'0',gray,64,z=31)


def curve(f,upper=True):
    return (287+388*f,456-153*f+(-1 if upper else 1)*72*sin(f*pi))


def fillpath(clr,pts,a):
    poly([pts[0]]+pts[1:]+[(pts[-1][0],647),(pts[0][0],647)],clr,a=a)


def graph(u):
    ps=[curve(i/80) for i in range(81)]
    scales()
    if u>0:fillpath(mint,[curve(i*u/80) for i in range(81)],.45)
    path(ps,ice,5)
    X,Y=curve(u)
    box(X-9,Y,18,646-Y,gold,3,a=.92)
    tag(245,434,'A',ice,85,z=37)
    tag(713,279,'B',ice,81,z=37)
    tag(468,187,'图 3.7（a）　可逆路径',mint,456,z=33)
    dot(X,Y,10,gold)


def s10():
    graph(during(1,-1))
    side('温度 × 熵，单位 J',1,-2)


def s11():
    scales()
    reverse=g.T>=g.playing[2][0]
    pts=[curve(i/80) for i in range(81)]
    ink=blue if reverse else mint
    fillpath(ink,pts,.48)
    path(pts,ice,6)
    if reverse:flow(*pts[54],*pts[29],gold,1,7)
    else:flow(*pts[29],*pts[54],gold,1,7)
    for j,(x,y) in enumerate([pts[0],pts[-1]]):
        dot(x,y,11,ice)
        tag(x+(38 if j else -36),y-27,'AB'[j],ice,57,z=34)
    tag(482,161,'可逆　·　同一路线',ice,568,z=39)
    tag(486,511,'B → A　放热' if reverse else 'A → B　吸热',ice,335,z=38)
    tag(1186,236,'热量的大小相同',mint,623,z=44)
    tag(1186,363,'从 A 到 B，Q > 0',ice,593,cue(1),48)
    tag(1186,503,'从 B 到 A，Q < 0',blue,616,cue(3),48)
    tag(1186,656,'竖着走，宽度呢？',gold,614,cue(-1),41)


def tsbox(top=0,bottom=False,cyclic=False):
    scales()
    x,X=286,680
    y,Y=347,247
    line(x,647,x,375,gray,2)
    line(X,647,X,375,gray,2)
    dash(161,y,x,y,mint,2)
    dash(161,Y,x,Y,gold,2)
    tag(109,y,'300',mint,92,z=29)
    tag(109,Y,'400',gold,92,z=29)
    if bottom:
        box(x,y,X-x,300,mint,1,a=.08 if cyclic else .31)
        flow(X if cyclic else x,y,x if cyclic else X,y,mint,1,6)
    if top:
        if top==2:box(x,Y,X-x,100 if bottom else 400,gold,1,a=.60)
        flow(x,y,x,Y,gold,1,5)
        if top==2:
            flow(x,Y,X,Y,gold,1,6)
            flow(X,Y,X,y,gold,1,5)
    for xx,k in [(x,'A'),(X,'C')]:
        dot(xx,y,11,ice)
        tag(xx+(-32 if xx==x else 32),y+40,k,ice,57,z=34)
    tag(481,702,'熵跨度 1 J/K',ice,324,z=35)
    if cyclic:
        tag(483,297,'100 J',navy,290,z=34)


def s12():
    flat=g.T>=g.playing[-3][0]
    tsbox(0 if flat else 1,flat)
    side('另取一份理想气体',1,-1)


def s13():
    tsbox(2 if g.T>=g.playing[-3][0] else 0,True)
    side('同样从 A 到 C',1,-2)


def s14():
    tsbox(2,True)
    side('两条可逆路线',1,-2)


def s15():
    tsbox(2,True,True)
    side('顺时针　·　可逆',1,-2)


def s16():
    scales()
    upper=[curve(j/80) for j in range(81)]
    lower=[curve(j/80,False) for j in range(81)]
    u=during(2,-2)
    fillpath(mint,lower,.45*(1-u))
    poly(upper+lower[::-1],gold,a=.62)
    path(upper,gold,6)
    path(lower,blue,6)
    for k,name,dx in [(upper[0],'A',-36),(upper[40],'B',0),(lower[-1],'C',36),(lower[40],'D',0)]:
        dot(*k,10,ice)
        tag(k[0]+dx,k[1]+(37 if name=='D' else -40),name,ice,72,z=37)
    flow(*upper[34],*upper[48],ice)
    flow(*lower[48],*lower[34],ice)
    for i,k in enumerate([upper[0],upper[-1]]):
        dash(*k,k[0],647,gray)
        tag(k[0],681,'EF'[i],gray,63,z=30)
    tag(442,183,'图 3.7（b）',mint,281,z=38)
    side('顺时针走完一圈',1,-2)


def s17():
    scales()
    tag(459,166,'图 3.7（c）',mint,310,z=38)
    with layer(opacity=cue(2)):
        box(294,263,371,262,gold,2,a=.15)
        box(294,263,371,262,gold,3,4)
        for i,(x,y,t) in enumerate([(254,229,'E'),(709,229,'G'),(709,557,'H'),(254,557,'L')]):
            tag(x,y,t,gold,55,z=32)
        for x,t in [(294,'M'),(665,'N')]:
            dash(x,528,x,647,gray)
            tag(x,682,t,gray,55,z=32)
        for y,t in [(263,'T₁'),(525,'T₂')]:
            dash(157,y,294,y,gray)
            tag(114,y,t,gray,76,z=34)
    ellipse(479.5,394,185.5,131,mint,0,.58)
    ellipse(479.5,394,185.5,131,mint,5)
    for i,(x,y) in enumerate([(294,394),(479.5,263),(665,394),(479.5,525)]):
        dot(x,y,10,ice)
        tag(x+[-44,0,44,0][i],y+[0,-36,0,42][i],'ABCD'[i],ice,63,z=34)
    side('外接卡诺循环 E → G → H → L → E',2,-1)


def s18():
    scales(True)
    box(295,347,374,300,blue,0,a=.38)
    flow(669,347,295,347,blue,1,6)
    dash(157,347,295,347,blue)
    tag(110,347,'300',blue,89,z=31)
    tag(482,463,'气体放热',ice,343,z=40)
    tag(482,541,'Q ≈ −1.09 J',ice,356,z=37)
    tag(484,250,'ΔS ≈ −3.65 mJ/K',mint,553,z=40)
    side('原针筒　·　理想气体',1,2)


def s19():
    scales(True)
    for x,t in [(669,'初态'),(295,'终态')]:
        dot(x,347,12,mint)
        tag(x,287,t,mint,153,z=36)
        dash(x,366,x,641,gray,2)
    tag(476,487,'途中非平衡',gold,268,z=36)
    tag(475,560,'不画成等温线',ice,315,z=35)
    side('恒定外压 120 kPa',1,-2)


def s20():
    if g.T<g.playing[-3][0]:
        result(True)
        return
    box(840,252,653,300,blue,11,a=.16)
    v=during(-3,-2)
    if v<.01:line(1166,253,1166,551,ice,9)
    else:dash(1166,253,1166,551,gray,2)
    gas(850,261,300+326*v,278,41,r=7)
    tag(480,211,'下一集　·　熵的计算',mint,654,z=39)
    tag(457,344,'绝热硬筒　·　向真空膨胀',ice,680,z=47)
    tag(463,489,'不吸热，熵会变吗？',gold,682,z=49)
    closing_note()


def poster():
    with layer(822,58,.90):
        syringe(77,413,50)
        tag(445,671,'同一份理想气体',mint,585,z=41)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
