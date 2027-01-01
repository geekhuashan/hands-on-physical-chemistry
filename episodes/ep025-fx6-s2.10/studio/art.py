"""Episode 025 · original animation. Render from the episode folder."""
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

def graph(*a,fs=30,**k):
    """Shared axes, with tick labels large enough to read on a phone."""
    return gasboard.graph(*a,fs=max(30,fs),**k)


def therm(x,y,h,level,lo=0,hi=100,q=None,ticks=5,labels=True):
    """Shared thermometer, with larger tick labels."""
    thermal.therm(x,y,h,level,lo,hi,q,ticks,False)
    for k in range(ticks+1) if labels else ():
        txt(x+48,y-h*k/ticks,f'{mix(lo,hi,k/ticks):g}',30,g.sub,-1)


def plug(x=453,y=424,insulate=True):
    with layer(x,y):
        for d in (-1,1):
            box(-338,d*67-9,676,18,sheen(-338,676),4)
            if insulate:
                box(-338,d*93-12,676,24,'9c683a',4)
                for j in range(34):
                    line(-336+19.4*j,d*93-9,-323+19.4*j,d*93+9,'ecbd79',3)
        for j in (0,1):
            X=-335+365*j
            box(X,-57,305,114,[blue,mint][j],a=.15)
            for z in range(21 if not j else 10):
                r=(z*0.408+g.T*(.12+.1*j))%1
                dot(X+12+r*276,37*sin(z*17+r*4),5,[blue,mint][j])
        box(-29,-65,58,130,gray,5)
        for j in range(8):
            for i in range(3):
                dot(-17+17*i,-53+j*15,5,navy)
        for X in [-278,64]:
            flow(X,21,X+210,21,ice,1,4,2)


def two_gases(use=True):
    tag(459,184,'入口　298.15 K　·　5 MPa',mint,700,z=36)
    for j,gas in enumerate(['Nitrogen','Hydrogen']):
        y=331+218*j
        q=[blue,gold][j]
        with layer(x=394,y=y,scale=.46):
            plug(0,0)
        tag(164,y,['氮气','氢气'][j],ice,131,z=35)
        tag(690,y-22,f'{m.temperature(gas,.1):.2f} K',q,269,z=38)
        tag(690,y+33,['−9.98 K','+1.53 K'][j],q,263,z=33)
    tag(448,684,'出口 0.1 MPa　·　CoolProp HEOS 等焓',gray,744,z=32)
    tag(1213,265,'同温　同压　分开节流',mint,636,z=40)
    tag(1213,400,'氮气降温　氢气升温',ice,650,z=47)
    tag(1213,548,'各自等焓　斜率相反' if not use else '降压相同，为什么？',gold,639,cue(2),45)


def s01():
    two_gases()


def s02():
    a=round((5-4.9*during(2,4))*10)/10
    tag(452,203,'各自从 298.15 K 出发',ice,623,z=41)
    tag(1212,702,'CoolProp HEOS　·　等焓计算',gray,649,z=32)
    line(193,436,732,436,mint,5)
    for p in [.1,1,2,3,4,5]:
        x=182+110*p
        line(x,425,x,447,ice,4)
        tag(x,492,str(p),gray,81,z=28)
    arr(726,336,198,336,gold,4)
    tag(455,275,'向左降压',gold,480,z=31)
    point(182+110*a,436,gold,13)
    tag(456,617,f'当前绝压　{a:.1f} MPa',mint,688,z=42)
    tag(1211,210,'5.0 → 0.1 MPa',ice,636,z=47)
    for j,gas in enumerate(['Nitrogen','Hydrogen']):
        label=['氮气','氢气'][j]
        tag(1211,346+126*j,f'{label}　{m.temperature(gas,a):.2f} K',[blue,gold][j],625,z=48)
    tag(1211,625,'同样的压降，为什么？',mint,647,cue(-2),41)


def s03():
    plug(451,495)
    for x,lab in [(223,'高压'),(679,'低压')]:
        line(x,258,x,459,ice,14)
        line(x,299,x,459,gold,6)
        dot(x,464,13,gold)
        tag(x,205,lab,ice,192,z=34)
    tag(448,660,'图 2.8　·　多孔塞节流',mint,584,z=34)
    tag(1208,201,'1852 年',gold,493,z=44)
    tag(1208,323,'焦耳　·　汤姆孙',ice,642,z=52)
    tag(1208,450,'稳定流动　两端测温',mint,620,cue(3),41)
    with layer(opacity=cue(2)):
        box(910,530,599,160,PAPER,13)
        tag(1208,587,'§2.10　上册第 100–105 页',navy,561,z=33)
        tag(1208,645,'焦耳–汤姆孙效应',navy,558,z=40)


