"""Episode 029 · original animation. Render from the episode folder."""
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


def comparison(answer=False):
    for i,x in enumerate([190,556]):
        col=[blue,gold][i]
        therm(x,574,287,298+300*i,298,598,col,3)
        tag(x+70,194,['298 K','598 K'][i],col,263,z=44)
    tag(455,699,'两端同温　·　水按气态算',gray,618,z=36)
    tag(1211,197,'每摩尔甲烷　·　完全氧化',mint,677,z=38)
    tag(1211,328,'298 K　放热约 802 kJ',ice,644,z=44)
    tag(1211,447,'598 K　少放约 2.25 kJ',gold,652,1 if answer else cue(5,.36,.36),45)
    tag(1211,536,'定压　·　理想气体　·　CoolProp',gray,642,z=32)
    tag(1211,627,'产物的焓增加得更多' if answer else '还是同一份燃料，怎么少了？',mint,681,cue(3 if answer else -1),40)


def s01():
    comparison()


def s02():
    chemrow(450,347,True)
    tag(455,185,'生成物  ·  全部按气态',mint,637,cue(2))
    tag(457,615,'另计  ·  水蒸气凝结',g.sub,625)
    line(241,617,678,617,gold,4,cue(3))
    tag(1217,223,'比较低位热值',mint,643,z=42)
    tag(1217,374,'反应式没改',gold,651,cue(3),49)
    tag(1217,532,'两边新增的焓一样吗？',ice,652,cue(5),43)


def pair(up=20):
    b,c,r,p=colors()
    for j,x in enumerate([198,586]):
        temp=298+up*j
        therm(x,608,315,temp,288,328,[b,r][j],4)
        tag(x+47,190,f'{temp:.0f} K',[b,r][j],317,z=37)
    tag(443,699,'反应前和反应后都按所标温度算',g.sub,705)


def s03():
    pair(20*during(5,6))
    tag(1214,218,'把差距先缩小到 20 K',gold,654,z=43)
    with layer(opacity=cue(2,.36,.37)):
        box(924,336,569,202,PAPER,14)
        tag(1209,396,'§2.14　上册第 120–122 页',navy,548,z=33)
        tag(1209,478,'基尔霍夫定律',navy,534,z=47)
    tag(1208,667,'暂取室温附近的热容',mint,643,cue(3),40)


def s04():
    chemrow(447,392)
    tag(454,198,'反应物  ·  共 3 mol',mint,659,cue(5,.30,.43))
    tag(456,661,'CH₄  +  2 O₂',g.ink,659,1,45)
    side('按式中的系数清点',1,2)


def s05():
    chemrow(445,262,False,.84)
    line(115,435,817,435,g.sub,2,.44)
    chemrow(445,547,True,.84,cue(1))
    side('二者都是三摩尔',1,3)


def s06():
    b,c,r,p=colors()
    tag(450,182,'1 mol 气体，升 1 K 要多少焦',g.ink,760,cue(3),42)
    for j,(k,name,v,q) in enumerate((('CH₄','甲烷',35.7,b),('O₂','氧气',29.4,b),('CO₂','二氧化碳',37.1,c),('H₂O','水蒸气',33.6,c))):
        y=272+118*j
        molecule(130,y,k,.52)
        tag(290,y,name,g.ink,190,z=40)
        f=clamp(4*cue(4,1.2)-j)
        bar(400,y-26,330,52,f*v/40,q)
        tag(800,y,f'{v}',q,130,f,46)
    tag(1230,256,'恒压下升温',ice,600,cue(2),48)
    tag(1230,390,'定压摩尔热容',gold,620,cue(5),60)
    tag(1230,500,'单位 J/(mol·K)',g.ink,600,cue(5),40)
    tag(1230,630,'气体不同，数也不同',mint,600,cue(6),46)


def stack(product):
    b,c,r,p=colors()
    col=c if product else b
    a=[37.1,33.6,33.6] if product else [35.7,29.4,29.4]
    chemrow(458,285,product,.9)
    for j,v in enumerate(a):
        x=148+209*j
        bar(x,476,196,68,v/40,col)
        tag(x+98,601,f'{v:g}',col,191,1,35)
    tag(453,697,'每份 1 mol  ·  升 1 K 的焓增量 / J',g.sub)
    tag(458,151,'产物' if product else '反应物',col,517)


def s07():
    stack(False)
    side('氧气两份',2,5)


def s08():
    stack(True)
    side('水蒸气两份',2,5)


