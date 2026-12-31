"""Episode 052 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def cup52(x,y,s=1,level=.67,stream=0,solvent=blue):
    with layer(x,y,s):
        v=-13-214*level
        box(-131,-241,262,241,GLASS,16,a=.065)
        box(-129,v,258,-3-v,solvent,9,a=.6)
        ellipse(0,v,128,9,GLASS,0,.75)
        ellipse(0,-240,131,12,GLASS,4)
        path([(-131,-241),(-131,-14),(-120,0),(113,0),(131,-16),(131,-241)],ice,6)
        for i in range(6):
            line(70,-44-i*32,124,-44-i*32,ice,3,.84)
        line(-112,-26,-112,-203,GLASS,5,.52)
        if stream:
            for i in range(24):
                t=(g.T*1.04+.117*i)%1
                dot(-31+26*sin(i*1.81),-278+(286+v)*t,6,gold,0,stream)


def balances52(stage):
    water=(100,90)
    for i,x in enumerate((432,1163)):
        if stage==0:
            t=during(4+2*i,4+2*i)
        elif stage==1:
            t=during(3,3) if not i else 1
        else:
            t=1
        value=(f'{water[i]+round(10*t)} g' if stage else '? g')
        scale(x,612,1.08,value)
        cup52(x,458,.691,.6+.06*t+.04*(1-i),sin(t*pi) if t<1 else 0)
        tag(x,220,['加进 100 g 水','配成 100 g 糖水'][i],ice,672,z=45)
        tag(x,676,'取糖 10 g' if stage==0 else f'水 {water[i]} g ＋ 糖 {round(10*t)} g',gold,693,z=40)
    if stage==0:
        tag(786,149,'糖质量分数 10%　·　贴哪杯，能比浓淡吗？',gold,1408,z=50)
    elif stage==1:
        tag(796,150,'称净质量　·　已扣空杯',mint,1415,z=46)
    else:
        for j,x in enumerate((432,1163)):
            tag(x,148,['质量分数 ≈ 9.09%','质量分数 10%'][j],mint if j else ice,642,z=46)


def s01():
    balances52(0)


def s02():
    balances52(1)


def quotient52(x,y,top,bottom,answer='',q=gold,reveal=1,w=567):
    tag(x,y-80,top,q,w,z=52)
    line(x-w*.49,y,x+w*.49,y,ice,5)
    tag(x,y+81,bottom,ice,w,z=51)
    if answer:
        tag(x,y+212,answer,mint,w,reveal,53)


def s03():
    tag(800,166,'质量分数　·　分母是整杯糖水的质量',ice,1418,z=47)
    for i,x in enumerate((433,1162)):
        tag(x,251,['加进','配成'][i],blue,575,z=42)
        quotient52(x,432,'10 g',['110 g','100 g'][i],['≈ 9.09%','= 10%'][i],gold,cue(-2+i,.51,.54))


def s04():
    tag(431,158,'照右杯各配一份',mint,697,z=50)
    scale(427,615,1.15,'100 g')
    cup52(430,451,.79,.62)
    tag(407,388,'10%',ice,160,z=47)
    tag(433,696,'水 90 g ＋ 糖 10 g',gold,675,cue(-2,.46,.49),40)
    box(808,250,720,310,PAPER,15)
    tag(1166,335,'上册　§4.2',navy,620,z=43)
    tag(1166,415,'多组分系统的组成表示法',TEAL,682,z=48)
    tag(1166,494,'224–226 页',navy,637,z=39)


def kinds52(y):
    for i,x in enumerate((435,1159)):
        tag(x,y,['蔗糖','无水葡萄糖'][i],gold if not i else mint,664,z=47)


def s05():
    tag(805,153,'重新配两杯　·　各有 90 g 水',ice,1446,z=46)
    kinds52(240)
    for j,x in enumerate((433,1159)):
        q=gold if not j else mint
        t=during(1+j,2+j)
        cup52(x,563,.82,.56+.13*t,sin(t*pi))
        tag(x-25,465,'10 g',ice,186,cue(1+j,.46,.52),44)
        tag(x,675,'质量分数 10%',q,664,cue(-2),46)


def s06():
    tag(801,154,'一个糖分子一个点　·　哪边亮点多？',ice,1441,z=46)
    kinds52(239)
    for i,x in enumerate((432,1168)):
        scale(x,635,1.26,'10 g')
        poly([(x-155,452),(x-101,384),(x-15,335),(x+57,359),(x+158,452)],GLASS,0,.74)
        for j in range(37):
            u=(j*31)%37/37
            dot(x+(2*u-1)*146,447-(1-abs(2*u-1))*(51+46*sin(j*11)**2),7,ice)
        tag(x,704,'糖分子数　？',gold if not i else mint,679,cue(2),40)


def s07():
    tag(797,148,'两盒分子数相同　·　每盒 1 mol',ice,1407,z=46)
    kinds52(239)
    for j,x in enumerate((432,1168)):
        q=mint if j else gold
        box(x-192,316,384,224,q,20,a=.15)
        for i in range(24):
            dot(x+(i%6-2.5)*59,428+(i//6-1.5)*51,13,q,0,cue(1,.36,.15-i*.052))
        box(x-192,316,384,224,q,20,3)
        tag(x,627,['约 342 g','约 180 g'][j],q,642,cue(-2+j,.42,.5),53)
    tag(800,718,'圆点只比较数量',gray,1123,z=32)


def s08():
    tag(809,153,'糖的物质的量　＝　质量 ÷ 摩尔质量',ice,1475,z=43)
    tag(1300,245,'单位　mol',ice,454,z=37)
    for j,(y,M) in enumerate(((332,342),(552,180))):
        q=mint if j else gold
        tag(278,y,['蔗糖','葡萄糖'][j],q,397,z=44)
        for i in range(11):
            x=463+70*i
            line(x,y-42,x,y+40,gray,2,.55)
        width=700*(10/M)/.1
        u=cue(1+j,2.35,-.24)
        box(463,y-40,width*u,80,q,5,a=.77)
        box(463,y-40,700,80,ice,6,3)
        for i in (0,5,10):
            tag(463+70*i,y+81,f'{i/100:.2f}',gray,164,z=32)
        tag(1356,y,f'≈ {10/M:.4f}',q,322,cue(2+j,.45,.53),44)
    tag(801,717,'每份取 10 g　·　摩尔质量取近似值',ice,1416,z=35)


def s09():
    tag(800,149,'同为 10 g　·　比较糖分子数',ice,1432,z=48)
    for j,y in enumerate((319,496)):
        tag(270,y,['蔗糖','葡萄糖'][j],gold if not j else mint,364,z=44)
        for i in range([10,19][j]):
            dot(498+i*51,y,17,gold if not j else mint,0,cue(1+j,.51,.45-i*.031))
    tag(797,626,'10 份 ∶ 19 份　＝　1 ∶ 1.9',ice,1385,cue(-1,.43,.53),56)
    tag(795,717,'一个点代表相同数目的糖分子',gray,1302,z=33)


def s10():
    tag(798,151,'水 90 g ÷ 18 g/mol ＝ 5 mol',ice,1412,z=47)
    for i,y in enumerate((328,540)):
        q=mint if i else gold
        tag(213,y,['蔗糖','葡萄糖'][i],q,267,z=42)
        box(368,y-34,554,68,blue,5,a=.76)
        tag(641,y,'水 5 mol',ice,441,z=39)
        a=10/[342,180][i]
        dx=a*554/5*cue(3)
        box(922,y-34,dx,68,q,0)
        with layer(opacity=cue(3)):
            dash(924,y-37,1114,y-70,gray)
            dash(924+dx,y+37,1114+dx*45,y+70,gray)
            box(1042,y-58,72,116,blue,0,a=.79)
            box(1114,y-58,dx*45,116,q,0)
    tag(803,698,'右边同幅放大 45 倍　·　水和糖都进分母',ice,1412,cue(3),38)


def s11():
    tag(799,157,'糖的摩尔分数　＝　糖的物质的量 ÷ 总物质的量',ice,1443,z=48)
    kinds52(257)
    for i,x in enumerate((432,1169)):
        tag(x,367,'质量分数 10%',ice,687,z=46)
        u=m.sample(90,10,[342,180][i])[1]
        with layer(opacity=cue(-2+i,.51,.57)):
            box(x-271,459,542,95,blue,9,a=.16)
            box(x-271,459,542*u/1.2,95,[gold,mint][i],9,a=.81)
            tag(x,636,f'摩尔分数 ≈ {u:.2f}%',mint if i else gold,706,z=45)
    tag(800,723,'摩尔分数　·　满刻度 1.20%',gray,1205,z=31)


def s12():
    tag(800,160,'只留下蔗糖水　·　混匀后取一半',ice,1441,z=45)
    t=during(3,3)
    f=1-.5*t
    for j,y in enumerate((346,554)):
        mass=(10 if not j else 100)*f
        q=gold if not j else blue
        tag(214,y,['糖','糖水'][j],q,324,z=45)
        box(368,y-41,500,82,q,4,a=.12)
        box(368,y-41,500*f,82,q,4,a=.76)
        dash(618,y-72,618,y+70,ice)
        tag(989,y,f'{mass:.1f} g',ice,205,z=42)
    tag(1322,303,'质量分数',gold,361,z=38)
    tag(1320,386,'10%',ice,352,z=50)
    tag(1322,521,'摩尔分数',mint,362,z=38)
    tag(1320,600,'≈ 0.58%',ice,361,z=49)
    tag(631,696,'条长各以原量为满格',gray,984,z=35)


def vol52(first):
    tag(797,164,'分母是整杯糖水的体积',ice,1426,z=46)
    for j,x in enumerate((432,1169)):
        age=cue(1+3*j,.46,.52) if not first else 0
        with layer(opacity=1 if age>.46 else .9):
            quotient52(x,416,['糖的质量','糖的物质的量'][j] if age>.46 else '？','糖水体积',
                ['g/L','mol/L'][j],[gold,mint][j],age,567)
        if not first:
            tag(x,248,['质量浓度','物质的量浓度'][j],[gold,mint][j],606,age,43)
        else:
            tag(x,658,['每升多少克？','每升多少摩尔？'][j],ice,603,cue(-1,.47,.51),41)


def s13():
    vol52(True)


def s14():
    vol52(False)


def s15():
    tag(798,163,'密闭　·　忽略挥发　·　糖水受热膨胀',ice,1450,z=43)
    u=during(3,4)
    x=409
    path([(x-65,256),(x-65,410),(x-137,525),(x-137,604),
            (x+137,604),(x+137,525),(x+65,410),(x+65,256)],ice,6)
    y=388-94*u
    poly([(x-62,y),(x-62,410),(x-134,526),(x-134,601),
        (x+134,601),(x+134,526),(x+62,410),(x+62,y)],blue,0,.73)
    box(x-83,230,166,43,sheen(x-83,166),8)
    dash(x-127,388,x+121,388,ice,4)
    tag(399,694,'液面上升示意',blue,662,z=40)
    for j,label in enumerate(['糖水的体积','按体积的两项','两种分数']):
        Y=303+152*j
        tag(942,Y,label,ice,476,z=44)
        tag(1342,Y,['增大','减小','不变'][j],[gold,blue,mint][j],288,cue([4,-2,-1][j],.46,.52),52)


def s16():
    tag(800,161,'分母只看溶剂　·　水',ice,1427,z=48)
    for j,x in enumerate((429,1164)):
        u=cue(1 if not j else -2,.48,.55)
        with layer(opacity=u):
            tag(x,251,['质量摩尔浓度','摩尔比'][j],[gold,mint][j],651,z=43)
            quotient52(x,439,'糖的物质的量',['水的质量','水的物质的量'][j],['mol/kg','无量纲'][j],[gold,mint][j],1,604)


def s17():
    tag(798,166,'回到分杯前　·　水 90 g　·　蔗糖 10 g',ice,1437,z=48)
    quotient52(483,434,'(10 ÷ 342) mol','0.090 kg','',gold,1,664)
    tag(1191,346,'90 g ＝ 0.090 kg',ice,649,z=47)
    tag(1191,505,'≈ 0.325 mol/kg',mint,666,cue(-1,.51,.53),52)
    tag(795,678,'水 90 g　·　只用溶剂的质量',blue,1411,cue(2),41)


def s18():
    tag(800,146,'六种组成表示法　·　量指物质的量',ice,1423,z=43)
    for i,x in enumerate((427,1168)):
        for j,y in enumerate((283,465,646)):
            label=['质量分数','摩尔分数','质量浓度','物质的量浓度','质量摩尔浓度','摩尔比'][2*j+i]
            val=['糖质量 ÷ 总质量','糖的量 ÷ 总量','糖质量 ÷ 总体积','糖的量 ÷ 总体积','糖的量 ÷ 水质量','糖的量 ÷ 水的量'][2*j+i]
            q=[mint,gold,blue][j]
            box(x-330,y-73,660,145,q,14,a=.07+.14*(cue(3+j)-cue(4+j)))
            tag(x,y-32,label,q,613,z=39)
            tag(x,y+31,val,ice,638,z=40)


def s19():
    if g.T<g.playing[3][0]-.02:
        balances52(2)
    else:
        tag(803,156,'换糖　·　两杯各用 90 g 水 ＋ 10 g 糖',ice,1483,z=45)
        kinds52(245)
        for j,x in enumerate((432,1169)):
            q=[gold,mint][j]
            cup52(x,469,.68,.69)
            tag(x,547,'质量分数 10%',ice,631,z=44)
            tag(x,667,f'摩尔分数 ≈ {m.sample(90,10,[342,180][j])[1]:.2f}%',q,674,z=46)


def s20():
    tag(804,152,'两份各半杯　·　混合后能到满杯线吗？',ice,1461,z=46)
    for j,x in enumerate((313,768,1285)):
        if j<2:
            cup52(x,509,.96,.5,0,[blue,GLASS][j])
        else:
            path([(x-126,277),(x-126,508),(x+126,508),(x+126,277)],ice,6)
            ellipse(x,277,126,11,GLASS,3)
        tag(x,589,['水','乙醇','混合以后'][j],[blue,ice,mint][j],425,z=41)
    tag(541,409,'＋',gold,143,z=57)
    tag(1015,409,'→',gold,136,z=65)
    dash(1115,285,1455,285,mint,4)
    tag(1286,396,'?',gold,164,z=72)
    closing_note()


def poster():
    for j,x in enumerate((994,1342)):
        scale(x,641,.77,'? g')
        cup52(x,533,.85,.68)
        tag(x,436,'10 g',gold,193,z=43)
        tag(x,715,['加进','配成'][j],ice,376,z=45)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