def s04():
    plug()
    for x,label in [(266,'入口'),(640,'出口')]:
        dash(x,244,x,594,gold,4,cue(2))
        tag(x,202,label,gold,189,cue(1))
    bracket(266,621,640,621,mint)
    tag(451,689,'固定的控制空间',mint,525,cue(3))
    side('质量流率相同',4,3)


def s05():
    b,c,r,p=colors()
    a=during(1,4)
    x=217+235*a
    box(126,303,657,214,b,a=.13)
    line(126,303,786,303,g.sub,6)
    line(126,517,786,517,g.sub,6)
    box(x,304,146,212,c,a=.42)
    box(x-21,308,21,205,sheen(x-21,21),5)
    tag(x+72,413,'1 kg',g.ink,108)
    flow(x-151,412,x-26,412,r,cue(1))
    flow(x+157,412,x+283,412,r,cue(2))
    bracket(218,575,x,575,c)
    tag(441,644,'压力推动同一份流体',g.sub)
    side('管口也有功',3,-1)


def s06():
    b,c,r,p=colors()
    entries([('比内能','u　kJ/kg',b,2),('比体积','ν　m³/kg',c,3),('压强项','pν　kJ/kg',r,4)])
    tag(440,685,'p 取 kPa，1 kPa · m³ = 1 kJ',g.sub,656,z=27)
    side('都按单位质量来算',4,5)


def s07():
    plug()
    for k,label in enumerate(['近似绝热','无轴功','动能、位能差小']):
        tag(220+217*k,177,label,mint,207,cue(k+2),25)
    side('选择入口和出口',3,5)


def s08():
    b,c,r,p=colors()
    tag(437,211,'速度箭头示意',g.ink,487)
    for d in [-1,1]:
        path([(113,421+d*112),(275,421+d*112),(352,421+d*35),
              (549,421+d*35),(626,421+d*112),(798,421+d*112)],b,6)
    for j,x in enumerate([134,359,654]):
        L=[94,172,94+84*cue(8)][j]
        flow(x,421,x+L,421,c,cue(1))
    for x,label in [(229,'入口'),(704,'出口')]:
        dash(x,268,x,556,r,3,cue(3))
        tag(x,637,label,r,186,cue(4))
    if g.T>=g.playing[7][0]:
        tag(1214,253,'换条件　·　出口高速',gold,615,z=43)
        tag(1214,387,'两端速度差大',ice,620,z=51)
        tag(1214,532,'保留动能变化项',mint,652,cue(9),44)
    else:
        side('流速平方差看哪儿？',4,6)


def s09():
    b,c,r,p=colors()
    u=during(2,4)
    for j,label in enumerate(['入口','出口']):
        y=303+210*j
        a=30+10*u*j
        X=233+(240-a)*2.3
        tag(150,y+33,label,g.ink,147)
        box(233,y,X-233,66,b,6)
        box(X,y,785-X,66,r,6)
        tag(456,y+33,f'u = {240-a:.0f}',PAPER,273)
        tag(X+21,y-45,f'pν = {a:.0f}',r,171)
    tag(440,679,'另举算例　·　合计 240 kJ/kg',g.sub,666)
    side('稳态收支',3,5)


def s10():
    plug()
    tag(191,202,'高压力',blue,211)
    tag(702,202,'低压力',gold,211,cue(2))
    side('节流降压',2,6)


def s11():
    b,c,r,p=colors()
    for j,x in enumerate([241,617]):
        therm(x-60,535,258,300,280,320,b,4)
        tag(x,642,['降压前','降压后'][j],g.ink,221)
    dash(266,406,505,406,c)
    tag(416,192,'理想气体　·　同一比焓　·　温度 / K',g.ink,715,1,33)
    side('温度由比焓确定',3,5)


def inversion(example):
    b,c,r,p=colors()
    xy=graph(158,595,638,323,[],[],'压强　p','温度　T',0,1,0,1)
    f=lambda x:.82-2.45*(x-.51)**2
    curve(xy,f,.02,.51,b,5)
    curve(xy,f,.51,.99,r,5)
    point(*xy(.51,.82),c)
    tag(453,190,'图 2.9　等焓线　·　向左降压',g.sub,616)
    if example:
        for j,x in enumerate([.38,.94]):
            v=x-.26*during(j+2,j+2)
            point(*xy(v,f(v)),[b,r][j],11)
            arr(*xy(x,f(x)),*xy(x-.25,f(x-.25)),[b,r][j],3)
        tag(452,713,'左半段降温　·　右半段升温',g.sub,615,cue(3))
    else:
        x=.9-.78*during(2,4)
        q=4.9*(.51-x)
        X,Y=xy(x,f(x))
        line(X-68,Y+q*34,X+68,Y-q*34,c,5)
        point(X,Y,c)


