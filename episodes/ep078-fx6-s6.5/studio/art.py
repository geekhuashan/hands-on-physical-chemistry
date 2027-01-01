"""Episode 078 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def cells78(x,y,v,q,w=502):
    for k in range(10):
        a=x-w/2+k*w/10
        box(a+3,y-24,w/10-6,48,q if k<v else '334c62',6)


def cylinder78(x,y,liquid,h,phase,rich=False):
    top=y-241-h*37
    box(x-182,y-306,364,338,'87b5ca',17)
    box(x-173,y-302,346,318,'254a62',13)
    if liquid:
        box(x-169,top+6,338,y-top+6,'3983a0',8)
        if phase:dot(x+64,y-130,43,GLASS,6)
    else:
        for k in range(20):
            dot(x-140+70*(k%5)+5*sin(k+g.T),top+38+((y-top-119)/3)*(k//5)+5*cos(g.T+k),
                10,gold if k<(16 if rich else 10) else blue)
        if phase:droplet(x+85,y-27,25,GLASS)
    box(x-185,top-17,370,24,'cadae3',7)
    box(x-20,y-336,40,top-y+320,'c9d9eb',4)
    line(x-67,y-336,x+67,y-336,ice,9)


def replay78(last=False):
    tag(799,144,'同温理想模型　·　两筒甲乙各半　·　按物质的量' if not last else '同温　·　左筒不动　·　右筒另配一份蒸气',ice,1522,z=43)
    u=cue(4,1.28,1.38) if not last else 1
    rich=last and cue(-1,.05,.72)==1
    v=cue(-2,1.34,1.44) if not last else 1
    for j in range(2):
        x=427+739*j
        q=gold if j else mint
        done=(v if j else u)>=1
        if not j:
            p=50 if done else 60-int(u*10)
            sub='左　液体甲 50%'
        else:
            p=50 if rich else 32 if done else 24+int(8*v)
            sub='右　蒸气甲 80%' if rich else '右　蒸气甲 50%'
        tag(x,232,sub,q,706,z=46)
        with layer(x,551,.68):
            cylinder78(0,0,not j,1-v if j else u,done,rich)
        label=('第一滴' if j else '第一泡') if done else ('加压' if j else '减压')
        tag(x,634,label+'　'+f'{p:.0f} kPa',q,688,z=50)
    tag(795,719,'气相甲 80% 与液相甲 50% 相平衡' if rich else '各半指不同的相' if last else '为什么相差 18 kPa？',ice,1434,1 if last else cue(-1,.52,.67),45)


def s01():
    replay78()


def s02():
    tag(798,146,'同温　·　把右筒露点调到 50 kPa',ice,1490,z=48)
    tag(417,254,'左筒封存',mint,592,z=45)
    cells78(419,375,5,mint)
    tag(417,485,'液体甲 50%',ice,630,z=49)
    tag(417,618,'泡点 50 kPa',mint,618,z=50)
    line(800,231,800,658,gray,3)
    tag(1182,229,'另配蒸气　甲占多少？',gold,673,z=43)
    for j,v in enumerate([2,5,8]):
        tag(921,344+136*j,f'{v}0%',ice,154,z=44)
        cells78(1252,344+136*j,v if cue(2,.48,.38-.83*j)==1 else 0,gold,450)


def s03():
    tag(797,145,'两种组分　·　先固定温度',ice,1498,z=50)
    arr(227,582,912,582,ice,4)
    arr(227,582,227,235,ice,4)
    tag(140,232,'压力',ice,155,z=42)
    tag(568,702,'甲的摩尔分数　·　无单位',ice,702,z=45)
    for j,s in enumerate(['0　纯乙','0.5','1　纯甲']):
        tag(246+j*297,629,s,gold if j==1 else ice,222,z=41)
    p=cue(-2,2,.15)
    dash(245+297*p,571,245+297*p,287,gold,4)
    point(245+297*p,378,gold,12)
    box(966,214,553,451,PAPER,15)
    for j,s in enumerate(['上册　§6.5','二组分系统的','相图及其应用','373–402 页']):
        tag(1244,287+100*j,s,TEAL if j in [1,2] else navy,501,z=48)


def pipes78(i):
    tag(795,143,'同温　·　理想溶液与理想蒸气　·　压力用 kPa',ice,1473,z=45)
    t=0 if i==4 else 1
    b=0 if i==4 else 1
    a=0 if i<=5 else cue(1,1.43,.06) if i==6 else 1
    tag(796,234,'纯物质的饱和蒸气压' if i==4 else '甲乙各半　·　算蒸气分压' if i==5 else '第一泡　·　分压相加',ice,1316,z=44)
    left=296
    y=362
    for j,(key,q,p) in enumerate([('甲',mint,80-40*t),('乙',gold,20-10*b)]):
        x=left+j*520*a
        v=y+(1-a)*146*j
        box(x,v-42,p*13,84,q,6)
        if a==0:tag(183,v,key,q,144,z=46)
        if i==5:
            tag(1130,v,'80 × 0.5' if not j else '20 × 0.5',q,441,cue(1 if not j else -2,.38,.51),47)
        if i==4 and j==0:tag(1271,485,'甲的饱和蒸气压高',mint,653,cue(-2,.54,.71),42)
        tag(x+p*6.5,v,f'{p:.0f}',navy,p*13-9,z=47)
    if i<=5:
        for j in [0,20,40,60,80]:
            x=left+13*j
            line(x,571,x,588,ice,4)
            tag(x,624,str(j),ice,137,z=40)
        line(left,572,left+1040,572,ice,3)
        tag(797,712,'纯甲更易挥发' if i==4 else '各自的分压　＝　纯物质读数 × 0.5',mint,1438,cue(-1,.6,.78),46)
    else:
        tag(801,519,'40 ＋ 10 ＝ 50 kPa',ice,1251,cue(2,.43,.62) if i==6 else 1,57)
        if i==7:
            tag(1170,348,'甲占 4 / 5',mint,435,cue(3,.55,.67),47)
        tag(800,681,'液体减压到 50 kPa　·　泡点' if i==6 else '蒸气中甲　40 ÷ 50 ＝ 80%',gold,1376,cue(-2,.56,.73),49)


def s04():
    pipes78(4)


def s05():
    pipes78(5)


def s06():
    pipes78(6)


def s07():
    pipes78(7)


def trial78(i):
    tag(800,145,'从蒸气出发　·　甲乙各半　·　等温加压',ice,1474,z=47)
    v=min(5,int(cue(3,1.65,1.78)*5.01))/5 if i==10 else 0
    p=24+8*v
    tag(419,252,'总压　'+f'{p:g} kPa',gold,628,z=50)
    tag(1153,252,'液相试算份额',ice,616,z=46)
    for j,(q,k,r) in enumerate([(mint,'甲',80),(gold,'乙',20)]):
        y=371+116*j
        f=1 if i!=9 else cue(3 if not j else -2,.46,.61)
        tag(404,y,k+'　'+f'{p/2:g} kPa',q,641,1 if i!=8 else cue(3,.42,.58),48)
        val=p/(2*r)
        tag(1148,y,'？' if i==8 else f'{p/2:g} ÷ {r} ＝ {val:.2f}',q,678,f,49)
    if i==8:
        tag(795,666,'两项加到 1　才能凑出第一滴',gold,1446,cue(-1,.41,.6),49)
    else:
        f=cue(-1,.41,.56) if i==9 else 1
        box(232,590,811,63,'365269',8,a=f)
        box(232,590,811*p/160,63,mint,6,a=f)
        box(232+811*p/160,590,811*p/40,63,gold,6,a=f)
        tag(1278,620,'合计 '+f'{p/32:.2f}',ice,428,f,46)
        tag(800,719,'正好到露点' if v==1 else '还没有液滴',gold,1333,f,44)


def s08():
    trial78(8)


def s09():
    trial78(9)


def s10():
    trial78(10)


def s11():
    tag(800,145,'同温　·　每一行都是刚好共存的两相',ice,1488,z=45)
    tag(656,252,'液体中甲',mint,438,z=46)
    tag(1209,252,'蒸气中甲',gold,438,z=46)
    for j,(title,l,v) in enumerate([('泡点　50 kPa',5,8),('露点　32 kPa',2,5)]):
        y=389+193*j
        tag(248,y,title,ice,397,z=44)
        for x,t,q in [(656,l,mint),(1209,v,gold)]:
            cells78(x,y,t,q,425)
            tag(x,y+68,str(t*10)+'%',q,326,z=44)
            if t==2 and g.T<4.38:dashed_box(x-228,y-47,456,154,mint,4,cue(2,.46,.61),16)
            if t==5:dashed_box(x-228,y-47,456,154,ice,3,cue(4 if j==0 else -1,.6,.71),16)


def vapor78(i):
    tag(799,145,'定温　·　理想混合物　·　横轴为甲的摩尔分数',ice,1482,z=46)
    xy=graph(199,620,812,365,[(0,'0'),(1/3,'1/3'),(.5,'0.5'),(2/3,'2/3'),(1,'1')],[(20,'20'),(32,'32'),(40,'40'),(50,'50'),(80,'80')],xi=-.03,xf=1.03,yi=12,yf=86,fs=35)
    tag(259,216,'压力 / kPa',ice,378,z=41)
    tag(564,715,'甲的摩尔分数',ice,671,z=45)
    a=cue(1,1.86,.13) if i==12 else 1
    b=cue(4,2.09,.21) if i==12 else 1
    curve(xy,m.bubble,0,a,mint,6)
    curve(xy,m.dew,0,b,gold,6)
    tag(*xy(.185,60),'液',mint,123,z=44)
    tag(*xy(.87,25),'气',gold,129,z=44)
    if i==12:
        for u in (0,.25,.5,.75,1):
            for v,c,r in [(m.bubble,mint,a),(m.dew,gold,b)]:
                if r>=u:point(*xy(u,v(u)),c,8)
        if b==1:tag(*xy(.615,48),'两相',ice,141,z=39)
        tag(1274,309,'直线　泡点线',mint,455,z=47)
        tag(1274,452,'曲线　露点线',gold,460,cue(4,.51,.66),47)
        tag(1275,593,'中间　气液共存',ice,464,cue(-1,.43,.64),45)
        return
    if i==13:
        dash(*xy(.5,12),*xy(.5,83),ice,3)
        point(*xy(.5,60-10*cue(3,1.68,1.76)),mint,13)
        point(*xy(.5,24+8*cue(-2,1.62,1.76)),gold,13)
        if cue(-1,.3,.35)==1:point(*xy(.5,40),ice,9)
        tag(1283,239,'甲占一半',ice,494,z=49)
        tag(1271,381,'减压　50 kPa',mint,501,cue(2,.45,.56),46)
        tag(1272,505,'加压　32 kPa',gold,501,cue(-2,.44,.61),46)
        tag(1276,654,'再看 40 kPa',ice,493,cue(-1,.43,.61),46)
        return
    x,y=m.tie(40.)
    t=cue(2,1.26,1.39) if i==16 else 0
    z=(6-t)/12
    for u,c in [(x,mint),(y,gold),(z,ice)]:
        dash(*xy(u,12),*xy(u,40),gray,3)
    if i==16 and t==1:
        line(*xy(x,40),*xy(z,40),gold,8)
        line(*xy(z,40),*xy(y,40),mint,8)
        tag(477,286,'右段长　·　液相多',mint,521,cue(-3,.54,.69),z=40)
    else:
        line(*xy(x,40),*xy(y,40),ice,5)
    for u,c in [(x,mint),(y,gold),(z,ice)]:point(*xy(u,40),c,11)
    if i==14:
        if g.T<8:
            dot(*xy(x,40),22,mint,4,a=cue(2,.52,.61))
        else:dot(*xy(y,40),22,gold,4)
        tag(1271,250,'横线　40 kPa',ice,509,z=45)
        tag(1271,389,'液相甲　1/3',mint,513,cue(2,.44,.66),47)
        tag(1271,522,'气相甲　2/3',gold,519,cue(-2,.44,.66),47)
        tag(1271,660,'整筒甲　1/2',ice,513,cue(-1,.52,.69),47)
    if i==15:
        tag(1281,237,'总量 12 mol',ice,502,z=43)
        tag(1281,353,'液 6　含甲 2',mint,521,cue(3,.51,.58),47)
        tag(1281,479,'气 6　含甲 4',gold,521,cue(-2,.51,.58),47)
        tag(1282,637,'甲　2 ＋ 4 ＝ 6',ice,540,cue(-1,.5,.58),45)
    if i==16:
        tag(1275,225,'40 kPa　·　12 mol',ice,533,z=42)
        tag(1276,337,'目标　甲 5/12',ice,510,cue(2,.51,.65),46)
        tag(1276,474,'杠杆规则　取反向比',ice,508,cue(-3,.55,.67),44)
        tag(1278,592,'液 9　气 3 mol',mint,525,cue(-2,.47,.56),45)
        tag(1277,694,'液 ∶ 气 ＝ 3 ∶ 1',gold,521,cue(-1,.47,.56),42)


def s12():
    vapor78(12)


def s13():
    vapor78(13)


def s14():
    vapor78(14)


def s15():
    vapor78(15)


def s16():
    vapor78(16)


def axes78(xname,header):
    tag(801,144,header,ice,1494,z=47)
    arr(192,621,1009,621,ice,4)
    arr(192,621,192,228,ice,4)
    tag(117,236,'温度',ice,144,z=41)
    tag(570,714,xname,ice,840,z=45)
    for j in range(2):tag(221+736*j,663,str(j),ice,100,z=37)
    return lambda x,y:(221+736*x,592-319*y)


def boiling78(i):
    xy=axes78('甲的摩尔分数','另取定压示例　·　甲沸点低　·　相对挥发度 2')
    low=lambda x:.9-.78*x
    high=lambda y:low(y/(2-y))
    curve(xy,low,0,1,mint,6)
    curve(xy,high,0,1,gold,6)
    tag(*xy(.16,.31),'液',mint,125,z=48)
    tag(*xy(.85,.76),'气',gold,125,z=48)
    x1=1/3
    for j in range(1 if i==17 else 2):
        y1=2*x1/(1+x1)
        v=cue(-1,1.22,.38) if i==17 else (1 if j==0 else cue(3,1.4,.22))
        if j==0 and i==17:
            line(*xy(x1,.06),*xy(x1,mix(.06,low(x1),cue(-2,1.22,.42))),ice,4)
        if j:
            line(*xy(x1,low(1/3)),*xy(x1,mix(low(1/3),low(x1),cue(2,1.43,.31))),blue,5)
        if not j or v>0:
            point(*xy(x1,low(x1)),mint,12)
            line(*xy(x1,low(x1)),*xy(mix(x1,y1,v),low(x1)),ice,5)
            if v>.98:point(*xy(y1,high(y1)),gold,11)
        x1=y1
    if i==17:
        tag(1266,293,'上面　气相',gold,481,z=50)
        tag(1264,434,'下面　液相',mint,481,z=50)
        tag(1267,596,'加热先到泡点',ice,523,cue(-2,.48,.65),43)
    else:
        tag(1264,249,'取第一股蒸气',gold,514,z=45)
        tag(1264,391,'另收　全部冷凝',blue,533,cue(2,.49,.62),44)
        tag(1267,522,'再沸腾　再取气',gold,526,cue(3,.49,.62),45)
        tag(1265,680,'气相更富甲',ice,530,cue(-1,.52,.65),47)


def s17():
    boiling78(17)


def s18():
    boiling78(18)


def s19():
    xy=axes78('甲的摩尔分数','定压　·　非理想混合物　·　最低恒沸示意')
    lo=lambda z:.16+(z-.59)**2*2.13
    hi=lambda z:lo(z)+4.7*z*(1-z)*(z-.59)**2
    curve(xy,lo,0,1,mint,6)
    curve(xy,hi,0,1,gold,6)
    dash(*xy(.59,0),*xy(.59,.16),ice,4)
    point(*xy(.59,.16),ice,13)
    tag(*xy(.59,.56),'恒沸点',ice,371,z=46)
    line(*xy(.59,.44),*xy(.59,.25),ice,3)
    tag(1267,262,'气液配比一样',gold,507,z=47)
    tag(1265,434,'全凝后配比不变',ice,546,cue(3,.56,.72),45)
    tag(1267,614,'定压分馏过不去',mint,542,cue(-1,.55,.71),44)


def s20():
    xy=axes78('乙的质量分数','定压　·　换成部分互溶的两种液体　·　示意')
    def f(x):
        return .86-4.23*(x-.5)**2
    curve(xy,f,.052,.948,blue,6)
    y=f(.2)
    tag(*xy(.5,.986),'单液相',ice,255,z=41)
    tag(*xy(.5,.231),'两个液相',ice,383,z=45)
    u=cue(3,1.47,1.25)
    line(*xy(.2,y),*xy(.2+.6*u,y),ice,4)
    point(*xy(.2,y),mint,12)
    if u>.98:point(*xy(.8,y),gold,12)
    tag(1265,276,'两端都是液体',ice,519,z=47)
    tag(1265,433,'左端　富甲',mint,502,cue(-2,.6,.43),48)
    tag(1265,580,'右端　富乙',gold,502,cue(-1,.6,.57),48)


def alloy78(i):
    xy=axes78('镉的质量分数','定压　·　铋和镉　·　图 6.17 示意')
    left=lambda z:.77-1.375*z
    right=lambda z:.22+(z-.4)*1.26
    curve(xy,left,0,.4,blue,6)
    curve(xy,right,.4,1,blue,6)
    line(*xy(0,.22),*xy(1,.22),gray,4)
    dash(*xy(.4,.22),*xy(.4,0),gray,3)
    tag(*xy(.53,.81),'熔液',ice,276,z=46)
    tag(*xy(.22,.066),'铋 ＋ 镉',ice,243,z=38)
    tag(*xy(.743,.366),'镉 ＋ 熔液',ice,302,z=40)
    tag(110,522,'413 K',gold,138,z=37)
    dash(*xy(.20,.427),*xy(.20,.74),gray,3)
    tag(*xy(.4,-.226),'0.40',gold,138,z=37)
    tag(*xy(.2,.85),'20%',mint,166,z=41)
    a=.25 if i==21 else mix(.25,.4,cue(1,3.65,.15))
    u=cue(2,2.17,.43) if i==21 else 1
    line(*xy(0,left(a)),*xy(a*u,left(a)),ice,5)
    point(*xy(0,left(a)),mint,12)
    if u>.99:point(*xy(a,left(a)),gold,12)
    if i==21 or a<.272 or a>=.4:
        tag(*xy(.144,.316),'铋＋熔液',ice,212,z=37)
    if i==22 and a>=.4:
        line(*xy(0,.22),*xy(1,.22),gold,5)
        point(*xy(1,.22),mint,11)
        point(*xy(.4,.22),gold,11)
    if i==21:
        tag(1267,256,'总组成　镉 20%',ice,515,z=46)
        tag(1267,419,'左端　纯铋晶体',mint,523,cue(-2,.56,.74),45)
        tag(1266,588,'右端　剩余熔液',gold,538,cue(-1,.56,.67),45)
    else:
        tag(1267,241,'熔液中镉占比增大',gold,543,z=46)
        tag(1267,397,'降到 413 K',gold,537,cue(3,.55,.66),48)
        tag(1267,531,'同时析出铋和镉',mint,519,cue(-2,.55,.65),44)
        tag(1267,684,'三相共存时恒温',ice,542,cue(-1,.51,.71),43)


def s21():
    alloy78(21)


def s22():
    alloy78(22)


def s23():
    tag(798,145,'区域熔炼　·　杂质偏向熔液时',ice,1512,z=48)
    x=373+844*during(2,-1)
    box(194,373,1213,151,'5985a2',11)
    box(x-85,365,170,166,'ba723b',12)
    for j in range(15):
        a=300+72*j
        dot(a if j in (2,8) else max(a,x-67+j%5*31),408+j%4*29,11,gold)
    tag(x,287,'熔区',gold,247,z=49)
    arr(484,612,1167,612,ice,6)
    tag(804,694,'杂质逐渐向右端集中',gold,1468,cue(-2,.63,.61),46)


def s24():
    replay78(True)


def s25():
    tag(800,142,'下一集　·　换成三种组分',ice,1480,z=48)
    a,b,c=(315,612),(735,612),(525,248.27)
    poly([a,b,c,a],GLASS,5)
    for (x,y),s in zip((a,b,c),'甲乙丙'):
        tag(x+(57 if y>600 and x>500 else -57 if y>600 else 0),y+(0 if y>600 else -43),s,ice,116,z=42)
    x,y=525,490.76
    for v,u in [(525,612),(420,430.14),(630,430.14)]:line(x,y,v,u,mint,4,cue(2,.75,.31))
    point(x,y,gold,15)
    tag(1145,328,'两个独立组成',mint,577,z=51)
    tag(1144,508,'怎样读出第三个？',ice,667,cue(-1,.53,.66),46)
    closing_note()


def poster():
    for j in (0,1):
        with layer(1027+j*301,575,.65):
            cylinder78(0,0,not j,j,1)
    tag(1171,689,'第一泡　·　第一滴',mint,675,z=51)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
