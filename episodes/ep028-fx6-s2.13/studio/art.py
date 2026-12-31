"""Episode 028 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def cups(done=0,show=False):
    for j,x in enumerate([260,657]):
        hm=3.9 if not j else -17
        t=m.dissolve(.05*done,hm)[2] if show else 25
        saltwater(x,601,1.08,done,f'{t:.2f} ℃' if show else ('？ ℃' if done>.03 else '25 ℃'))
        tag(x,673,['氯化钠','无水乙酸钠'][j],mint,334)


def pair_salt(done=False):
    cups(1 if done else during(1,1),True)
    tag(464,141,'同从 25 ℃ 开始　·　各 0.050 mol',mint,723,z=32)
    tag(1207,207,'恒压隔热　·　稀溶液估算',gray,637,z=35)
    tag(1207,336,'食盐　终温 24.91 ℃',blue,613,z=50)
    tag(1207,448,'无水乙酸钠　终温 25.40 ℃',gold,643,z=44)
    if done:
        tag(1207,579,'拆开晶体吸热　水合放热',ice,682,cue(2),39)
        tag(1207,678,'温度方向看净效应',mint,644,cue(4),37)
    else:
        tag(1207,596,'怎么一凉一热？',ice,618,cue(4),47)


def s01():
    pair_salt()


def s02():
    cups()
    side('标清晶体种类',1,3)


def s03():
    b,c,r,p=colors()
    for j,x in enumerate([258,652]):
        passport(x,392,['氯化钠','无水乙酸钠'][j],['2.92 g','4.10 g'][j],[b,c][j],['58.44 g/mol','82.03 g/mol'][j])
        tag(x,644,'0.050 mol',r,324,cue(4),33)
    side('先除以摩尔质量',1,4)


def s04():
    b,c,r,p=colors()
    droplet(272,401,74)
    vapour(639,511,1.42,.88)
    tag(274,601,'水  ·  液态',b,310,cue(2))
    tag(642,601,'水  ·  气态',r,310,cue(2))
    tag(1212,211,'查热效应先问什么？',mint,620,z=42)
    tag(1212,345,'始末状态　·　一摩尔指谁',ice,650,cue(2),40)
    with layer(opacity=cue(3)):
        box(908,481,595,161,PAPER,10)
        tag(1205,530,'§2.13　上册第 112–120 页',navy,549,z=32)
        tag(1205,591,'几种热效应',navy,538,z=44)


def endpoints(a,d,j):
    b,c,r,p=colors()
    for k,txt0 in enumerate([a,d]):
        y=265+k*331
        tag(455,y-58,'起点' if not k else '终点',g.sub)
        tag(455,y,txt0,r if j==k else b,645,cue(1+k),43)
    flow(451,325,451,472,c,cue(2))


def s05():
    endpoints('参考态单质','1 mol 指定物质',1)
    side('一摩尔在终点',1,3)


def s06():
    endpoints('1 mol 燃料  +  氧气','规定状态的完全燃烧产物',0)
    side('一摩尔在起点',1,3)


def s07():
    for j,x in enumerate([261,661]):
        beaker(x,588,1.18,.38+j*.42,0,'5aabd7' if not j else '8ab9cc')
        tag(x,667,['水少一些','水多一些'][j],colors()[j],335,cue(4))
    tag(451,187,'相同物质的量的盐',g.ink,651)
    side('哪一种浓度',3,4)


def s08():
    crystal(451,425,1.02,during(3,5))
    tag(449,708,'蓝色 Na⁺    ·    青色 Cl⁻',g.ink,681)
    side('分散晶格',4,5)


def hydrated(x,y,pos,activity):
    col='37639e' if pos else '158077'
    dot(x,y,56,col)
    tag(x,y,'Na⁺' if pos else 'Cl⁻',ice,104,1,36)
    for j in range(6):
        a=j*1.0472+.08*sin(g.T+j)
        r=150-24*activity
        with layer(x+r*cos(a),y+r*sin(a),1,a+(0 if pos else 3.14159)+(1-activity)*1.79,.6+.4*activity):
            for dy in [-1,1]:
                line(0,0,23,dy*28,ALLOY,10)
                dot(23,dy*28,12,'618cac')
                dot(20,dy*28-3,6,ice)
            dot(0,0,19,'b74530')
            dot(-5,-6,4,ice,a=.62)


def s09():
    hydrated(251,424,True,during(2,3))
    hydrated(663,424,False,during(3,4))
    tag(261,680,'氧端朝里',colors()[0],339,cue(3))
    tag(668,680,'氢端朝里',colors()[1],339,cue(4))
    tag(458,166,'红色为氧  ·  浅色为氢',g.sub)
    side('水合',2,5)


def s10():
    crystal(200,460,.68)
    crystal(458,268,.4,1)
    saltwater(707,548,.65,1)
    b,c,r,p=colors()
    flow(253,339,346,281,b,cue(1))
    flow(560,290,642,359,c,cue(2))
    flow(310,568,609,568,r,cue(4))
    tag(464,685,'可相加的计算路径',g.sub)
    side('分散离子只用来计算',2,4)


def s11():
    b,c,r,p=colors()
    tag(461,186,'食盐　·　示意分项　·　kJ/mol',g.ink)
    for j,(v,a,lab,col) in enumerate([(780,2,'分散  +780',b),(776.1,3,'水合等  −776.1',c)]):
        t=1
        y=322+j*164
        tag(454,y-58,lab,col,630,1,35)
        bar(131,y,649,42,v*t/780,col)
    tag(456,663,'两项之和  +3.9',r,662,cue(4,.35,.52),44)
    if g.T < g.playing[5][0]:
        side('两笔相加',4,5)
    else:
        tag(1210,226,'换成另一种盐',mint,621,z=39)
        tag(1210,378,'若水合等放热更多',ice,654,z=46)
        tag(1210,555,'合计变成负值',gold,656,z=51)


def s12():
    saltwater(466,637,1.36,.58)
    dashed_box(258,222,411,441,gold,3,cue(2))
    tag(460,173,'盐和水一起算',mint,652)
    side('近似条件',1,3)


def s13():
    b,c,r,p=colors()
    for j,y in enumerate([603,262]):
        line(126,y,812,y,g.sub,3)
    flow(261,583,261,283,r,cue(2))
    flow(669,283,669,583,b,cue(4))
    tag(351,436,'同温溶解',r,166,cue(2))
    tag(575,436,'溶液变温',b,162,cue(4))
    tag(467,684,'整杯  ΔH = 0',c,665,cue(3),38)
    side('终点回到同一高度',3,5)


def s14():
    b,c,r,p=colors()
    entries([('氯化钠','0.050 mol',b,1),('摩尔溶解焓','+3.9 kJ/mol',p,2),('同温溶解','+0.195 kJ',r,3)])
    side('一小勺的量',2,4)


def s15():
    b,c,r,p=colors()
    therm(213,603,347,25-during(4,5)*.195/2.1,24.8,25.2,b,4)
    tag(600,245,'同温溶解焓变',blue,484,z=37)
    tag(615,359,'+0.195 kJ',ice,341,z=50)
    line(444,414,794,414,ice,4)
    tag(614,475,'2.1 kJ/K',ice,348,z=49)
    tag(384,414,'−',gold,92,z=67)
    tag(611,586,'整杯的热容',mint,415,z=37)
    tag(439,703,'温度刻度放大  ·  ℃',g.sub)
    side('温差等于终温减初温',5,6)


def s16():
    b,c,r,p=colors()
    entries([('无水乙酸钠','0.050 mol',b,1),('摩尔溶解焓','−17 kJ/mol',p,2),('同温溶解','−0.850 kJ',c,4)])
    side('稀溶液估算',3,5)


def s17():
    b,c,r,p=colors()
    for i,x in enumerate([187,566]):
        dt=m.dissolve(.05,[3.9,-17][i])[1]
        tag(x+78,179,['氯化钠','无水乙酸钠'][i],[b,r][i],310)
        therm(x,566,307,25+dt*during(1,1),24.8,25.6,[b,r][i],4)
        tag(x+69,693,f'{25+dt:.2f} ℃',[b,r][i],338,cue(2),39)
    tag(1211,217,'同一把放大的尺　·　℃',mint,637,z=38)
    tag(1211,371,'右边升约 0.40 ℃',gold,653,cue(2,.31,.4),53)
    tag(1211,531,'左边降约 0.09 ℃',blue,653,cue(4,.31,.4),50)


def s18():
    for j,x in enumerate([259,655]):
        saltwater(x,519,1.02,1,jacket=j==1)
        tag(x,611,['2.1 kJ/K','4.2 kJ/K'][j],g.ink,318,cue(3))
        tag(x,699,['−0.093 K','−0.046 K'][j],mint,323,cue(5),33)
    tag(259,185,'食盐　·　原杯',mint,372,z=36)
    tag(655,185,'食盐　·　加杯套',gold,374,z=35)
    tag(1211,224,'只改变总热容',mint,637,z=40)
    tag(1211,391,'同温溶解仍吸热 195 J',ice,655,cue(2),44)
    tag(1211,552,'热容翻倍，温差减半',gold,627,cue(5,.29,.36),42)


def s19():
    xy=graph(181,617,621,325,[(0,'0'),(5,'5'),(10,'10'),(20,'20'),(40,'40'),(60,'60')],[(0,'0'),(20,'20'),(40,'40'),(60,'60'),(80,'80')],'水与硫酸的摩尔数之比','每摩尔硫酸放热 / kJ',0,63,0,86,fs=25)
    tag(464,175,'换例　·　硫酸水溶液',gold,644,z=40)
    path([xy(x,y) for x,y in m.HEAT],mint,5,.83)
    for i,(x,y) in enumerate(m.HEAT):
        if i in (1,5,6,7,8,9):
            point(*xy(x,y),mint,6)
    for x,y in m.HEAT[5:8]:
        X,Y=xy(x,y)
        dash(X,617,X,Y,ice,2,cue(4))
        dot(X,Y,9,gold,a=cue(4))
    tag(1207,185,'图 2.13　·　按表 2.3 重画',mint,628,z=35)
    tag(1207,284,'298.15 K　·　100 kPa',ice,640,z=38)
    tag(1207,392,'比值 5　→　58.03 kJ/mol',gold,633,cue(4),36)
    tag(1207,479,'比值 10　→　67.03 kJ/mol',gold,633,cue(4),36)
    tag(1207,566,'比值 20　→　71.50 kJ/mol',gold,633,cue(4),36)
    tag(1207,687,'只读数据　·　不做实验',gray,645,z=35)
    for a,b,col,when in [(5,6,gold,7),(6,7,blue,8)]:
        x,y=m.HEAT[a]
        xx,yy=m.HEAT[b]
        slope=(yy-y)/(xx-x)
        q=cue(when,.45)
        line(*xy(x,y),*xy(xx,yy),col,8,q)
        dash(*xy(xx,yy),*xy(18 if a==5 else 40,yy+slope*((18 if a==5 else 40)-xx)),col,3,q)
        tag(622,437+77*(a-5),f'{x}→{xx}   每 mol 水平均放 {'1.80' if a==5 else '0.447'} kJ',col,482,q,29)


def s20():
    b,c,r,p=colors()
    tag(451,205,'每格与预计降幅　·　同一标尺',mint,702,z=35)
    for j,(label,value,f,q) in enumerate([('一格','0.100 ℃',1,b),('预计降温','约 0.093 ℃',.195/.21,r)]):
        y=344+168*j
        tag(254,y-41,label,ice,312,z=38)
        tag(631,y-41,value,q,345,z=41)
        bar(134,y+15,650,37,f,q)
    side('分辨力有限',1,5)


def s21():
    if g.T<g.playing[-4][0]:
        pair_salt(True)
    else:
        therm(1031,536,274,298,298,598,blue,3)
        therm(1323,536,274,298+300*during(-3,-2),298,598,gold,3)
        tag(1186,605,'比较温度　/　K',mint,464,z=33)
        tag(446,251,'下一集　·　同一个反应',mint,648,z=40)
        tag(446,381,'换个温度',ice,638,z=56)
        tag(446,517,'反应热会变吗？',gold,632,cue(-2),48)
        closing_note()


def poster():
    saltwater(1065,619,.91,1,'24.91 ℃')
    saltwater(1359,619,.91,1,'25.40 ℃')
    tag(1061,697,'食盐',mint,249,1,34)
    tag(1358,697,'无水乙酸钠',gold,264,1,33)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
