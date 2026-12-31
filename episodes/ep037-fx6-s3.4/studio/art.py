"""Episode 037 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def bench(final=False):
    u=1 if final else during(1,1)
    a=2*pi*u
    xc=544+61*cos(a)
    yc=404+61*sin(a)
    x=xc-sqrt(245**2-(yc-404)**2)
    box(117,296,297,216,blue,12,a=.17)
    gas(122,308,x-142,192,28,r=6)
    line(x,297,x,511,ALLOY,17)
    tag(253,236,'气体',mint,225,z=36)
    line(x,404,xc,yc,ALLOY,13)
    ellipse(544,404,95,95,mint,7)
    dot(xc,yc,13,gold)
    dot(544,404,14,ALLOY)
    line(635,402,736,402,gray,6)
    ellipse(736,402,24,24,ALLOY,6)
    y=645-u*138
    line(760,402,760,y-60,gold,4)
    dash(679,645,839,645,gray,3)
    brass(759,y,.78)
    tag(383,635,'可逆卡诺循环　·　示意',ice,552,z=32)


def s01():
    bench()
    side('一整圈之后',-4,-2)


def s02():
    tag(443,167,'热量　/　J　·　气体收热为正',mint,719,z=37)
    for j,(a,q) in enumerate([(600,gold),(-300,blue),(300,mint)]):
        y=299+154*j
        with layer(opacity=int(g.T>=g.playing[[1,3,5][j]][0])):
            x=353
            box(min(x,x+a*.63),y,abs(a)*.63,52,q,3)
            tag(x+a*.31,y-37,f'{a:+} J',q,223,z=38)
    line(353,248,353,687,ice,3)
    side('取热机向外做功为正',3,6)


def cycle(signed=False,full=False):
    pts=[(287,294),(616,294),(616,554),(287,554)]
    for j,q in enumerate([gold,ice,blue,ice]):
        x,y=pts[j]
        X,Y=pts[(j+1)%4]
        focus=([0] if g.i==4 and g.T<g.playing[3][0] else [2] if g.i in [4,5] else [1,3] if g.i==6 and g.T<g.playing[2][0] else [0,2])
        flow(x,y,X,Y,q,1,11 if j in focus else 3)
    tag(458,171,'热源 600 K',gold,438,z=36)
    tag(455,674,'热源 300 K',blue,469,z=36)
    for j,q in enumerate([gold,blue]):
        y=238 if j==0 else 611
        title=['+600 J','−300 J'][j]
        if full:title=['+1 J/K','−1 J/K'][j]
        tag(452,y,title,q,410,z=39)
    for x in [183,727]:
        tag(x,424,'0 J/K' if full else '绝热',ice,162,z=33)
    tag(449,423,'沿箭头走一圈',mint,281,z=35)


def s03():
    cycle()
    side('气体可逆地换热',1,-2)


def s04():
    cycle(True)
    if g.T<g.playing[3][0]:
        tag(1193,260,'用绝对温度',mint,664,z=42)
        tag(1193,391,'+600 J ÷ 600 K',gold,680,z=56)
        tag(1193,530,'高温段 +1 J/K',ice,674,int(g.T>=g.playing[2][0]),43)
    else:
        tag(1193,243,'高温段 +1 J/K',gold,653,z=38)
        tag(1193,382,'换到 300 K 的冷端',ice,667,z=45)
        tag(1193,524,'放热 −300 J',blue,639,z=55)


def s05():
    cycle(True)
    tag(1203,243,'−300 J ÷ 300 K',blue,656,z=52)
    tag(1203,366,'低温段 −1 J/K',ice,665,int(g.T>=g.playing[1][0]),45)
    tag(1203,541,'(+1 − 1) J/K = 0 J/K',mint,668,int(g.T>=g.playing[2][0]),47)


def s06():
    cycle(full=True)
    side('同一个循环，两种和',1,3)


def axes():
    arr(146,690,815,690,gray,4)
    arr(146,690,146,169,gray,4)
    tag(115,171,'p',ice,57,z=38)
    tag(800,733,'V',ice,64,z=38)
    tag(340,730,'示意　·　只做体积功',gray,462,z=32)


def contour(s,z):
    return (449+1735*(exp(s-2.5*z)-1),443-1236*(exp(3.5*z-s)-1))


def outer(s,sign):
    return .32*s+.029*sign*sqrt(max(0,1-(s/.34)**2))


def ringpath():
    pp=[contour(.34*cos(a*pi/150),.32*.34*cos(a*pi/150)+.029*sin(a*pi/150)) for a in range(301)]
    path(pp,mint,5)
    return pp


def s07():
    axes()
    pp=ringpath()
    j=150-round(during(1,-1)*146)
    dot(*pp[j],12,gold)
    tag(1218,211,'任意可逆循环',mint,649,z=41)
    tag(1218,372,'温度沿途变化',ice,648,z=54)
    with layer(opacity=cue(2)):
        box(920,488,592,172,PAPER,14)
        tag(1216,545,'§3.4　上册第 153–155 页',navy,543,z=34)
        tag(1216,614,'熵的概念',navy,504,z=38)


def piece():
    # For the illustrative ideal gas T = 1 + .29s on the original arc.
    # The equal-work isotherm has the mean T, since p dV = T ds - Cv dT.
    def pos(s,t):
        return (462+430*(exp(s)*t**-2.5-1),460-324*(t**3.5*exp(-s)-1))
    a=.4
    def orig(s):
        return pos(s,1+.29*s)
    axes()
    path([orig(a*j/40) for j in range(-40,41)],ice,5)
    f=during(1,2) if g.i==8 else 1
    h=1+.035*(1-during(-2,-1)) if g.i==8 else 1
    for j in [-1,1]:
        s=a*j
        path([pos(s,1+.002*i*j) for i in range(-10,67)],blue,4,f)
        x,y=orig(s)
        dot(x,y,10,ice)
        line(x,y,x+35*j,y-54*j,ice,2)
        tag(x+52*j,y-81*j,'P' if j<0 else 'Q',ice,62,z=41)
    if f>.81:
        for j in [-1,1]:
            u=(h-1)/.29
            ss=[u+(j*a-u)*i/60 for i in range(61)]
            poly([orig(s) for s in ss]+[pos(j*a,(1+.29*j*a)+(h-1-.29*j*a)*i/30) for i in range(31)]+[pos(s,h) for s in reversed(ss)],mint if j<0 else gold,a=.64)
            dot(*pos(j*a,h),9,gold)
        path([pos(a*i/50,h) for i in range(-50,51)],gold,6)
        dot(*pos((h-1)/.29,h),9,gold)
    tag(510,165,'白色原路　·　蓝色绝热　·　金色等温',ice,584,z=29)


def s08():
    piece()
    side('图 3.3　取 P 到 Q 的一段',3,-1)


def s09():
    piece()
    side('面积差一正一负',1,-2)


def s10():
    axes()
    ringpath()
    n=[9,14,22,32][min(3,int(4*during(1,-1)))]
    for j in range(n):
        a=-.34+.68*j/n
        b=a+.68/n
        p=(a+b)/2
        low,high=outer(p,-1),outer(p,1)
        for z in [low,high]:
            path([contour(mix(a,b,k/14),z) for k in range(15)],gold,4)
        for s in [a,b]:
            path([contour(s,mix(low,high,k/24)) for k in range(25)],blue,2.3)
    s=-.34+.68*round(n/2)/n
    h=outer(s-.34/n,1)
    l=outer(s+.34/n,-1)
    if h>l:
        x,y=contour(s,l)
        X,Y=contour(s,h)
        flow(x-9,y+6,X-9,Y+6,ice,1,3)
        flow(X+9,Y-6,x+9,y-6,ice,1,3)


    side('图 3.4　分成 '+str(n)+' 圈',1,-2)

def s11():
    axes()
    pp=ringpath()
    j=(150-round(during(1,-2)*300))%300
    dot(*pp[j],11,gold)
    tag(1191,210,'可逆循环　·　温度用 K',mint,673,z=39)
    tag(1192,370,'∮ δQ可逆 / T = 0',gold,675,cue(2),53)
    tag(1192,546,'每一段先除，再相加',ice,654,cue(-3),40)
    tag(1192,664,'有限温差传热不能照搬',blue,678,cue(-1),34)


def split(same=False):
    tag(434,169,'图 3.5　·　两条可逆路径',ice,687,z=39)
    for j,q in enumerate([gold,blue]):
        def xy(f):
            return 246+441*f,554-286*f+(-1 if not j else 1)*135*sin(f*pi)
        p=clamp((g.T-.8)/2)
        back=j and (not same or g.T<g.playing[0][1])
        path([xy(i/80) for i in range(81)],q,5)
        u=.5
        if back:flow(*xy(u+.09),*xy(u-.09),q)
        else:flow(*xy(u-.09),*xy(u+.09),q)
        t=during(3,-2) if same else during(3,3) if j else during(2,2)
        dot(*xy(1-t if back else t),11,q)
    for x,y,t in [(246,554,'甲'),(687,268,'乙')]:
        dot(x,y,13,ice)
        tag(x-38,y-35,t,ice,105,z=39)
    tag(452,677,'两路同向' if same and g.T>=g.playing[0][1] else '连成一圈',mint,639,z=38)


def s12():
    split()
    side('两个端点',1,-2)


def s13():
    split(True)
    side('S乙 − S甲 = ΔS',-2,-1)


def meal(x,y,t):
    with layer(x,y):
        box(-248,-156,496,173,sheen(-248,496),35)
        box(-232,-128,464,130,blue,17)
        box(-232,-128,464,130,gold,17,a=clamp((t-300)/60))
        box(-263,-162,526,43,sheen(-263,526),21)
        path([(-59,-169),(-59,-202),(59,-202),(59,-169)],ALLOY,13)
        line(131,-45,131,-262,ice,6)
        box(16,-341,230,96,navy,14)
        box(16,-341,230,96,ALLOY,14,4)
        tag(131,-293,f'{t:.0f} K',ice,212,z=43)
        tag(-46,-62,'密封硬盒',navy,274,z=40)


def s14():
    meal(431,581,300+30*during(-2,-1))
    tag(435,684,'无相变，忽略其他功',ice,645,z=37)
    side('热容保持不变',2,-2)


def area(t,steps=False):
    def xy(z):
        return (144+10*(z-300),595-99000/z)
    arr(144,595,811,595,gray,4)
    arr(144,595,144,203,gray,4)
    tag(277,164,'C / T　[J/K²]',ice,339,z=35)
    tag(783,697,'T / K',ice,164,z=34)
    for j in range(3):
        x,y=xy(300+30*j)
        line(x,595,x,612,ice,3)
        tag(x,649,str(300+30*j),ice,144,z=38)
    for j in range(60):
        a=j+300
        b=min(t,a+1)
        if b<=a:break
        x,y=xy(a)
        X,Y=xy(b)
        poly([(x,595),(x,y),(X,Y),(X,595)],mint if j<30 else gold,a=.64)
        if steps and j%2==0:line(x,y,x,594,navy,2,.58)
    path([xy(300+i/4) for i in range(241)],ice,5)
    x,y=xy(t)
    line(x,595,x,y,gold,4)
    dot(x,y,12,gold)
    tag(x,y-42,f'{t:.0f} K',gold,159,z=34)
    if t>319: tag(305,475,'ΔS',ice,210,z=47)


def s15():
    area(300+30*during(1,-2),True)
    side('热容乘温度变化，再除以 T',2,-2)


def s16():
    area(330+30*during(3,4)-30*during(5,5))
    side('ΔS = 100 ln(330/300) J/K',0,-1)


def s17():
    t=360-30*during(3,3)
    area(t)
    tag(1194,191,'每项单位都是 J/K',ice,635,z=39)
    for j,(a,q) in enumerate([('升温　+18.23',gold),('降温　−8.70',blue),('合计　+9.53',mint)]):
        tag(1198,326+133*j,a,q,603,int(g.T>=g.playing[[1,3,4][j]][0]),52)


def s18():
    tag(458,167,'很小的一段　·　间隔还可缩小',mint,674,z=33)
    u=during(2,4)-during(5,5)
    x=220+486*u
    for j,z in enumerate([220,463,706]):
        box(z-91,401,182,141,blue,20,a=.37)
        path([(z-91,346),(z-91,544),(z+91,544),(z+91,346)],ALLOY,6)
        line(z-83,402,z+83,402,blue,4)
        tag(z,620,['310.0 K','310.1 K','310.2 K'][j],ice,205,z=34)
    line(x,314,x,432,gold,5)
    box(x-62,401,124,72,sheen(x-62,124),9)
    tag(x,273,f'{310+.2*u:.1f} K',gold,201,z=36)
    side('温度间隔可继续减小',1,-2)


def s19():
    box(122,346,670,288,blue,20,a=.25)
    line(127,352,787,352,blue,4)
    with layer(444,506,.83):
        meal(0,0,300+30*during(1,1))
    tag(453,575,'水浴保持 330 K',blue,576,z=42)
    tag(450,705,'水浴熵变约 −9.09 J/K',mint,640,cue(3),38)
    side('实际过程　·　有限温差',2,-2)


def s20():
    if g.T<g.playing[1][0]:
        tag(801,272,'饭盒和水浴　·　没有别的影响',mint,1213,z=44)
        tag(800,446,'9.53 − 9.09 ≈ 0.44 J/K',gold,1197,z=62)
        return
    if g.T<g.playing[-2][0]:
        bench(True)
        tag(1208,222,'换回开头的卡诺热机',mint,646,z=39)
        tag(1208,343,'净吸热 +300 J',gold,626,z=48)
        tag(1208,462,'600/600 − 300/300',ice,643,z=45)
        tag(1208,597,'气体熵变 0 J/K',blue,641,z=50)
        return


    box(1018,163,286,422,sheen(1018,286),17)
    box(1044,184,234,123,navy,7)
    box(1044,328,234,230,navy,7)
    tag(1161,416,'冷藏室',blue,215,z=41)
    flow(1183,487,1431,487,gold,1)
    tag(1414,420,'厨房',gold,173,z=39)
    tag(476,211,'下一集　·　熵增加原理',mint,712,z=39)
    tag(485,356,'冰箱跑完一圈',ice,728,z=55)
    tag(467,486,'哪里多了熵？',gold,713,z=52)
    closing_note()


def poster():
    with layer(764,0,.92):
        cycle(full=True)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