def s12():
    inversion(False)
    tag(1210,201,'单相真实气体',mint,609,z=36)
    tag(1210,312,'等焓线上取斜率',ice,630,cue(2),45)
    tag(1210,451,'μ = (∂T/∂p)ₕ',gold,618,cue(4),55)
    tag(1210,586,'焦耳–汤姆孙系数',ice,632,cue(-1,.36,.41),43)


def s13():
    inversion(True)
    side('只看局部的温度变化',2,5)


def ruler(p,y,bars=False):
    b,c,r,pl=colors()
    temp,l,v,f,mass=m.outlet(p)
    X=lambda val:125+(val-180)*3
    x1,Xh,x2=X(l),X(240),X(v)
    tag(459,y-126,f'{p:.0f} kPa　·　{temp+0:.0f} ℃',g.ink,572)
    line(x1,y,x2,y,b,12)
    line(x1,y,Xh,y,r,12)
    for x,val,q in [(x1,l,b),(Xh,240,r),(x2,v,b)]:
        point(x,y,q)
        tag(x,y-52,f'{val:.0f}',q,91,z=26)
    if bars:
        bracket(x1,y+45,Xh,y+45,r)
        tag(454,y+81,f'{240-l:.0f} / {v-l:.0f}  ≈  {100*f:.1f}%',g.ink,607,z=34)


def s14():
    # Smooth schematic isenthalps with zero slope at the inversion boundary.
    # dT/dp ~ pinv(T)-p (in scaled coordinates); integrate while p grows.
    xy=graph(158,612,627,358,[],[],'压强　p','温度　T',0,1,0,1)
    boundary=lambda t:.8-4*(t-.5)**2
    for j in range(7):
        T=.06+.145*j
        pts=[]
        slope=None
        for i in range(101):
            P=i/100
            if .01<T<.99:
                pts.append(xy(P,T))
            now=boundary(T)-P
            if slope is not None and slope*now<=0 and .06<T<.94:
                dot(*xy(P,T),8,mint,a=cue(2,.45,-j*.1))
            slope=now
            T+=.005*now
        path(pts,gray,2.5,.86 if j==2 else .53*cue(1,.5,-j*.25))
    a=during(2,3)
    if a>.01:
        ys=[.055+.89*a*i/70 for i in range(71)]
        path([xy(boundary(z),z) for z in ys],mint,6)
    tag(443,177,'图 2.10　·　转化曲线示意',mint,671,z=35)
    for xc,yc in [(374,458),(718,302)]:
        box(xc-74,yc-26,148,53,navy,8,a=cue(4))
    tag(374,458,'μ > 0',blue,209,cue(4),39)
    tag(718,302,'μ < 0',gold,183,cue(4),34)
    tag(1209,203,'沿等焓线降压',ice,618,z=39)
    tag(1209,326,'分界　μ = 0',mint,602,cue(3),44)
    tag(1209,430,'内侧　降温',blue,602,cue(4),43)
    tag(1209,536,'外侧　升温',gold,602,cue(4),43)
    tag(1209,651,'一张图只代表一种物质',gray,635,cue(-2),32)


def real_curves(both=False):
    xy=graph(174,590,612,323,[(.1,'0.1'),(2.5,'2.5'),(5,'5')],[(288,'288'),(293,'293'),(298.15,'298.15'),(300,'300')],'绝压 / MPa','温度 / K',0,5.18,287,301,fs=23)
    tag(473,184,'等焓　·　5 MPa → 0.1 MPa',mint,655,z=36)
    p=round((5-4.9*during(1,2))*10)/10
    for j,gas in enumerate(['Nitrogen','Hydrogen'] if both else ['Nitrogen']):
        q=[blue,gold][j]
        a=p if j==int(both) else .1
        linepts=[xy((i+1)/10,t) for i,t in enumerate(m.ISENTHALP[gas])]
        path(linepts,q,3,.37)
        path(linepts[int(round(a*10))-1:],q,5)
        point(*xy(a,m.temperature(gas,a)),q,10)
    arr(697,526,432,526,mint,4)
    tag(565,565,'降压方向',mint,228,z=31)
    tag(1220,204,'氢气　·　负斜率' if both else '氮气　·　正斜率',ice,627,z=39)
    tag(1220,322,'入口　298.15 K',mint,641,z=38)
    tag(1220,436,'出口　299.68 K' if both else '出口　288.17 K',gold if both else blue,628,z=49)
    tag(1220,554,'升高 1.53 K' if both else '降低 9.98 K',ice,509,cue(-2),44)
    tag(1220,667,'CoolProp HEOS　·　等焓计算',gray,657,z=30)


def s15():
    real_curves()


def s16():
    real_curves(True)


