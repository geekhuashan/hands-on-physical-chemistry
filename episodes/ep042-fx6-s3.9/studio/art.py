"""Episode 042 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


COL=[mint,gold,blue,red]


def bead(x,y,i,r=37):
    dot(x,y,r+2,navy)
    dot(x,y,r,COL[i])
    dot(x-.39*r,y-.42*r,.19*r,ice,.6)
    if r>17:tag(x,y+2,str(i+1),navy,1.58*r,z=int(r*.99))


def binbox(x,y,n=4,sides=(0,0,0,0),tilt=False):
    with layer(x,y):
        box(-18,-18,646,354,ALLOY,22)
        box(-8,-8,626,334,navy,18)
        box(0,0,305,318,mint,12,a=.095)
        dash(305,8,305,309,gray,3)
        if n==4:
            indices=[0,0]
            for j,v in enumerate(sides):
                q=indices[v]
                bead(84+305*v+137*(q%2),86+140*(q//2),j,45)
                indices[v]+=1
        else:
            for j in range(n):
                dot(20+14*(j%20),20+14.45*(j//20),5,COL[j%4])


def twin(done=False):
    tag(790,156,'每轮独立重摆　·　每颗左右等可能　·　指定全左',ice,1370,z=37)
    for j,x in enumerate([115,866]):
        binbox(x,242,[4,400][j])
        tag(x+300,632,['4 颗','400 颗'][j],mint,558,z=42)
        tag(x+300,707,(['每轮 1 / 16','每轮约 3.87 × 10⁻¹²¹'][j] if done else ['平均 16 轮','平均要等几轮？'][j]),gold,636,z=45)


def s01():
    twin()
    for i,x in enumerate([415,1166]):
        fade=1-cue(3) if not i else cue(3)
        box(x-312,234,631,336,gold,18,6,fade*.84)


def s02():
    binbox(146,287,4,[0,1,0,1])
    for j,q in enumerate([mint,gold]):
        x=296+305*j
        ellipse(x,188,55,50,q,0,.93)
        tag(x,188,'正反'[j],navy,86,z=37)
        arr(x,244,x,278,q,4)
    tag(448,692,'编号不变，逐颗分边',ice,608,z=40)
    side('一次抛一枚公平硬币',1,-2)


def s03():
    u=during(1,2)
    with layer(452,419,1,.19*u):
        box(-312,-105,624,209,mint,21,a=.1)
        line(-310,102,310,102,ice,7)
        line(310,102,310,-105,ice,7)
        dash(0,99,0,-103,gray,3)
        for j in range(4):
            bead(mix(-255+165*j,49+74*j,u),63,j)
    tag(443,172,'实际的小盒子',gold,675,z=43)
    tag(436,680,'重力会让珠子偏向低处',ice,726,z=37)
    side('刚才的假设还成立吗？',1,-2)
    with layer(opacity=cue(-2)):
        box(889,591,620,113,PAPER,15)
        tag(1198,629,'§3.9　上册 167–172 页',navy,576,z=33)
        tag(1198,676,'第二定律的本质和熵的统计意义',navy,585,z=31)


def tree(n):
    levels=[[ (140+148*j,426+492*((k+.5)/2**j-.5)) for k in range(2**j)] for j in range(5)]
    for j in range(n):
        for k,(x,y) in enumerate(levels[j]):
            for i in range(2):
                X,Y=levels[j+1][k*2+i]
                line(x,y,X,Y,[mint,gold][i],4,.88)
    for j in range(n+1):
        for k,(x,y) in enumerate(levels[j]):
            dot(x,y,8,ice if not j else [mint,gold][k%2])
            if n==2 and j==n:tag(x+116,y,['左左','左右','右左','右右'][k],ice,147,z=39)
        tag(140+148*j,711,str(2**j)+' 条',gray,124,z=31)
    if n==4:
        for y,w in [(levels[4][0][1],'全左'),(levels[4][-1][1],'全右')]:
            tag(814,y,w,ice,120,z=31)
    tag(441,144,'青线往左，金线往右',ice,550,z=32)


def s04():
    tree(1 if g.T<g.playing[2][0] else 2)
    side('每一条再分两条',1,-2)


def s05():
    tree(3 if g.T<g.playing[2][0] else 4)
    side('从根走到末端',1,-2)


def s06():
    tag(800,158,'都是两颗在左　·　只记左右归属',ice,1335,z=44)
    for j,x in enumerate([119,864]):
        binbox(x,260,4,[(0,0,1,1),(0,1,0,1)][j])
        a=cue(2+j)*(.38+.62*(1-cue(3)) if not j else 1.)
        box(x+13,274,279,281,mint,17,5,a)
        tag(x+305,676,['左边　1、2','左边　1、3'][j],mint,580,cue(2+j),48)


def table(focus=-1):
    tag(792,149,'表 3.1　四颗珠子　·　每行从左到右为 1、2、3、4 号',ice,1325,z=36)
    for j,codes in enumerate(m.groups()):
        x=239+277*j
        level=1 if focus in (-1,4-j) else .36
        with layer(opacity=level):
            tag(x,224,f'左 {4-j}　右 {j}',ice,224,z=33)
            for k,code in enumerate(codes):
                box(x-116,266+56*k,232,47,ALLOY,9,a=.16)
                for i in range(4):
                    u=bool(code&(1<<(3-i)))
                    tag(x-78+52*i,289+56*k,'左' if u else '右',mint if u else gold,47,z=31)
            tag(x,641,str(len(codes))+' 种',mint,195,z=42)
    tag(791,713,'1 + 4 + 6 + 4 + 1 = 16',ice,955,z=37)


def s07():
    table()
    box(677,264,237,50,ice,9,4,1-cue(3))
    for j in range(5):
        u=clamp((g.T-g.playing[3][0]-.4*j)/.38)
        line(140+277*j,249,140+277*j+198*u,249,mint,4,u)


def s08():
    table(3 if g.T<g.playing[3][0] else 2)


def s09():
    tag(456,181,'左边两颗的全部归属',ice,642,z=42)
    for j,k in enumerate(['12','13','14','23','24','34']):
        x=232+j%3*224
        y=318+j//3*154
        box(x-97,y-55,194,110,mint,18,a=.1+.26*cue(1+j//3))
        for i,w in enumerate(k):bead(x-43+86*i,y,int(w)-1,34)
    tag(457,642,'十六条中占六条',gold,677,z=46)
    side('指定这一档',1,-2)


def s10():
    n=4+int(4*during(1,1))
    w,h=2**((n+1)//2),2**(n//2)
    for i in range(2**n):
        box(176+550*(i%w)/w,183+427*(i//w)/h,526/w,402/h,red if i==0 else blue,3,a=1 if i==0 else .51)
    tag(455,675,f'{n} 颗，{2**n} 种等可能归属',ice,734,z=39)
    bx=176+550*(w-1)/w
    by=183+427*(h-1)/h
    box(bx,by,526/w,402/h,gold,3,4,cue(-2))
    side('红格全左　·　金框全右另计',1,-2)

def pairs(n,x,y):
    w=63 if n==4 else 48
    for j in range(n+1):
        h=847*m.mass(n,j)
        dx=x+(j-n/2)*w
        box(dx-w*.43,y-h,w*.86,h,gold if j==n//2 else blue,5)
        tag(dx,y+40,str(j),gray,44,z=29)
    line(x-227,y,x+227,y,ice,4)
    tag(x,204,f'{n} 颗　·　中间一根',ice,525,z=42)
    tag(x,y-847*m.mass(n,n//2)-53,f'{100*m.mass(n,n//2):.1f}%',gold,325,z=40)
    tag(x,y+98,'左侧颗数',gray,347,z=34)


def s11():
    pairs(4,414,621)
    with layer(opacity=cue(4)):pairs(8,1174,621)
    for n,x,q in [(4,414,cue(3)*(1-cue(4))),(8,1174,cue(4))]:
        h=847*m.mass(n,n//2)
        box(x-33,616-h,66,10+h,ice,5,4,q*.9)
    tag(800,144,'一轮的概率　·　同样的纵轴比例',mint,1300,z=34)
    line(791,217,791,656,gray,2)


def band(width=0,fluctuate=False):
    tag(454,159,'400 颗　·　只放大中段',mint,688,z=40)
    arr(146,618,810,618,gray,3)
    arr(146,618,146,208,gray,3)
    for p in [2,4]:
        y=618-p*92
        dash(146,y,780,y,gray)
        tag(101,y,str(p)+'%',ice,88,z=29)
    for j in range(160,241):
        x=474+7.4*(j-200)
        h=9200*m.mass(400,j)
        box(x-3,618-h,6,h,gold if abs(j-200)<=width else blue,0)
        if j%20==0:tag(x,662,str(j),ice,99,z=31)
    tag(476,713,'左侧颗数',gray,304,z=31)
    if fluctuate:
        k=[191,204,196,202,213,189,202,197][int(g.T*1.28)%8]
        x=474+7.4*(k-200)
        dot(x,616-9200*m.mass(400,k),12,ice)
        tag(1188,652,f'例　·　左 {k}　右 {400-k}',ice,643,z=37)


def s12():
    band()
    side('独立等概率分边',2,3)
    tag(1176,634,'200 颗这一档',gold,530,cue(2),35)


def s13():
    w=round(20*during(1,1))
    band(w)
    side('目标　·　左侧占 45% 至 55%',2,-1)
    tag(1206,644,f'{200-w} 到 {200+w} 颗',ice,551,z=39)


def s14():
    band(20,True)
    side('白点是几次摆法示意',1,-2)


def matrix():
    tag(459,166,'两套允许的状态',mint,648,z=40)
    for k in range(3):
        x=309+192*k
        tag(x,257,'甲乙丙'[k],gold,133,z=37)
        for i in range(2):
            y=371+156*i
            if not k:tag(139,y,'AB'[i],mint,89,z=46)
            box(x-74,y-55,148,110,blue,12,a=.19)
            with layer(opacity=cue(i+1)):
                tag(x,y,'AB'[i]+'甲乙丙'[k],ice,124,z=43)
    tag(452,679,'每格是一对',ice,681,z=41)


def s15():
    matrix()
    side('两种选择 × 三种选择',1,-1)


def s16():
    matrix()
    side('独立系统的熵相加',2,-1)


def s17():
    tag(456,174,'左四右零　与　各占一半',ice,676,z=42)
    for j,(s,h) in enumerate([('全左　1 种',1),('对半　6 种',6)]):
        y=337+196*j
        tag(454,y-59,s,ice,548,z=40)
        for i in range(h):
            box(160+100*i,y,89,71,gold if j else blue,7)
    tag(462,693,'只比较编号归属',gray,585,z=34)
    side('玻尔兹曼公式',1,-2)


def s18():
    gate=cue(2,1.02)
    u=cue(3,2.73)
    box(132,267,639,288,blue,13,a=.13)
    box(132,267,639,288,ALLOY,13,6)
    gas(145,278,306+305*u,264,51,r=6)
    line(451,267,451,555-288*gate,ice,7,1-gate**8)
    dash(451,271,451,550,gray)
    tag(450,169,'绝热硬筒　·　理想气体',mint,694,z=39)
    tag(452,651,'每个分子的空间选择翻倍',gold,697,z=37)
    if g.T<g.playing[2][0]:
        tag(608,407,'真空',ice,232,z=35)
    side('1 mol 理想气体',3,4)
    tag(1210,642,'ΔS ≈ 5.76 J/K',gold,576,cue(5),48)


def s19():
    dashed_box(124,190,690,486,gray,3)
    u=during(4,-3)
    for j,x in enumerate([312,632]):
        value=.54+(.35 if not j else -.35)*(1-u)
        box(x-108,272,216,300,navy,20)
        box(x-97,559-271*value,194,271*value,red if not j else blue,9,a=.8)
        tag(x,615,['原来较热','原来较冷'][j],ice,218,z=33)
    if 0<u<.99:flow(423,413,524,413,gold,1-u,6)
    tag(465,232,'内能变化示意　·　不与外界交换',ice,627,z=32)
    side('要数能量怎样分配',1,-2)


def s20():
    if g.T<g.playing[-2][0]:
        twin(True)
        for x,label in [(415,'平均 16 轮'),(1166,'平均约 2.58 × 10¹²⁰ 轮')]:
            box(x-301,601,602,61,navy,12)
            tag(x,633,label,mint,588,z=40)
        return
    tag(470,208,'下一集　·　自由能',mint,696,z=45)
    tag(473,358,'恒温下的气体',ice,698,z=56)
    tag(470,501,'最多能做多少功？',gold,700,z=54)
    ellipse(1132,403,202,146,blue,0,.21)
    ellipse(1132,403,202,146,blue,5)
    gas(1014,324,242,153,28,r=7)
    flow(1337,403,1433,403,gold,1,6)
    box(1436,336,73,134,sheen(1436,73),8)
    closing_note()


def poster():
    with layer(854,58,.92):
        binbox(68,251,4)
        tag(374,679,'每颗独立　·　左右等可能',mint,649,z=41)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
