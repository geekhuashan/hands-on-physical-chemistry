"""Episode 030 · original animation. Render from the episode folder."""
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


def bluefire(x,y,s=1):
    with layer(x,y,s):
        ellipse(0,12,277,84,navy)
        ellipse(0,6,243,72,'405060')
        ellipse(0,-8,236,67,'253f50')
        ellipse(0,-16,155,45,grad(-120,-77,112,25,'304965','254055','456879'),a=.89)
        for i in range(24):
            a=6.283185*i/24+1.571
            fx=211*sin(a)
            fy=-12+51*cos(a)
            dot(fx,fy,10,'132536')
            cone(fx,fy,i)


def cone(x,y,j):
    with layer(x,y):
        h=94+19*sin(4*g.T+j*.74)+15*cos(g.T*7-j)
        lean=13*sin(5*g.T+j)
        for k in range(2):
            r=19-7*k
            H=h*(1-.44*k)
            g.c.new_path()
            g.c.move_to(0,1)
            g.c.curve_to(-r,0,-r,-H*.48,lean,-H)
            g.c.curve_to(1,-H*.64,2*r,-8,0,1)
            finish(grad(0,1,0,-H,'398fe8','77e0fa','1471e0') if k==0 else mint)


def flame_pair(answer=False):
    for j,x in enumerate([228,603]):
        tint=[blue,gold][j]
        tag(x+42,181,['空气刚够','空气多一半'][j],tint,329,z=38)
        y=m.final(extra=m.EXTRA*j)[2]
        therm(x,548,280,y,0,2500,tint,5)
        tag(x+42,679,f'约 {y:.0f} K',tint,330,z=50)
    tag(1211,195,'甲烷 1 mol　·　初温 298 K',ice,656,z=36)
    tag(1211,292,'同温反应焓降 802 kJ',mint,636,z=44)
    tag(1211,401,'等压绝热　·　代表热容估算',gray,650,z=36)
    tag(1211,555,'多出的气体也要升温' if answer else '为什么差五百多度？',gold,668,1 if answer else cue(-2,.32,.4),47)
    if answer:
        tag(1211,671,'总热容越大，温升越小',mint,658,cue(3),37)