def s09():
    b,c,r,p=colors()
    top=[]
    for j,(lab,a) in enumerate([('反应物',94.5),('产物',104.3)]):
        x=180+304*j
        dy=a*2.88*during(1,3)
        top.append(612-dy)
        box(x,612-dy,209,dy,[b,c][j],6)
        tag(x+104,673,lab,[b,c][j],237)
        tag(x+104,568-dy,f'{dy/2.88:.1f} J',g.ink,222,1,36)
    dash(390,top[0],773,top[0],r,3,cue(4))
    bracket(763,top[0],763,top[1],r,4)
    tag(451,173,'目标  ·  两边各升 1 K',g.sub)
    side('多出的一截',3,5)


def s10():
    b,c,r,p=colors()
    u=cue(7,.65,-.12)
    v=-10+2*u
    line(133,501,797,501,g.sub,4)
    for k in range(-10,1):
        x=135+(10+k)*65
        line(x,488,x,518,g.sub,3)
        if k%2==0:tag(x,566,str(k).replace('-','−'),g.sub,100)
    point(135+130*u,501,r,11)
    tag(141+130*u,425,f'{v:.1f}'.replace('-','−'),r,159,1,36)
    tag(460,233,'负数变大，绝对值变小',g.ink,695,cue(9),37)
    side('先用小数目试一试',8,9)


def circuit():
    b,c,r,p=colors()
    for i in range(2):
        for j in range(2):
            x=215+490*j
            y=600-343*i
            tag(x,y-33,['反应物','产物'][j],g.ink,204)
            tag(x,y+31,['298 K','318 K'][i],[b,r][i],211)
    for i in range(2):
        y=600-i*343
        flow(348,y,573,y,[b,r][i],cue(2 if not i else 4))
        x=705-490*i
        flow(x,515,x,344,[b,r][i],cue(2+i))
    tag(460,426,'起点和终点相同',g.sub,383,cue(-1))


def s11():
    circuit()
    side('两条路径',2,3)


def s12():
    b,c,r,p=colors()
    k=.19
    u=cue(3,.9);v=cue(5,.9);w=cue(7,.9)
    line(110,640,850,640,g.sub,3)
    box(150,640-2086*k*u,170,2086*k*u,c,4)
    box(400,640-1890*k*v,170,1890*k*v,b,4)
    tag(235,686,'产物',c,220,z=42)
    tag(485,686,'原料',b,220,z=42)
    tag(235,206,'+2086 J',c,260,u,46)
    tag(485,244,'+1890 J',b,260,v,46)
    q=cue(6)
    dash(320,640-1890*k,800,640-1890*k,ice,3,q)
    if q>.02:
        box(150,640-2086*k,170,196*k,r,3,a=q)
        box(650,640-1890*k-196*k*w,150,196*k*max(.05,w),r,3)
        tag(725,350,'196 J',r,260,q,48)
    tag(1230,236,'两边都升 20 K',ice,600,cue(1),46)
    tag(1230,370,'2086 − 1890 ＝ 196 J',r,620,cue(6),54)
    tag(1230,510,'反应焓往上走 196 J',mint,620,cue(7),52)
    tag(1230,630,'产物那边涨得多一点',g.ink,600,cue(7),42)


