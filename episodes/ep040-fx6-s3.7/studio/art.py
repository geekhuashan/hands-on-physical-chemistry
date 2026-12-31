"""Episode 040 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def evacuated(x,y,u=0,wall=True):
    with layer(x,y):
        box(-18,-18,636,246,sheen(-18,636),23)
        box(-5,-5,610,220,navy,11)
        if wall:
            for j in range(30):
                for h in [-15,216]:
                    line(20*j,h,20*j+7,h+8,gold,3,.72)
        if u<.999:
            box(60,-62*u,8,210-150*u,sheen(60,8),2)
            tag(331,99,'真空',gray,223,1-u,z=43)
        else:
            dash(62,0,62,210,gray,2)
        for j in range(48):
            a=j*2.399963+.55
            speed=127+j*53%138
            t=g.T
            if u<.999:
                xx=7+45*fold(.4+.61*j+speed*cos(a)*t/45)
            else:
                # The gate is open. Unfold in a rigid box; reflect at both ends.
                t0=g.playing[1][0]+.59 if g.i==4 else -20
                p=.4+.61*j+speed*cos(a)*t0/45
                xx=7+586*fold((45*fold(p)+speed*cos(a)*(t-t0)*(1 if p%2<1 else -1))/586)
            yy=7+196*fold(.2+.77*j+speed*sin(a)*t/196)
            dot(xx,yy,5.6,mint if j else gold)
        for j in range(11):
            line(j*60,229,j*60,244,ice,3)
            if j in [0,1,5,10]:tag(60*j,271,str(j),gray,57,z=30)
        tag(430,271,'L',gray,50,z=33)


def expansion(x,y,v,heat=False):
    with layer(x,y):
        p=60*v
        box(-21,-38,642,286,blue,26,a=.15)
        line(-12,-26,611,-26,blue,4)
        box(0,0,p,210,mint,5,a=.1)
        gas(6,4,p-12,200,48,r=5.5)
        box(p,97,667-p,19,sheen(p,667-p),3)
        box(p,-10,22,230,sheen(p,22),4)
        line(0,0,0,210,ice,6)
        for h in [0,210]:line(0,h,632,h,ice,5)
        for j in range(11):
            line(j*60,211,j*60,227,ice,3)
            if j in [0,1,5,10]:tag(60*j,271,str(j),gray,57,z=30)
        tag(430,271,'L',gray,50,z=33)
        if heat:
            for k in range(3):flow(p*(k+1)/4,-54,p*(k+1)/4,35,gold,w=4)


def both(done=False):
    tag(795,152,'1 mol 理想气体　·　1 L → 10 L　·　两端 300 K',ice,1340,z=42)
    expansion(105,268,10)
    evacuated(870,268,1)
    for i,x in enumerate([407,1167]):
        label=['等温可逆　·　吸热约 5743 J','绝热自由膨胀　·　吸热 0 J'][i]
        if done and g.T>=g.playing[4][0]:label=label.replace('吸热','对外做功')
        tag(x,611,label,mint if not i else blue,663,z=39)
        if done:tag(x,691,'气体熵变 +19.14 J/K',gold,661,z=41)
    if not done:tag(805,702,'右筒没吸热，气体的熵也会增加吗？',gold,1400,cue(-2),z=45)


def s01():
    both()


def s02():
    arr(178,631,764,631,ice,4)
    arr(178,631,178,226,ice,4)
    tag(769,680,'熵',gray,104,z=35)
    tag(181,170,'温度',gray,133,z=35)
    u=cue(-3)
    box(270,354,385,276,mint,0,a=.34*(1-u))
    line(270,354,655,354,mint,5,1-u)
    for x in [270,655]:dot(x,354,11,mint)
    tag(462,286,'300 K',gold,443,z=39)
    tag(462,492,'可逆吸热',ice,420,1-u,z=47)
    tag(462,492,'只标两个平衡态',ice,451,u,z=43)
    side('温熵图下的面积',1,-3)
    with layer(opacity=cue(1)*(1-cue(-3))):
        box(885,610,630,99,PAPER,11)
        tag(1200,659,'§3.7　熵变的计算　上册 161–166 页',navy,597,z=31)


def s03():
    evacuated(162,315)
    tag(461,178,'绝热硬筒　·　抽去右边的空气',ice,720,z=38)
    tag(212,260,'隔板',gold,170,z=31)
    tag(461,688,'气体只占左边的十分之一',mint,705,z=39)
    side('初态　·　还没撤板',1,3)


def s04():
    evacuated(161,315,cue(2,.64))
    tag(457,171,'没有负载，筒壁也没有动',ice,731,z=40)
    tag(461,683,'分子运动示意',gray,610,z=33)
    side('忽略抽板所需的功',2,-2)


def s05():
    evacuated(161,317,1)
    tag(457,178,'绝热层',gold,614,z=47)
    for x in [239,462,681]:arr(x,219,x,291,gold,3)
    tag(459,680,'系统　·　筒内气体',mint,631,z=40)
    side('热和功都为零',2,-1)


def s06():
    evacuated(161,326,1)
    display(450,202,'300 K',310,105)
    tag(450,679,'终态平衡　·　10 L',mint,618,z=39)
    side('绝热自由膨胀',1,-3)


def s07():
    for i,x in enumerate([234,677]):
        tag(x,222,['同一初态','同一终态'][i],ice,336,z=43)
        display(x,324,['1 L','10 L'][i],251,91)
        tag(x,432,'300 K',gold,332,z=42)
    for j,y in enumerate([537,663]):
        q=[blue,mint][j]
        line(139,y,235,y,q,5)
        arr(664,y,775,y,q,5)
        tag(453,y,['实际　·　自由膨胀','计算　·　等温可逆'][j],q,400,cue(j+1),z=37)
    side('1 mol 理想气体',2,-2)


def s08():
    u=during(3,-1)
    v=1+9*u
    expansion(152,347,v,.001<u<.999)
    tag(465,154,'薄砝码表示等效载荷',ice,741,z=38)
    flow(792,228,660-91*(1-u),228,gold,1,5)
    tag(411,228,'外压逐渐降低',gold,294,cue(3),34)
    x=152+60*v
    for j in range(10):
        a=clamp(10/v-j)
        if a>0:box(x+34,457-j*18-(1-a)*76,68,16,gold,3,a=a)
    tag(467,684,'热浴 300 K　·　理想气体',blue,717,z=39)
    side('可逆极限',1,-2)


def s09():
    u=during(1,4)
    expansion(151,336,5+.45*u,.001<u<.999)
    dash(451,313,451,555,gold,3)
    box(451,339,27*u,204,gold,0,a=.46)
    box(136,550,696,114,navy,12)
    tag(457,189,'局部放大　·　无穷小的一步 dV',ice,709,z=39)
    tag(461,622,'一步结束，热流停止' if u>.999 else '水浴为气体补热',mint,680,z=37)
    side('可逆等温　·　理想气体',1,-2)


def integral(end=2,right=2,scaled=False):
    w=62 if end>4 else 191
    xy=lambda v:(169+w*(v-1),629-363/v)
    arr(128,629,819,629,gray,4)
    arr(128,629,128,177,gray,4)
    tag(180,143,'1 / V',ice,159,z=36)
    tag(758,713,'V / L',ice,167,z=32)
    for v in ([1,2,4,6,8,10] if end>4 else [1,2,3,4]):
        x,y=xy(v)
        tag(x,667,str(v),ice,62,z=35)
        line(x,629,x,641,ice,3)
    for a,b,q in [(1,end,mint),(2,right,gold)]:
        if b<=a:continue
        pts=[xy(a+(b-a)*i/100) for i in range(101)]
        poly(pts+[(xy(b)[0],629),(xy(a)[0],629)],q,a=.56)
        line(*xy(b),xy(b)[0],629,q,5)
    path([xy(1+(9 if end>4 else 3)*i/130) for i in range(131)],ice,5)
    if scaled:
        tag(526,233,'面积乘 nR 得到熵变',gold,526,z=37)
        tag(533,337,'n = 1 mol',gray,442,z=35)


def s10():
    u=during(1,-1)
    integral(1+3*u,2,True)
    side('等温　·　pV = nRT',1,-2)


def s11():
    r=2+during(3,4)
    integral(2,r)
    tag(525,215,'1 mol 理想气体　·　等温',gray,576,z=35)
    tag(540,308,f'第二块　{m.R*log(r/2):.2f} J/K',gold,530,z=39)
    side('面积乘 nR',1,5)


def s12():
    r=3+during(1,1)
    integral(2,r)
    tag(511,204,'第一块　5.76 J/K',mint,520,z=39)
    tag(534,308,f'第二块　{m.R*log(r/2):.2f} J/K',gold,530,z=39)
    side('1 mol 理想气体　·　等温',2,-2)


def s13():
    integral(10)
    tag(505,233,'ln 10 ≈ 2.303',ice,544,z=42)
    tag(536,346,'300 K × ΔS ≈ 5743 J',gold,546,cue(-2),z=36)
    side('等温　·　1 mol 理想气体',1,-2)
    tag(1191,660,'横轴缩放至 10 L',blue,585,z=39)


def bends(route=0,u=1):
    # pV=nRT. y distance measures pressure, including the factor of two.
    def xy(v,k=1):
        return 133+145*v,633-257*k/v
    arr(133,633,817,633,ice,4)
    arr(133,633,133,158,ice,4)
    tag(130,132,'p',ice,76,z=39)
    tag(823,673,'V',ice,72,z=42)
    for j in [1,2]:
        path([xy(1+.03*i if j==1 else 1.28+.0272*i,j) for i in range(101)],gray,4)
    tag(588,207,'600 K',mint,302,z=36)
    tag(463,582,'300 K',blue,210,z=33)
    tag(460,717,'图 3.8　·　2 mol 理想气体',ice,681,z=32)
    a,b,c,d=xy(1),xy(4,2),xy(4),xy(2)
    if route in [1,3]:
        v=1+3*min(1,2*u)
        path([xy(1+(v-1)*i/100) for i in range(101)],blue,7)
        if u>.5:line(*c,c[0],mix(c[1],b[1],2*u-1),blue,7)
        if u>.69:arr(c[0],c[1],b[0],mix(c[1],b[1],2*u-1),blue,5)
    if route in [2,3]:
        v=1+min(1,2*u)
        path([xy(1+(v-1)*i/100) for i in range(101)],gold,6)
        if u>.55:arr(*d,mix(d[0],b[0],2*u-1),b[1],gold,5)
    for name,(x,y),dx,dy in [('A',a,-41,-21),('B',b,42,-19),('C',c,43,7),('D',d,-38,17)]:
        if name=='C' and route not in [1,3] or name=='D' and route not in [2,3]:continue
        dot(x,y,10,ice)
        tag(x+dx,y+dy,name,ice,54,z=35)


def s14():
    bends()
    line(133,633,803,633,gold,5,cue(3))
    line(133,633,133,174,gold,5,cue(4))
    for x,y in [(278,376),(713,504.5)]:ellipse(x,y,18,18,gold,5,cue(-1))
    side('另取一组初末状态',2,-2)


def s15():
    bends(1,during(-4,-1))
    side('25 → 100 L　·　300 → 600 K',2,-2)


def s16():
    bends(2,during(1,-1))
    side('D 处 50 L　·　300 K',1,-2)


def s17():
    bends(3)
    tag(1205,152,'例 3.5　Cᵥ,ₘ = 19.5 J/(mol·K)',ice,654,z=36)
    dot(713,568.75,17,blue,cue(1)*(1-cue(2)))
    dot(423,504.5,17,gold,cue(2)*(1-cue(3)))
    for x,y in [(278,376),(713,504.5)]:ellipse(x,y,18,18,mint,4,cue(-2))
    tag(1205,277,'A → C → B',blue,590,z=42)
    tag(1205,353,'23.05 + 27.03 ≈ 50.1',ice,621,cue(1),41)
    tag(1205,482,'A → D → B',gold,589,z=42)
    tag(1205,559,'11.53 + 38.56 ≈ 50.1',ice,610,cue(2),41)
    tag(1205,683,'单位 J/K　·　理想气体',mint,585,z=36)


def account(free):
    tag(800,164,'1 mol 理想气体　·　两端 300 K　·　1 → 10 L',ice,1309,z=37)
    if free:evacuated(150,313,1)
    else:expansion(157,316,10)
    tag(456,691,'没有热交换' if free else '热浴交出约 5743 J',blue,701,z=39)
    tag(1156,255,'熵变　·　J/K',ice,555,z=38)
    for j,(k,s,q) in enumerate([('气体','+19.14',mint),('环境','0' if free else '−19.14',blue),('合计','+19.14' if free else '0',gold)]):
        with layer(opacity=cue([1,2,-2][j])):
            tag(995,352+125*j,k,q,187,z=42)
            tag(1312,352+125*j,s,q,338,z=54)
    line(908,534,1461,534,gray,3)


def s18():
    account(False)


def s19():
    account(True)


def s20():
    if g.T<g.playing[5][0]:
        both(True)
    else:
        tag(476,180,'给定 300 K 环境　·　气体对外做功',mint,761,z=36)
        tag(471,343,'等温可逆　约 5743 J',ice,712,z=47)
        tag(470,509,'自由膨胀　0 J',blue,677,z=48)
        dish(1176,477,1.1,steam=.41)
        tag(1175,581,'下一集　·　做功的机会',gold,625,z=40)
        closing_note()


def poster():
    with layer(817,55,.95):
        evacuated(77,310,0)
        tag(377,695,'抽开隔板　·　理想气体',mint,625,z=41)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
