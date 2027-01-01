"""Episode 082 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


from itertools import permutations

H82=(1,1,1,1)
P82=(1,1,0,0)
COLS82=(gold,mint,GRAPE,'ec986a')
BOARD82='21435a'
TAIL82='8db8df'


def face82(x,y,r,v,flip=0,opacity=1,word=True):
    q=gold if v else TAIL82
    ry=max(.08,abs(cos(pi*flip)))*r
    if r>25:
        ellipse(x,y+7,r,ry,'9e6328' if v else '4a7693',a=opacity)
    ellipse(x,y,r,ry,q,a=opacity)
    if r>25:
        ellipse(x,y,r*.84,ry*.84,navy,2.3,opacity*.61)
    if r>28 and word and ry>.64*r:tag(x,y,'正' if v else '反',navy,1.32*r,opacity,min(61,r*.93))
    elif r<29 and not v:line(x-r*.42,y,x+r*.42,y,navy,max(2,r*.24),opacity)


def strip82(x,y,vals,l=50,r=18,a=1,framecolor=BOARD82):
    w=len(vals)*l+14
    box(x-w/2,y-r-10,w,2*r+20,framecolor,11,0,a)
    for j,v in enumerate(vals):face82(x+l*(j-(len(vals)-1)*.5),y,r,v,0,a)


def common82(s):
    tag(801,146,s,ice,1498,z=46)


def answer82(y,s,q=ice,k=0,z=47):
    tag(1289,y,s,q,483,cue(k,.44,.62),z)


def trays82(n):
    common82('公平硬币　·　各自独立　·　金色为正　蓝色为反' if n!=21 else '换成完全同步　·　第一枚公平　·　其余照着摆')
    for j,vals in enumerate((H82,P82)):
        x=428+j*746
        q=gold if j==0 else mint
        tag(x,263,'全是正面' if j==0 else '恰好两正　顺序不限',q,655,z=49)
        if n==1:line(x-228,304,x+228,304,q,4,cue(3+j,.8,.43))
        box(x-314,339,628,203,'214459',26)
        box(x-305,348,610,185,'183545',20)
        if n==20 and j:
            vals=m.COLUMNS[2][int(min(5,6*during(2,4)))]
        for k,v in enumerate(vals):
            u=x+(k-1.5)*146
            a=.65+.35*cue(1,1.11+.22*k,.27) if n==1 else 1
            face82(u,421,60,v,0,a)
            tag(u,512,str(k+1),ice,83,z=35)
        if n==1:tag(x,636,'正面数　4' if not j else '正面数　2',ice,565,z=57)
        if n==20:tag(x,617,'1 / 16' if j==0 else '6 / 16',q,645,z=67)
        if n==21:
            if j:
                t=1
                line(x-279,353,x+279,531,'f27760',12,t)
                line(x-279,531,x+279,353,'f27760',12,t)
            tag(x,614,'1 / 2' if j==0 else '0',q,622,cue(2,.45,.66),66)
    if n==1:tag(797,730,'哪边赢的机会大？',ice,1235,cue(-2,.5,.64),52)
    if n==20:tag(799,729,'两正两反是全正的 6 倍' if cue(-1,.22,.31)<.5 else '如果都跟着第一枚翻呢？',ice,1377,cue(4,.57,.68),48)
    if n==21:
        tag(442,724,'能出现的仅有',ice,486,z=44)
        strip82(846,716,H82,69,28)
        strip82(1211,716,(0,0,0,0),69,28)


def s01():
    trays82(1)


def s02():
    common82('右盘　·　翻转第 1 枚和第 4 枚')
    x=492
    box(x-372,282,744,242,BOARD82,26)
    t=cue(2,1.89,.18)
    for i,v in enumerate(P82):
        u=x+(i-1.5)*179
        h=t if i in (0,3) else 0
        face82(u,392-72*sin(pi*h),72,1-v if h>.5 else v,h)
        tag(u,488,str(i+1),ice,123,z=42)
    tag(x,664,'翻转前　正面数 2' if t<.12 else '翻转后　正面数 2' if t>=.98 else '翻转中',mint,680,z=53)
    answer82(259,'先看顺序')
    strip82(1220,363,P82,72,29)
    strip82(1220,511,(0,1,0,1),72,29,cue(3,.47,.64))
    answer82(672,'换图样　数目没变',mint,-2,45)


def s03():
    common82('从格子里的粒子到盘里的硬币')
    box(904,215,614,468,PAPER,18)
    for j,s in enumerate(['上册　§7.1','概论','434–437 页']):tag(1211,311+136*j,s,TEAL if j==1 else navy,588,z=54)
    for i in range(4):
        u=238+151*i
        box(u-71,327,142,152,GLASS,9,4)
    t=cue(2,1.12,.18)
    a=cue(3,.67,.28)
    for j in range(2):
        dot(238+151*(2*j+1-t),403-42*sin(pi*t),37,[gold,mint][j],0,1-a)
    for i in range(4):
        face82(238+151*i,403,59,P82[i],0,a)
    tag(463,259,'统计热力学基础',mint,679,z=51)
    tag(461,593,'一个总数　几种图样？',ice,772,z=48)


def s04():
    common82('公平独立　·　从第一个位置开始')
    for k in range(2):
        a=cue(2,.51,.47)
        y=325+227*k
        face82(380,y,65,1-k)
        line(168,442,300,y,GLASS,5,a)
        for j in range(2):
            v=cue(-2,.52,.56)
            line(461,y,798,y+(j-.5)*108,GLASS,5,v)
            if v>.96:dot(680,y+(j-.5)*70.2,6,mint,0,cue(-1,.48,.47))
            strip82(924,y+(j-.5)*108,(1-k,1-j),97,40,v)
    tag(165,332,'起点',ice,162,z=40)
    tag(387,696,'1 枚　2 种',ice,420,z=48)
    tag(938,696,'2 枚　4 种',ice,432,cue(-1,.43,.57),48)
    tag(1314,423,'每次 × 2',gold,404,cue(-2,.48,.62),55)


def album82(label=False,other=False):
    for k,v in enumerate(m.ALBUM):
        x=198+k%4*239
        y=278+k//4*117
        a=1
        if not label:
            if k%2:a=cue(3,1.13,.28)
            else:a=.38+.62*cue(1,1.03,.31)
        selected=v==P82 or (v==H82 and other)
        if label:
            if selected:
                h=cue(1,1.25,.24) if v==H82 or not other else 1.
                box(x-115,y-47,230,94,gold if v==H82 else mint,17,5,h)
            else:a=.4
        vals=v if label or cue(3,.6,.28)>.5 or k%2 else v[:-1]
        strip82(x,y,vals,50,21,a)
    tag(550,729,'金　正面　　　　蓝　反面',ice,798,z=44)


def s05():
    common82('每一位都有两种　·　按位置分辨')
    album82()
    tag(1289,278,'3 枚',ice,412,z=48)
    answer82(367,'2³ ＝ 8',mint,2,61)
    answer82(515,'4 枚',ice,3)
    answer82(604,'2⁴ ＝ 16',gold,4,61)


def s06():
    common82('指定顺序　·　只猜前两枚正　后两枚反')
    album82(True)
    answer82(251,'正　正　反　反',mint,0,48)
    for j in range(4):
        a=cue(3,.49,.52)
        tag(1064+j*114,378,'½',gold,99,a,58)
        if j<3:tag(1123+j*114,379,'×',ice,40,a,39)
    answer82(527,'独立　四次都中',ice,-2,44)
    answer82(638,'1 / 16',mint,-1,67)


def s07():
    common82('比较两张指定照片　·　各有四个位置')
    album82(True,True)
    answer82(264,'正　正　正　正',gold)
    answer82(359,'1 / 16',gold,2,61)
    answer82(512,'正　正　反　反',mint)
    answer82(616,'1 / 16',mint,3,61)
    box(1051,457,480,210,mint,16,4,cue(4,.55,.57))
    box(1051,207,480,215,gold,16,4,cue(-1,.56,.67))


def s08():
    common82('只问正面数　·　找齐所有两正两反')
    for k in range(2):
        x=416+755*k
        q=mint if k==0 else blue
        tag(x,251,['第 1 枚正','第 1 枚反'][k],q,600,z=48)
        for j,v in enumerate(m.COLUMNS[2][k*3:k*3+3]):
            y=355+117*j
            a=cue(3 if k==0 else -2,.53+.31*j,.41)
            strip82(x,y,v,99,39,a)
            box(x-198,y-49,100,98,q,11,4,a)
        tag(x,700,'3 种',q,396,cue(4 if k==0 else -1,.55,.64),55)


def s09():
    common82('全正与两正两反　·　每张机会均为 1 / 16')
    for j,q in enumerate((gold,mint)):
        x=422+j*760
        tag(x,242,'全正' if j==0 else '两正两反',q,606,z=47)
        if j:
            for k,v in enumerate(m.COLUMNS[2]):
                strip82(x+(k%2-.5)*301,347+104*(k//2),v,62,26,.74+.26*cue(1,.91+.25*k,.22))
        else:strip82(x,447,H82,79,33)
        tag(x,691,['1 / 16','6 / 16'][j],q,564,z=68)
    tag(792,446,'× 6',ice,206,cue(-1,.49,.61),51)


def stacks82(focus=False):
    common82('公平独立　·　16 个等可能微态' if focus else '把 16 张照片按正面数归栏')
    line(119,616,1486,616,GLASS,4)
    for k,col in enumerate(m.COLUMNS):
        x=224+285*k
        a=1 if focus else cue(1,.93+.21*k,.18)
        if focus and k==2:
            box(x-118,249,236,376,mint,14,4,cue(4,.58,.67))
        if not focus:
            v=cue(k+3,.37,.48)*(1-cue(k+4,.32,.48))
            box(x-127,185,254,431,gold,15,5,v)
        for j,v in enumerate(col):
            h=1 if not focus or k==2 else .36
            y=578-61*j
            strip82(x,y,v,47,16,h*(.31+.69*a))
            if focus and v==P82:
                box(x-106,y-31,212,62,gold,13,5)
        q=mint if k==2 else ice
        tag(x,180+342-61*(len(col)-1),f'{len(col)} 张',q,245,a,44)
        tag(x,676,str(k)+' 正',q,221,z=46)
    if focus:tag(810,747,'金框　一个微态　　　整栏　一个宏观结果',ice,1416,cue(-2,.51,.63),39)
    else:tag(820,745,'每一栏的概率　＝　张数 ÷ 16',ice,1304,cue(-1,.55,.65),40)


def s10():
    stacks82()


def s11():
    stacks82(True)

def s12():
    common82('换成四颗可辨的球　·　只记球在左盒还是右盒')
    for k in range(2):
        x=330+462*k
        box(x-191,363,382,239,BOARD82,18)
        path([(x-191,347),(x-191,602),(x+191,602),(x+191,347)],GLASS,6)
        tag(x,682,('左盒' if not k else '右盒')+('　此例 2 颗' if cue(3,1.09,.05)>=1 else ''),ice,446,z=44)
    for i,q in enumerate(COLS82):
        x=330+462*(i//2)+(i%2-.5)*154
        y=259+258*cue(2+i//2,.92+(i%2)*.48,.47)
        dot(x,y,56,q)
        tag(x,y,str(i+1),navy,93,z=52)
    answer82(238,'每球两种')
    answer82(361,'进左盒对应正面',mint,3,45)
    answer82(503,'按左右记',ice,-2)
    answer82(653,'2⁴ ＝ 16',gold,-1,58)


def s13():
    common82('另换　·　三把椅子　·　每把放一球')
    v=cue(-1,1.45,.31)
    for i,r in enumerate(permutations(range(3))):
        x=256+(i%3)*526
        y=325+(i//3)*224
        for j,z in enumerate(r):
            a=x+(j-1)*109
            box(a-47,y+47,94,16,GLASS,5)
            for k in (1,-1):line(a+k*30,y+65,a+k*35,y+92,gray,6)
            t=cue(1,.72+.21*i,.24)
            dot(a,y,43,COLS82[z],0,(.47+.53*t)*(1-v))
            box(a-51,y-55,102,110,ice,12,4,cue(j+3,.41,.58)*(1-cue(j+4,.31,.50)))
            tag(a,y,str(z+1),navy,77,1-v,46)
            dot(a,y,43,STEEL82,0,v)
    tag(799,717,'可辨　3 × 2 × 1 ＝ 6' if v<.56 else '换成相同的球　还有几种？',gold,1283,cue(-2,.52,.64),53)


STEEL82='bbd6e3'


def s14():
    if cue(3,.25,.49)<.68:
        common82('相同的三个球　·　每把椅子一个　·　只剩 1 种')
        t=cue(1,1.15,.17)
        for i in range(6):
            x=(256+(i%3)*526)*(1-t)+790*t
            y=(325+(i//3)*224)*(1-t)+452*t
            for j in range(3):
                a=x+(j-1)*109
                box(a-47,y+47,94,16,GLASS,5)
                for z in (1,-1):line(a+z*30,y+65,a+z*35,y+92,gray,6)
                dot(a,y,43,STEEL82)
        return
    common82('换成粒子　·　能按固定格点分辨吗？')
    for j in range(2):
        x=417+749*j
        q=mint if not j else blue
        tag(x,257,['晶体中的格点','同一种气体'][j],q,578,z=50)
        box(x-273,342,546,239,BOARD82,15)
        for k in range(3):
            a=x+(k-1)*171
            if not j:
                line(a,355,a,565,gray,4,.53)
                line(a-75,462,a+75,462,gray,4,.53)
                dx,dy=19*sin(g.T*5+k),21*cos(g.T*6+k)
                tag(a,379,str(k+1),ice,87,z=38)
            else:dx,dy=54*cos(k+.86*g.T),71*sin(2*k+1.65*g.T)
            dot(a+dx,467+dy,32,STEEL82)
        tag(x,684,['定位　按格点分辨','非定位　交换不另计'][j],q,652,cue(4 if not j else -1,.56,.66),49)


def energy82(pair):
    common82('改看相互作用　·　外部调距　·　假设吸引模型' if pair else '两个粒子的能量　·　能否直接相加？')
    u=cue(2,2.47,.53) if pair else 0
    r=round(2-u,2)
    for i in range(2):
        x=534+(2*i-1)*160*r
        q=[mint,gold][i]
        dot(x,369,76,q)
        tag(x,253,'能量',q,202,z=45)
        tag(x,369,str(i+1),navy,132,z=69)
    bracket(534-160*r,519,534+160*r,519,ice,4)
    tag(531,617,f'距离 r　{r:.2f}' if pair else '总和 ？' if cue(-2,.41,.65)<.5 else '总和 3',ice,753,z=44)
    tag(530,723,'距离、能量各按约定单位' if pair else '各用同一个能量单位',ice,777,z=39)
    if pair:
        v=m.potential(r)
        answer82(257,'各自仍是 1 和 2',ice)
        answer82(394,f'势能 −1/r ＝ {v:.2f}',gold,0,46)
        answer82(526,f'总和　{3+v:.2f}',mint,0,54)
        answer82(684,'相依粒子',ice,-1,49)
    else:
        answer82(271,'相互作用可忽略',ice,-3)
        answer82(435,'1 ＋ 2 ＝ 3',mint,-2,58)
        answer82(611,'近独立粒子',ice,-1)


def s15():
    energy82(False)


def s16():
    energy82(True)


def bits82(x,y,bits,r=30,opacity=1):
    for k,b in enumerate(bits):
        a=x+(k-1)*r*2.89
        box(a-r*1.23,y-r*1.21,2.46*r,2.42*r,BOARD82,8,0,opacity)
        if b:dot(a,y,r*.89,gold,0,opacity)
        else:dot(a,y,r*.87,gray,4,opacity)
        tag(a,y,str(b),navy if b else ice,r*1.46,opacity,r*1.31)


def s17():
    common82('孤立平衡　·　固定总能量 U、体积 V、粒子数 N')
    t=cue(2,2.84,.16)
    for k in range(8):
        x=273+398*(k//4)
        y=274+113*(k%4)
        bits=[(k>>j)&1 for j in (2,1,0)]
        ok=sum(bits)==2
        bits82(x,y,bits,34,1 if ok else 1-.81*t)
        if ok:box(x-164,y-53,328,106,mint,13,4,t)
    tag(475,738,'每格能量　0 或 1 份',ice,778,z=45)
    answer82(265,'三格　共 2 份',gold)
    answer82(398,'只看可及微态',mint,2)
    answer82(540,'等概率假设',ice,4)
    answer82(674,'每个可及态　1 / Ω',ice,-1,46)


def each82(mean=False):
    common82('充分取样　·　看第一个位置　·　三态等权' if mean else '孤立平衡　·　固定两份能量　·　三格可交换能量')
    for i,v in enumerate(m.SITES):
        y=284+169*i
        bits82(461,y,v,51)
        tag(832,y,['1','1','0'][i] if mean else '1 / 3',mint,206,cue(2 if mean else -1,.25+i*.15,.61),52)
    if mean:
        box(242,201,141,501,mint,14,5)
        answer82(273,'第一格亮两次',ice,3)
        answer82(421,'(1 ＋ 1 ＋ 0) ÷ 3',ice,-2,46)
        answer82(571,'平均　2 / 3',mint,-1,59)
        answer82(713,'瞬时　只有 0 或 1',gold,-1,43)
    else:
        answer82(265,'微态数 Ω ＝ 3',mint,3)
        answer82(437,'各占 1 / 3',gold,-1,61)
        answer82(643,'总概率 ＝ 1',ice,-1)


def s18():
    each82(False)


def s19():
    each82(True)


def s20():
    trays82(20)


def s21():
    trays82(21)


def s22():
    common82('下一集　·　每灯 0、1 或 2 份　·　只数每档有几盏')
    for j,vals in enumerate([(2,2,2,0,0,0),(1,1,1,1,1,1)]):
        x=418+766*j
        for k,v in enumerate(vals):
            a=x-263+105*k
            t=.62+.38*cue(1,1.13+.36*k,.38)
            box(a-29,426,58,36,gray,8)
            line(a,426,a,395,gray,7)
            dot(a,349,45,STEEL82,4)
            if v:dot(a,349,40,gold,0,t*v/2)
            tag(a,349,str(v),navy if v==2 else ice,65,z=40)
        tag(x,566,'合计　6 份',mint if j else gold,566,z=52)
    closing_note()


def poster():
    for j,r in enumerate([H82,P82,(1,0,1,0)]):
        strip82(1203,265+166*j,r,136,58)
    tag(1201,731,'正　或　反',mint,599,z=46)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