def exhaust(n2,o2=0,a=1,b2=1,c2=1,d=1,base=7.52):
    """Every exit molecule stands for one mole; a cut one is a part of a mole."""
    molecule(150,236,'CO₂',.52)
    if c2>.01:
        with layer(opacity=c2):
            molecule(330,236,'H₂O',.56);molecule(450,236,'H₂O',.56)
    n=int(n2)+(n2>int(n2))
    for j in range(n):
        x=130+(j%6)*126;y=362+(j//6)*104
        v=d if j<8 else a
        if v<.02:continue
        with layer(opacity=v*(1 if j<int(n2) else .55)):molecule(x,y,'N₂',.58)
        if j>=8:box(x-54,y-38,108,76,gold,10,l=3,a=v)
    if o2 and b2>.01:
        with layer(opacity=b2):molecule(670,236,'O₂',.58)
        box(614,198,112,76,gold,10,l=3,a=b2)


def s01():
    flame_pair()


def s02():
    chemrow(447,264,False,.81)
    flow(451,388,451,460,gold,cue(3))
    chemrow(451,557,True,.82,cue(3))
    side('承接上一集',1,4)


def s03():
    tag(444,170,'只作纸面比较　·　每份 1 mol 甲烷',mint,711,z=33)
    for j,title in enumerate(['空气刚够','空气多一半']):
        y=296+190*j
        tag(247,y,title,ice,331,z=38)
        bar(439,y-15,363,39,(2+j)/3,[blue,gold][j])
    tag(471,660,'两批带来的空气量',gray,651,z=36)
    box(913,179,601,188,PAPER,14)
    tag(1214,234,'§2.15　上册第 122–125 页',navy,569,z=32)
    tag(1214,308,'绝热反应　·　非等温反应',navy,569,z=40)
    tag(1210,492,'跟来的气体没参加反应',ice,678,cue(3),39)
    tag(1210,614,'也要分能量吗？',gold,648,cue(4),50)


def s04():
    dashed_box(196,251,511,349,mint)
    for i in [306,536]:
        box(121,i,659,12,sheen(121,659),4)
    for j in range(13):
        u=(g.T*.23+j/13)%1
        x=149+612*u
        y=419+59*sin(2.4*j+g.T*u*1.6)
        molecule(x,y,['O₂','CH₄','N₂'][j%3] if u<.5 else ['CO₂','H₂O','N₂'][j%3],.29,g.T+2*j)
    tag(464,194,'固定空间  ·  绝热边界',g.ink,650,cue(2))
    flow(219,657,690,657,gold,cue(2))
    side('按入口和出口核对',2,4)


def s05():
    b,c,r,p=colors()
    u=during(1,2)
    for y in (230,420):line(90,y,830,y,ice,9,.8)
    for x in (270,650):dash(x,212,x,438,c,3)
    for j,k in enumerate(('CH₄','O₂','O₂')):molecule(110+70*j+150*u,280+44*((j*2)%3),k,.36)
    for j,k in enumerate(('CO₂','H₂O','H₂O')):molecule(600+70*j+60*u,280+44*((j*2)%3),k,.36)
    a=cue(2)
    if a>.3:
        arr(96,190,236,190,gold,8);arr(680,190,820,190,gold,8)
    tag(460,190,'推进来　挤出去',gold,400,a,40)
    v=cue(3,.9)
    for y,s,q,t in ((520,'入口总焓',b,cue(5)),(640,'出口总焓',c,cue(6))):
        tag(190,y,s,q,240,t,42)
        box(330,y-36,350,72,q,4,a=t);box(684,y-36,110,72,gold,4,a=t)
        tag(505,y,'内能',navy,240,t,40);tag(739,y,'推挤',navy,104,t,38)
    dash(798,470,798,690,ice,3,cue(6))
    tag(1230,266,'焓里已经有推挤的功',gold,620,v,48)
    tag(1230,420,'同一批物料',ice,600,cue(4),46)
    tag(1230,560,'入口总焓 ＝ 出口总焓',mint,620,cue(6),54)


def s06():
    for i in range(2):
        y=272+i*285
        for j in range(2):
            x=208+j*478
            molecule(x,y,['CH₄','CO₂'][i*j],1.1)
            tag(x,y+113,['甲烷','二氧化碳'][i*j],g.ink,291)
        flow(330,y,571,y,colors()[i],cue(1+i*3))
        tag(453,y-67,['节流','参加反应'][i],g.sub,277)
    tag(456,716,'只示意其中一种气体',g.sub)
    side('固定组成才可照搬',3,5)


def route(second=True):
    b,c,r,p=colors()
    for h,data in [(231,'入口总焓'),(632,'298 K 的气态产物')]:
        line(125,h,793,h,g.sub,3)
        tag(463,h+(-50 if h==231 else 51),data,g.ink,631)
    flow(226,252,226,610,b,cue(1))
    tag(347,429,'−802 kJ',b,201,cue(2),39)
    if second:
        flow(693,610,693,252,r,during(1,3))
        tag(568,429,'+802 kJ',r,224,cue(3),39)


def s07():
    route(False)
    side('假想第一步',3,5)


def s08():
    route()
    side('假想第二步',1,5)


def s09():
    b,c,r,p=colors()
    bad=cue(3);no=cue(5)
    for y in (270,540):line(90,y,830,y,ice,10,.85)
    box(190,286,540,238,g.sub,8,l=2,a=.35)
    flow(330,310,330,500,b,1,7);flow(590,500,590,310,r,1,7)
    tag(330,222,'先降 802 kJ',b,320,z=40);tag(590,222,'再升 802 kJ',r,320,z=40)
    tag(460,410,'纸上拆开',g.ink,180,cue(4),40)
    if bad>.02:
        flow(460,690,460,556,HOT,bad*(1-.6*no),12)
        tag(690,650,'802 kJ 的热？',HOT,320,bad*(1-.6*no),44)
        if no>.02:
            line(410,584,510,676,HOT,10,no);line(510,584,410,676,HOT,10,no)
    tag(1230,256,'两步只在纸上',ice,600,cue(4),52)
    tag(1230,410,'管壁没有热穿过',mint,620,cue(6),54)
    tag(1230,560,'Q ＝ 0',gold,600,cue(6),78)


def s10():
    b,c,r,p=colors()
    xy=graph(184,605,563,330,[(0,'初温'),(1,'终温')],[(0,0),(45,45),(65,65)],'温度','热容  /  [J/(mol·K)]',0,1,0,70)
    n=2+int(14*during(1,4))
    for j in range(n):
        x,y=xy(j/n,45+20*(j+1)/n)
        box(x,y,563/n-2,605-y,c,a=.42)
        poly([(x,y),xy(j/n,45+20*j/n),xy((j+1)/n,45+20*(j+1)/n)],r,a=.67)
    line(*xy(0,45),*xy(1,65),b,5)
    tag(452,169,'单种气体的假想热容线',g.ink)
    side('从一小段算到整段',3,4)


def s11():
    b,c,r,p=colors()
    molecule(249,322,'O₂',1.34)
    molecule(659,322,'N₂',1.29)
    for j,x in enumerate([249,659]):
        tag(x,457,['2 mol 氧气','7.52 mol 氮气'][j],[r,b][j],334,cue(4+j),38)
    tag(457,613,'2 × 3.76  =  7.52',c,632,cue(5),46)
    side('按氧气恰好用完计算',2,3)


def s12():
    b,c,r,p=colors()
    exhaust(7.52,c2=cue(4),d=cue(5))
    h=cue(6,1.2)
    tag(300,640,'一个分子代表 1 mol',g.ink,520,z=38)
    if h>.02:
        box(640,612,190*h,50,HOT,5);tag(735,696,'一起升温',HOT,240,h,40)
    tag(1230,240,'二氧化碳　1 mol',b,600,cue(3),48)
    tag(1230,340,'水蒸气　2 mol',c,600,cue(4),48)
    tag(1230,440,'氮气　7.52 mol',p,600,cue(5),48)
    tag(1230,590,'没反应，也要升温',gold,620,cue(6),54)


def s13():
    b,c,r,p=colors()
    tag(450,196,'每 1 mol 升 1 K 要多少焦',g.ink,760,cue(4),42)
    for j,(k,name,v,q,when) in enumerate((('CO₂','二氧化碳',55,b,5),('H₂O','水蒸气',45,c,6),('N₂','氮气',34,p,7))):
        y=306+140*j
        f=cue(when,.8)
        molecule(130,y,k,.6)
        tag(304,y,name,q,200,max(.35,f),42)
        bar(420,y-32,300,64,f*v/60,q)
        tag(796,y,f'{v}',q,130,f,52)
    tag(1230,256,'温度跨得很远',ice,600,cue(1),50)
    tag(1230,400,'改用一组代表热容',gold,620,cue(3),54)
    tag(1230,540,'只为手算',mint,600,cue(2),48)
    tag(1230,650,'单位 J/(mol·K)',g.sub,600,cue(4),40)


def pieces(extra=False):
    b,c,r,p=colors()
    X=121
    vals=[(55,b),(90,c),(255.68,p)]
    if extra:vals=[(m.BASE,b),(127.84,r),(35,'b6dfa3')]
    a=sum(v for v,q in vals)
    for j,(v,q) in enumerate(vals):
        dx=673*v/(m.BASE+m.EXTRA)
        box(X,462,dx-3,77,q,3,a=1)
        X+=dx
    row=[('CO₂','55',b),('H₂O','90',c),('N₂','255.68',p)] if not extra else [('第一批','400.68',b),('新增 N₂','127.84',r),('余氧','35','b6dfa3')]
    for j,(lab,v,col) in enumerate(row):
        x=212+242*j
        tag(x,246,lab,col,205)
        tag(x,339,v,col,217,1,43)
    tag(455,164,'各项热容 / (J/K)  ·  同一尺度',gray,650,z=34)
    bracket(121,594,X-3,594,g.ink)
    if extra:dash(121+673*m.BASE/a,406,121+673*m.BASE/a,549,ice,3)
    tag(456,673,f'{a:.2f} J/K',g.ink,637,cue(3,.37,.44),45)


def s14():
    pieces()
    side('第一批  ·  整批热容',3,5)


def s15():
    b,c,r,p=colors()
    u=cue(3,1.1)
    T=298+2002*u
    therm(210,620,400,T,0,2500,r,5)
    y=lambda t:620-400*t/2500
    dash(170,y(298),640,y(298),b,3)
    tag(560,y(298)+34,'初温 298 K',b,300,cue(6),42)
    if u>.03:
        bracket(420,y(298),420,y(T),r,4)
        tag(560,(y(298)+y(T))/2,f'升 {T-298:.0f} K',r,260,u,46)
    dash(170,y(2300),700,y(2300),c,3,cue(7))
    tag(600,y(2300)-34,'终温约 2300 K',c,380,cue(7),46)
    tag(1230,236,'802 kJ ＝ 802000 J',ice,600,cue(1),50)
    tag(1230,360,'÷ 400.68 J/K',b,600,cue(2),50)
    tag(1230,480,'温升约 2002 K',r,600,cue(3),54)
    tag(1230,630,'2002 ＋ 298 ≈ 2300 K',c,620,cue(7),54)


def s16():
    b,c,r,p=colors()
    exhaust(11.28,1,a=cue(4,.9),b2=cue(5,.9))
    tag(450,664,'金框是比第一批多出来的',gold,720,cue(4),42)
    tag(1230,220,'空气变成 1.5 倍',ice,600,cue(2),48)
    tag(1230,316,'甲烷还是 1 mol',g.ink,600,cue(3),44)
    tag(1230,440,'多 3.76 mol 氮气',gold,620,cue(4),52)
    tag(1230,540,'剩 1 mol 氧气',gold,620,cue(5),52)
    tag(1230,660,'都要来分 802 kJ',mint,620,cue(6),48)


def s17():
    pieces(True)
    side('第二批  ·  整批热容',2,5)


def s18():
    b,c,r,p=colors()
    xy=graph(162,600,609,324,[(298,298),(1721,1721),(2300,2300)],[(0,0),(401,401),(802,802)],
             '温度  /  K','累计的升温焓增量  /  kJ',298,2460,0,865)
    dash(*xy(298,802),*xy(2460,802),g.sub,2)
    for j,q in enumerate([b,r]):
        u=during(1,2) if j else 1
        t=298+802000*u/(m.BASE+m.EXTRA*j)
        line(*xy(298,0),*xy(t,802*u),q,5)
        point(*xy(t,802*u),q)
        dash(*xy(t,0),*xy(t,802*u),q,3)
    tag(466,167,'蓝色　第一批　　金色　第二批',g.sub)
    tag(1212,213,'代表热容　·　同样 802 kJ',mint,626,z=37)
    tag(1212,318,'空气刚够　2299.6 K',blue,639,z=43)
    tag(1212,423,'多一半　1721.2 K',gold,637,cue(3,.28,.39),44)
    tag(1212,539,'先减，再取整',ice,622,cue(4),36)
    tag(1212,665,'相差 578.4 K',mint,656,cue(-1,.35,.46),49)


def s19():
    b,c,r,p=colors()
    bluefire(460,600,1.05)
    for (x,y,s,q,k) in ((230,250,'热容会变',b,4),(690,250,'产物会解离',r,5),(200,690,'向周围散热',HOT,6),(690,690,'各处不一样热',c,7)):
        tag(x,y,s,q,340,cue(k),44)
    a=cue(6)
    if a>.02:
        flow(250,470,110,430,HOT,a,8);flow(670,470,810,430,HOT,a,8)
    tag(1230,266,'2300 K 是估算',gold,620,cue(1),58)
    tag(1230,410,'要连着假设一起读',ice,620,cue(2),50)
    tag(1230,560,'真实火焰会偏离它',mint,620,cue(6),50)


def s20():
    bluefire(449,621,.97)
    dish(449,415,.88)
    for x in [306,452,598]:
        flow(x,493,x,423,gold,cue(2))
    tag(456,168,'锅和气体温度可以不同',g.ink,667,cue(3))
    side('把视线移回锅底',3,5)


def s21():
    if g.T<next(v[0] for v in g.playing if '下回' in v[2]):
        flame_pair(True)
        return
    t=during(-2,-1)
    therm(956,532,289,300+30*t,300,330,gold,3)
    for j,y in enumerate([251,509]):
        line(1161,y,1496,y,mint,5)
        for k in range(6):
            if (j or k<1+round(t)) and (not j or k>=1+round(t)):
                dot(1192+k*54,y-17,13,gold)
    tag(988,163,'温度 / K',gold,286,z=33)
    tag(1244,611,'两能级模型　·　粒子数仅示意',mint,598,z=33)
    tag(452,242,'下一集　·　温度升高',mint,655,z=40)
    tag(452,381,'温度计在动',ice,649,z=49)
    tag(452,517,'能级也要动吗？',gold,656,cue(-2),50)
    closing_note()


def poster():
    bluefire(1198,609,1.02)
    tag(1184,339,'802 kJ',gold,514,1,80)
    tag(1185,775,'多少气体一起升温？',mint,579,1,35)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
