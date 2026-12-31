"""Episode 030 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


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
    passport(255,433,'反应物','入口总焓',b,'包含推挤功',288)
    passport(668,433,'全部出口气体','出口总焓',c,'包含推挤功',313)
    tag(457,442,'=',r,92,cue(4),61)
    side('同一批物料',2,4)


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
    entries([('假想同温反应','−802 kJ',b,1),('假想产物升温','+802 kJ',r,2),('实际边界传热','0 kJ',c,5)])
    side('两步只用来计算',4,5)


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
    entries([('二氧化碳','1 mol',b,2),('水蒸气','2 mol',c,3),('氮气','7.52 mol',p,4)])
    tag(456,173,'第一批  ·  出口气体',g.ink)
    side('假设产物不解离',2,5)


def s13():
    b,c,r,p=colors()
    entries([('二氧化碳','55',b,4),('水蒸气','45',c,4),('氮气','34',p,5)])
    tag(453,186,'代表热容  ·  J/(mol·K)',g.sub)
    tag(455,681,'宽温区估算',g.sub)
    side('区别于室温热容',4,5)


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
    entries([('升温焓增量','802000 J',b,0),('除以热容','400.68 J/K',r,0),('温升','约 2002 K',c,2)])
    tag(454,671,'298 K  +  2002 K  ≈  2300 K',r,668,cue(5,.37,.50))
    side('最后加初温',2,4)


def s16():
    b,c,r,p=colors()
    entries([('二氧化碳','1 mol',c,2),('水蒸气','2 mol',c,2),('氮气','11.28 mol',b,3),('氧气','1 mol',r,4)],gap=119)
    tag(456,155,'第二批  ·  全部出口气体',g.ink)
    side('甲烷仍 1 mol，空气为原来的 1.5 倍',3,4)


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
    entries([('热容','随温度变化',b,2),('高温','产物可能解离',r,3),('边界','实际还会散热',c,4)])
    side('别把估算当测量',1,3)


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
