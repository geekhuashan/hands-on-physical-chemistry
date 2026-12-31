"""Episode 050 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def cells50(x,y,gap,kind,n=8,opened=False,glow=0):
    at=n*(n//2-1)+n//2
    seed=81
    for i in range(n*n):
        r,c=divmod(i,n)
        seed=(seed*16807)%2147483647
        color=blue if kind==0 else (ice if (seed>1073741824 if kind==1 else (r+c)%2==0) else '112033')
        cx=x+(c-n/2+.5)*gap
        cy=y+(r-n/2+.5)*gap
        box(cx-gap*.46,cy-gap*.46,gap*.92,gap*.92,color,3)
        if i==at:
            if not opened:
                box(cx-gap*.48,cy-gap*.48,gap*.96,gap*.96,navy,3)
                tag(cx,cy,'?',gold,gap*.83,z=int(gap*.76))
            box(cx-gap*.48,cy-gap*.48,gap*.96,gap*.96,gold,4,4)
        elif abs(c-at%n)+abs(r-at//n)==1 and glow:
            box(cx-gap*.46,cy-gap*.46,gap*.92,gap*.92,mint,2,4,glow)


def two50(phase):
    texts=[['纯蓝　·　颜色已知','随机雪花　·　独立各半'],['一定能猜中','独立各半　·　猜中率 50%'],['纯蓝　·　0 bit','等概率独立　·　1 bit']]
    tag(797,155,['同一位置　·　哪边更难猜？','规则已知　·　用上所有邻格','回到揭晓之前　·　每格平均'][phase],ice,1430,z=43)
    for j,x in enumerate([435,1168]):
        opened=(phase==1 and j==0 and cue(1)>.5) or (phase==2 and cue(2+j)>.4)
        cells50(x,421,50,j,8,opened,cue(-2) if phase==1 else (.18*cue(-1) if not phase else 0))
        tag(x,688,texts[phase][j],mint if not j else gold,706,z=43)


def s01():
    two50(0)


def s02():
    two50(1)


def bar50(y,p):
    x=186
    w=492
    box(x,y,w,108,'112033',5)
    box(x,y,p*w,108,ice,5)
    box(x,y,w,108,gray,5,3)
    for i in range(1,10):
        line(x+i*w/10,y+1,x+i*w/10,y+107,ALLOY,2)
    tag(x+w/2,y-46,f'白格 {p*100:g}%',ice,566,z=41)


def s03():
    tag(437,165,'按概率分十份',mint,697,z=42)
    bar50(288,.5)
    with layer(opacity=cue(2,.48,.53)):
        bar50(523,.9)
        line(481,657,626,657,ALLOY,3,.65)
    tag(1201,262,'白格机会增加',ice,616,z=46)
    tag(1206,433,'黑格更少见',gold,607,cue(3),52)
    tag(1206,610,'平均更难猜吗？',mint,621,cue(-2),42)


def s04():
    tag(426,172,'去掉大小王　·　52 张等可能',mint,756,z=38)
    for r in range(4):
        for c in range(13):
            q=gold if c==0 else ice
            x=134+51*c
            y=291+r*94
            with layer(opacity=1-.82*(cue(-4,.41,0) if c else (cue(-1,.45,.49) if r else 0))):
                box(x-22,y-33,44,67,q,8)
                if not c:
                    tag(x,y,'A',navy,41,z=34)
                else:
                    dot(x,y,6,navy)
    tag(432,693,'第一列都是 A',gold,619,cue(-4),36)
    if cue(-4)<.05:
        box(901,258,621,287,PAPER,15)
        tag(1209,332,'上册　§3.17　211–213 页',navy,594,z=36)
        tag(1209,414,'信息熵浅释',navy,598,z=48)
        line(985,489,1447,489,ALLOY,4)
    else:
        tag(1198,286,'提示　·　A',mint,558,z=45)
        tag(1200,423,'52 张 → 4 张',ice,628,cue(-3,.46,.47),51)
        tag(1198,576,'黑桃 A　·　1 张',gold,630,cue(-1,.46,.46),43)


def s05():
    tag(448,178,'两种等可能的结果',mint,708,z=41)
    for j,x in enumerate([282,599]):
        with layer(opacity=1-j*.78*cue(-2)):
            box(x-128,308,256,238,ice if not j else '112033',13)
            box(x-128,308,256,238,gray,13,4)
            tag(x,427,'白' if not j else '黑',navy if not j else ice,198,z=65)
            tag(x,619,'1 / 2',ice,190,z=42)
    tag(1203,285,'两种里确定一种',ice,641,z=46)
    tag(1197,440,'1 bit',gold,600,cue(-1,.49,.65),72)
    tag(1195,598,'两个等可能中揭晓一个',gray,645,z=35)


def s06():
    tag(438,161,'独立抽两次　·　每次各半',mint,737,z=39)
    for j,q in enumerate([blue,gold]):
        y=319+224*j
        line(137,435,359,y,q,4)
        dot(359,y,13,q)
        for k in range(2):
            Y=y+(k-.5)*109
            line(359,y,623,Y,q,4)
            dot(623,Y,15,gold if k else blue)
            tag(739,Y,'1/4',ice,140,z=35)
    dot(137,435,13,ice)
    tag(451,694,'四种结果　·　每种概率都是四分之一',gray,810,z=34)
    tag(1197,222,'½ × ½ = ¼',ice,604,z=56)
    tag(1202,381,'1 bit + 1 bit = 2 bit',gold,654,cue(3),46)
    tag(1202,538,'I = −log₂ p',mint,625,cue(-1),54)
    tag(1205,677,'单次信息量',gray,638,cue(-1),34)


def s07():
    tag(785,164,'每格独立　·　单次信息量 / bit',mint,1352,z=43)
    for j,(p,q) in enumerate([(.9,ice),(.1,blue)]):
        y=348+191*j
        v=m.share(p)/p
        with layer(opacity=cue(4,.5,.52) if j else 1):
            tag(242,y,['白　90%','黑　10%'][j],q,348,z=46)
            box(451,y-36,242*v,72,q,8)
            tag(591+242*v,y,f'{v:.3f}',q,231,z=47)
    tag(796,706,'越少见，单次揭晓带来的信息越多',gold,1409,cue(-1),42)


def s08():
    tag(796,173,'独立抽 1000 次　·　期望次数',mint,1356,z=45)
    box(181,327,1211,121,'112033',8)
    box(181,327,1089.9,121,ice,8)
    box(181,327,1211,121,gray,8,4)
    for i in range(1,10):
        line(181+i*121.1,327,181+i*121.1,448,ALLOY,3)
    tag(686,537,'白格　900 次',ice,954,cue(4,.43,.52),48)
    tag(1334,536,'黑格　100 次',blue,407,cue(5,.43,.54),40)
    tag(793,700,'按份额加权　·　实际次数会有起伏',gray,1383,z=37)


def s09():
    tag(426,171,'宽度是概率　·　高度是单次信息',mint,801,z=36)
    arr(146,612,146,229,gray)
    arr(146,612,807,612,gray)
    x=146
    for i,(p,q) in enumerate([(.9,ice),(.1,blue)]):
        w=p*624
        h=101*m.share(p)/p
        box(x,612-h,w,h,q,2,a=.93)
        tag(x+w/2,671,str(int(p*100))+'%',q,111,z=34)
        x+=w
    tag(395,416,'面积是平均贡献',ice,475,z=38)
    tag(1192,221,'每格平均　·　bit',mint,624,z=40)
    tag(1198,361,'白　≈ 0.137',ice,589,cue(3,.52,.54),49)
    tag(1198,489,'黑　≈ 0.332',blue,588,cue(5,.52,.55),49)
    tag(1191,637,'一共多少？',gold,600,cue(-1),47)


def s10():
    tag(805,163,'每格平均　·　bit',ice,1401,z=47)
    for j,(p,q) in enumerate([(.9,blue),(.5,mint)]):
        y=333+182*j
        v=m.entropy(p)
        with layer(opacity=cue(2,.46,.54) if j else 1):
            tag(243,y,['白占九成','白占五成'][j],q,352,z=43)
            box(457,y-35,724*v,70,q,7,a=.89)
            tag(625+724*v,y,'≈ 0.469' if not j else '1',q,278,z=52)
    tag(792,694,'信息熵　·　揭晓前的平均不确定性',gold,1350,cue(-1),45)


def s11():
    tag(437,164,'信息熵　·　bit / 格',mint,714,z=42)
    arr(193,605,193,218,gray)
    arr(193,605,781,605,gray)
    xy=lambda p:(193+p*541,605-311*m.entropy(p))
    path([xy(i/130) for i in range(131)],ice,5)
    for p in [0,.5,1]:
        tag(xy(p)[0],659,f'{p:g}',ice,116,z=37)
    tag(446,729,'白格概率',ice,536,z=36)
    tag(142,294,'1',ice,70,z=35)
    dash(193,294,464,294,gray,3)
    p=round(50*during(3,3)+50*during(5,6))/100
    dot(*xy(p),14,gold)
    tag(1205,225,'白格概率',mint,634,z=42)
    tag(1205,341,f'{p*100:.0f}%',ice,631,z=61)
    tag(1204,491,'平均信息　·　bit / 格',mint,638,z=36)
    tag(1208,613,f'{m.entropy(p):.3f}',gold,641,z=56)

def board50(answer):
    tag(798,154,'先知道排列规则，再看一个邻格',ice,1338,z=43)
    for j,x in enumerate([440,1162]):
        cells50(x,406,48,1 if j else 2,8,answer and not j,cue(2) if not answer else 1)
        label=['棋盘　·　黑白交替','雪花　·　独立各半'][j]
        tag(x,654,label,ice,674,z=39)
        if answer:
            tag(x,712,['只剩一种　0 bit','还有两种　1 bit'][j],mint if not j else gold,652,cue(4+j,.55,.59),39)
    if not answer:
        tag(792,728,'金框盖住一格　·　青框是它的邻居',gray,1349,z=35)


def s12():
    board50(False)


def s13():
    board50(True)


def s14():
    tag(793,163,'香农信息熵　·　1948 年',mint,1336,z=48)
    tag(802,297,'每项贡献 = 概率 × 单次信息量',ice,1422,z=47)
    tag(792,419,'H = −Σ pᵢ log₂ pᵢ',gold,1361,cue(4),64)
    tag(791,524,'式 3.113 换用以 2 为底的对数',gray,1337,cue(3),34)
    with layer(opacity=cue(-1,.5,.58)):
        line(133,582,1468,582,ALLOY,4)
        tag(472,674,'信息熵　bit',mint,667,z=46)
        tag(1091,674,'热力学熵　J/K',blue,685,z=46)


def gate50(mode):
    tag(458,160,'图 3.19　·　按速度选择',mint,701,z=40)
    x=445
    if mode==1:
        fast=during(1,2)
        slow=during(3,4)
    else:
        fast=slow=0 if mode==0 else 1
    gap=42 if .06<fast<.94 or .06<slow<.94 else 0
    for j,q in enumerate([blue,gold]):
        a=.11+.15*slow
        box(116+j*329,268,329,322,q if slow else ice,4,a=a)
    for j,y in enumerate([350,518]):
        for i in range(6):
            z=i//3
            offset=i%3
            length=24
            speed=2.05 if j else 4.74
            X=169+93*offset+341*z+length*sin(speed*g.T+i*1.61)
            Y=y+33*cos(speed*g.T+i*1.73)
            dot(X,Y,14,blue if j else gold)
    box(116,268,658,322,ice,6,5)
    line(x,269,x,429-gap,ice,6)
    line(x,429+gap,x,590,ice,6)
    box(x-50,215,100,56,ALLOY,14)
    dot(x,242,15,mint if gap else navy)
    dot(216+12*cos(2*g.T),452,13,blue)
    dot(681+13*sin(5*g.T),409,13,gold)
    dot(178+398*fast,410,13,gold)
    dot(713-398*slow,451,13,blue)
    if mode==1 and fast<1:
        arr(231,413,396,413,gold,5)
    if mode==1 and fast==1 and slow<1:
        arr(660,450,494,450,blue,5)
    tag(257,669,'暖色　快',gold,306,z=36)
    tag(618,669,'蓝色　慢',blue,320,z=36)
    tag(450,734,'思想实验　·　只画代表粒子',gray,724,z=32)


def s15():
    gate50(0)
    tag(1206,245,'麦克斯韦妖',mint,642,z=53)
    tag(1201,390,'开始时两边同温',ice,640,cue(2),42)
    tag(1198,530,'测速度　·　控制小门',gold,641,cue(-2),41)
    tag(1198,674,'传感器代表守门员',gray,632,z=34)


def s16():
    gate50(1)
    tag(1209,230,'每次只放一个过门',ice,623,z=42)
    tag(1205,364,'快的向右　→',gold,648,z=48)
    tag(1207,498,'←　慢的向左',blue,658,cue(3),48)
    tag(1200,654,'重复多次　·　右边偏热',mint,657,cue(-2),40)


def s17():
    gate50(2)
    tag(1194,225,'再看记录器',mint,598,z=44)
    with layer(opacity=cue(2)):
        box(1002,327,398,156,ALLOY,12,6)
        for i in range(4):
            tag(1055+94*i,405,'0' if i%3 else '1',gold,72,cue(2,.46,.26-i*.45),53)
        path([(502,239),(843,239),(843,403),(999,403)],mint,4)
        tag(1201,553,'选择结果也在边界里',ice,625,z=40)
    with layer(opacity=cue(-1)):
        dashed_box(77,200,1449,414,blue,4,.97,13)


def s18():
    tag(793,168,'换成一位记录　·　等概率，无可用副本',mint,1418,z=44)
    for i,y in enumerate([335,577]):
        q=blue if not i else gold
        box(233,y-65,212,130,q,16,5)
        tag(339,y,str(i),q,185,z=68)
        tag(552,y,'50%',ice,158,z=43)
        with layer(opacity=cue(-2)):
            arr(678,y,1084,451+(i-.5)*48,q,6)
    box(1129,367,225,167,ice,13,6)
    tag(1240,454,'0',ice,194,cue(-1,.47,.46),69)
    tag(1237,632,'统一复位',mint,417,z=42)
    tag(794,730,'两种初态　·　一个标准终态',gray,1351,z=37)


def s19():
    tag(788,151,'对称的一位记录　·　理想等温复位',ice,1412,z=44)
    box(165,293,405,206,blue,18,a=.21)
    box(1020,293,405,206,gold,18,a=.22)
    tag(368,361,'记录器',ice,379,z=52)
    tag(368,446,'等概率 → 确定',blue,386,z=39)
    tag(1226,360,'环境',ice,365,z=50)
    tag(1223,444,'恒温热浴',gold,358,z=41)
    with layer(opacity=cue(2,.54,.56)):
        arr(596,397,991,397,gold,8)
        tag(799,335,'放热',gold,238,z=42)
        tag(788,582,'环境熵增 ≥ k ln 2',gold,1399,z=49)
    tag(799,708,'完整循环看总熵　·　k 为玻尔兹曼常数',mint,1382,cue(-2),37)


def s20():
    two50(2)


def s21():
    tag(782,151,'下一章　·　同温同压的两杯拿铁',mint,1392,z=47)
    for j,x in enumerate([445,1155]):
        path([(x-177,248),(x-137,493),(x+137,493),(x+177,248)],ice,7)
        h=334-j*60*cue(4,1.34)
        w=137+(493-h)*40/245
        poly([(x-w,h),(x-136,488),(x+136,488),(x+w,h)],'b88052' if not j else 'd2a97f',0,.98)
        line(x-w,h,x+w,h,'ffe7c5',12)
        tag(x,566,'原配方' if not j else '再加一勺奶',ice,667,z=40)
    closing_note()


def poster():
    with layer(1173,465,1):
        cells50(0,-14,61,1,8,False,1.)
        tag(0,307,'黑白各半　·　各格独立',ice,736,z=43)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
