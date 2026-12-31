"""Episode 038 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def fridge(x,electric):
    with layer(x,0):
        box(-240,213,480,348,sheen(-240,480),25)
        box(-212,245,211,277,navy,17)
        box(-183,282,149,34,blue,7,a=.66)
        for y in [390,448]:
            line(-191,y,-21,y,gray,5)
        for i in range(5):
            X=80+26*i
            line(X,266,X,492,red,7)
            if i<4:
                y=266 if i%2 else 492
                line(X,y,X+26,y,red,7)
        for j in range(3):flow(250,282+76*j,323,282+76*j,gold,1,4)
        tag(-107,354,'300 J',blue,192,z=36)
        box(70,346,128,106,navy,11)
        tag(132,397,'？' if getattr(g,"i",1)!=20 else str(electric+300),ice,112,z=52)
        box(-145,591,290,81,navy,12)
        box(-145,591,290,81,ALLOY,12,3)
        tag(0,630,f'电功 {electric} J',mint,265,z=40)


def s01():
    tag(804,161,'冷端取热相同　·　两台模型冰箱',ice,1265,z=37)
    for x,e in [(408,100),(1149,60)]:fridge(x,e)
    tag(800,719,'同取 300 J，哪台每圈产生的熵少？',gold,1193,z=36)


def bath(y,q,s):
    box(115,y-43,662,86,q,16,a=.22)
    tag(446,y,s,q,615,z=42)


def loop(u,edge=False):
    bath(187,gold,'厨房　300 K')
    bath(663,blue,'冷端　270 K')
    X=[282,604,604,282,282]
    Y=[305,305,557,557,305]
    for i in range(4):
        line(X[i],Y[i],X[i+1],Y[i+1],blue,11)
    for i in [334,447,558]:
        flow(i,287,i,237,gold,1,4)
        flow(i,616,i,571,blue,1,4)
    phase=4*u
    i=min(3,int(phase))
    dot(X[0],Y[0],19,ice)
    dot(X[0],Y[0],15,navy)
    dot(mix(X[i],X[i+1],phase-i),mix(Y[i],Y[i+1],phase-i),13,gold)
    tag(459,431,'制冷剂',ice,278,z=42)
    if edge:
        dashed_box(212,231,471,389,mint,4)
    else:
        box(178,393,131,71,ALLOY,11)
        tag(243,429,'压缩机',navy,119,z=31)


def s02():
    loop(during(3,-2))
    side('理想化的两个恒温热库',1,-1)


def s03():
    tag(456,182,'给厨房的热　/　J',ice,651,z=44)
    for j,w in enumerate([100,60]):
        y=318+214*j
        tag(270,y-48,'取热 300 J',blue,295,z=37)
        box(137,y,450,76,blue,3)
        box(587,y,1.5*w,76,gold,3)
        tag(640,y-48,f'电功 {w} J',gold,298,z=38)
        if not j or g.T>=g.playing[-3][0]:
            tag(359,y+38,f'合计 {300+w} J',navy,380,z=39)
    side('稳定地工作一圈',1,-1)


def s04():
    loop(during(1,2),True)
    side('绿色虚线内　·　含换热接触',1,-1)


def changes(mode):
    tag(456,175,'热库的熵变　/　(J/K)',ice,683,z=40)
    for i,(s,q,v) in enumerate([('冷端',blue,-300/270),('厨房',gold,400/300),('合计',mint,400/300-300/270)]):
        y=281+163*i
        if i>mode:continue
        if i==2 and g.T<g.playing[-2][0]:continue
        tag(217,y-42,s,q,187,z=36)
        tag(625,y-42,f'{v:+.3f}',q,295,z=37)
        box(425+206*min(v,0),y,206*abs(v),59,q,4)
    line(425,219,425,683,ice,3)
    tag(425,712,'0',ice,96,z=31)


def s05():
    changes(0)
    tag(592,537,'放热 300 J',blue,296,z=37)
    side('热库恒温 270 K',2,5)


def s06():
    changes(2)
    side('热库恒温 300 K',1,-2)


def signed(flowing=True):
    tag(447,173,'装置一圈　·　单位 J/K',ice,682,z=39)
    tag(449,275,'传热接触在框内',mint,598,z=34)
    dashed_box(318,308,254,253,mint,4)
    dot(446,435,94,ALLOY)
    tag(446,435,'装置',navy,164,z=40)
    flow(119,435,334,435,blue)
    flow(555,435,786,435,gold)
    tag(206,364,'+1.111',blue,208,z=39)
    tag(685,364,'−1.333',gold,223,z=39)
    tag(209,513,'来自冷端',blue,210,z=34)
    tag(683,513,'排往厨房',gold,211,z=34)
    if flowing:
        tag(446,655,'净输入 −0.222，产生 +0.222',mint,690,cue(-3),35)


def s07():
    signed(False)
    side('转到装置一侧',1,4)


def s08():
    signed()
    side('装置的熵变 = 净输入 + 产生',1,-1)


def s09():
    loop((g.T*.16)%1,True)
    tag(442,365,'有温差',gold,245,z=32)
    tag(442,502,'有摩擦',gold,245,cue(3),32)
    side('只看这条边界',-2,-1)


def s10():
    tag(445,197,'热量进装置为正',ice,653,z=40)
    for i,(t,q,u) in enumerate([('不可逆',gold,'＜ 0'),('可逆',mint,'= 0')]):
        y=342+171*i
        tag(263,y,t,q,238,z=44)
        tag(602,y,u,q,270,z=57)
        line(146,y+70,746,y+70,q,2,.54)
    tag(446,664,'一整圈热温商的代数和',gray,635,z=35)
    tag(1194,225,'克劳修斯不等式',mint,666,z=41)
    tag(1196,350,'∮ δQ / T源 ≤ 0',gold,672,z=53)
    tag(1196,446,'T源 为换热处的热源温度',ice,660,z=33)
    with layer(opacity=cue(2)):
        box(896,518,602,168,PAPER,11)
        tag(1197,564,'§3.5　上册第 155–159 页',navy,571,z=35)
        tag(1197,630,'不等式与熵增加原理',navy,557,z=37)

def route(actual=True):
    tag(449,183,'图 3.6　·　取两个平衡态',ice,656,z=40)
    for i,q in enumerate([gold,mint]):
        def pt(v):
            return (218+453*v,300+298*v+(1 if i else -1)*119*sin(pi*v))
        if i==0 or not actual or g.T>=g.playing[-1][0]:
            path([pt(j/60) for j in range(61)],q,5,dotted=not i)
            a,b=(.43,.59) if not i else (.57,.41)
            flow(*pt(a),*pt(b),q,1,4)
            tag(594 if not i else 284,284 if not i else 628,'实际' if not i else '可逆',q,274,z=40)
    for x,y,t in [(218,300,'甲'),(671,598,'乙')]:
        dot(x,y,11,ice)
        tag(x-48 if t=='甲' else x+54,y-40 if t=='甲' else y+32,t,ice,91,z=42)


def s11():
    route()
    side('借一条回程，凑一整圈',2,-1)


def s12():
    route(False)
    tag(1196,221,'回程 = S甲 − S乙 = −ΔS',mint,676,z=40)
    tag(1196,371,'∑ (Q / T源) − ΔS ≤ 0',ice,688,cue(1),40)
    tag(1196,500,'∑ (Q / T源) ≤ ΔS',gold,691,cue(2),51)
    tag(1196,655,'求和只看实际去程',ice,658,cue(-2),38)


def meal(t,wall=False):
    if wall:dashed_box(123,206,659,445,mint,5)
    box(164,253,579,346,blue,15,a=.24)
    box(344,310,233,176,sheen(344,233),20)
    box(333,304,255,44,ALLOY,11)
    tag(459,419,f'{t:.0f} K',navy,203,z=41)
    tag(459,546,'恒温水浴　330 K',ice,499,z=38)
    if t<330 and g.i!=14:
        flow(220,408,326,408,gold,1)
        flow(689,408,593,408,gold,1)


def s13():
    meal(300+30*during(1,2))
    side('全程 300 → 330 K，热容 100 J/K',3,-2)


def s14():
    meal(300,True)
    side('回到初态 300 K，扩大边界',1,3)


def s15():
    t=round(300+30*during(1,3))
    meal(t,True)
    a=100*(log(t/300)-(t-300)/330)
    tag(448,706,f'整体熵变 +{a:.3f} J/K',mint,673,z=36)
    side('只让两者接触',2,-1)


def s16():
    items=[('冷端','−1.111',blue),('厨房','+1.333',gold),('制冷装置','0',ice),('理想功源','0',mint)]
    tag(455,182,'第一台　·　熵变 / (J/K)',ice,681,z=38)
    for j,(s,v,q) in enumerate(items):
        t=280+100*j
        tag(311,t,s,q,255,z=38)
        tag(604,t,v,q,243,z=40)
    dashed_box(130,234,657,96+100*round(3*during(2,4)),mint,4)
    tag(460,700,'合计约 +0.222 J/K',mint,645,cue(-2),38)
    side('先看一处，再看全体',1,-2)


def s17():
    tag(456,187,'热库的熵变　/　(J/K)',ice,657,z=41)
    for j,w in enumerate([100,60]):
        y=300+j*192
        tag(225,y,'电功 '+str(w)+' J',ice,281,z=36)
        tag(571,y,'冷端 −1.111',blue,402,z=38)
        tag(570,y+79,f'厨房 +{(300+w)/300:.3f}',gold,392,z=38)
        line(157,y+126,749,y+126,gray,2)
    tag(1206,211,'现在看第二台　·　电功 60 J',mint,692,z=36)
    tag(1206,336,'360 J ÷ 300 K = 1.200 J/K',gold,688,z=42)
    tag(1206,461,'1.200 − 1.111 ≈ 0.089',ice,671,z=46)
    tag(1206,569,'整体增加约 0.089 J/K',mint,654,z=44)
    tag(1206,694,'比第一台少多少？',ice,645,cue(-2),38)


def s18():
    if g.T<g.playing[2][0]:
        tag(446,173,'厨房的熵变相差多少？',mint,679,z=40)
        for j,(w,u) in enumerate([(100,400/300),(60,360/300)]):
            y=332+183*j
            tag(247,y-45,f'电功 {w} J',ice,270,z=36)
            tag(618,y-45,f'{u:.3f} J/K',gold,323,z=37)
            box(131,y,u*467,58,gold,4)
        bracket(691,644,754,644,ice,5)
        tag(432,643,'差约 0.133 J/K',ice,460,z=38)
        side('两台冷端相同',0,1)
        return
    f=during(3,4)
    w=60-(60-300/9)*f
    a,b=(300+w)/300,300/270
    tag(456,179,'热温商的大小　/　(J/K)',ice,697,z=36)
    x,y,X=173,639,717
    arr(x,y,X+60,y,gray,3)
    arr(x,y,x,245,gray,3)
    for u,q in [(a,gold),(b,blue)]:
        line(x,y,X,y-291*u,q,7)
    bracket(X+23,y-291*a,X+23,y-291*b,mint,4)
    tag(371,306,'厨房',gold,245,z=38)
    tag(615,510,'冷端',blue,221,z=38)
    tag(486,701,'一圈的累计进度',gray,545,z=33)
    tag(1196,206,'电功从 60 J 开始减',mint,664,z=42)
    tag(1196,353,f'输入功 {w:.1f} J',gold,654,z=50)
    tag(1196,482,f'熵产生 {max(0,a-b):.3f} J/K',ice,668,z=43)
    if f==1:tag(1196,626,'熵产生归零，仍要供功',blue,663,z=38)


def s19():
    tag(439,225,'两端热温商的大小相等',mint,690,z=39)
    tag(448,361,'300 J ÷ 270 K',blue,675,z=51)
    tag(448,451,'× 300 K ≈ 333.3 J',gold,656,cue(2),51)
    tag(449,608,'333.3 J − 300 J ≈ ？',ice,699,cue(-2),43)
    side('可逆极限',2,-1)


def s20():
    if g.T<g.playing[3][0]:
        tag(804,185,'搬走 300 J　·　270 K 到 300 K',mint,1296,z=42)
        tag(801,332,'最少输入 300 J × (300/270 − 1) ≈ 33.3 J',gold,1322,z=54)
        tag(803,526,'可逆极限　·　真冰箱还要更多',ice,1271,cue(2),45)
        return
    if g.T<g.playing[-2][0]:
        tag(800,162,'装置复原　·　两热库合计增熵',mint,1238,z=43)
        for i,w in enumerate([100,60]):
            x=413+i*747
            with layer(78+i*127,10,.82):
                fridge(x,w)
            tag(x,602,['厨房收 400 J','厨房收 360 J'][i],gold,595,z=37)
        tag(800,698,'少给厨房 40 J，少产生约 0.133 J/K 的熵',ice,1313,z=39)
        return


    tag(455,221,'下一集　·　T–S 图',mint,625,z=41)
    tag(453,368,'图下的面积',ice,645,z=53)
    tag(458,508,'什么时候是热量？',gold,702,z=50)
    arr(893,571,1467,571,gray,5)
    arr(893,571,893,180,gray,5)
    tag(847,187,'T',ice,88,z=42)
    tag(1464,614,'S',ice,98,z=42)
    path([(996+386*i/60,492-206*(i/60)**2) for i in range(61)],gold,6)
    closing_note()


def poster():
    with layer(1201,24,.95):
        fridge(0,60)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
