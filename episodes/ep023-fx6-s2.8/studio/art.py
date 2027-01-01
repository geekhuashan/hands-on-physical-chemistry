"""Episode 023 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import gasboard
import thermal
import model as m

PAPER_SHOTS = set()


def graph(*a,fs=30,**k):
    """Shared axes, with tick labels large enough to read on a phone."""
    return gasboard.graph(*a,fs=max(30,fs),**k)


def therm(x,y,h,level,lo=0,hi=100,q=None,ticks=5,labels=True):
    """Shared thermometer, with larger tick labels."""
    thermal.therm(x,y,h,level,lo,hi,q,ticks,False)
    for k in range(ticks+1) if labels else ():
        txt(x+48,y-h*k/ticks,f'{mix(lo,hi,k/ticks):g}',30,g.sub,-1)


def fridge(x,y,s=1,cold='277 K',warm='298 K',power=1):
    """Shared refrigerator, with larger names on it."""
    thermal.fridge(x,y,s,cold,'',power)
    with layer(x,y,s):
        box(-88,-80,176,53,navy,17)
        tag(0,-53,'压缩机',ice,166,z=min(34/s,46))
        if warm:txt(176,-388,warm,min(34/s,46),colors()[2],-1)


def pump_view(v,read=True):
    rise,p,iso=m.state(v)
    pump(397,674,1,v/120,(rise-293)/94)
    if read:
        therm(678,576,324,rise,280,400,red,4)
        display(682,176,f'{rise:.0f} K',189,78)
    tag(405,725,f'{v:.0f} mL',g.ink,317)


def two_pumps():
    for v,x,c in [(80,246,mint),(60,652,gold)]:
        temp=m.state(v)[0]
        pump(x,590,.86,v/120,(temp-293)/94)
        dash(x-122,289,x+122,289,gray,2.2)
        tag(x,193,f'约 {temp:.0f} K',c,316,z=45)
        tag(x,667,f'{v} mL',c,289,z=43)
    tag(440,735,'理想气体　·　可逆绝热计算',gray,682,z=29)


def s01():
    two_pumps()
    tag(1211,223,'两次从同一状态出发',ice,645,z=40)
    tag(1211,343,'120 mL　·　293 K',mint,633,z=45)
    tag(1211,470,'80 mL　→　345 K',mint,627,z=46)
    tag(1211,585,'60 mL　→　387 K',gold,624,z=46)


def s02():
    two_pumps()
    tag(1208,243,'同样从 293 K 开始',ice,606,z=40)
    tag(1208,396,'又高了约 42 K',gold,628,z=57)
    tag(1208,534,'没有吸热，能量从哪儿来？',mint,650,cue(2),41)


def s03():
    pump_view(120,False)
    dashed_box(296,304,201,368,mint,3,cue(2))
    tag(682,620,'阀门关闭',mint,209,cue(2))
    tag(1211,241,'同一团空气　·　理想气体',ice,635,z=39)
    tag(1211,355,'初温 293 K',mint,618,cue(3),50)
    tag(1211,460,'初始绝压 100 kPa',gold,618,cue(4),43)
    with layer(opacity=cue(2)):
        box(905,545,598,156,PAPER,10)
        tag(1204,594,'§2.8　上册第 88–95 页',navy,550,z=32)
        tag(1204,655,'第一定律与理想气体',navy,539,z=36)


def s04():
    pump_view(120-31*during(3,8),False)
    for X in [272,522]:
        box(X,304,26,346,'d4a362',7,a=cue(2))
        for j in range(17):
            y=312+j*19
            line(X+3,y,X+21,y+10,'9a4c25',3,cue(2))
    flow(176,262,176,327+100*during(3,8),gold,cue(3))
    side('传热和做功要分开',3,4)


def s05():
    b,c,r,p=colors()
    v=89-9*during(2,5)
    pump_view(v,False)
    for X in [272,522]:
        box(X,304,26,346,'d4a362',7)
        for j in range(17):
            y=312+j*19
            line(X+3,y,X+21,y+10,'9a4c25',3)
    for j in range(3):
        Y=456+72*j
        line(551,Y,573,Y,b,2,cue(3))
        tag(694,Y,f'{m.state(v)[1]:.1f} kPa',b,227,cue(3),28)
    side('每步都有确定的压强',2,4)


def s06():
    b,c,r,p=colors()
    compare([('气体内部达到平衡','快',.15,c,1),('压缩动作','居中',.47,b,2),('与外界明显换热','慢',.96,r,3)],gap=137)
    note(445,688,'时间尺度示意　·　越短越快')
    side('需要同时满足两个条件',2,3)


def s07():
    b,c,r,p=colors()
    t=during(1,3)
    y=pump(337,649,.91,1-t*.37,t)
    old=649-350*.91
    box(264,old,146,y-old,r,a=.19)
    bracket(502,old,502,y,r)
    tag(650,379,'dV < 0',r,213,cue(1),40)
    flow(186,293,186,509,c,cue(3))
    side('外界压缩空气',3,5)


def s08():
    # Fig 2.4. A rigid two-bulb calorimeter. Each dot is a tracer.
    a=during(3,4)
    tag(446,196,'图 2.4　焦耳实验',ice,616,z=40)
    box(92,302,718,318,blue,18,a=.13)
    path([(92,254),(92,620),(810,620),(810,254)],gray,5)
    for k in range(3):
        path([(92+12*i,302+4*sin(i*.46+g.T*2+k*.11)+4*k) for i in range(61)],blue,2,.65)
    box(338,432,232,46,navy,3)
    line(339,432,569,432,gray,5)
    line(339,478,569,478,gray,5)
    for j,x in enumerate([257,655]):
        dot(x,455,123,gray)
        dot(x,455,118,navy)
        if j==0:gas(x-81,374,162,162,12,r=6,scale=.73)
        if j==1: tag(x,451,'真空',ice,187,clamp(1-a*10),32)
    for i in range(12):
        z=clamp(2.15*a-1.13*i/11)
        dot(265+390*z+54*cos(i*2+g.T),454+(14+54*abs(2*z-1)**10)*sin(5*i+g.T),5.1,mint)
    line(456,347,456,427,ice,6)
    line(456-28*(1-a),345,456+28*(1-a),345,gold,10)
    line(456-21*a,455-20*(1-a),456+21*a,455+20*(1-a),gold,8)
    tag(451,668,'隔热外壁　·　量热水浴',blue,616,z=34)
    tag(1210,219,'向真空自由膨胀',mint,607,cue(2),42)
    tag(1210,345,'Q = 0　 W = 0',ice,614,cue(4),48)
    tag(1210,466,'ΔU = 0',gold,611,cue(5),56)
    tag(1210,589,'定量理想气体　U 只随 T 变',ice,647,cue(-1),39)
    tag(1210,682,'真实气体须考虑测量精度',gray,597,cue(-2),30)


def s09():
    b,c,r,p=colors()
    xy=graph(170,577,601,335,[(v,str(v)) for v in (60,80,100,120)],[(p,str(p)) for p in (0,100,200)],'体积 / mL','绝对压强 / kPa',60,120,0,285)
    v=120-60*during(1,4)
    under(xy,lambda x:100,v,120,b)
    under(xy,lambda x:m.state(x)[1],v,120,r,100)
    curve(xy,lambda x:m.state(x)[1],60,120,r)
    tag(426,685,'橙色区域是按初压漏算的功',r,604,cue(4))
    side('初压只能代表起点',2,5)


def s10():
    b,c,r,p=colors()
    for j,x in enumerate([238,647]):
        h=[328,164][j]
        box(x-94,587-h,188,h,b,6,a=.31)
        box(x-94,587-h,188,11,r,a=cue(1+2*j))
        tag(x,526,['120 mL','60 mL'][j],g.ink,161,z=26)
        tag(x,543-h,'4 mL',r,179,cue(1+2*j))
        tag(x,657,['3.3%','6.7%'][j],b,233,cue(2+4*j,.34,.4),36)
    side('同样挤掉 4 mL',2,6)


def s11():
    b,c,r,p=colors()
    u=during(2,3)
    pump(250,640,.95,1-.06*u,.35*u)
    arr(408,190,408,262,gold,9)
    tag(250,700,'只压很小一步',g.ink,330,z=38)
    tag(690,236,'体积缩小　1%',b,420,cue(2),44)
    bar(480,280,420,52,cue(2,.7),b)
    tag(690,436,'温度升高　0.4%',r,420,cue(3),44)
    bar(480,480,420,52,.4*cue(3,.9),r)
    tag(690,612,'按 K 算的比例',g.sub,420,cue(3),34)
    tag(1230,250,'dT/T ＝ −(γ − 1) dV/V',gold,600,cue(3),50)
    tag(1230,400,'γ ＝ Cₚ / Cᵥ ＝ 1.40',mint,560,cue(4),46)
    tag(1230,540,'γ − 1 ＝ 0.40',ice,560,cue(6),54)


def s12():
    b,c,r,p=colors()
    compare([('4 / 120 的局部估计','升约 1.33%',.4,b,0),
             ('4 / 60 的局部估计','升约 2.67%',.8,c,0)],'用局部斜率估计',gap=177)
    tag(429,682,'温度必须用 K',r,488,cue(5))
    side('小步近似',1,4)


def s13():
    # Fig 2.5. Oblique projection, p in kPa, V in mL, T in K.
    def pos(v,p,t):
        return 146+6.65*(v-60)+1.84*(t-293),604-1.23*(p-75)-.89*(t-293)
    def pos_iso(v,t):return pos(v,100*120*t/(293*v),t)
    origin=pos(60,75,293)
    for end,q,label,dx,dy in [(pos(60,353,293),ice,'p',0,-36),(pos(136,75,293),ice,'V',41,0),(pos(60,75,413),ice,'T',22,28)]:
        line(*origin,*end,q,3)
        tag(end[0]+dx,end[1]+dy,label,q,66,z=31)
    for t in [293,316,345,365,387]:
        path([pos_iso(v,t) for v in range(60,121,2)],mint,3 if t in [293,345,387] else 1.6,.83)
        if t in [293,345,387]:
            X,Y=pos_iso(120,t)
            tag(X+73,Y,str(t)+' K',mint,114,z=25)
    for v in range(60,121,12):
        path([pos_iso(v,t) for t in range(293,388,2)],mint,1.6,.28)
    def loc(v):return pos(v,m.state(v)[1],m.state(v)[0])
    path([loc(v) for v in range(60,121)],gold,6)
    v=round(120-60*during(2,5))
    point(*loc(v),ice,10)
    tag(450,194,'图 2.5　理想气体状态曲面',ice,705,z=35)
    tag(440,701,'青色等温线　·　金色可逆绝热线',ice,697,z=32)
    tag(1210,230,'从右下向左上压缩',mint,608,z=39)
    tag(1210,341,f'{v:.0f} mL　·　{m.state(v)[0]:.0f} K',gold,641,z=47)
    tag(1210,456,f'绝压 {m.state(v)[1]:.0f} kPa',ice,585,z=41)
    tag(1210,606,'T₂ = T₁ (V₁/V₂)⁰·⁴',gold,598,cue(5),50)


def curve_T(v,compare=False):
    b,c,r,p=colors()
    fn=lambda x:m.state(x)[0]
    xy=graph(167,581,632,321,[(j,str(j)) for j in (60,80,100,120)],[(j,str(j)) for j in (293,345,387)],'体积 / mL','温度 / K',60,120,280,400)
    curve(xy,fn,60,120,b,3,.25)
    curve(xy,fn,v,120,b,5)
    guides(xy,v,fn(v),r,60,280)
    if compare:guides(xy,80,fn(80),c,60,280)
    tag(536,211,f'{v:.0f} mL  ·  {fn(v):.1f} K',r,436,z=31)


def s14():
    curve_T(120-40*during(1,1))
    tag(1211,223,'理想气体　·　可逆绝热',mint,600,z=39)
    tag(1211,352,'120 ÷ 80 = 1.5',gold,616,cue(2,.3,.4),52)
    tag(1211,463,'293 K × 1.5⁰·⁴ ≈ 344.6 K',ice,646,cue(4,.32,.45),43)
    tag(1211,597,'温升约 52 K',mint,602,cue(7,.35,.41),42)


def s15():
    curve_T(120-60*during(1,1),True)
    tag(1211,223,'理想气体　·　可逆绝热',mint,600,z=39)
    tag(1211,352,'120 ÷ 60 = 2',gold,616,cue(2,.3,.4),52)
    tag(1211,463,'293 K × 2⁰·⁴ ≈ 386.6 K',ice,646,cue(4,.32,.45),43)
    tag(1211,597,'再高约 42 K',mint,602,cue(6,.35,.41),42)


def press_axes(expanding=False):
    if expanding:
        lo,hi=120,240
        xy=graph(154,595,590,332,[(120,'120'),(180,'180'),(240,'240')],[(0,'0'),(50,'50'),(100,'100')],'体积 / mL','绝压 / kPa',lo,hi,0,116)
    else:
        lo,hi=60,120
        xy=graph(154,595,590,332,[(60,'60'),(80,'80'),(120,'120')],[(0,'0'),(100,'100'),(200,'200')],'体积 / mL','绝压 / kPa',lo,hi,0,300)
    ad=lambda v:100*(120/v)**1.4
    iso=lambda v:12000/v
    for f,q in [(iso,mint),(ad,gold)]:
        curve(xy,f,lo,hi,q,5)
    for j,q in enumerate([mint,gold]):
        tag(263+251*j,713,('等温','可逆绝热')[j],q,228,z=30)
    point(*xy(120,100),ice,8)
    tag(463,167,'图 2.6　'+('同一起点向右膨胀' if expanding else '反向观察压缩'),ice,686,z=36)
    return xy,ad,iso


def s16():
    xy,ad,iso=press_axes()
    v=120-60*during(1,4)
    point(*xy(v,ad(v)),gold,8)
    for vv in [60,80]:
        X,Y=xy(vv,ad(vv))
        dash(X,Y,X,595,gray,2)
        point(X,Y,gold,7)
    tag(1207,243,'可逆绝热压缩',gold,610,z=39)
    tag(1207,356,'p₂/p₁ = (V₁/V₂)¹·⁴',ice,641,cue(3),50)
    tag(1207,476,'80 mL　约 176 kPa',gold,620,cue(5,.32,.42),43)
    tag(1207,578,'60 mL　约 264 kPa',gold,620,cue(5,.32,.42),43)
    tag(1207,685,'体积减小，温度升高',gray,608,cue(2),32)


def s17():
    back=g.T>=g.playing[4][0]
    xy,ad,iso=press_axes(back)
    if not back:
        for q,p in [(mint,200),(gold,ad(60))]:
            point(*xy(60,p),q,8)
        tag(1212,238,'都压到 60 mL',ice,605,z=44)
        tag(1212,375,'等温 293 K　·　200 kPa',mint,626,z=42)
        tag(1212,488,'可逆绝热　·　约 264 kPa',gold,636,z=42)
        tag(1212,616,'温度不升，压强涨得慢',ice,614,cue(3),36)
    else:
        v=120+120*during(5,-1)
        for vv,pp,dx,dy,label,q in [(120,100,34,-29,'A',ice),(240,iso(240),33,-23,'B',mint),(240,ad(240),33,23,'C',gold)]:
            X,Y=xy(vv,pp)
            tag(X+dx,Y+dy,label,q,66,z=33)
        dash(*xy(240,0),*xy(240,50),gray,2)
        for f,q in [(iso,mint),(ad,gold)]:point(*xy(v,f(v)),q,8)
        tag(1207,245,'从 A 出发，向右膨胀',ice,608,z=42)
        tag(1207,370,'AB　等温　pV 不变',mint,614,z=42)
        tag(1207,489,'AC　绝热　温度下降',gold,642,z=42)
        tag(1207,628,'同一点，绝热线更陡',ice,608,cue(-1),38)


def s18():
    b,c,r,p=colors()
    u=during(1,2)
    a=cue(5,.9)
    f=cue(6,.9)
    pump(300,640,.98,1-.5*u,0)
    if u>.6:arr(300,176,300,290,b,10)
    tag(386,226,'功',b,120,u,52)
    for y in (480,550):
        flow(410,y,540,y,c,f,7)
    tag(610,515,'热',c,110,f,52)
    tag(300,702,'一直保持 293 K',g.ink,420,z=38)
    for y,lab,val,q,w in ((240,'手送进来','8.3 J',b,cue(5,.8)),(415,'内能变化','0',g.ink,cue(4)),(590,'往外放热','8.3 J',c,f)):
        tag(880,y,lab,g.ink,260,w,40)
        box(1030,y-32,300,64,g.sub,5,l=2,a=.3)
        if val!='0' and w>.01:box(1030,y-32,300*w,64,q,5)
        tag(1430,y,val,q,180,w,48)
    tag(1190,704,'120 mL 慢慢压到 60 mL',g.sub,640,1,34)


def s19():
    opened=g.T>=g.playing[1][0]
    pump(429,630,.96,1-.49*during(1,4),.71,not opened)
    flow(558,618,803,618,mint,cue(2))
    for j in range(6 if opened else 0):
        u=((g.T-g.playing[1][0])/3+j/6)%1
        g.mol(562+217*u,596+24*sin(j*2.6),7,j%2,g.T)
    tag(701,518,'空气流出',mint,242,cue(2))
    side('实际会有物质流出',2,3)


def s20():
    pump_view(80)
    flow(418,537,577,537,gold,cue(4))
    tag(203,509,'筒壁',mint,143,cue(5))
    side('345 K 是模型的结果',3,5)


def s21():
    if g.T < g.playing[5][0]:
        two_pumps()
        tag(1209,241,'同一团空气　·　近似绝热',mint,650,z=37)
        tag(1209,386,'外界做功　→　内能增加',ice,644,cue(3),44)
        tag(1209,539,'所以升温',gold,602,cue(4),55)
        tag(1209,661,'实测不一定沿可逆路径',gray,625,cue(4),30)
    else:
        fridge(1167,577,.81,power=cue(6))
        tag(432,261,'下一集　·　冰箱',mint,645,z=42)
        tag(432,391,'消耗一份电',ice,633,cue(6),50)
        tag(432,512,'能搬走几份热？',gold,662,cue(-1),53)
        closing_note()


def poster():
    pump(1139,747,1.11,2/3,.72)
    gauge(1370,395,124,176,0,300,'kPa',6,False,True)
    flow(961,233,961,465,gold)
    tag(1377,620,'约 345 K',gold,283,z=43)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