def axes(y,top):
    return graph(166,609,604,351,[(0,298),(10,308),(20,318)],[(0,0),(top/2,top//2),(top,top)],
                 '温度  /  K',y,0,20,0,top)


def s13():
    b,c,r,p=colors()
    xy=axes('反应焓增量  /  (J/mol)',300)
    fn=lambda t:9.8*t+.2*t*t
    d=20-19*during(2,4)
    curve(xy,fn,0,20,b,6)
    line(*xy(0,0),*xy(20,196),p,4)
    line(*xy(0,0),*xy(20,20*fn(d)/d),r,4)
    point(*xy(d,fn(d)),r)
    tag(439,161,'假设热容差随温度上升',r,672)
    side('切线与局部斜率',3,5)


def s14():
    b,c,r,p=colors()
    xy=axes('热容差  /  [J/(mol·K)]',20)
    nt=2+int(during(7,8)*18)
    fn=lambda t:9.8+.4*t
    for i in range(nt):
        t=i*20/nt
        end=t+20/nt
        x,y=xy(t,fn(end))
        X,Y=xy(end,0)
        box(x,y,X-x,Y-y,c,0,a=.24)
        poly([(x,y),xy(t,fn(t)),xy(end,fn(end))],red,a=.88)
        line(x,y,x,Y,c,2)
    curve(xy,fn,0,20,b,4)
    tag(455,161,f'演示斜线  ·  分成 {nt} 段',g.sub)
    side('斜线仅作演示',2,3)


def s15():
    b,c,r,p=colors()
    xy=axes('热容差  /  [J/(mol·K)]',20)
    fn=lambda t:9.8+.4*t
    under(xy,fn,0,20*during(1,3),c)
    curve(xy,fn,0,20,b)
    tag(451,167,'演示斜线  ·  相加有符号面积',g.sub)
    side('K 与每开尔文抵消',3,5)


def area(end):
    b,c,r,p=colors()
    xy=axes('热容差  /  [J/(mol·K)]',14)
    under(xy,lambda t:9.8,0,end,c)
    line(*xy(0,9.8),*xy(20,9.8),c,5)
    dash(*xy(end,9.8),*xy(end,0),r,3)
    point(*xy(end,9.8),r)
    tag(451,166,'甲烷  ·  取常数 9.8',g.sub)
    tag(166+end*15.1,481,f'{end*9.8:.0f} J/mol',g.ink,271,clamp(end-8),38)


def s16():
    area(20*during(3,5))
    side('一个矩形',6,7)


def s17():
    b,c,r,p=colors()
    w=cue(5,1.)
    tag(450,200,'每摩尔放热约 802 kJ',b,720,cue(2),46)
    box(110,246,690,70,b,4)
    dot(798,281,50,ice,4)
    line(752,300,150,466,ice,2,.6);line(846,300,790,466,ice,2,.6)
    tag(540,424,'把末端放大',g.ink,360,z=40)
    end=mix(802,801.804,w)
    f=lambda v:150+(v-801)*640
    box(150,470,f(802)-150,80,r,4,a=.8*w)
    box(150,470,f(end)-150,80,b,4)
    for v in (801,801.5,802):
        line(f(v),562,f(v),580,g.sub,3)
        tag(f(v),612,f'{v:g}',g.sub,160,z=38)
    tag(700,682,'少放 0.196 kJ',r,420,w,46)
    tag(1230,256,'196 J ＝ 0.196 kJ',r,600,cue(5),56)
    tag(1230,390,'−802 ＋ 0.196',ice,600,cue(5),54)
    tag(1230,540,'每摩尔少放约 0.2 kJ',mint,620,cue(7),50)
    tag(1230,650,'先把焦换成千焦',g.ink,600,cue(4),42)


def s18():
    area(20-10*during(1,3))
    side('温宽减半',1,5)


def s19():
    xy=graph(168,609,605,342,[(298,298),(398,398),(498,498),(598,598)],
             [(0,0),(5,5),(10,10)],'共同温度 / K','热容差 / [J/(mol·K)]',298,598,0,12,fs=26)
    cp=lambda t:m.at(min(598,t))[0]
    upto=298+300*during(2,4)
    under(xy,cp,298,upto,mint)
    curve(xy,cp,298,598,mint,5)
    dash(*xy(298,9.8),*xy(598,9.8),gold,4,cue(-2))
    point(*xy(upto,cp(upto)),mint,8)
    tag(451,160,'甲烷　·　CoolProp 理想气体',mint,696,z=33)
    tag(475,534,f'{m.at(upto)[1]:.0f} J/mol',ice,372,z=38)
    tag(1213,185,'298 → 598 K　·　每 mol 甲烷',ice,657,z=35)
    tag(1213,322,'热容差随温度变',mint,654,z=40)
    tag(1213,427,'积分约 2246 J/mol',mint,655,cue(-3,.4,.36),51)
    tag(1213,556,'常数　9.8 × 300 = 2940',gold,674,cue(-2),38)
    tag(1213,665,'多算约 694 J/mol',gold,648,cue(-1,.31,.39),39)


def s20():
    dish(452,603,.99,.67,steam=.76)
    for j in [-1,1]:
        flow(449+234*j,536,449+359*j,387,gold,cue(2))
    tag(447,696,'锅壁散热　·　烟气带热',g.sub,659,cue(2))
    side('别把凝结放热算进来',3,5)


def s21():
    if g.T<next(v[0] for v in g.playing if '下回' in v[2]):
        comparison(True)
    else:
        for j,x in enumerate([1035,1357]):
            therm(x,554,298,300+j*1170*during(-3,-1),300,1500,blue if not j else gold,4,False)
            tag(x,647,['反应物','产物'][j],g.ink,237)
        tag(1197,172,'只示意升温',mint,552)
        tag(453,223,'下一集　·　绝热反应',mint,632,z=42)
        tag(453,368,'不向外传热',ice,626,z=51)
        tag(453,508,'火焰能有多热？',gold,623,cue(-2),48)
        closing_note()


def poster():
    hotplate(1195,591,.89)
    chemrow(1198,329,True,.81)
    tag(1199,778,'固定水的状态',mint,577,1,40)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
