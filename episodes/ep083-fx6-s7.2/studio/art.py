"""Episode 083 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


from itertools import combinations,product

BG83='183a4c'
SIL83='a8c5d4'
DARK83='112a3b'
GLOW83='ffba53'
FIRST83=(2,2,2,0,0,0)
ALL83=(1,)*6
MIX83=(2,2,1,1,0,0)


def header83(label):
    tag(790,148,label,ice,1471,z=47)


def bulb83(x,y,v,r,pattern=None,bright=1):
    q=(SIL83,mint,gold)[v]
    for j in range(3):
        if v:dot(x,y,r*(1.02+.07*j),q,0,.037*v*bright)
    box(x-.44*r,y+.99*r,.88*r,.46*r,SIL83,.1*r)
    if r>22:
        line(x-.34*r,y+1.18*r,x+.34*r,y+1.18*r,navy,2.8)
        line(x-.21*r,y+1.47*r,x+.21*r,y+1.47*r,gray,4)
    dot(x,y,r,'193344')
    if v:dot(x,y,r*.91,q,0,(.28 if v==1 else .98)*bright)
    dot(x,y,r,q,max(2,r*.076))
    if v==1 and pattern!=None:
        if pattern==0:dot(x,y,.36*r,ice)
        else:line(x-r*.51,y,x+r*.51,y,ice,max(3,r*.21))
    elif r>24:
        tag(x,y,str(v),navy if v==2 else ice,1.46*r,z=min(68,1.18*r))
    elif not v:line(x-r*.34,y,x+r*.34,y,ice,2.5)


def board83(x,y,values,step=106,index=False,pattern=None,fx=1):
    w=6*step+.24*step
    r=step*.392
    box(x-w/2,y-r*1.43,w,r*(4.25 if index else 3.23),BG83,.19*step)
    for j,v in enumerate(values):
        a=x+(j-2.5)*step
        bulb83(a,y,v,r,None if pattern is None else pattern[j],fx)
        if index:tag(a,y+2.13*r,str(j+1),SIL83,.81*step,z=min(38,r*.83))


def label83(x,y,s,q=ice,n=0,w=656,z=47):
    tag(x,y,s,q,w,cue(n,.4,.64),z)


def pair83(final=False):
    header83('每档一种　·　六份能量　·　可及照片等可能' if final else '0、1、2 份　·　每档一种　·　可及照片等可能')
    for j,row in enumerate([FIRST83,ALL83]):
        x=427+j*748
        q=gold if j==0 else mint
        tag(x,246,['很亮 3 盏　灭 3 盏','微亮 6 盏'][j],q,651,z=51)
        board83(x,370,row,106,True,fx=.8+.2*cue(1,.85+.31*j,.26))
        tag(x,582,'合计　6 份',ice,556,z=54)
        if final:label83(x,665,['20 张','1 张'][j],q,3,555,57)
        else:line(x-189,281,x+189,281,q,4,cue(4 if not j else 7,.53,.38))
    if final:label83(794,742,'左是右的 20 倍　·　各 2 盏最多　90 张',ice,-1,1482,43)
    else:label83(798,702,'只押各档盏数　·　位置不限　·　选哪边？',ice,-3,1416,51)


def s01():
    pair83()


def s02():
    header83('同样的动作　·　位置固定　·　交换第 1 和第 6 盏的能量')
    for j,r in enumerate([FIRST83,ALL83]):
        x=427+j*748
        board83(x,275,r,95,True)
        aft=(r[-1],)+r[1:5]+(r[0],)
        v=cue(1 if j==0 else -2,2.16,-.36)
        board83(x,526,aft if v>=.98 else r,95,True)
        for k in (-1,1):
            u=x+k*237.5
            box(u-45,225,90,115,ice,12,4)
            box(u-45,476,90,115,ice,12,4)
            line(u,379,u-k*475,458,SIL83,3,.64)
            if 0<v<1:dot(u-k*475*v,379+79*v,12,gold if not j else mint)
        label83(x,701,['换了一张　·　仍有 3 盏很亮','还是原来一张　·　全都微亮'][j],[gold,mint][j],2 if j==0 else -1,663,43)


def s03():
    header83('把一张照片写成一行数字')
    box(933,224,576,469,PAPER,21)
    for i,s in enumerate(('上册　§7.2','玻尔兹曼统计','437–451 页')):
        tag(1222,314+143*i,s,TEAL if i==1 else navy,531,z=54)
    if cue(3,.27,.45)<.5:
        for j in (0,1):
            for i in range(4):
                h=(i in [(0,1),(1,2)][j])
                dot(230+150*i,298+156*j,54,gold if h else SIL83)
                tag(230+150*i,298+156*j,'正' if h else '反',navy,98,z=48)
        tag(464,647,'两种图样　·　都 2 正',ice,798,z=48)
        return
    board83(467,320,FIRST83,111,True)
    for k,v in enumerate((3,0,3)):
        x=242+226*k
        q=[SIL83,mint,gold][k]
        label83(x,544,['灭','微亮','很亮'][k],q,4,196,48)
        label83(x,665,str(v),q,-2,202,60)


def s04():
    header83('定位模型　·　能量分档　·　固定总量')
    for j,v in enumerate((0,1,2)):
        x=414+390*j
        q=[SIL83,mint,gold][j]
        bulb83(x,334,v,75,bright=.56+.44*cue(2,.47+.54*j,.29))
        label83(x,526,['灭　0 份','微亮　1 份','很亮　2 份'][j],q,0,385,48)
    label83(795,642,'每档各一种样子　·　位置可辨',ice,3,1407,46)
    line(250,579,1352,579,SIL83,3,cue(4,.78,.52))
    label83(795,720,'只数合计 6 份的照片　·　每张等可能',ice,-2,1443,48)


def s05():
    header83('每盏先拿一份　·　再从第一盏挪给第六盏')
    t=cue(3,1.84,.31)
    row=(1 if t<=0 else 0,1,1,1,1,2 if t>=1 else 1)
    if 0<t<1:tag(798,651,'灯里 5 份　·　途中 1 份',gold,1007,z=43)
    board83(799,474,row,137,True)
    for i in range(1,6):dot(799+137*(i-2.5),342,24,mint)
    dot(799+685*(t-.5),342-102*sin(pi*t)-55*t,24,gold)
    label83(798,719,'一盏灭　·　一盏很亮　·　总量不变',mint,-2,1437,51)


def s06():
    header83('六盏灯　·　六份能量　·　位置暂时不计')
    for j,name in enumerate(['灭','微亮','很亮','合计能量']):
        tag(902+164*j+(49 if j==3 else 0),238,name,[SIL83,mint,gold,ice][j],147 if j<3 else 253,z=44)
    for i in range(4):
        y=321+i*116
        a=cue(2+i,.46,.61)
        with layer(opacity=.11+.89*a):
            board83(432,y,(2,)*i+(1,)*(6-2*i)+(0,)*i,90)
            for k,v in enumerate((i,6-2*i,i,6)):
                tag(902+164*k+(49 if k==3 else 0),y,str(v),[SIL83,mint,gold,ice][k],154,z=52)
    line(1314,215,1314,728,gray,3)
    box(840,201,453,532,ice,14,4,cue(-2,.46,.65))


def s07():
    header83('每档一种　·　三盏很亮的位置可以改变')
    label83(381,250,'全微亮',mint)
    board83(381,342,ALL83,86)
    label83(380,480,'只有 1 张',mint,2,533,51)
    label83(379,599,'六选三　不看先后',ice,-4,609,45)
    label83(380,702,'6 × 5 × 4 ÷ 3! ＝ 20',gold,-1,644,50)
    for j,ss in enumerate(combinations(range(6),3)):
        x=833+211*(j%4)
        y=258+101*(j//4)
        with layer(opacity=.16+.84*cue(3,.59+.11*j,.44)):
            board83(x,y,tuple(2 if k in ss else 0 for k in range(6)),29)
    label83(1148,741,'三盏很亮　20 组位置',gold,-1,797,46)


def s08():
    header83('另看　·　1 盏很亮　·　4 盏微亮　·　1 盏灭')
    t=cue(3,2.4,.29)
    i=min(5,1+int(5*t))
    board83(799,307,[2]+[0 if j==i else 1 for j in range(1,6)],139,True)
    box(799-2.5*139-63,241,126,149,gold,15,4,cue(2,.47,.62))
    box(799+(i-2.5)*139-63,241,126,149,ice,15,4,cue(3,.47,.62))
    label83(512,535,'选很亮的　6 种',gold,2,589,51)
    label83(1104,535,'再选灭的　5 种',ice,3,590,51)
    label83(798,674,'6 × 5 ＝ 30 张',mint,-1,953,65)


def s09():
    header83('另看　·　2 盏很亮　·　2 盏微亮　·　2 盏灭')
    label83(411,257,'先固定两盏很亮的灯',gold)
    board83(410,370,MIX83,101,True)
    label83(412,552,'6 × 5 ÷ 2 ＝ 15',gold,2,660,51)
    label83(1154,242,'从余下四盏中选两盏灭',ice,3,785,45)
    for j,ss in enumerate(combinations(range(2,6),2)):
        with layer(opacity=.12+.88*cue(3,.65+.21*j,.53)):
            board83(993+330*(j%2),333+112*(j//2),(2,2)+tuple(0 if k in ss else 1 for k in range(2,6)),46)
    label83(803,703,'15 × 6 ＝ 90 张',mint,-3,1220,62)


def bars83(g=1):
    wt=m.weights(6,g)
    factor=347/max(wt)
    for j in range(4):
        y=635-j*factor*(30 if g==1 else 160)
        line(209,y,1013,y,GLASS,2,.42)
        tag(141,y,str(j*(30 if g==1 else 160)),ice,107,z=37)
    tag(275,218,'微态数 / 张',ice,400,z=42)
    for j,w in enumerate(wt):
        x=311+191*j
        q=mint if w==max(wt) else gold
        a=cue(j+2,.4,.57) if g==1 else 1
        h=w*factor
        box(x-54,635-h,108,h,q,1,0,.22+.78*a)
        tag(x,635-h-34,str(w),q,164,z=44)
        tag(x,680,str(j),ice,135,z=40)
    line(209,635,209,263,ice,3)
    line(209,635,1018,635,ice,3)
    tag(608,737,'很亮的灯数 / 盏',ice,713,z=40)


def s10():
    header83('六盏分六份　·　每档各一种　·　所有微态等权')
    bars83()
    label83(1292,317,'合计 141 张',ice,-3,490,52)
    label83(1292,465,'最多　90 张',mint,-2,480,52)
    label83(1292,606,'每档 2 盏',mint,-1,456,53)


def s11():
    header83('141 张照片　·　每张机会相同')
    w=1269
    box(165,343,w,121,GLASS,10)
    x=165
    for j,h in enumerate(m.weights()):
        box(x,343,9*h,121,[blue,SIL83,mint,gold][j],0)
        if j:tag(x+4.5*h,404,f'{h} 张',navy,8*h,z=48)
        x+=h*9
    tag(800,254,'三档各两盏　·　90 张',mint,966,z=49)
    tag(1360,547,'其余三栏',ice,314,cue(-1,.49,.61),41)
    line(169,467,169,526,blue,4)
    tag(169,567,'1 张',ice,176,z=44)
    box(436,329,827,148,mint,10,5,cue(3,.47,.56))
    label83(840,558,'90 / 141 ≈ 63.83 %',mint,2,936,57)
    label83(800,703,'最概然分布　·　其他三栏仍有 51 张',ice,-2,1485,47)

def s12():
    header83('改规则　·　微亮这一档多一种花样')
    for j in range(2):
        x=466+662*j
        t=cue(4,.46,.55) if j else 1.
        with layer(opacity=.12+.88*t):
            bulb83(x,361,1,104,j)
            tag(x,594,['圆点　1 份','短横　1 份'][j],mint,525,z=53)
    label83(799,392,'同能',ice,5,311,52)
    v=cue(7,.88,.28)
    if v>.02:
        bulb83(799,570,1,62,int(v>.56))
    label83(803,708,'位置不动　·　同一盏灯　·　两个状态',ice,-1,1422,48)


def s13():
    header83('微亮的简并度　g ＝ 2　·　其余各 1')
    label83(428,252,'先固定各档的位置',ice)
    f=int(15*during(2,-1))
    board83(427,380,[2,1,1,1,1,0],107,True,[0]+[(f>>(3-j))&1 for j in range(4)]+[0])
    label83(436,553,'四盏各有两种选择',mint,-2)
    label83(432,681,'2⁴ ＝ 16',gold,-1,528,63)
    for j,bits in enumerate(product([0,1],repeat=4)):
        x=912+191*(j%4)
        y=289+108*(j//4)
        box(x-86,y-36,172,75,mint if f==j else BG83,10,4 if f==j else 0)
        for i,v in enumerate(bits):
            a=x+(i-1.5)*39
            if v:line(a-12,y,a+12,y,ice,6)
            else:dot(a,y,8,ice)
    tag(1185,703,'只画四盏微亮的图案',ice,726,z=43)


def s14():
    header83('六盏六份　·　微亮两种　·　纵轴换成 0 到 480 张')
    bars83(2)
    label83(1295,235,'微亮 4 盏',mint)
    label83(1295,324,'30 × 16 ＝ 480',mint,2,516,49)
    label83(1295,446,'微亮 2 盏',gold,3)
    label83(1295,534,'90 × 4 ＝ 360',gold,5,502,49)
    label83(1295,681,'合计 924 张',ice,-1,499,51)


def s15():
    header83('定位　·　近独立粒子　·　总数和总能量固定')
    board83(411,307,MIX83,101,True)
    label83(411,504,'六个位置　·　各档两个' if cue(-2,.45,.57)<.65 else '只给两盏微亮灯加花样',ice,2,710,43)
    label83(412,610,'6! ÷ (2! 2! 2!) ＝ 90',gold,2,736,47)
    label83(415,707,'90 × 2² ＝ 360',mint,-1,712,50)
    line(803,227,803,739,gray,3)
    tag(1186,253,'先分位置',gold,614,z=49)
    tag(1186,343,'N! / (N₀! N₁! N₂! …)',gold,685,z=51)
    label83(1186,464,'再选同能状态',mint,-2,668,49)
    label83(1186,579,'第 i 级每个位置有 gᵢ 种',mint,-2,718,44)
    label83(1186,695,'微态数 W ＝ 两项相乘',ice,-2,712,47)


def s16():
    header83('大量近独立定位粒子　·　正温度下的平衡分布')
    tag(417,262,'固定 N 和 U',ice,681,z=51)
    tag(417,401,'Σ Nᵢ ＝ N',gold,670,z=56)
    tag(417,530,'Σ Nᵢ εᵢ ＝ U',mint,676,z=55)
    label83(417,677,'让 ln W 取最大值',ice,3,697,48)
    line(798,217,798,743,gray,3)
    label83(1188,264,'第 i 级的权重',ice,3,671,48)
    label83(1188,391,'wᵢ ＝ gᵢ exp(−εᵢ / kT)',gold,4,682,53)
    label83(1188,541,'Nᵢ / N ≈ wᵢ / Σ wⱼ',mint,4,678,54)
    label83(1188,685,'k 为玻尔兹曼常数',ice,4,696,43)


def states83(top=3):
    x=423
    for i in [0,1]:
        y=574-259*i
        q=[mint,gold][i]
        line(211,y,747,y,q,5)
        tag(137,y,'低' if not i else '高',q,128,z=48)
        tag(477,y+56,f'{top if i else 1} 个状态',q,557,z=39)
        for j in range(top if i else 1):
            a=482+154*(j-(top-1)*.5) if i else 482
            box(a-61,y-88,122,78,q,11,4)
            if i:box(a-55,y-45,110,30,q,5)
            else:box(a-55,y-82,110,67,q,6)
    tag(x,727,'框内填色表示相对权重',ice,742,z=42)


def s17():
    header83('两能级　·　同温　·　能隙 Δε ＞ 0　·　下级只有一态')
    v=cue(-3,1.45,.45)
    states83(1+int(2.01*v))
    tag(1161,256,'单态的权重比　上 / 下',gold,701,z=46)
    label83(1164,361,'exp(−Δε / kT) ＜ 1',gold,2,732,54)
    label83(1161,505,'整级的占据数比　上 / 下',mint,-2,736,45)
    label83(1164,627,'上级简并度 × 单态比',mint,-2,707,48)


def s18():
    header83('两能级　·　取 Δε / kT ＝ ln 2　·　下级只有一态')
    t=cue(-2,.38,.62)
    g=3 if t>.5 else 1
    states83(g)
    label83(1157,245,'单态权重比　上 / 下',ice)
    label83(1157,354,'1 / 2',gold,2,716,67)
    label83(1157,490,'整级占据数比　上 / 下',ice,3,747,46)
    label83(1157,606,f'{g} × 0.5 ＝ {g*.5:.1f}',mint,2,729,62)
    label83(1157,708,'上级合计更多',mint,-1,684,46)


def s19():
    header83('换成两盒　·　每颗粒子独立等概率进左盒或右盒')
    for i,n in enumerate([100,400]):
        x=396+i*784
        tag(x,246,f'{n} 颗',ice,642,z=49)
        a,b=m.half(n)
        u=cue(-3,.61,.77)
        for j,p in enumerate([a,b]):
            y=397+191*j
            q=[gold,mint][j]
            s='恰好一半' if not j else '四成至六成'
            t=u if not j else cue(-2,.49,.67)
            box(x-300,y+41,600,30,BG83,5)
            box(x-300,y+41,600*p,30,q,4,0,t)
            tag(x-156,y-25,s,q,352,z=46)
            tag(x+148,y-25,f'{p:.3%}',q,321,t,47)
    tag(799,738,'每条满刻度都代表 100%　·　区间含两端',ice,1438,z=42)


def s20():
    pair83(True)


def s21():
    header83('下一集　·　两个全同粒子　·　三个量子态')
    for i in range(2):
        x=419+i*742
        for j in range(3):
            u=x+(j-1)*176
            box(u-82,288,164,190,BG83,15)
            line(u-75,451,u+75,451,GLASS,6)
            if j==0 or (j==1 and i==0):dot(u,411,36,gold)
            if j==0 and i==1:
                t=cue(-2,1.44,.33)
                dot(u+176*(1-t),411-79*t-38*sin(pi*t),36,gold)
        tag(x,570,['分开坐','可以同坐吗？'][i],mint if i else ice,667,z=52)
    closing_note()


def poster():
    for i,vals in enumerate((FIRST83,ALL83,MIX83)):
        board83(1197,239+187*i,vals,101)
    tag(1197,759,'三档　·　共六份',mint,651,z=47)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
