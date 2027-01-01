"""Episode 031 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import thermal
import model as m

PAPER_SHOTS = set()


def therm(x,y,h,level,lo=0,hi=100,q=None,ticks=5,labels=True):
    """Shared thermometer, with larger tick labels."""
    thermal.therm(x,y,h,level,lo,hi,q,ticks,False)
    for k in range(ticks+1) if labels else ():
        txt(x+48,y-h*k/ticks,f'{mix(lo,hi,k/ticks):g}',30,g.sub,-1)


def bath(x,y,s=1,level=1,value='',temp=0):
    with layer(x,y,s):
        beaker(0,0,1,.74)
        coin(0,-284+221*level,.38,.12+level*.36,temp)
        if value: probe(55,-93,.76,value)


def temperature(ending=False):
    a=1 if ending else during(1,1)
    t=300+30*a
    therm(148,568,305,t,300,330,gold,3)
    tag(189,683,f'{t:.0f} K',gold,247,z=43)
    levels(m.high(t),554,434,392,126,m.high(300))
    tag(465,167,'两能级模型　·　间距固定',mint,636,z=37)
    tag(1215,220,'300 K → 330 K',gold,632,z=50)
    tag(1215,343,'高态概率',mint,625,z=35)
    tag(1215,433,'0.2689 → 0.2872',ice,647,z=48)
    tag(1215,575,'高处占得多，平均能量升高' if ending else '能量怎么加进去的？',mint,660,cue(2 if ending else 4),43)
    if ending:tag(1215,665,'不必抬高能级',gold,642,cue(3),43)


def s01():
    temperature()


def s02():
    for i,x in enumerate([255,653]):
        bath(x,575,1,1,['315 K','330 K'][i])
        tag(x,664,['水温 315 K','水温 330 K'][i],mint,324,1)
    side('读水温  ·  硬币初温相同',0,3)


def levels(p=.2,x=424,y=452,w=571,dh=130,ref=None):
    b,c,r,v=colors()
    for j,size in enumerate([p,1-p]):
        Y=y+dh*(2*j-1)
        X=x-w/2
        col=[b,c][j]
        tag(X-53,Y,['高','低'][j],col,69)
        line(X,Y,X+w,Y,g.sub,3)
        box(X,Y-44,w*size,40,col,4)
        if ref is not None:
            base=ref if not j else 1-ref
            if not j and size>ref:
                box(X+w*ref,Y-44,w*(p-ref),41,'c28a18' if light() else gold)
            dash(X+w*base,Y-69,X+w*base,Y+17,r,3)
        tag(X+w-63,Y+44,f'{size:.4f}',col,156,z=31)


def s03():
    levels(m.high(330),ref=m.high(300))
    tag(456,172,'300 → 330 K　·　蓝条看高态',blue,647,z=37)
    flow(479,231,309,260,gold,cue(2))
    tag(570,226,'金边',gold,170,cue(2),32)
    tag(1217,245,'换成两能级模型',mint,635,z=39)
    tag(1217,370,'假设间距不变',ice,650,cue(2),46)
    tag(1217,532,'平均能量会多多少？',gold,666,cue(4),45)


def s04():
    coin(232,432,.86,.15,.67)
    levels(m.high(300),632,448,282,142)
    tag(448,176,'真实硬币　　　单独的两态单元',mint,681,z=36)
    box(918,200,595,195,PAPER,13)
    tag(1216,255,'§2.16　上册第 125–130 页',navy,563,z=33)
    tag(1216,338,'第一定律的微观诠释',navy,564,z=45)
    tag(1212,551,'每级一个状态',gold,626,cue(-2),49)


def s05():
    b,c,r,p=colors()
    for j,a in enumerate([b,c]):
        y=276+318*j
        line(192,y,687,y,a,6)
        tag(402,y-62,['高态    ε','低态    0'][j],a,424)
    bracket(744,279,744,591,r,5)
    tag(465,425,'能量差  ε',r,440,cue(3),42)
    side('两条能级线',2,3)


def tokens(f):
    b,c,r,p=colors()
    for i in range(100):
        high=clamp(f*100-i)
        y=506+i//20*27-high*(201+i//40*52)
        x=155+i%20*31
        dot(x,y,10.5,b if high>=.5 else c)
    tag(456,212,f'高态  {100*f:.0f}%',b,584)
    tag(456,716,f'低态  {100-100*f:.0f}%',c,584)
    line(135,336,787,336,b,3)
    line(135,644,787,644,c,3)


def s06():
    tokens(.2)
    side('另取筹码示例  ·  共一百枚',1,4)


def s07():
    b,c,r,p=colors()
    f=.2+.2*during(4,4)
    levels(f)
    tag(419,167,'只示意加权平均',g.sub)
    tag(434,452,f'平均能量  {f:.2f} ε',r,527,1,44)
    side('沿用筹码示例',4,5)


def s08():
    b,c,r,p=colors()
    tag(455,173,'概率总和为 1',g.sub)
    for j,q in enumerate([b,c,r,p]):
        y=258+115*j
        X=149
        line(X,y+27,530,y+27,g.sub,2)
        bar(X,y-23,381,43,[.1,.2,.3,.4][j]*cue(j+1),q,False)
        tag(676,y+4,f'0.{j+1} × E{str(j+1).translate(str.maketrans("1234","₁₂₃₄"))}',q,255,cue(j+1))
    side('把贡献加起来',2,4)


def s09():
    # Same coordinate scale and 100 particles in all three distributions.
    tag(800,156,'图 2.14　·　竖着看能量，横着数粒子',ice,1167,z=39)
    for j,x in enumerate([180,671,1160]):
        q=[blue,mint,gold][j]
        change=0 if not j else during(4,6) if j==1 else during(7,-2)
        tag(x+147,246,['原来','吸热　·　能级不动','做功　·　每层人数不变'][j],q,438,z=34)
        arr(x,598,x,295,gray,3)
        arr(x,598,x+347,598,gray,3)
        tag(x-47,318,'εᵢ',ice,80,z=30)
        tag(x+361,629,'nᵢ',ice,74,z=30)
        old=[53,26,13,6,2]
        hot=[38,27,18,11,6]
        points=[]
        for k,v in enumerate(old):
            y0=556-52*k
            y=y0-(15+4*k)*change if j==2 else y0
            amount=mix(v,hot[k],change) if j==1 else v
            dash(x,y0,x+v*5.55,y0,gray,2)
            dot(x+v*5.55,y0,6,gray,2)
            line(x,y,x+amount*5.55,y,q,4)
            dot(x+amount*5.55,y,7,q)
            points.append((x+amount*5.55,y))
        path(points,q,3,.81)
        tag(x+144,685,['100 个粒子　·　示意','高处增多，低处减少','占据不变，能级升高'][j],q,433,z=32)


def s10():
    bath(235,579,.87,1)
    tank(705,433,258,273,mint,'模型单元','W = 0')
    flow(373,428,541,428,gold,cue(2))
    tag(458,337,'热',gold,147,cue(3))
    tag(445,693,'忽略耦合能',g.sub)
    side('热流入为正',2,5)


def s11():
    b,c,r,p=colors()
    levels(.4,446,451,624,151,.2)
    tag(445,174,'金色段表示高态概率的净增加',g.sub)
    tag(446,448,'Δp = 0.40 − 0.20 = 0.20',r,647,1,42)
    side('筹码示例  ·  低态能量为零',3,5)


def s12():
    b,c,r,p=colors()
    u=cue(2,.8)
    line(120,620,560,620,c,7);line(120,260,560,260,b,7)
    tag(210,662,'低态　0',c,300,z=42);tag(210,216,'高态',b,300,z=42)
    bracket(440,614,440,266,gold,4)
    for j in range(4):
        k=clamp(4.14*u-j)
        if k>.01:box(300,620-360*(j+k)/4.14,90,360*k/4.14-4,gold,3,a=.8)
    if u>.97:box(300,260,90,360*.14/4.14-3,gold,3,a=.8)
    tag(640,440,'4.14 zJ',gold,300,u,54)
    tag(1230,236,'1 zJ ＝ 10⁻²¹ J',ice,620,cue(5),58)
    tag(1230,380,'4.14 zJ 写成焦耳：',g.ink,600,cue(5),40)
    z=cue(5,1.)
    tag(1230,450,'0.000 000 000 000',b,620,z,46)
    tag(1230,514,'000 000 004 14',b,620,z,46)
    tag(1230,650,'后面都用 zJ',mint,600,cue(6),48)


def s13():
    b,c,r,p=colors()
    u=cue(4,.8);v=cue(5,1.)
    w=2.718281828**(-4.14/(.0138*300))
    for y,lab,q,f in ((600,'低态',c,u),(380,'高态',b,w*v)):
        line(190,y,830,y,q,5)
        tag(126,y-24,lab,q,130,z=42)
        box(200,y-96,600,88,g.sub,4,l=2,a=.3)
        if f>.01:box(200,y-96,600*f,88,q,4)
    tag(500,556,'权重 1',navy,300,u,46)
    tag(600,336,'权重小一些',b,360,v,44)
    tag(500,676,'每层只有一个状态',g.ink,600,cue(3),42)
    tag(450,206,'w ＝ exp(−ε / kT)',b,700,cue(6),58)
    tag(1230,256,'平衡时看权重',ice,600,cue(2),52)
    tag(1230,420,'能量越高，权重越小',gold,620,v,46)
    tag(1230,570,'k 是玻尔兹曼常数',g.ink,600,cue(6),42)


def s14():
    b,c,r,p=colors()
    f=m.high(300)
    tag(431,199,'300 K  ·  两段相加为总权重',g.sub)
    X=146
    w=625
    bar(X,340,w,69,1-f,c,False)
    box(X+w*(1-f),340,w*f,69,b,5,a=1)
    tag(370,294,'1',c,274)
    tag(691,294,'0.368',b,159,1)
    bracket(X,455,X+w,455,g.sub)
    tag(453,544,'0.368 / (1 + 0.368)',g.ink,635,cue(4),39)
    tag(459,639,'约 0.269',r,327,cue(5),45)
    side('除以总和',4,5)


def arrival(temp):
    val=temp
    levels(m.high(val),461,450,629,132,m.high(300))
    tag(461,176,f'单元温度  {val:.1f} K',g.sub)
    tag(442,457,f'高态净增加  {m.change(end=val)[2]:.2f} 个百分点',colors()[2],680,1,34)


def s15():
    arrival(315)
    side('左边  ·  从 300 K 算起',2,5)


def s16():
    b,c,r,p=colors()
    u=cue(1,.8);v=cue(2,.9);w=cue(4)
    for y,q in ((620,c),(300,b)):line(110,y,560,y,q,6)
    tag(160,262,'高态',b,160,z=40);tag(160,664,'低态',c,160,z=40)
    if u>.02:
        box(330,620-320*v,120,max(6,320*v),gold,4,a=.85)
        bracket(330,250,450,250,gold,3)
        tag(470,206,'多 0.00946（放大画）',gold,520,u,38)
    bracket(500,614,500,306,ice,4) if v>.3 else None
    tag(650,460,'4.14 zJ',ice,240,v,48)
    tag(390,470,'面积',navy,116,w,42)
    tag(1230,236,'4.14 × 0.00946',gold,600,cue(2),54)
    tag(1230,366,'平均吸热约 0.039 zJ',mint,620,w,54)
    tag(1230,530,'单看一次呢？',ice,600,cue(5),46)
    tag(1230,620,'要么 0，要么 4.14 zJ',b,620,cue(6),48)


def s17():
    arrival(330)
    side('右边  ·  从 300 K 算起',3,5)


def s18():
    b,c,r,p=colors()
    a=m.change()[2]
    d=m.change(end=330)[2]
    tag(451,187,'同一尺度放大高态概率增量',gold,708,z=34)
    for j,y in enumerate([337,531]):
        tag(260,y-57,['左杯 315 K','右杯 330 K'][j],ice,242,z=33)
        tag(591,y-57,f'{[a,d][j]:.4f} 个百分点',gold,412,z=38)
        bar(141,y,627,48,[a,d][j]/(2*a),gold)
    dash(768,315,768,604,gray,3)


    tag(454,675,'吸热量之比约为 1.93',g.ink,665,cue(4),37)
    side('都从 300 K 出发',2,5)


def s19():
    if g.T<next(v[0] for v in g.playing if '气体' in v[2]):
        levels(m.high(330),ref=m.high(300))
        tag(443,174,'两能级模型　·　330 K',mint,625,z=37)
        tag(1212,317,'每一条都看平衡时的概率',ice,645,z=39)
        tag(1212,508,'这里读不出升温时间',gold,673,z=44)
        return
    tag(458,187,'图 2.15　·　双原子分子转动',mint,663,z=34)
    # Bond orientation in 3D, orthogonal projection, two transverse axes.
    u=g.T*.91
    v=.57*sin(g.T*.63)
    vec=(cos(u)*cos(v),sin(v))
    vectors=[(-sin(u),0),(-cos(u)*sin(v),cos(v))]
    for j,(a,b) in enumerate(vectors):
        dash(451-216*a,417-216*b,451+216*a,417+216*b,[gold,mint][j],4)
    a,b=vec
    X,Y=451+161*a,417+161*b
    line(902-X,834-Y,X,Y,ice,19)
    for k in [-1,1]:
        x,y=451+k*161*a,417+k*161*b
        dot(x,y,45,blue)
        dot(x-14,y-16,11,ice,a=.71)
    tag(450,685,'绕两条垂直于键的轴转动',ice,718,z=36)
    tag(1212,222,'滑尺看平衡　·　不计秒数',mint,657,z=37)
    tag(1212,365,'换看气体分子',ice,649,cue(3),44)
    tag(1212,485,'平动　转动　振动',gold,658,cue(4),46)
    tag(1212,636,'热容看哪些运动能被激发',mint,664,cue(-2),37)


def s20():
    coin(453,411,1.81,.2+.11*sin(g.T),1)
    tag(453,684,'金属中的微观状态远多于两种',g.sub)
    side('真实硬币',2,5)


def s21():
    if g.T<next(v[0] for v in g.playing if '下回' in v[2]):
        temperature(True)
        return
    for x in [1041,1367]:
        beaker(x,578,.96,.65)
    a=during(-3,-1)
    probe(1044+323*a,523-151*sin(a*3.141593),.58,'？ ℃')
    tag(451,239,'下一集　·　两杯水',mint,652,z=39)
    tag(451,380,'两杯从没碰过面',ice,674,z=49)
    tag(451,531,'怎么知道一样热？',gold,657,cue(-2),42)
    closing_note()


def poster():
    coin(1185,486,1.06,.13,.67)
    levels(.4,1215,505,478,210,.2)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