def s17():
    xy=graph(167,596,602,320,[],[(.51,'RT')],'压强　p','pVₘ',0,1,0,1)
    tag(442,193,'图 2.11　·　273.15 K　趋势示意',ice,691,z=33)
    dash(*xy(0,.51),*xy(1,.51),gray)
    curve(xy,lambda z:.51+.34*z,0,max(.002,.88*during(3,4)),gold,5)
    curve(xy,lambda z:.51-1.3*z+1.52*z*z,0,max(.002,.92*during(4,5)),blue,5)
    tag(748,321,'氢气',gold,124,cue(4),31)
    tag(540,558,'甲烷',blue,164,cue(4),31)
    tag(1204,219,'现在比同一温度',mint,613,z=43)
    tag(1204,368,'理想气体　pVₘ = RT',ice,623,cue(2),43)
    tag(1204,494,'真实气体　pVₘ 随 p 变',gold,641,cue(3),39)
    tag(1204,641,'这张图不沿等焓线',gray,600,cue(4),32)


def s18():
    a=during(1,3)
    tag(445,188,'恒温膨胀　·　范德华模型',mint,703,z=38)
    w=366+a*291
    box(126,260,w,266,blue,a=.1)
    box(126,260,w,266,ice,8,4)
    for j in range(4):
        for k in range(3):
            x=178+j*(w-104)/3
            y=316+k*78+5*sin(g.T+1.3*j+k)
            dot(x,y,16,blue)
            dot(x-6,y-6,5,ice)
            if j<3:
                dx=(w-104)/6
                arr(x+19,y,x+dx*.86,y,gold,2)
                arr(x+dx*2-19,y,x+dx*1.14,y,gold,2)
    tag(450,612,'克服吸引作用　内能增加',gold,690,cue(2),36)
    tag(1212,208,'等温时，内能也可变',ice,619,z=39)
    tag(1212,337,'ΔH = ΔU + Δ(pV)',gold,610,cue(3),50)
    tag(1212,470,'再看节流　ΔH ≈ 0',mint,614,cue(4),42)
    tag(1212,608,'温度可能随之调整',ice,611,cue(-1),42)


def s19():
    ruler(200,432)
    tag(206,557,'饱和液',blue,194,z=32)
    tag(745,557,'饱和气',blue,174,z=32)
    tag(442,656,'比焓 / (kJ/kg)　·　教学值',gray,668,z=33)
    side('制冷剂　·　两相平衡',3,2)


def s20():
    if g.T < g.playing[-2][0]:
        ruler(200,427,True)
        tag(438,638,'比焓 / (kJ/kg)　·　教学值',gray,643,z=33)
        tag(1209,239,'比焓为 240 kJ/kg',ice,643,z=43)
        tag(1209,394,'53 ÷ 206 ≈ 25.7%',gold,631,cue(2),48)
        tag(1209,542,'约四分之一是蒸气',mint,625,cue(4),38)
    else:
        evaporator()


def s21():
    if g.T < g.playing[5][0]:
        two_gases(False)
    else:
        beaker(1180,580,1.28,.66,during(7,-1))
        tag(450,220,'下一集　·　醋里加小苏打',mint,682,z=40)
        tag(450,391,'小苏打加倍',ice,669,cue(7),51)
        tag(450,506,'气泡也加倍吗？',gold,670,cue(-2),52)
        closing_note()


def poster():
    plug(1180,430)
    tag(1186,222,'298.15 K　·　5 MPa',mint,624,z=46)
    tag(1186,662,'氮气降温　氢气升温',ice,597,z=44)


def evaporator():
    tag(458,176,'蒸发器  ·  低压混合物沿管路流动',mint,694,1)
    pipe=[(124,273),(688,273),(709,283),(719,303),(709,323),(688,333),(231,333),
          (210,343),(200,363),(210,383),(231,393),(786,393)]
    path(pipe,'3b7184',46)
    path(pipe,'a4d7d8',37)
    path(pipe,'29899f',30)
    for j in range(3):
        for i in range(18):
            t=(i/18+.14*g.T)%1
            x=(140+t*534 if j==0 else 680-446*t if j==1 else 240+530*t)
            y=273+60*j+3*sin(7*i+2*g.T)
            rad=2+(i*17%5)+j*1.8*1
            dot(x,y,rad,ice,1.8)
        flow(299+149*j,557,299+149*j,432,gold,1)
    box(267,575,380,85,grad(267,0,647,0,'62818c','cee6e7','3d687c'),19)
    box(247,569,420,24,mint,10)
    box(401,572,109,29,'3d687c',4)
    tag(451,706,'饭盒周围的热传给制冷剂',gold,612,1)
    tag(1212,235,'蒸发器入口',mint,615,z=41)
    tag(1212,375,'蒸气质量占 25.7%',gold,637,z=47)
    tag(1212,507,'沿管吸热　继续汽化',ice,636,z=42)
    tag(1212,640,'蒸气质量占比上升',mint,628,cue(-1),36)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
