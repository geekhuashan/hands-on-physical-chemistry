"""Episode 073 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def val73(v,z=2):
    v=round(v,z)
    return (f'{v:+.{z}f}' if v else '0').replace('-','−')


def probe73(x,y,s=1,p=7.4,drop=0):
    with layer(x,y,s):
        beaker(0,0,1,.68,0,'a593d1')
        for i in range(6):
            dot(-58+19*i+8*sin(1.3*g.T+4*i),-48-57*((i*31)%5)/4+11*cos(g.T+3*i),3,GLASS,a=.33)
        probe(42,-91,.82,f'{p:.1f}')
        if drop>0:
            box(-101,-356,42,103,sheen(-101,42),9)
            box(-96,-388,32,84,'af478b',13)
            poly([(-95,-253),(-65,-253),(-75,-218),(-85,-218)],GLASS)
            if drop<.98:droplet(-80,-200+43*drop**2,.95*13,GRAPE)


def open73(answer=False):
    tag(800,145,'假想模型　·　310 K　·　反应值单位 kJ/mol',ice,1478,z=46)
    probe73(379,638,1.2,7.4)
    tag(377,721,'实际 pH 7.4',ice,559,z=49)
    tag(1063,241,'恒温恒压　·　只做体积功' if answer else '参考卡上的标准值',ice,740,z=47)
    for j,(ref,q) in enumerate([(7,blue),(6,gold)]):
        x=855+j*418
        if not answer and j:x+=int(103*(1-cue(1,1.42,.1)))
        g,adjust,v=m.cup(7.4,ref)
        box(x-194,315,388,204,PAPER,15)
        box(x-194,315,388,16,q,7)
        if not answer and cue(2,.63,.2)>.55 and j:line(x-78,543,x+78,543,q,5)
        tag(x,371,'参考 pH '+str(ref),navy,362,z=43)
        tag(x,460,val73(g),TEAL if j==0 else '963d1d',359,z=58)
        if answer:
            tag(x,593,'修正 '+val73(adjust),q,385,cue(3,.55,.64),44)
            tag(x,666,'合计 '+val73(v),mint,381,cue(4,.53,.64),48)
    if answer:
        tag(1067,738,'都小于 0　·　正向有利',mint,761,cue(-2,.53,.61),44)
    if not answer:
        tag(1063,654,'反应会掉头吗？',mint,802,cue(-1,.41,.63),53)


def axis73(x=300):
    Y=lambda v:400-7.4*v
    line(x,190,x,640,gray,4)
    for v in (-20,0,20):
        line(x-12,Y(v),x+12,Y(v),gray,4);tag(x-66,Y(v),f'{v:+d}'.replace('-','−').replace('+0','0').replace('+','＋'),gray,110,z=42)
    dash(x,Y(0),820,Y(0),ice,3)
    return Y


def s01():
    open73()


def s02():
    tag(803,145,'看表头　·　参考条件',ice,1472,z=50)
    box(1036,227,466,456,PAPER,12)
    for j,z in enumerate(['上册 §5.8','生物能学简介','342–347 页']):
        tag(1268,329+120*j,z,TEAL if j==1 else navy,379,z=48)
    tag(549,268,'普通标准值',blue,791,z=47)
    tag(552,355,'ΔᵣG°ₘ',blue,753,z=60)
    a=cue(3,.42,.56)
    tag(547,483,'生化标准值　·　固定 pH',gold,851,a,46)
    tag(547,577,'ΔᵣG°′ₘ　或　ΔᵣG⊕ₘ',gold,791,a,56)
    tag(552,704,'教材用圈加号　⊕',ice,797,cue(-1,.47,.66),43)


def s03():
    tag(809,144,'简化约定　·　310 K　·　明确写出质子',ice,1475,z=47)
    probe73(416,625,1.13)
    tag(410,704,'杯里 pH 7.4',mint,561,z=48)
    box(806,264,602,316,PAPER,16)
    tag(1107,343,'生化参考　pH 7',TEAL,549,z=49)
    tag(1106,482,'氢离子活度　10⁻⁷',navy,556,cue(2,.56,.63),47)
    tag(1106,703,'参考不等于杯中读数',gold,699,cue(-1,.56,.67),46)


def s04():
    tag(803,142,'假想反应　·　酸分子放出一个质子',ice,1472,z=48)
    tag(791,258,'HA　⇌　A⁻ ＋ H⁺',mint,1172,z=60)
    for j,(x,label,q) in enumerate([(385,'HA',blue),(995,'A⁻',blue),(1285,'H⁺',gold)]):
        if j and cue(2,.44,.52)<.56:continue
        dot(x,448,72,q)
        tag(x,447,label,navy,135,z=44)
    arr(554,447,848,447,ice,6)
    tag(803,628,'除去质子后的反应商 Q₀ ＝ a(A⁻) / a(HA)',ice,1454,cue(3,.54,.61),44)
    tag(801,720,'本例固定 Q₀ ＝ 2',gold,1227,cue(-1,.47,.65),46)


def references73(i):
    tag(799,142,'假想反应　·　310 K　·　Q₀ ＝ 2　·　实际 pH 7.4',ice,1474,z=46)
    xy=graph(222,637,737,390,[],[(k,str(k).replace('-','−')) for k in [-6,-4,-2,0,2]],xi=0,xf=2,yi=-6.5,yf=3,fs=39)
    tag(405,205,'反应值 kJ/mol',ice,621,z=41)
    line(*xy(0,0),*xy(2,0),ice,4)
    for j,q in enumerate((blue,gold)):
        if j==1 and i<7:continue
        x=.5+j
        ref=7-j
        G,cor,v=m.cup(7.4,ref)
        X,Y=xy(x,G)
        Z=xy(x,v)[1]
        tag(X,711,'参考 '+str(ref),q,302,z=43)
        dash(X-133,Y,X+133,Y,q,5,.96)
        point(X,Y,q,10,True)
        if i==5 or (i==7 and j):continue
        if i==6:
            mid=G+m.R*310*log(2)
            Y1=xy(x,mid)[1]
            if cue(1,.69,.43)>.73:arr(X-41,Y,X-41,Y1,blue,6)
            if cue(2,.76,.43)>.63:arr(X+41,Y1,X+41,Z,gold,6)
            dash(X-41,Y1,X+41,Y1,ice,3,.8)
            if cue(-2,.47,.65)>.74:point(X,Z,mint,12)
        else:
            line(X,Y,X,Z,q,6,.85)
            point(X,Z,mint,12)
    if i==8:dash(*xy(.5,m.cup()[2]),*xy(1.5,m.cup()[2]),mint,4,1)
    rows={5:['虚线　标准项','−4.00','修正　？','实点　？'],
          6:['标准值 −4.00','先加 1.7865','再减 2.3738','净修正 ≈ −0.59','实点 ≈ −4.59'],
          7:['参考 7 → 6','参考活度 ×10','标准项升 5.93','新标准值 +1.93'],
          8:['参考 6　+1.93','修正 −6.52','多减 5.93','合计 −4.59']}[i]
    for j,z in enumerate(rows):
        q=([ice,blue,gold,gold,mint][j] if i==6 else
           [ice,blue if i<7 else gold,gold,gold if i==7 else mint][j])
        cid={5:[0,2,4,5],6:[0,0,2,3,5],7:[0,2,3,4],8:[0,2,4,5]}[i][j]
        tag(1254,(235+106*j if i==6 else 273+126*j),z,q,546,cue(cid,.51,.68),46)


def s05():
    references73(5)


def s06():
    references73(6)


def s07():
    references73(7)


def s08():
    references73(8)


def actual73(i):
    a=max(.002,cue(1,.68,.06)) if i==9 else 1
    p=round(7.4-.4*cue(1,1.23,-.75),1) if i==9 else 7.
    tag(799,142,'假想反应　·　参考 7　·　310 K　·　其余活度比 2',ice,1477,z=45)
    probe73(359,622,1.08,p,a)
    tag(349,706,f'实际 pH　{p:.1f}',mint,496,z=49)
    if i==9:
        tag(1048,319,'HA ⇌ A⁻ ＋ H⁺',ice,868,z=56)
        tag(1047,462,'产物 H⁺ 活度升高　→　反应商变大',gold,872,cue(3,.53,.67),48)
        tag(1044,603,'向前更有利吗？',mint,888,cue(-1,.51,.64),51)
    elif i==10:
        xy=graph(768,607,616,341,[(v,str(v)) for v in (7,7.2,7.4)],[(v,str(v).replace('-','−')) for v in (-5,-4,-3,-2)],xi=7,xf=7.4,yi=-5,yf=-1.6,fs=39)
        tag(1078,213,'当前值 kJ/mol　·　放大负值区',ice,866,z=41)
        curve(xy,lambda v:m.cup(v)[2],7,7.4,mint,7)
        for v,q in [(7.4,blue),(7,gold)]:
            x,y=xy(v,m.cup(v)[2])
            point(x,y,q,12)
            tag(x+(106 if v==7 else -77),y-(36 if v==7 else 107),val73(m.cup(v)[2]),q,203,z=44)
        tag(1083,713,'实际 pH　·　从右向左看',ice,872,z=45)
        u=cue(2,1.97,.16)
        v=7.4-.4*u
        point(*xy(v,m.cup(v)[2]),mint,16,True)
        dot(*xy(v,m.cup(v)[2]),7,mint)
    else:
        tag(1050,214,'反应值与修正　·　kJ/mol',ice,861,z=43)
        for j,(z,q) in enumerate([('标准值　−4.00',ice),('质子修正　0',gold),('其余修正　+1.79',blue),('合计　−2.21',mint)]):
            tag(1050,293+122*j,z,q,826,1 if j==0 else cue([0,3,4,5][j],.56,.64),48)


def s09():
    actual73(9)


def s10():
    actual73(10)


def s11():
    actual73(11)


def s12():
    tag(801,142,'换到 298.15 K　·　每摩尔反应净生成 1 mol H⁺',ice,1471,z=46)
    xy=graph(226,606,740,325,[(x,str(x)) for x in (0,1,3,5,7)],[(v,str(v).replace('-','−')) for v in (0,-10,-20,-30,-40)],xi=0,xf=7,yi=-44,yf=4,fs=38)
    tag(535,216,'标准值改变量 kJ/mol',ice,834,z=42)
    t=7*cue(1,2.86,.1)
    line(*xy(0,0),*xy(t,-m.per_ph(298.15)*t),blue,6)
    point(*xy(t,-m.per_ph(298.15)*t),blue,13)
    tag(620,709,'参考 pH',ice,611,z=46)
    tag(1258,319,'参考每升 1 格',blue,459,z=49)
    tag(1254,448,'−5.708 kJ/mol',blue,495,z=48)
    tag(1251,601,'七格 −39.95',mint,501,cue(-1,.51,.69),47)


def s13():
    Y=axis73()
    u=cue(5,1.2);h=cue(3,.9)
    lo,hi=m.textbook(0)[0],m.textbook(7)[0]
    line(360,Y(lo),560,Y(lo),blue,9);tag(500,Y(lo)+44,'普通标准 '+val73(lo),blue,340,1,40)
    if u>.02:
        arr(460,Y(lo)-8,460,Y(mix(lo,hi,u))+6,gold,10)
        line(400,Y(hi),760,Y(hi),gold,9,u)
        tag(590,Y(hi)-36,'参考 pH 7　'+val73(hi),gold,440,u,42)
        tag(600,Y(-8),'＋39.95',gold,230,u,52)
    tag(560,690,'标准反应值　kJ/mol',gray,600,z=38)
    box(960,206,230,110,blue,16,a=.85);tag(1075,261,'NADH',navy,210,z=50)
    x=mix(1440,1236,h)
    dot(x,261,42,gold);tag(x,261,'H⁺',navy,80,z=44)
    tag(1220,370,'质子写在左边，要被吃掉',ice,660,cue(2),46)
    tag(1220,480,'上一镜放出质子：减',gray,660,cue(4),44)
    tag(1220,556,'这一镜吃掉质子：加',gold,660,cue(4),50)
    tag(1220,676,'生成 NAD⁺ 和 H₂',mint,660,cue(3),46)


def s14():
    Y=axis73()
    a=cue(2,1.1);b=cue(3);c=cue(4)
    z=m.textbook(0)[2]
    for x,ref,q,t in ((450,0,blue,'普通标准'),(700,7,gold,'参考 pH 7')):
        v=m.textbook(ref)[0]
        line(x-80,Y(v),x+80,Y(v),q,9)
        up=z>v
        tag(x,Y(v)+(40 if up else -36),val73(v),q,220,z=46)
        if a>.03:arr(x,Y(v)+(-8 if up else 8),x,Y(mix(v,z,a)),q,10)
        tag(x+104,Y((v+z)/2)+(0 if up else -40),val73(z-v),q,170,a,42)
        tag(x,670,t,q,240,z=42)
    line(360,Y(z),800,Y(z),mint,6,b)
    tag(1230,220,'同一组浓度，同一氢气压力',ice,660,cue(1),44)
    tag(1230,340,'起点不一样',gold,660,cue(2),48)
    tag(1230,440,'修正也不一样',gold,660,cue(2),48)
    tag(1230,580,'落在同一处',mint,660,b,54)
    tag(1230,676,val73(z)+' kJ/mol',mint,660,c,66)


def phosphate73(x,y,q):
    dot(x,y,43,q)
    tag(x,y,'P',navy,72,z=49)
    for j,a in enumerate([-1,1]):
        line(x-5,y+43*a,x-5,y+78*a,ice,3)
        if not j:line(x+5,y+43*a,x+5,y+78*a,ice,3)
        tag(x,y+105*a,'O',ice,72,z=39)


def s15():
    tag(795,143,'图 5.5　·　ATP 连接简图　·　省略电荷与部分氢',ice,1470,z=45)
    line(494,432,1295,432,ice,6)
    if cue(3,.56,.7)>.83:
        line(547,403,547,461,gold,5)
    for j,x in enumerate((473,755,1037)):
        phosphate73(x,432,gold if j==0 else mint)
        dot(x+139,432,31,navy)
        tag(x+139,432,'O',ice,59,z=42)
    line(431,432,374,432,ice,5)
    tag(332,432,'O',ice,78,z=42)
    tag(1370,430,'腺苷',blue,189,z=48)
    dashed_box(580,250,917,362,mint,4,cue(3,.59,.61),16)
    tag(1035,666,'两组留在 ADP 上',mint,774,cue(-1,.56,.64),46)
    tag(375,672,'末端磷酸基团',gold,455,cue(3,.58,.66),45)
    dashed_box(235,267,312,325,gold,4,cue(3,.54,.67),15)
    tag(796,221,'三个磷酸基团',blue,1365,cue(2,.45,.71),44)


def s16():
    a=cue(1,.8);d=cue(3,.9);e=cue(5,.9);s=cue(6)
    f=lambda x:330+ (190/(1+2.718**(-(x-560)/34))) - 150*2.718**(-((x-500)/80)**2)
    path([(x,f(x)) for x in range(130,871,8)],ice,7)
    r=26
    X=250+34*abs(sin(1.5*g.T))*e+ (6*sin(3*g.T))
    dot(X,f(X)-r,r,gold)
    tag(220,404,'ATP ＋ 水',gold,300,a,44)
    tag(760,586,'ADP ＋ 无机磷酸',mint,360,a,44)
    if d>.02:
        dash(600,330,900,330,gray,3,d)
        arr(840,334,840,mix(334,514,d),mint,9)
        tag(780,424,'−30',mint,110,d,50)
    tag(500,166,'没有酶，坡太高',HOT,460,e,44)
    tag(1240,236,'pH 7 的参考条件，310 K',ice,620,cue(2),44)
    tag(1240,350,'每摩尔约降 30 kJ',mint,620,d,52)
    tag(1240,460,'往下走有利',mint,620,cue(4),52)
    tag(1240,600,'翻不过坡，还是很慢',HOT,620,s,52)
    tag(450,690,'坡的高低只作示意',gray,600,z=36)


def hex73(x,y,rel):
    with layer(x,y):
        pts=[(-193,-30),(-115,-131),(115,-131),(193,-30),(95,95),(-95,95),(-193,-30)]
        path(pts,ice,6)
        line(-95,95,95,95,ice,11)
        dot(115,-131,34,navy)
        tag(115,-131,'O',ice,65,z=46)
        line(-115,-131,-115,-222,mint,6)
        tag(-116,-258,'CH₂',mint,114,z=48)
        line(-54,-258,1,-258,ice,5)
        tag(45,-258,'O',ice,65,z=45)
        if rel:
            line(77,-258,112,-258,gold,5)
            tag(188,-258,'PO₃²⁻',gold,149,z=41)
        else:
            line(65,-258,95,-258,ice,5)
            tag(121,-258,'H',ice,65,z=43)
        for j,(u,v,d) in enumerate([(-193,-30,1),(-95,95,-1),(95,95,1),(193,-30,-1)]):
            line(u,v,u,v+45*d,ice,4)
            tag(u,v+72*d,'OH',ice,89,z=38)
        point(-216,-262,gold,27)
        tag(-216,-262,'6',navy,46,z=35)


def s17():
    tag(793,143,'据图 5.7　·　酶促转移　·　省略环上的氢',ice,1455,z=45)
    for j,x in enumerate((409,1148)):
        hex73(x,506,j)
        tag(x,732,['葡萄糖','葡萄糖-6-磷酸'][j],mint if not j else gold,612,z=45)
    arr(673,446,876,446,gold,5)
    tag(781,322,'ATP',mint,235,1,46)
    tag(784,405,'酶',ice,170,1,36)
    tag(781,532,'ADP',blue,233,cue(1,1,.13),45)
    if cue(2,.45,.7)>.75:
        arr(1228,346,1177,287,gold,5)


def glucose73(n):
    tag(799,146,'图 5.6　·　每份葡萄糖　·　核算 ATP',ice,1470,z=47)
    if n==18:
        a=cue(2,1.04,.53)
        for i,(s,q) in enumerate([('葡萄糖',ice),('葡萄糖-6-磷酸',blue),('果糖-6-磷酸',blue),('果糖-1,6-二磷酸',mint)]):
            x=275+i*357
            tag(x,306,s,q,325,z=42)
            if i<3:arr(x+127,370,x+236,370,ice,5)
            if i in (0,2):tag(x+166,230,'−1 ATP',gold,298,a,43)
        tag(397,463,'六碳',ice,413,z=48)
        for j in range(6):dot(210+76*j,551,25,blue)
        u=cue(-2,.58,.76)
        if u>.52:
            arr(665,541,849,461,mint,5)
            arr(665,541,849,614,mint,5)
        for i in range(2):
            for j in range(3):dot(913+82*j,461+151*i,25,mint,a=u)
            tag(1290,462+151*i,['甘油醛-3-磷酸','磷酸二羟丙酮'][i],ice,396,u,42)
        tag(792,715,'各含三碳　·　都转入甘油醛-3-磷酸这一路',mint,1465,cue(-1,.52,.66),46)
    else:
        for j,(title,q) in enumerate([('甘油醛-3-磷酸',blue),('1,3-二磷酸甘油酸',blue),('3-磷酸甘油酸',mint),('2-磷酸甘油酸',mint),('磷酸烯醇式丙酮酸',blue),('丙酮酸',gold)]):
            x=461 if j<3 else 1134
            y=245+154*(j%3)
            tag(x,y,title+' ×2',q,576,z=41)
            if j%3<2:arr(x,y+38,x,y+111,ice,4)
            if j in [1,4]:tag(x+160,y+77,'+2 ATP',gold,257,cue(2,.49,.64),42)
            if j==0: tag(x-151,y+76,'2 NADH',blue,237,cue(1,.51,.51),39)
        line(455,593,455,626,gray,4)
        line(455,626,796,626,gray,4)
        line(796,626,796,244,gray,4)
        arr(796,244,850,244,gray,4)
        tag(805,716,'ATP　　2 ＋ 2 − 2 ＝ 2　·　净得两份',gold,1446,cue(-2,.51,.62),48)
        tag(1142,644,'还可转成乳酸',gray,551,cue(-1,.5,.61),40)


def s18():
    glucose73(18)


def s19():
    glucose73(19)


def s20():
    tag(801,146,'换范围　·　每摩尔葡萄糖　·　教材估算',ice,1470,z=46)
    tag(462,267,'糖酵解',blue,610,z=48)
    tag(1150,267,'完全氧化',gold,618,cue(2,.42,.53),48)
    tag(461,377,'到丙酮酸　净得 2 mol ATP',ice,645,z=46)
    tag(1142,377,'假定净得 36 mol ATP',ice,655,cue(3,.51,.64),45)
    line(171,465,1434,465,gray,3)
    tag(803,531,'36 × 30.5 ÷ 2879 ≈ 38%',gold,1432,cue(-1,.58,.75),57)
    tag(799,624,'2879 kJ/mol　·　完全氧化标准自由能变的绝对值',ice,1481,cue(-2,.48,.53),42)
    tag(799,713,'教材估计　·　产量随条件而变',mint,1473,cue(-1,.48,.54),44)


def s21():
    open73(True)


def s22():
    tag(792,143,'下一章　·　水和糖　·　只看杯内液体与固体',ice,1475,z=47)
    beaker(452,581,1.18,.69,0,'70bdc8')
    for j in range(8):sugar(366+55*(j%4),548-(j//4)*35,.207)
    tag(449,638,'糖水和糖晶',ice,617,z=44)
    tag(1135,318,'两种物质',blue,558,cue(4,.56,.63),55)
    tag(1134,505,'几个相？',gold,565,cue(-1,.51,.64),59)
    closing_note()


def poster():
    probe73(1164,622,1.2,7.4)
    tag(1155,707,'−4.00　→　+1.93',mint,599,z=53)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
