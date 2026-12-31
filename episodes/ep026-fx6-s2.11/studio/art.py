"""Episode 026 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def vinegar(x,y,s=1,big=False,f=1):
    with layer(x,y,s):
        dish(0,0,.96,.62)
        for i in range(25 if big else 15):
            v=(g.T*.47+.618*i)%1
            xx=-154+(i*91.54)%298+6*sin(v*7+i)
            yy=-139-v*(285 if big else 207)*(1-.17*cos(i))
            rad=6+v*8+3*sin(i)
            opacity=f*clamp(3*v)*clamp(4*(1-v))
            dot(xx,yy,rad,mint,a=.22*opacity)
            dot(xx,yy,rad,ice,2,opacity)
            dot(xx-3,yy-4,rad*.28,ice,a=opacity)


def bowls():
    for j,x in enumerate([259,657]):
        vinegar(x,550,.75,j==1)
        tag(x,632,['1.26 g','2.52 g'][j],gold,338,1,39)


def pair(answer=False):
    bowls()
    tag(448,175,'每碗 30.0 g 食醋　·　醋酸 5.00%',mint,716,z=34)
    tag(459,701,'小苏打质量　·　气泡大小只作示意',gray,709,z=29)
    tag(1213,206,'CO₂　理论生成量',ice,599,z=43)
    tag(1213,345,'左碗　15 mmol',mint,631,1 if answer else cue(2,.34,.38),49)
    if answer or g.T>=g.playing[4][0]:
        tag(1213,456,'右碗　25 mmol',gold,631,1,49)
    else:
        tag(1213,456,'右碗　？',gold,631,cue(3,.27,.3),49)
    if answer:
        tag(1213,589,'左缺小苏打　右缺醋酸',ice,616,cue(2),42)
        tag(1213,687,'换了限量反应物',mint,608,cue(3),35)
    else:
        tag(1213,613,'粉加倍，气怎么没加倍？',ice,651,cue(-1,.4,.4),42)


def s01():
    pair()


def s02():
    bowls()
    tag(446,171,'同一瓶食醋　·　每碗 30.0 g',mint,709,z=37)
    tag(454,701,'小苏打的质量',gray,562,z=32)
    tag(1213,257,'小苏打多一倍',ice,640,z=49)
    tag(1213,403,'1.26 g → 2.52 g',gold,612,cue(2,.3,.38),52)
    tag(1213,562,'哪边会剩小苏打？',mint,634,cue(-2),44)


def s03():
    for j,x in enumerate([259,657]):
        with layer(x,563,.78):
            dish(0,0,.96,.36)
            h=-139-35*j
            for k in range(26):
                u=(g.T*.7+.3819*k)%1
                px=-154+(k*97.13)%303
                py=-93+(h+93)*u
                dot(px,py,5+k%4*2,ice,2,.85*sin(u*pi))
            dash(-197,h,197,h,gold,4)
            for a in [-1,1]:
                dot(a*195,h,6,gold)
            tag(0,92,['1.26 g','2.52 g'][j],gold,395,z=48)


    tag(452,166,'泡层高度  ≠  产气量',mint,680,cue(3),35)
    tag(1210,231,'泡有大有小',ice,647,z=46)
    tag(1210,346,'破得有快有慢',gold,650,cue(2),44)
    with layer(opacity=cue(-2)):
        box(919,478,578,168,PAPER,12)
        tag(1208,529,'§2.11　上册第 105–111 页',navy,563,z=33)
        tag(1208,596,'热化学',navy,537,z=45)


def s04():
    b,c,r,p=colors()
    u=cue(3,1.2)
    for j,(lab,col) in enumerate([('醋酸',b),('碳酸氢根',p)]):
        x=237+j*424
        tag(x,234,lab,col,344)
        blocks(x-57+(1-2*j)*142*u,299,1,col,cue(1),114,87)
    flow(450,421,450,500,c,cue(4))
    blocks(393,531,1,c,cue(4),114,87)
    tag(450,678,'CO₂  ·  另有乙酸根和水',g.ink,647,cue(4))
    side('看净反应里的配对',3,4)


def s05():
    b,c,r,p=colors()
    passport(259,418,'醋酸','60.0 g',b,'1 mol',show=1)
    passport(656,418,'小苏打','84.0 g',p,'1 mol',show=1)
    tag(454,228,'一摩尔各有多重？',g.ink,634)
    side('先换算单位',4,5)


def s06():
    b,c,r,p=colors()
    entries([('食醋','30.0 g',b,0),('醋酸质量','1.50 g',r,2),('除以 60.0 g/mol','0.0250 mol',c,3)])
    bar(128,651,670,33,.05*cue(2),b)
    side('能配对的只有醋酸',1,5)


def s07():
    b,c,r,p=colors()
    tag(456,197,'每格 5.0 mmol',g.sub)
    for j,txt in enumerate(['左碗　1.26 g','右碗　2.52 g']):
        u=cue(4+2*j,.29,.36)
        tag(277,293+205*j,txt,p,319,cue(2+3*j,.29,.36),37)
        tag(611,293+205*j,['→ 15.0 mmol','→ 30.0 mmol'][j],ice,305,u,37)
        blocks(148,344+j*205,3+3*j,p,u,93,68,10)


    side('除以 84.0 g/mol',4,6)


def columns(soda,progress):
    b,c,r,p=colors()
    t,a,d=m.react(soda=soda,fraction=progress)
    for j,(lab,val,orig,col) in enumerate([('醋酸',a,a+t,b),('碳酸氢根',d,d+t,p),('新生成的 CO₂',t,0,c)]):
        x=214+j*249
        tag(x,202,lab,col,235)
        for k in range(6):
            box(x-81,552-52*k,162,48,col,6,l=2,a=.28)
            ht=48*clamp(val/5-k)
            if ht>0:box(x-81,600-52*k-ht,162,ht,col,6)
        dash(x-94,602-52*orig/5,x+94,602-52*orig/5,g.sub,2)
        tag(x,666,f'{val:.1f} mmol',col,232,1,32)


def s08():
    columns(1.26,during(2,2)/3)
    side('先看左碗',1,3)


def rise(initial,end,f):
    b,c,r,p=colors()
    values=[(k,str(k)) for k in range(0,31,5)]
    xy=graph(162,610,613,354,values,values,'进度 ξ  /  mmol','n / mmol',0,30,0,30)
    pos=end*f
    for h,slope,col in [(25,-1,b),(initial,-1,p),(0,1,c)]:
        line(*xy(0,h),*xy(min(initial,25),h+min(initial,25)*slope),col,3,.35)
        line(*xy(0,h),*xy(pos,h+pos*slope),col,5)
        point(*xy(pos,h+pos*slope),col,9)
    dash(*xy(pos,0),*xy(pos,30),r,3)
    tag(451,165,f'进度  {pos:.1f} mmol',r,649,z=32)
    for x,s,col in [(375,'醋酸',b),(563,'碳酸氢根',p),(741,'CO₂',c)]:
        tag(x,219,s,col,165,z=28)


def s09():
    rise(15,5,during(1,3))
    side('累计走过多远',2,3)


def s10():
    b,c,r,p=colors()
    entries([('醋酸','25 − ξ',b,4),('碳酸氢根','15 − ξ',p,4),('二氧化碳','0 + ξ',c,5)])
    tag(461,184,'n = n₀ + νξ',r,648,cue(2),48)
    tag(461,658,'左碗  ·  各量都用 mmol',g.sub)
    side('计量数 ν',2,4)


def s11():
    rise(30,10,during(1,1))
    side('右碗  ·  从现量倒查',3,4)


def s12():
    rise(15,15,during(1,2))
    side('左碗终点剩 10.0 mmol 醋酸',3,4)


def s13():
    rise(30,25,during(1,1))
    side('右碗终点剩 5.0 mmol 碳酸氢根',2,3)


def s14():
    b,c,r,p=colors()
    for j,lab in enumerate(['左碗  ·  15.0 mmol','右碗  ·  25.0 mmol']):
        tag(449,255+222*j,lab,c,634,z=35)
        blocks(151,313+222*j,6,c,(3+2*j)/6,92,76,10)
    side('生成的二氧化碳',2,3)


def cylinder(fixed):
    y=load_piston(449,630,1.11,1.18 if fixed else 1.18+.55*during(1,3),100,bath=False)
    dashed_box(311,y+4,276,620-y,mint,4,r=6)
    for j in [-1,1]:
        flow(449+300*j,529,449+129*j,529,gold,cue(2))
        tag(449+235*j,474,'Q',gold,124,cue(2),40)
        if fixed: box(449+130*j-35,y-51,70,24,gold,5)
    tag(448,709,'封闭模型  ·  包含气体',mint,638)


def s15():
    cylinder(False)
    side('活动活塞',3,5)


def s16():
    cylinder(True)
    side('固定活塞',2,3)


def s17():
    tag(448,171,'图 2.12　·　同温，固定反应量',mint,712,z=34)
    for x,y,lab,par,co in [(215,306,'反应物','p₁，V₁',ice),(701,306,'产物','p₁，V₂',mint),(457,593,'产物','p₂，V₁',blue)]:
        tag(x,y,lab,co,231,z=37)
        tag(x,y+61,par,co,235,z=32)
    flow(334,320,588,320,gold,cue(2))
    tag(461,260,'恒压',gold,218,z=33)
    flow(219,399,337,557,blue,cue(3))
    tag(180,543,'恒容',blue,172,cue(3),33)
    flow(578,557,697,399,mint,cue(4))
    tag(737,546,'调压',mint,158,cue(4),32)
    tag(1214,203,'两条路　同一终点',ice,651,z=43)
    tag(1214,332,'Qₚ − Qᵥ ≈ Δn气 RT',gold,643,cue(5),46)
    tag(1214,455,'Δn气　气体物质的量变化',ice,658,cue(5),35)
    tag(1214,553,'理想气体　只做体积功',mint,647,cue(5),34)
    tag(1214,640,'略去液体、固体体积变化',gray,631,cue(-3),32)


def s18():
    b,c,r,p=colors()
    tag(461,186,'假设值　·　不能预测醋的温度',gold,699,z=32)
    entries([('每摩尔进度','10 kJ/mol',b,0),('左碗进度','15 mmol' if g.T<g.playing[4][0] else '0.015 mol',p,4),('总焓变','+0.150 kJ',c,-3)])
    tag(1212,249,'左碗　·　恒压模型',mint,628,z=39)
    tag(1212,386,'0.015 mol × 10 kJ/mol',ice,635,cue(4,.31,.39),40)
    tag(1212,531,'吸热 150 J',gold,611,cue(-1,.36,.4),53)


def s19():
    b,c,r,p=colors()
    for j,(first,second) in enumerate([('15 mmol','10 kJ/mol'),('7.5 mmol','20 kJ/mol')]):
        x=259+387*j
        passport(x,407,first,second,b,'+150 J',300,cue(1+2*j,.35,.42))
        tag(x,230,['原写法','系数乘二'][j],g.ink,317)
    tag(459,663,'进度 × 每摩尔进度的焓变',c,642,cue(4))
    side('同样的实际变化',3,5)


def s20():
    vinegar(466,628,.87,True)
    tag(465,157,'理论上限　15 / 25 mmol',ice,705,z=39)
    for x,y,title,at in [(193,253,'已收集',3),(724,253,'逸散',6),(457,704,'留在液体里',7)]:
        tag(x,y,title,mint,294,cue(at))
    side('分清上限与实测',1,4)


def s21():
    if g.T<g.playing[5][0]:
        pair(True)
    else:
        sugar(981,397,.74)
        flow(1087,395,1354,395,mint,cue(5))
        path([(1087,395),(1176,249),(1283,249),(1355,395)],gold,5,cue(6))
        droplet(1414,408,32)
        tag(445,252,'下一集　·　同一块葡萄糖',mint,698,z=41)
        tag(445,388,'反应绕个弯',ice,663,cue(6),53)
        tag(445,517,'放出的热会变吗？',gold,676,cue(-2),46)
        closing_note()


def poster():
    vinegar(1184,664,1.2,True)
    tag(1185,741,'醋酸  +  小苏打',mint,555,1,42)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
