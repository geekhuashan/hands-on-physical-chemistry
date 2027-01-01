"""Episode 084 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


BED84='17384d'
LIGHT84='aac5d8'
SKY84='529fac'
ROSE84='f08871'


def top84(s):
    tag(799,145,s,ice,1490,z=47)


def give84(x,y,s,q=ice,n=0,w=627,z=48):
    tag(x,y,s,q,w,cue(n,.44,.67),z)


def chairs84(x,y,r=153,count=3,labels=False):
    for j in range(count):
        a=x+(j-(count-1)/2)*r
        box(a-.448*r,y-.51*r,.896*r,.98*r,BED84,r*.103)
        line(a-.37*r,y+.39*r,a+.37*r,y+.39*r,LIGHT84,max(2,.027*r))
        if labels:tag(a,y+.73*r,'甲乙丙丁'[j],LIGHT84,r*.83,z=min(43,r*.34))


def token84(x,y,r,q=gold):
    dot(x,y,r,q)
    if r>18:
        dot(x-r*.22,y-r*.25,r*.45,ice,0,.18)
        dot(x-r*.29,y-r*.32,r*.177,ice,0,.51)


def cards84(x,y,row,r=153,labels=False,color=gold):
    chairs84(x,y,r,len(row),labels)
    for j,v in enumerate(row):
        a=x+(j-(len(row)-1)/2)*r
        for k in range(v):
            token84(a,y+r*(.167-.425*k),r*.189,color)


def two84(x,y,j,k,r=99,labels=False,wipe=0):
    chairs84(x,y,r,3,labels)
    for z,(i,q) in enumerate([(j,gold),(k,blue)]):
        a=x+(i-1)*r
        b=y+r*(.167-(.425 if j==k and z else 0))
        token84(a,b,r*.189,q)
        if z:dot(a,b,r*.189,gold,0,wipe)


def both84(end=False):
    top84('同一能级　·　三张卡各代表一个完整态　·　两个全同粒子' if end else '同样三张卡　·　两颗一样的棋子　·　每边先摆一种')
    for j in range(2):
        x=423+751*j
        q=gold if j==0 else mint
        tag(x,234,'允许同坐' if not j else '每格最多一颗',q,588,z=51)
        cards84(x,384,m.SIX[0 if not j else 3],159,True)
        give84(x,590,['共 6 种','共 3 种'][j],q,(4 if not j else 6) if end else 5+j,641,57)
        if not end:line(x-171,280,x+171,280,q,4,cue(3+j,.57,.61))
    if not end:give84(799,706,'多出的三种　长什么样？',ice,-1,1411,52)
    else:
        give84(360,703,'多出的三种',gold,-4,460,48)
        for j in range(3):
            with layer(opacity=cue(-3+j,.42,.66)):
                cards84(715+312*j,692,m.DIAG[j],83)


def s01():
    both84()


def s02():
    top84('允许同坐　·　不靠粒子编号区分照片')
    x,y,r=801,382,223
    chairs84(x,y,r,3,True)
    u=cue(2,1.53,.32)
    t=cue(-2,1.08,.39)
    a,b=x-r,y-r*.045
    for j in [-1,1]:
        tx=a+j*96*sin(pi*u)+(r*t if j==1 else 0)
        ty=b+j*.211*r*cos(pi*u)+(94*t-72*sin(pi*t))*(j==1)
        token84(tx,ty,41)
    if t==0:tag(x,677,'2　0　0',gold,588,z=65)
    if t>=1:tag(x,677,'1　1　0',gold,588,z=65)


def s03():
    top84('从带编号的灯到三个同能的状态')
    box(895,217,632,475,PAPER,19)
    for j,label in enumerate(('上册　§7.3','玻色与费米统计','451–455 页')):
        tag(1212,316+138*j,label,TEAL if j==1 else navy,589,z=55)
    if cue(2,.38,.49)<.8:
        for i in range(6):
            x=163+117*i
            dot(x,369,43,gold if i in (0,1,4) else LIGHT84)
            tag(x,479,str(i+1),ice,88,z=43)
        tag(463,615,'固定编号的六盏灯',mint,714,z=51)
        return
    cards84(463,364,(1,1,0),173,True)
    give84(468,610,'卡片可分　·　粒子全同',mint,3,787,48)


def s04():
    top84('对照　·　两颗可以分辨　·　允许同坐')
    u=cue(-1,2.25,.58)
    k=int(2.99*u)
    two84(797,373,0,k,205,True)
    give84(433,676,'金色固定在甲',gold,-2,629,51)
    give84(1158,676,'蓝色可选甲、乙、丙',blue,-1,711,47)


def grid84(shrink):
    top84('擦掉颜色　·　同色框配一对　·　金框不动' if shrink else '可辨的两颗　·　行看金色　·　列看蓝色')
    t=cue(2,1.03,.38) if shrink else 0
    for j in range(3):
        tag(369+289*j,234,'蓝在'+'甲乙丙'[j],blue,267,1-t,40)
        tag(152,343+147*j,'金在'+'甲乙丙'[j],gold,196,1-t,40)
        for k in range(3):
            a,b=369+289*k,338+147*j
            u=cue(3,.49+.26*(j+k),.55) if shrink and j>k else 0
            x=a
            y=b
            with layer(opacity=(1 if shrink else .16+.84*cue(1,.65+.47*j+.16*k,.33))):
                if u<.999:
                    with layer(opacity=1-u):two84(x,y,j,k,80,wipe=t)
                if shrink and j!=k:
                    q=[mint,GRAPE,blue][j+k-1]
                    box(a-127,b-55,254,108,q,13,4,cue(1,.71,.15)*(1-u))
                if j==k and shrink:box(a-127,b-55,254,108,gold,13,4)
    if shrink:
        give84(1300,301,'分开 6 → 3',mint,3,459,50)
        give84(1300,447,'同坐 3 → 3',gold,5,459,50)
        give84(1300,610,'3 ＋ 3 ＝ 6',ice,-2,479,53)
        give84(526,739,'同坐那三张　交换前后都一样',ice,-1,995,40)
    else:
        give84(1301,367,'3 行 × 3 列',ice,-3,468,50)
        give84(1301,540,'9 张',mint,-2,470,65)
        box(228,261,862,150,blue,9,4,cue(3,.43,.64)*(1-cue(4,.34,.31)))
        box(235,268,266,437,gold,9,4,cue(4,.45,.61)*(1-cue(5,.39,.41)))


def s05():
    grid84(False)


def s06():
    top84('分开坐　·　同样占着甲和乙　·　擦掉颜色')
    u=cue(-2,.8,0)
    for j in range(2):
        x=799+(j-.5)*756
        two84(x,365,j,1-j,170,True,u)
        tag(x,583,['金甲　蓝乙','蓝甲　金乙'][j],ice,627,1-u,47)
        tag(x,583,'1　1　0',mint,603,u,49)
    tag(799,402,'＝',mint,153,cue(-1,.48,0),59)
    tag(799,701,'只留一张　·　两颗分开坐',ice,1176,cue(-1,.5,0),51)


def s07():
    grid84(True)


def album84(exclude=False):
    top84('费米子　·　每个完整态至多一颗' if exclude else '两个玻色子　·　同能三态　·　可重复占据')
    for j in range(2):
        x=420+747*j
        q=mint if j else gold
        tag(x,232,'分开坐' if j else '同坐一态',q,607,z=46)
        for k in range(3):
            row=m.SIX[j*3+k]
            y=328+k*137
            cards84(x-122,y,row,114)
            tag(x+179,y,' '.join(map(str,row)),q,272,z=48)
            if exclude and not j:
                t=cue(5,.38+.31*k,.37)
                line(x-312,y-52,x+268,y+45,ROSE84,8,t)
                line(x-312,y+46,x+268,y-52,ROSE84,8,t)
            else:
                a=cue(3 if exclude else -3+j,.55+.32*k,.27)
                box(x-306,y-61,370,121,q,11,3,a)
    give84(797,729,'只有分开坐的 3 种' if exclude else '各 3 种　·　合起来 6 种',ice,-1,1270,51)


def s08():
    album84()


def bar84(x,y,h=90):
    box(x-9,y-.5*h,18,h,mint,7)


def word84(x,y,row,r=106):
    for j,b in enumerate(row):
        a=x+(j-1.5)*r
        if b:token84(a,y,.283*r)
        else:bar84(a,y,.83*r)


def s09():
    top84('隔板数比状态数少一个　·　每一段数点')
    cards84(799,311,(1,0,1),156,True)
    with layer(opacity=cue(3,.48,.61)):
        word84(799,550,(1,0,0,1),112)
    for k,name in enumerate('甲乙丙'):
        x=798+(k-1)*170
        give84(x,676,name,mint,4+k,163,50)
        line(x-45,616,x+45,616,mint,4,cue(4+k,.46,.6))
    give84(1247,560,'乙　0 颗',ice,-1,373,50)


def s10():
    top84('两点两板　·　六种次序　·　等于六个微态')
    for j,bs in enumerate(m.BARS):
        x=419+753*(j//3)
        y=286+141*(j%3)
        word84(x-123,y,bs,92)
        tag(x+191,y,' '.join(map(str,m.SIX[j])),ice,261,z=49)
        box(x-305,y-49,366,98,gold,12,4,cue(3,.56+.27*j,.61))
        if j in [0,2,4]:
            box(x+154,y-34,71,73,mint,12,3,cue(-2,.45,.64))
    give84(795,710,'4 × 3 ÷ 2 ＝ 6',mint,-4,1288,56)


def s11():
    top84('让一块隔板越过两颗点　·　总数守恒')
    t=cue(-2,1.68,.49)
    x=511
    bar84(x-225,339,137)
    bar84(x-75+300*t,339-103*sin(pi*t),137)
    for j in range(2):token84(x+75+j*150-150*t,339,45)
    cards84(1164,339,(0,0,2) if t<1/3 else (0,1,1) if t<2/3 else (0,2,0),158,True)
    give84(824,650,'0　0　2' if t<1/3 else '0　1　1' if t<2/3 else '0　2　0',gold,0,926,64)


def s12():
    album84(True)

def s13():
    top84('两个全同费米子　·　从三态中选两个')
    for j in range(3):
        x=310+490*j
        row=tuple(int(k!=j) for k in range(3))
        cards84(x,369,row,134,True)
        a=cue(j+4,.43,.61)
        box(x+(j-1)*134-63,295,126,142,mint,15,5,a)
        tag(x,571,'空 '+'甲乙丙'[j],mint,399,a,50)
    give84(800,702,'选空位　＝　选哪两个被占据',ice,-1,1260,48)


def s14():
    top84('电子是费米子　·　还要看自旋')
    for j,q in enumerate([mint,gold]):
        x=798+(j-.5)*457
        y=381
        box(x-168,y-124,336,248,BED84,20)
        line(x-122,y+87,x+122,y+87,q,5)
        sign=1-2*j
        if cue(4+j,.33,.61)>.34:arr(x,y+sign*57,x,y-sign*69,q,8)
        give84(x,562,['自旋向上','自旋向下'][j],q,4+j,375,47)
    with layer(opacity=cue(-1,.47,.6)):
        line(432,242,1165,242,ice,5)
        line(432,242,432,259,ice,5)
        line(1165,242,1165,259,ice,5)
    tag(178,380,'同一',ice,215,z=45)
    tag(178,455,'空间轨道',ice,294,z=44)
    give84(805,690,'两个自旋轨道　·　各占一个',mint,-1,1465,51)


def s15():
    top84('再添一态　·　换成四个同能态　·　两颗')
    for j in range(4):
        x=293+341*j
        cards84(x,301,tuple(2*(j==i) for i in range(4)),74)
    tag(798,385,'允许同坐时　·　这四种都能出现',gold,1305,z=42)
    line(187,427,1414,427,GLASS,3)
    for j,(s,n,q) in enumerate(zip(['可辨','玻色','费米'],m.counts(4,2),(ice,gold,mint))):
        x=341+452*j
        tag(x,488,s,q,402,z=47)
        give84(x,590,f'{n} 种',q,[3,5,7][j],429,62)
    give84(789,703,'玻色比费米多 4 种',gold,-1,1365,52)


def s16():
    pick=cue(3,.8);e=cue(5,.8);t=cue(6,.8)
    n=int(g.T*1.6)
    for k in range(5):
        y=620-98*k
        for j in range(7):
            x=150+j*92
            box(x-36,y-38,72,70,BED84,8)
            line(x-28,y+34,x+28,y+34,LIGHT84,3)
            p=(.93,.74,.42,.18,.06)[k]
            s=(sin(12.9898*(j+7*k+1)+78.233*n)*43758.5453)%1
            if s<p:token84(x,y,22,gold)
    if pick>.02:
        x=150+92*3;y=620-98*2
        dot(x,y,54,mint,5,pick)
        tag(1060,250,'盯住这一格',mint,420,pick,48)
    tag(450,160,'热平衡，粒子一直在换座',ice,760,cue(2),44)
    tag(1240,350,'平均坐着几颗？',gold,620,cue(4),60)
    dash(110,620-98*2.35,800,620-98*2.35,HOT,4,e)
    tag(1240,476,'这一格的能量',ice,620,e,46)
    tag(1240,546,'离化学势有多远',HOT,620,e,46)
    tag(1240,650,'再看温度有多高',gold,620,t,50)
    tag(450,706,'红虚线是化学势，画面只作示意',gray,760,z=36)


def s17():
    a=cue(4);b=cue(6,.8);c=cue(7);d=cue(9,.8);h=cue(10)
    tag(800,160,'能量差 ÷ 热能，再取指数，假定得 2',ice,1400,cue(3),46)
    for y,q,lab,u in ((330,gold,'玻色',b),(560,mint,'费米',d)):
        bose=y<400
        tag(150,y,lab,q,220,cue(5) if bose else cue(8),54)
        for j in range(3):
            x=300+j*120
            if j<2:
                k=1-u if bose and j==1 else 1
                if a*k>.01:box(x,y-46,104,92,q,6,a=.9*a*k)
                if bose and j==1 and u>.02:box(x,y-46,104,92,q,6,l=3,a=.6*u)
            elif not bose and u>.01:box(x,y-46,104,92,q,6,a=.9*u)
        tag(772,y,'2 − 1' if bose else '2 ＋ 1',q,220,u,54)
        if u>.3:arr(866,y,928,y,ice,7)
    for j in range(1):chairs84(1060,330,150,1)
    token84(1060,336,46,gold) if c>.3 else None
    for j in range(3):chairs84(1000+j*130,560,124,1)
    if h>.3:token84(1000+130*(int(g.T*1.2)%3),566,38,mint)
    tag(1400,330,'平均 1 颗',gold,320,c,54)
    tag(1460,560,'1/3 颗',mint,220,h,54)
    tag(1130,672,'看三次，平均坐着一次',mint,700,h,42)
    tag(400,690,'方块数就是分母',ice,600,b,42)


def s18():
    top84('单态平均占据数　·　z ＝ 2')
    for j,q in enumerate([gold,ice,mint]):
        x=359+439*j
        tag(x,242,['玻色','经典','费米'][j],q,417,z=51)
        give84(x,349,['1','1 / 2','1 / 3'][j],q,2 if j==1 else 0,428,62)
    tag(797,462,'费米　·　三次观察示例',mint,1279,z=45)
    for j in range(3):
        x=798+144*(j-1)
        box(x-59,517,118,106,BED84,15)
        dot(x,570,43,mint,4 if j else 0)
        box(x-61,513,122,115,ice,10,4,cue(4,.39+.26*j,.43))
        tag(x,570,str(int(j==0)),ice if j else navy,78,z=48)
    give84(802,713,'(1 ＋ 0 ＋ 0) ÷ 3 ＝ 1/3',mint,4,1343,53)


def s19():
    from math import log
    top84('单态平均占据数　·　z 从 2 增大到 100')
    tag(449,241,'横轴 z 取对数刻度',ice,683,z=42)
    X=lambda z:181+602*log(z/2)/log(50)
    Y=lambda v:627-v*328
    for v in (0,.5,1):
        line(164,Y(v),793,Y(v),gray,3)
        tag(105,Y(v),str(v),ice,104,z=39)
    line(167,636,167,279,ice,4)
    for z in [2,5,10,20,50,100]:
        line(X(z),628,X(z),642,ice,3)
        tag(X(z),674,str(z),ice,111,z=39)
    for j,q in enumerate([gold,ice,mint]):
        f=lambda z:m.occupancy(z)[j]
        for h in range(127):
            a,b=2*50**(h/127),2*50**((h+1)/127)
            line(X(a),Y(f(a)),X(b),Y(f(b)),q,5)
        for z in [2,100]:dot(X(z),Y(f(z)),12,q)
        z=2*50**cue(1,2.55,-.04)
        dot(X(z),Y(f(z)),16,q,4)
    dot(X(100),623,29,ice,4,cue(2,.39,.34))
    tag(1198,244,'z ＝ 100　·　局部放大',ice,704,cue(2,.47,.52),45)
    for j,q in enumerate([gold,ice,mint]):
        f=m.occupancy(100)[j]
        y=473-(f-.01)*1240000
        a=cue(2,.71+.94*j,.39)
        line(868,y,1493,y,q,3,a*.67)
        tag(929,y-37,['玻色','经典','费米'][j],q,164,a,43)
        tag(1159,y-37,f'1 / {99+j}',q,207,a,45)
        tag(1393,y-37,f'{f:.5f}',q,210,a,44)
        dot(1037,y,8,q,0,a)
    give84(1191,673,'两侧各差约 0.0001',ice,3,694,44)
    give84(794,742,'相对经典值　·　上下各差约 1%',gold,-1,1401,43)


def s20():
    both84(True)


def s21():
    top84('下一集　·　同样的能隙　·　改变温度')
    for j in range(2):
        x=424+748*j
        for i in range(2):
            y=498-175*i
            line(x-206,y,x+117,y,mint if i==0 else gold,6)
            if i:tag(x-36,y-64,'？',gold,285,z=65)
            else:token84(x-36,y-50,35,mint)
        therm(x+205,497,239,31+54*j*cue(4,1.28,.26),ticks=4,labels=False)
        tag(x,597,'较低温度' if not j else ('较高温度' if cue(4,1.28,.26)>=1 else '准备升温' if not cue(4,1.28,.26) else '升温中'),ice,485,z=45)
    closing_note()


def poster():
    for j,row in enumerate(((2,0,0),(0,1,1),(1,0,1))):
        cards84(1194,244+183*j,row,159)
    tag(1194,749,'同坐算几种？',mint,681,z=45)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
