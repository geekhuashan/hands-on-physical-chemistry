"""Episode 047 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def dipole(x,y,sign=1,r=14):
    dx,dy=sign*r*.99,0
    line(x-dx,y,x+dx,y,ice,5)
    dot(x-dx,y,r,blue)
    dot(x+dx,y,r*.84,gold)


def cube(x,y,z=1,s=0):
    with layer(x,y,z):
        poly([(-112,-110),(-48,-159),(173,-159),(109,-110)],ice,0,.4)
        poly([(109,-110),(173,-159),(173,57),(109,110)],ALLOY,0,.75)
        box(-112,-110,221,220,blue,5,a=.2)
        path([(-112,-110),(109,-110),(109,110),(-112,110),(-112,-110),(-48,-159),(173,-159),(173,57),(109,110)],ice,5)
        line(109,-110,173,-159,ice,5)
        for i in range(4):
            for j in range(4):
                x0=-79+52*i
                y0=-78+52*j
                if s:
                    dipole(x0,y0,(-1)**((i*3+j+int(i*j*.8))%2),10)
                else:
                    dot(x0,y0,15,blue if (i+j)%2 else ice)


def twin(last=False):
    tag(795,167,'温度相同　·　同时趋近 0 K',ice,1331,z=44)
    u=1 if last else during(3,3)
    for j,x in enumerate([412,1134]):
        q=gold if j else mint
        tag(x,256,['有序盐晶体','假想分子晶体'][j],q,591,z=39)
        cube(x-92,470,.96,j)
        h=(1-u)*175+116*j
        line(x+133,579,x+268,579,ice,5)
        box(x+156,579-h,86,h,q,7)
        tag(x+198,575-h-43,'熵',q,111,z=35)
        tag(x,663,(['Sₘ → 0','Sₘ → R ln 2'][j] if last else ['趋近零','还剩一段'][j]),q,593,1 if last else cue(4+j,.4,.4),48)
    tag(791,731,'每摩尔格位　·　右边独立等能双取向' if last else '同一温度，为什么右边的熵还剩一截？',gray,1333,z=33)


def s01():
    twin()


def s02():
    u=during(1,2)
    for i in range(5):
        for j in range(5):
            q=ice if (i+j)%2 else blue
            x,y=192+i*115,230+j*105
            r=31+(5 if q==blue else 0)
            a=(i*14+j)*.3+g.T
            x+=18*(1-u)*sin(a)
            y+=18*(1-u)*cos(a)
            dot(x,y,r,q)
            tag(x,y,'+' if q==ice else '−',navy,56,z=39)
    tag(419,155,'理想盐晶体　·　截面',mint,687,z=38)
    tag(416,733,'只看最低能量时的排列',gray,709,z=34)
    side('交替占据晶位',2,-1)


def s03():
    tag(452,169,'假想分子　·　两头不同',ice,704,z=41)
    flip=pi*(1-cue(4,.94,.12))
    with layer(435,350,1,flip):
        dipole(0,0,1,69)
    for i in range(5):
        dipole(175+132*i,573,1 if i in [0,3] else -1,24)
    line(131,636,752,636,ALLOY,5)
    tag(442,701,'两种取向一样低',mint,678,z=37)
    side('各个位置独立',2,-2)


def rows47(k,show=True):
    for n in range(2**k):
        y=446+(n-(2**k-1)/2)*66
        for i in range(3):
            x=230+149*i
            box(x-64,y-29,128,58,ALLOY,7,2,.69)
            if i<k:
                dipole(x,y,-1 if n//(2**(k-i-1))%2 else 1,18)
        if show:
            tag(663,y,f'{n+1}',ice,67,z=32)
    tag(390,150,'三个位置　·　每行一种排法',mint,647,z=35)


def s04():
    k=1+int(g.T>=g.playing[2][0])+int(g.T>=g.playing[-2][0])
    rows47(k,False)
    tag(1178,264,['先放一格','再放一格','第三格'][k-1],mint,602,z=42)
    tag(1177,416,['2','2 × 2','2 × 2 × 2'][k-1],ice,597,z=58)
    tag(1178,583,['两种','四种','一共几种？'][k-1],gold,628,z=52)


def s05():
    rows47(3)
    tag(1173,210,'三个独立位置',mint,644,z=41)
    tag(1176,327,'2³ = 8',gold,659,z=58)
    tag(1178,471,'Ω = 2ᴺ',ice,635,cue(2),54)
    tag(1171,612,'ln Ω = N ln 2',gold,660,cue(-2),49)
    tag(1174,710,'N 是位置个数',gray,622,z=31)


def s06():
    tag(791,161,'每个位置　·　两个等能取向　·　相互独立',mint,1398,z=42)
    tag(797,287,'S = k ln Ω = N k ln 2',ice,1321,z=57)
    tag(797,429,'k 为玻尔兹曼常数　·　一摩尔位置取 N k = R',ice,1288,cue(2),48)
    line(330,504,1260,504,gray,3)
    tag(792,594,'Sₘ = R ln 2',gold,1063,cue(-2),59)
    tag(791,699,'≈ 5.76 J/(mol·K)',gold,1238,cue(-1,.5,.52),53)


def s07():
    tag(795,160,'残余熵　·　独立取向和集体取向',mint,1393,z=43)
    for i,x in enumerate([438,1157]):
        tag(x,252,['三个位置各自调头','三个位点只能一起调头'][i],ice,647,z=39)
        j=int(g.T*.81)%8
        for k in range(3):
            dipole(x+149*(k-1),398,1-2*((j//2**k)%2 if not i else j%2),32)
        tag(x,535,['8 种','2 种'][i],gold,616,z=49)
        tag(x,655,['S / (N k) = ln 2','S / (N k) = (ln 2) / N'][i],ice,666,cue(-2),41)
    tag(787,727,'推广到 N 个位置　·　k 为玻尔兹曼常数',gray,1301,z=30)


def richard(done=0):
    tag(453,145,'图 3.12　·　凝聚系统　·　示意',mint,742,z=36)
    arr(149,666,149,199,ice,4)
    arr(149,675,845,675,ice,4)
    tag(117,224,'变',ice,53,z=29)
    tag(117,258,'化',ice,53,z=29)
    tag(117,292,'量',ice,53,z=29)
    tag(160,712,'0',ice,73,z=33)
    tag(824,711,'T',ice,64,z=37)
    for j in [0,1]:
        q=blue if j else gold
        ps=[(150+585*k/100,424+(1 if j else -1)*177*(k/100)**2) for k in range(101)]
        if not done:
            ps=ps[:2+int(99*cue(1,2.6))]
        path(ps,q,6)
        tag(788,424+(1 if j else -1)*178,'ΔH' if j else 'ΔG',q,121,z=39)
        if done==1:
            x=1-during(1,2)
            dot(150+585*x,424+(1 if j else -1)*177*x*x,13,q)
    if done==2:
        dash(150,424,168+599*cue(-2,1),424,mint,5)
        tag(666,366,'共同水平切线',mint,362,cue(-1,.47,.49),35)
        with layer(opacity=cue(-1,.47,.49)):
            arr(639,394,638,422,mint,4)


def s08():
    richard()
    box(920,285,591,251,PAPER,16)
    tag(1212,348,'上册 §3.14',navy,516,z=47)
    tag(1219,422,'热力学第三定律与规定熵',navy,548,z=37)
    tag(1216,486,'192–197 页',navy,485,z=34)


def s09():
    richard(1)
    tag(1193,307,'碰到同一点',mint,547,z=48)
    tag(1203,473,'就能推出',ice,561,cue(2),44)
    tag(1197,556,'ΔS → 0 吗？',gold,576,cue(-2),56)


def s10():
    tag(433,178,'数学对照　·　设 ΔS 为负常数',mint,754,z=38)
    arr(151,649,151,250,ice,4)
    arr(151,649,833,649,ice,4)
    tag(813,699,'T',ice,99,z=41)
    tag(167,697,'0',ice,98,z=33)
    line(151,523,732,523,blue,6)
    tag(787,523,'ΔH',blue,109,z=36)
    line(151,523,732,282,gold,6)
    tag(787,282,'ΔG',gold,113,z=36)
    t=1-during(2,-2)
    dash(151+581*t,523-241*t,151+581*t,523,ice,4)
    dot(151+581*t,523-241*t,11,gold)
    dot(151+581*t,523,11,blue)
    side('恒压　·　差里多乘了温度',1,-2,size=49)

def s11():
    richard(2)
    tag(1202,247,'能斯特　·　1906',mint,576,z=43)
    tag(1206,377,'当 T → 0 K',ice,573,z=45)
    tag(1202,486,'ΔS → 0',gold,584,cue(-3),60)
    tag(1212,617,'定压下　∂ΔG / ∂T = −ΔS',ice,579,cue(-2),39)


def s12():
    cube(431,455,1.35)
    tag(436,152,'完整晶体　·　唯一基态',ice,704,z=43)
    tag(421,700,'普朗克　·　1912',mint,658,z=36)
    tag(1187,253,'热力学第三定律',mint,629,z=41)
    tag(1187,365,'完整有序　·　基态唯一',ice,652,z=41)
    tag(1187,480,'T → 0 K',ice,563,cue(1),50)
    tag(1187,590,'S → 0',gold,566,cue(2,.46,.64),59)


def measure(part):
    x=lambda t:158+8*t
    y=lambda t:617-388*t*t/(t*t+27**2)
    end=40 if part else 40*during(1,-2)
    tag(464,144,'图 3.13　·　定压　·　示意',mint,739,z=38)
    arr(158,617,158,213,gray,4)
    arr(158,617,844,617,gray,4)
    tag(214,206,'Cₚ / T',ice,222,z=39)
    tag(772,700,'T / K',ice,213,z=37)
    for i in range(5):
        t=20*i
        tag(x(t),657,str(t),gold if i==2 else ice,93,z=32)
        line(x(t),610,x(t),623,gray,3)
    for i in range(20):
        b=min(2,max(0,end-2*i))
        if b>0:
            h=617-y(2*i+b/2)
            box(x(i*2),617-h,8*b-.1,h,gold if part and i<10 else blue,0,a=.58)
    path([(x(i),y(i)) for i in range(81)],mint,5)
    dash(x(end),y(end),x(end),617,gold,4)
    dot(x(end),y(end),11,gold)
    if part:
        tag(509,246,'积分到 40 K',gold,389,z=37)
        dash(318,y(20),318,617,gold,3)
        arr(247,477,247,590,gold,4)
        tag(231,423,'低温外推',gold,328,z=33)


def s13():
    measure(False)
    side('升一小步',2,-2,size=52)


def s14():
    measure(True)
    side('假设最低实测温度 20 K',2,-1,size=48)


def s15():
    arr(126,633,126,192,gray,4)
    arr(126,633,824,633,gray,4)
    tag(123,151,'S',ice,136,z=42)
    tag(837,674,'T',ice,122,z=43)
    tag(459,144,'沿定压路径逐段相加',mint,536,z=34)
    path([(126,633),(171,626),(221,608),(278,571),(341,518)],blue,6)
    k=cue(1)
    line(341,518,341,518-91*k,gold,8)
    tag(341,682,'熔点',gold,180,z=36)
    dash(341,519,341,633,gray,3)
    tag(239,504,'固',ice,88,z=38)
    with layer(opacity=cue(2)):
        path([(341,427),(423,385),(520,352),(609,335)],mint,6)
        tag(471,325,'液',ice,90,z=38)
    with layer(opacity=cue(-1,.54,.58)):
        dash(609,337,609,633,gray,3)
        line(609,335,609,235,gold,7)
        path([(609,235),(711,211),(801,197)],blue,6)
        tag(609,682,'沸点',gold,182,z=36)
        tag(708,266,'气',ice,119,z=38)
    side('相变时要加一级',3,-2,size=48)


def s16():
    tag(455,153,'按标准压强　·　100 kPa',mint,693,z=36)
    if g.T<g.playing[2][0]:
        tag(786,321,'从 0 K 起，逐段累加',ice,1170,z=53)
        arr(334,467,1217,467,mint,6)
        tag(333,551,'0 K',ice,303,z=43)
        tag(1207,550,'298.15 K',gold,542,z=43)
        tag(800,659,'规定熵',mint,608,z=55)
        return
    tag(456,275,'298.15 K',ice,664,cue(2),56)
    tag(455,419,'H₂ (g)',blue,628,cue(2),67)
    tag(455,551,'130.684',gold,595,cue(2),58)
    tag(458,649,'J/(mol·K)',ice,664,cue(2),43)
    tag(1197,305,'氢气是单质',mint,648,cue(2),42)
    tag(1199,439,'标准摩尔熵',ice,641,cue(2),54)
    tag(1190,559,'怎么不为零？',gold,646,cue(-1,.52,.43),49)


def table47(u=False):
    tag(791,141,'例 3.12　·　298.15 K　·　标准态　·　均为气体',mint,1381,z=36)
    for i,(x,s,k,q) in enumerate([(356,'C₂H₂','200.9',blue),(792,'2 H₂','2 × 130.684',gold),(1272,'C₂H₆','229.2',ice)]):
        with layer(opacity=1):
            tag(x,269,s,q,333,z=57)
            tag(x,382,k,q,384,z=45)
    tag(558,270,'+',ice,115,z=55)
    arr(963,270,1064,270,ice,5)
    tag(790,463,'各项均以 J/(mol·K) 计　·　按一摩尔反应加权',gray,1279,z=32)
    line(190,519,1418,519,ALLOY,4)
    if u:
        tag(792,593,'229.2 − 200.9 − 2 × 130.684',ice,1234,z=46)
        tag(791,696,'≈ −233.1 J/(mol·K)',gold,1308,cue(-3,.54,.68),53)
    else:
        tag(790,629,'这一项要取两份' if cue(-2)>.01 else '从 0 K 累加至 298.15 K',gold,1235,z=48)
        with layer(opacity=cue(-2)):
            arr(792,573,792,504,gold,6)


def s17():
    table47()


def s18():
    table47(True)


def s19():
    twin(True)


def s20():
    tag(457,221,'下一集　·　每轮减半',mint,678,z=46)
    tag(440,392,'定得出零点',ice,628,z=55)
    tag(443,538,'就能到零点吗？',gold,687,z=52)
    k=8*(.5**(cue(-3,1.4)+cue(-2,1.03)))
    box(1116,202,54,432,ice,14,5)
    box(1127,628-48*k,32,48*k,blue,9)
    for i in [0,2,4,8]:
        line(1171,628-i*48,1222,628-i*48,ice,5)
        tag(1325,628-i*48,f'{i} K',gold if i==0 else ice,168,z=39)
    closing_note()


def poster():
    with layer(1168,464,.98):
        cube(-200,0,1,0)
        cube(184,0,1,1)
        tag(-169,219,'趋近零',mint,306,z=47)
        tag(201,219,'R ln 2',gold,299,z=48)
        tag(0,-248,'两种晶体　·　不同取向',ice,738,z=42)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
