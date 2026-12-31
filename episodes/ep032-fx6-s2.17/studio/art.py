"""Episode 032 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def capillary(x,y,v,mm=.8,start=10,label='',h=342):
    height=(start+mm*(v-20))/32
    therm(x,y,h,height,0,1,'c74330',8,False)
    if label: tag(x,y+118,label,g.ink,294,z=28)
    return y-h*height


def solo(temp,showref=True):
    b,c,r,p=colors()
    y=capillary(297,629,temp,h=380)
    if showref:
        pos=629-380*22/32
        dash(177,pos,752,pos,c,3)
        tag(643,pos-55,'22.0 mm',c,290)
    flow(422,y,350,y,r)
    tag(606,539,f'{10+.8*(temp-20):.1f} mm',g.ink,325,z=51)
    tag(459,175,'从同一条基线量起',g.sub)


def records(mm,answer=False):
    for j,x in enumerate((249,633)):
        val=22 if not j else mm
        pos=capillary(x,591,20+(val-10)/.8,h=348)
        col=blue if not j else gold
        tag(x,174,f'{val:.1f} mm',col,287,z=44)
        line(x+50,pos,x+135,pos,col,4)
        tag(x,685,('左杯  ·  停稳' if not j else
                       ('右杯  ·  停稳' if answer and mm>23.59 else
                        '右杯  ·  路过' if answer else '右杯  ·  定格')),col,316,z=33)
    dash(115,591-348*22/32,799,591-348*22/32,mint,3)
    tag(450,753,'同一支表的两次记录　·　直线刻度示例',gray,683,z=29)


def s01():
    records(22)
    side('两杯没有直接接触',4,5)


def s02():
    solo(20+15*during(1,2))
    line(150,629,738,629,gray,3)
    tag(538,699,'固定基线  ·  0 mm',gray,452)
    tag(1217,245,'左杯  ·  22.0 mm',mint,633,cue(3),46)
    with layer(opacity=cue(-2)):
        box(885,363,659,217,PAPER,13)
        tag(1215,422,'§2.17　上册第 130–132 页',navy,603,z=34)
        tag(1215,500,'由热力学第零定律导出温度的概念',navy,622,z=37)


def s03():
    for j,x in enumerate([197,460,720]):
        beaker(x,597,.81,.59)
        tag(x,688,['左杯','凉水','右杯'][j],g.ink,204)
    a=during(1,1)
    d=during(3,4)
    u=a+d
    x=197+263*ease((a-.27)/.46)+260*ease((d-.27)/.46)
    y=528-231*min(1,min(u%1,1-u%1)/.27)
    capillary(x,y,35-15*during(2,2),h=134)
    side('从 20 ℃（10 mm）出发',1,5)


def s04():
    beaker(431,650,1.72,.69)
    capillary(428,538,20+12*during(1,5),h=323)
    for j in [-1,1]:
        flow(428+j*140,570,428+j*44,570,colors()[2],cue(2))
    tag(441,727,'较暖的水向玻璃泡传热',g.ink,640)
    side('热量还在传递',2,4)


def s05():
    solo(20+7.5*during(1,2))
    tag(586,682,'玻璃泡 27.5 ℃',colors()[0],422,cue(4,.4,.54))
    side('直线刻度  ·  经过 16 mm 时定格',0,3)


def s06():
    for j,x in enumerate([254,662]):
        beaker(x,624,1.17,.73)
        capillary(x,506,20+15*during(1+j,5),h=288)
    dash(139,537,803,537,mint,3,cue(4))
    tag(455,701,'同样的浸入深度',mint,633,cue(4))
    side('避开杯底与杯壁',4,5)


def compare_h(right=35,slope=.8):
    b,c,r,p=colors()
    for j,(val,x) in enumerate([(35,228),(right,589)]):
        pos=capillary(x,590,val,slope,h=358)
        f=10+slope*(val-20)
        tag(x+75,704,['左杯','右杯'][j],g.ink,281)
        tag(x+105,157,f'{f:.1f} mm',[b,r][j],306,1,33)
        line(x+48,pos,x+178,pos,[b,r][j],3)
    dash(138,590-358*(10+15*slope)/32,797,590-358*(10+15*slope)/32,c,2,.67)


def s07():
    compare_h()
    side('如果它也停在这里',2,4)


def triangle(connect):
    b,c,r,p=colors()
    for x,y,k,label,col in [(211,558,'A','甲  ·  左杯',b),(710,558,'B','乙  ·  右杯',p),(460,272,'C','丙  ·  温度计',c)]:
        dot(x,y,63,col)
        tag(x,y,k,ice,100,1,45)
        tag(x,y+(109 if y>300 else -105),label,col,239)
    for x,i in [(211,4),(710,5)]:
        X=460+(x-460)*.20
        Y=335
        a=1 if connect else cue(i)
        if a>0:line(X,Y,mix(X,x+(460-x)*.20,a),mix(Y,498,a),c,6)
    if connect:
        line(293,558,625,558,r,7,cue(2))
        tag(457,481,'净热流为零',r,264,cue(4))


def s08():
    triangle(False)
    side('丙的测温状态相同',4,5)


def s09():
    triangle(True)
    side('假想接触  ·  只有传热',2,5)


def s10():
    for j,x in enumerate([171,413,688]):
        beaker(x,603,.75*2**((j==2)/3),.66)
    tag(450,211,'平衡读数都为 22.0 mm',g.ink,692,cue(3))
    for j,x in enumerate([171,413,688]):
        tag(x,681,['第一杯','第二杯','两倍水量'][j],colors()[j],274)
    dash(128,310,794,310,mint,3,cue(3))
    for x in (171,413,688):dot(x,310,7,mint,a=cue(3))
    side('把冷热相同的放在一行',2,4)


def s11():
    b,c,r,p=colors()
    entries([('左杯状态','22.0 mm',b,1),('右杯状态','22.0 mm',p,2),('大杯状态','22.0 mm',c,3)])
    tag(449,176,'平衡读数单调、可重复',g.sub)
    side('给同一组状态编号',4,5)


def s12():
    b,c,r,p=colors()
    pos=capillary(454,620,35,h=387)
    for j,(lab,col,x) in enumerate([('22.0 mm',b,233),('35 ℃',r,691)]):
        tag(x,pos-55,lab,col,277,cue(j+1),43)
        line(x-65,pos,x+75,pos,col,5)
    dash(135,pos,796,pos,c)
    tag(454,697,'同一条刻线',g.ink,500)
    side('换成摄氏温标',1,2)


def scaleplot(t=35,s=.8,second=False):
    b,c,r,p=colors()
    xy=graph(166,607,597,363,[(20,20),(25,25),(30,30),(35,35),(37,37),(40,40)],
             [(10,10),(16,16),(22,22),(28,28),(34,34)],'温度  /  ℃','平衡柱高  /  mm',20,40,8,36)
    line(*xy(20,10),*xy(40,10+20*s),b,5)
    if second:
        line(*xy(20,10),*xy(40,26),p,4,.73)
    t=round(t,1)
    v=10+(t-20)*s
    dash(*xy(t,8),*xy(t,v),r,2)
    dash(*xy(20,v),*xy(t,v),r,2)
    point(*xy(t,v),r,10)
    point(*xy(20,10),c)
    tag(455,161,f'{t:.1f} ℃   →   {v:.1f} mm',g.ink,560,1,34)


def s13():
    scaleplot(20+during(4,5))
    side('假想的直线刻度',2,5)


def s14():
    scaleplot(20+during(1,1)*15)
    side('温差和柱高增量',2,4)


def s15():
    solo(20+15*during(1,2))
    tag(615,691,'水仍比玻璃泡热 2 ℃',colors()[2],429,cue(-1,.34,.52))
    side('直线刻度  ·  经过的一帧',0,4)


def s16():
    temp=35+2*during(2,4)
    compare_h(temp)
    bracket(449,590-358*22/32,449,590-358*(10+.8*(temp-20))/32,gold,4)
    tag(437,477,'差 1.6 mm',gold,249,cue(5),34)
    side('等它停稳',3,5)


def s17():
    b,c,r,p=colors()
    xy=graph(150,616,624,348,[(20,20),(25,25),(30,30),(35,35),(37,37),(40,40)],
             [(10,10),(16,16),(22,22),(28,28),(34,34)],'温度  /  ℃','平衡柱高  /  mm',20,40,8,36)
    for slope,col in ((.8,p),(1.2,b)):
        line(*xy(20,10),*xy(40,10+20*slope),col,5)
    for t,h,col in ((35,28,r),(37,30.4,c)):
        dash(*xy(t,8),*xy(t,h),col,3)
        point(*xy(t,h),col,9)
    tag(285,168,'原表 0.8 mm/℃',p,331,z=33)
    tag(634,168,'新表 1.2 mm/℃',b,333,z=33)
    tag(1211,219,'换用第二支  ·  从 10 mm 起',mint,644,z=35)
    tag(1211,358,'左 35 ℃  →  28.0 mm',gold,630,z=46)
    tag(1211,468,'右 37 ℃  →  30.4 mm',mint,630,z=46)
    tag(1211,634,'还是右杯更热',ice,651,cue(-1),43)


def s18():
    b,c,r,p=colors()
    passport(253,405,'第一支 0.8 mm/℃','22.0 mm',b,'35 ℃',331)
    passport(646,405,'第二支 1.2 mm/℃','22.0 mm',r,'30 ℃',331,cue(2))
    tag(449,670,'柱高相同，温度可以不同',c,656,cue(4))
    side('校准关系要相同',3,5)


def s19():
    dish(454,646,.99,.48,True)
    probe(460,563-38*(1-cue(2)),1.09,'？ ℃')
    tag(456,704,'温度计也要吸热',mint,639,cue(2))
    side('很少的一点水',2,3)


def s20():
    b,c,r,p=colors()
    bar(131,452,650,16,0,c)
    box(298,412,320,94,c,6,a=.25*cue(3))
    for j in range(5):
        x=131+j*162
        line(x,431,x,488,g.sub,4)
    for j,x in enumerate([397,513]):
        point(x,458,[b,r][j],10)
        tag(x,372,['甲','乙'][j],[b,r][j],99)
    tag(451,603,'刻度与不确定范围示意',g.sub)
    side('现实里的结论',3,5)


def s21():
    if g.T<next(v[0] for v in g.playing if '下回' in v[2]):
        records(22+1.6*during(3,4),True)
        tag(1212,238,'同一支表　·　水温各自不变',mint,664,z=37)
        tag(1212,372,'开头两杯不同温',gold,655,cue(3),51)
        tag(1212,469,'右杯更热',ice,639,cue(4),45)
        tag(1212,619,'两次平衡读数相同才可判为同温',mint,691,cue(5),38)
    else:
        tag(419,218,'下一集　·　能量和功率',mint,630,z=39)
        tag(419,346,'一大卡，1 kW',ice,544,z=51)
        tag(419,483,'能用几秒？',gold,559,cue(-2),48)
        stopwatch(1197,399,.86,0)
        closing_note()


def poster():
    for j,x in enumerate([1058,1377]):
        beaker(x,671,1.04,.68)
        capillary(x,545,35+2*j,h=303)
    dash(941,337,1495,337,gold)
    tag(1209,755,'经过  ·  还是停稳？',mint,560,1,38)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
