"""Episode 057 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def tank57(u):
    # Equal volumes and equal amounts. Exchange whole pairs, retaining both counts.
    f=clamp((u-.18)/.69)
    path([(99,272),(99,568),(940,568),(940,272)],GLASS,6)
    box(104,343,831,220,blue,6,a=.13)
    line(104,343,935,343,mint,4)
    for j in range(6):
        for i in range(16):
            rx=i%8
            side=i//8
            # Four pair exchanges in each row, no alternating pattern.
            sel=rx in ((0,1,3,6),(2,3,6,7),(0,4,5,6),(0,2,4,7),(1,4,5,7),(1,2,3,5))[j]
            stop=rx+8*(1-side if sel else side)
            ph=ease((f-.31*((3*rx+5*j)%7)/6)/.69) if sel else f
            y=367+35*j+4*sin(1.5*g.T+1.8*i+2*j)
            X=134+51.5*mix(i,stop,ph)+5*cos(g.T+i*j+j)
            if sel:y+=(1-2*side)*8*sin(pi*ph)
            dot(X,y,9,GRAPE if side else blue)
    lift=clamp(u/.18)
    line(520,211,520,563-358*lift,PAPER,11,clamp(4-4*lift))
    box(483,208,74,14,PAPER,7,a=1-lift)
    for j in range(7):line(948,343+36*j,989-12*(j%2),343+36*j,ice,3)
    tag(305,277,'共用蓝液　0.5 mol',blue,380,z=42)
    tag(732,277,'共用紫液　0.5 mol',GRAPE,380,z=42)


def trial57(end=False):
    tag(803,145,'恒温恒压　·　只做体积功　·　理想模型',ice,1428,z=44)
    tank57(during(1,3))
    therm(1098,507,238,298,296,300,ticks=4,labels=False)
    tag(1319,259,'抽开前　　混匀后',gray,408,z=37)
    tag(1320,340,'298 K　　 298 K',ice,418,z=42)
    tag(1320,422,'液位　　　相同',mint,439,z=42)
    tag(1320,508,'混合热　　0 J',gold,425,z=45)
    if end:
        tag(803,662,'混合熵增加　→　整槽自由能降低约 1.72 kJ',mint,1484,cue(3),48)
    else:
        tag(803,662,'不放热，为什么也会自己混匀？',gold,1452,z=54)


def s01():
    trial57()


def s02():
    tag(804,145,'重新装槽　·　两种液体都能挥发',ice,1410,z=47)
    tank57(0)
    box(1042,245,470,324,PAPER,16)
    for i,t in enumerate(['上册　§4.7','理想液态混合物','246–250 页']):
        tag(1277,318+i*91,t,TEAL if i==1 else navy,432,z=49 if i==1 else 42)
    tag(800,671,'颜色仅区分两种分子　·　同温同压',mint,1428,z=42)


def s03():
    tag(798,148,'恒温槽　·　恒压　·　只做体积功',ice,1417,z=45)
    tank57(during(1,2))
    for i,t in enumerate(['温度','交换的热量']):
        tag(1273,233+i*201,t,ice,463,z=39)
        display(1273,325+i*201,['298 K','0 J'][i],325,92)
    tag(805,672,'恒压热 ＝ 混合焓 ＝ 0 J',gold,1447,cue(3),52)


def s04():
    tag(795,149,'相同大小　·　相邻分子间作用相近',ice,1434,z=46)
    u=during(1,2)
    for j in range(2):
        x=411+772*j
        for i in range(6):
            a=i*pi/3+.04*sin(g.T+i)
            X=x+141*cos(a)
            Y=391+141*sin(a)
            line(x,391,X,Y,gray,5,.62)
            dot(X,Y,42,GRAPE if j else blue)
            dot(X-12,Y-16,11,PAPER,a=.44)
    for j in range(2):
        X=mix(411+772*j,1183-772*j,u)
        Y=391+(1-2*j)*56*sin(pi*u)
        dot(X,Y,42,GRAPE if j else blue)
        dot(X,Y,54,gold if j==0 else ice,5)
    tag(791,685,'理想模型　·　交换位置不改变混合焓和总体积',mint,1472,cue(2),42)


def seats57(x,y,pattern,step):
    for j,c in enumerate(pattern):
        X=x+(j-1.5)*step
        dot(X,y,.4*step,gray,3)
        dot(X,y,.29*step,blue if c=='B' else GRAPE)
    dash(x,y-step*.46,x,y+step*.46,ice)


def s05():
    tag(807,145,'四个位置　·　按颜色计数',ice,1387,z=48)
    seats57(802,373,'BBPP',173)
    line(802,243,802,493,gold,8,1-cue(4))
    for i in range(4):tag(542+173*i,510,str(i+1),gray,123,cue(4),40)
    tag(397,564,'左边 1、2',ice,385,z=43)
    tag(1188,564,'右边 3、4',ice,385,z=43)
    tag(800,688,'拿走限制，随便挑两席放蓝色　·　有几种？',gold,1471,cue(2),47)


def s06():
    tag(805,153,'四个位置选两个放蓝色　·　共 6 种',ice,1462,z=46)
    for i,p in enumerate(['BPBP','PBBP','BPPB','PBPB','BBPP','PPBB']):
        X=288+501*(i%3)
        Y=323+168*(i//3)
        j=i<4
        box(X-185,Y-68,370,136,mint if j else gray,19,4,cue(2))
        seats57(X,Y,p,78)
    tag(795,620,'两边各半 4 种　·　同色分居 2 种',mint,1448,cue(2),43)
    tag(795,709,'可达微观排列增多　·　混合熵增加',ice,1406,cue(-2),39)


def s07():
    tag(799,148,'回到瓶顶　·　同温　·　只数蓝色蒸气',ice,1448,z=46)
    for j,x in enumerate([414,1162]):
        box(x-244,244,488,265,GLASS,21,5)
        box(x-239,384,478,120,blue,17,a=.19)
        for i in range(16):
            X=x-190+54*(i%8)+4*cos(i+g.T)
            dot(X,417+54*(i//8)+5*sin(i+g.T),13,GRAPE if j and i%2 else blue)
            if not j or i%2==0:
                dot(X,280+61*(i//8)+11*sin(i+g.T*1.6),11,blue)
        box(x-239,549,478,36,gray,4,a=.18)
        box(x-239,549,478/(1+j),36,blue,4)
        tag(x,640,['纯蓝液　分压 p*','各半　分压 0.5 p*'][j],ice,692,z=43)
    tag(800,720,'只画蓝色蒸气　·　气相近似理想',mint,1459,z=38)


def s08():
    tag(807,148,'每种分压都除以各自纯液的蒸气压',ice,1466,z=44)
    u=during(1,3)
    xy=graph(195,607,635,367,[(0,'0'),(.5,'0.5'),(1,'1')],[(0,'0'),(.5,'0.5'),(1,'1')],fs=35)
    tag(290,199,'相对分压',ice,474,z=37)
    tag(512,694,'蓝色的液相摩尔分数',ice,725,z=40)
    for i,q in enumerate([blue,GRAPE]):
        curve(xy,lambda v:1-v if i else v,0,1,q,4,.28)
        curve(xy,lambda v:1-v if i else v,0,u,q,7)
        point(*xy(u,1-u if i else u),q)
        tag(1182,293+129*i,['蓝色　比值 ＝ x','紫色　比值 ＝ 1 − x'][i],q,650,z=45)
    tag(1184,555,'全程服从拉乌尔定律',ice,663,cue(-2),41)
    tag(1184,664,'理想液态混合物',gold,640,cue(-1),53)


def s09():
    tag(798,148,'相平衡　·　同温　·　蓝色组分 B',ice,1457,z=47)
    for j,x in enumerate([406,1174]):
        box(x-286,246,572,313,GLASS,20,4)
        box(x-279,404,558,149,blue,14,a=.23)
        tag(x,318,['纯态上方　p*','各半时　0.5 p*'][j],ice,556,z=41)
        tag(x,481,'气、液中 B 的化学势相等',blue,538,z=39)
        arr(x-34,369,x-34,437,mint,5)
        arr(x+34,437,x+34,369,mint,5)
    tag(793,633,'理想蒸气　·　分压之比 ＝ 0.5',gold,1410,cue(2),43)
    tag(807,713,'忽略纯液的小压力修正',gray,1384,z=37)


def mu57(x):
    x=round(x,2)
    tag(794,145,'蓝色组分　·　以同温同压纯液为参照',ice,1439,z=46)
    xy=graph(196,592,605,337,[(0,'0'),(.5,'0.5'),(1,'1')],[(-6,'−6'),(-3,'−3'),(0,'0')],yi=-6,yf=0,fs=36)
    tag(365,207,'化学势差 / (kJ/mol)',mint,607,z=39)
    tag(496,686,'液相摩尔分数 x',ice,658,z=41)
    curve(xy,lambda X:m.potential(X)/1000,.09,1,blue,6)
    guides(xy,x,m.potential(x)/1000,gold)
    tag(1177,294,'化学势差 ＝ RT ln x',ice,682,z=44)
    tag(1177,406,'298 K',mint,661,z=44)
    tag(1177,523,f'x ＝ {x:.2f}',blue,659,z=46)
    tag(1177,632,f'{m.potential(x)/1000:.2f} kJ/mol',gold,684,z=49)


def s10():
    mu57(1-.5*during(-2,-2))


def s11():
    mu57(.5)
    a=cue(3)
    tag(1148,210,'各半　·　紫色降低相同',GRAPE,741,a,39)
    for j,q in enumerate([blue,GRAPE]):
        box(951,710+27*j,442*cue(2+j),13,q,6)


def s12():
    tag(804,147,'各自的化学势差 × 各自用量　·　298 K',ice,1454,z=45)
    for j,q in enumerate([blue,GRAPE]):
        y=264+145*j
        tag(222,y,['蓝液','紫液'][j],q,263,z=48)
        tag(730,y,'−1.72 kJ/mol × 0.5 mol',ice,703,z=49)
        tag(1284,y,'≈ −0.86 kJ',q,433,cue(2,.45,.52),46)
        box(296+501*j,516,497*cue(2),48,q,7)
    tag(790,675,'整槽 1 mol　·　混合自由能约 −1.72 kJ',gold,1458,cue(3,.45,.55),50)


def s13():
    tag(809,150,'另换一槽　·　298 K　·　每槽 1 mol',ice,1488,z=44)
    for i,x in enumerate([426,1157]):
        tag(x,231,['蓝液 50%','蓝液 1%'][i],blue,604,z=44)
        for j in range(100):
            val=blue if (j%2==0 if not i else j==0) else GRAPE
            dot(x-186+41*(j%10),300+30*(j//10)+2*sin(g.T+j),10,val)
        tag(x,657,['整槽约 −1717 J','整槽　？'][i],gold,632,z=49)


def s14():
    tag(800,154,'蓝液占 1%　·　298 K　·　总量 1 mol',ice,1467,z=43)
    for i,x in enumerate([188,600,1000,1352]):
        tag(x,253,['组分','化学势差','用量','贡献'][i],gray,375,z=38)
    for i,q in enumerate([blue,GRAPE]):
        a=1 if not i else cue(3,.59,.64)
        for x,v in zip([188,600,1000,1352],(['蓝','−11.41 kJ/mol','0.01 mol','−114 J'],['紫','−24.9 J/mol','0.99 mol','−24.7 J'])[i]):
            tag(x,355+126*i,v,q,414,a,45)
    line(97,568,1503,568,gray,2)
    for i,(q,z) in enumerate([(blue,114.0964),(GRAPE,24.6514)]):
        box(1017+i*418,552,379*z/114.0964*cue(i+2),10,q,4)
    tag(790,667,'整槽混合自由能 ≈ −139 J',gold,1395,cue(-1,.47,.62),55)


def chart57(mode):
    mol=mode>=3
    h=mode==4
    tag(792,142,['把各槽终点搬到图上','表 4.2　·　蓝、紫互换','温度 × 混合熵和自由能符号相反','图 4.4　·　二元理想液态混合物','图 4.5　·　氯仿与丙酮'][mode]+('　·　定性比较' if h else '　·　298 K'),ice,1458,z=44)
    tag(533,210,'每摩尔变化　·　定性示意' if h else '每摩尔混合物 / (J/mol)' if mol else '整槽 1 mol　·　ΔH、TΔS、ΔG / J' if mode==2 else '整槽混合自由能 / J　·　1 mol',mint,902,z=39)
    xy=graph(215,615,702,366,[(0,'0'),(.1,'0.1'),(.5,'0.5'),(.9,'0.9'),(1,'1')],([(0,'0')] if h else [(-2000,'−2000'),(-1000,'−1000'),(0,'0'),(1000,'1000'),(2000,'2000')]),yi=-2000,yf=2000,fs=32)
    tag(561,712,'丙酮的摩尔分数' if h else '蓝色组分的摩尔分数',ice,744,z=40)
    def G(x):return m.mixing(x)[1]
    def H(x):return -1530*4*x*(1-x) if h else 0.
    def TS(x):return -G(x)-1360*4*x*(1-x) if h else -G(x)
    def dg(x):return H(x)-TS(x)
    line(*xy(0,0),*xy(1,0),gray,3)
    if mode<2:
        values=[.01,.5,.1] if not mode else [.1,.5,.9,0,1]
        for v in values:
            guides(xy,v,G(v),gold)
        if mode:
            u=during(2,-1)
            curve(xy,G,0,u,blue,5)
            for i in range(11):
                if i/10<=u:point(*xy(i/10,G(i/10)),blue,7)
            values=[.1,.9,0.,1.]
        for i,x in enumerate(values):
            tag(1233,272+104*i,f'{x:.2f}　　{G(x) or 0:.0f} J'.replace('-','−'),gold if x in (.1,.9) else ice,551,z=43)
        tag(1233,697,'横轴表示配比',mint,579,z=40)
    else:
        q=during(3,5) if mode==2 else 1
        if h:curve(xy,G,0,1,gray,3,.75,dotted=True)
        curve(xy,dg,0,1,blue,6)
        curve(xy,H,0,1,GRAPE,5)
        curve(xy,TS,0,q,gold,6)
        for i,(y,msg,c) in enumerate([(289,'温度 × 混合熵',gold),(425,'混合焓',GRAPE),(558,'混合自由能',blue)]):
            tag(1238,y,msg,c,583,z=44)
            if h and i==1:
                at=.12+.76*during(3,-1)
                point(*xy(at,H(at)),GRAPE,10)
            if mode==3:
                tag(1238,y+56,['＋1717 J/mol','0 J/mol','−1717 J/mol'][i],c,585,z=41)
                point(*xy(.5,[TS(.5),0,dg(.5)][i]),c,9)
        if mode==2:tag(1238,683,'ΔG ＝ ΔH − TΔS',ice,578,z=40)
        if mode==3:
            dash(*xy(.5,TS(.5)),*xy(.5,dg(.5)),ice)
            tag(1238,705,'右栏读中点　·　两侧看光点',gray,630,z=36)
            for sign in (-1,1):
                v=.5+.45*sign*during(-2,-1)
                for f,c in [(dg,blue),(TS,gold)]:
                    dot(*xy(v,f(v)),14,c,4)
        if h:
            tag(1236,667,'虚线为理想混合自由能',gray,592,z=38)


def s15():
    chart57(0)


def s16():
    chart57(1)


def s17():
    chart57(2)


def s18():
    chart57(3)


def s19():
    chart57(4)


def s20():
    trial57(True)


def s21():
    tag(795,148,'下一集　·　换成稀水溶液',ice,1452,z=46)
    for i,x in enumerate([302,799,1298]):
        y=516-70*(2**i)
        line(x-169,217,x-169,518,GLASS,4)
        line(x+169,217,x+169,518,GLASS,4)
        line(x-169,518,x+169,518,GLASS,4)
        box(x-166,y,332,516-y,blue,5,a=.25)
        for j in range(6):
            dot(x-131+52*j,y+(.27+.16*(j%3))*(512-y)+5*sin(j+g.T),11,blue)
        tag(x,580,['浓度 c','浓度 c / 2','浓度 c / 4'][i],mint,476,z=41)
    closing_note()


def poster():
    with layer(834,129,.7):
        tank57(.53)
    tag(1198,686,'298 K　·　0 J',gold,681,z=60)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
