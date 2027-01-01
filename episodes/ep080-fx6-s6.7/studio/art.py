"""Episode 080 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def pair80(i):
    tag(801,146,'恒压模型　·　各 1 mol　·　转变温度 300 K',ice,1490,z=45)
    if i==2:
        w=1-.5*cue(1,2.23,.24)
    elif i==7:
        w=.5*(1-cue(2,3.68,.14))
    else:w=1
    w=round(20*w)/20
    t=round(60*cue(3,3.2,.06))/60 if i==1 else 1
    if i==1:
        T=299+min(1,3*t)+max(0,3*t-2)
        right=8*min(1,3*t)+5*max(0,3*t-2)
        left=right+30*min(1,max(0,3*t-1))
        label=f'两份同温　{T:.2f} K'
    else:
        left,right=m.heat(w)
        label='两端趋近 300 K　·　取极限' if w==0 else f'{300-w:g} K　→　{300+w:g} K'
    tag(800,241,label,ice,1334,z=50)
    for j,q in enumerate([gold,mint]):
        x=435+j*733
        v=right if j else left
        box(x-244,350,488,236,'2e5267',24)
        box(x-222,374,444,136,'142d44',15)
        bar(x-179,536,358,20,0 if i==2 and not j else v/43,q)
        if i==2 and not j:
            tag(x,442,'？',q,369,z=84)
        else:
            tag(x,442,f'{v:.2f} J' if w not in (0,.5,1) or 0<t<1 else f'{v:.1f} J',q,408,z=67)
        if i==7 or i==21:
            tag(x,651,'熔化　有潜热' if not j else '连续　无潜热',q,625,z=47)
        else:
            tag(x,651,'左　吸热' if not j else '右　吸热',q,540,z=48)
    if i==21:
        tag(797,727,'潜热看跳跃　·　热容看斜率',ice,1386,cue(-2,.53,.67),45)
    if i==1:tag(799,727,'相差的 30 J 花到哪儿了？',ice,1396,cue(-2,.59,.72),47)


def s01():
    pair80(1)


def s02():
    pair80(2)


def s03():
    tag(794,144,'同样跨过转变温度',ice,1455,z=50)
    box(947,213,566,467,PAPER,18)
    for j,s in enumerate(['上册　§6.7','二级相变','414–418 页']):
        tag(1229,305+j*136,s,TEAL if j==1 else navy,527,z=51)
    arr(198,602,839,602,ice,4)
    arr(198,602,198,242,ice,4)
    tag(171,201,'吸热',ice,213,z=44)
    tag(612,666,'温度',ice,311,z=44)
    for j,q in enumerate([gold,mint]):
        line(227,557,501,468,ice,6)
        p=cue(2+j,1.91,.18)
        y=468-135*(1-j)
        line(501,468,501,y,q,5,p)
        line(501,y,501+p*288,y-54*p,q,7)
    tag(820,367,'？',ice,113,z=58)


def info80(y,s,q=ice,k=0):
    tag(1254,y,s,q,571,cue(k,.47,.62),46)


def heat80(i):
    first=i==6
    tag(797,144,'恒压模型　·　1 mol　·　从 299 K 起计',ice,1478,z=46)
    xy=graph(210,616,699,361,[(299,'299'),(300,'300'),(301,'301')],[(0,'0'),(8,'8'),(38,'38'),(43,'43')] if first else [(0,'0'),(4,'4'),(8,'8'),(13,'13')],xi=298.94,xf=301.06,yi=-1,yf=46 if first else 14,fs=38)
    tag(300,209,'累计吸热 / J',ice,515,z=43)
    tag(568,722,'温度 / K',ice,445,z=45)
    y0=38 if first else 8
    q=gold if first else mint
    line(*xy(299,0),*xy(300,8),mint,7)
    if i==6:
        v=cue(5,2.45,.18)
        line(*xy(300,8),*xy(300,38),gray,6,.7)
        line(*xy(300,8),*xy(300,8+30*v),gold,9)
        point(*xy(300,8+30*v),gold,13)
    line(*xy(300,y0),*xy(301,y0+5),blue,7)
    if i==4:
        t=cue(2,1.67,.31)
        v=cue(4,1.53,.28)
        point(*xy(299+t+v,8*t+5*v),ice,13)
        info80(276,'右　连续模型',mint)
        info80(409,'前 1 K　吸热 8 J',mint,3)
        info80(536,'后 1 K　吸热 5 J',blue,5)
        info80(668,'8 ＋ 5 ＝ 13 J',ice,-1)
    if i==5:
        w=1-.5*cue(1,1.46,.28)
        for k,z in [(0,8-8*w),(1,8+5*w)]:
            x=300+(2*k-1)*w
            dash(*xy(x,z),*xy(x,-1),ice,3)
            dash(*xy(x,z),*xy(301.05,z),gray,3)
            point(*xy(x,z),mint if not k else blue,12)
        bracket(*xy(301,8-8*w),*xy(301,8+5*w),gold,5)
        info80(259,'目标　各留 0.5 K',ice)
        info80(396,'低温侧　4 J',mint,2)
        info80(517,'高温侧　2.5 J',blue,3)
        info80(657,'窗口吸热　6.5 J',gold,4)
    if i==6:
        info80(251,'左　纵轴改量程',gold)
        info80(386,'300 K　熔化',ice,3)
        bar(1038,449,418,31,v,gold)
        info80(536,'38 − 8 ＝ 30 J',gold,-2)
        info80(673,'潜热　30 J',gold,-1)


def s04():
    heat80(4)


def s05():
    heat80(5)


def s06():
    heat80(6)


def s07():
    pair80(7)


def tangent80(i):
    first=i!=11
    tag(795,144,'定压模型　·　同减低温侧切线　·　放大差别' if first else '定压　·　仍减同一切线　·　纵轴再放大约 7.6 倍',ice,1473,z=46)
    xy=graph(239,615,649,347,[(299,'299'),(300,'300'),(301,'301')],[(-.10,'−0.10'),(-.05,'−0.05'),(0,'0')] if first else [(-.01,'−0.01'),(0,'0')],xi=298.91,xf=301.09,yi=-.122 if first else -.016,yf=.018 if first else .0025,fs=36)
    tag(376,213,'μ 减切线 / (J/mol)',ice,660,z=41)
    tag(582,717,'温度 / K',ice,498,z=45)
    for k,(u,v,q) in enumerate([(299,300,mint),(300,301,gold)]):
        def f(t):return m.residual(t,first,bool(k))
        curve(xy,f,u,v,q,7)
        t=cue(1+k,2.43,.39)
        x=299+t if not k else 301-t
        point(*xy(x,f(x)),q,12)
    if i>8:
        for k,q in enumerate([mint,gold]):
            x=300+(.8 if k else -.8)
            dash(*xy(x,(-.1 if first and k else 0)*(x-300)),*xy(300,0),ice,4)
        point(*xy(300,0),ice,11)
    if i==8:
        info80(295,'左　熔化',gold)
        info80(434,'300 K 交点',ice,2)
        info80(586,'μ 固 ＝ μ 液',mint,-1)
        info80(690,'μ　摩尔吉布斯自由能',ice,-2)
    if i==9:
        info80(229,'300 K　看原曲线',ice)
        info80(313,'原斜率 ＝ 图上斜率 − 10',ice,2)
        info80(416,'固态　0 → −10.00',mint,2)
        info80(509,'液态　−0.1 → −10.10',gold,3)
        info80(603,'原斜率 ＝ −Sₘ',ice,-2)
        info80(690,'单位　J/(mol·K)',ice)
    if i==11:
        info80(234,'右　连续转变',mint)
        info80(312,'300 K 两侧极限',ice,2)
        info80(396,'Sₘ ＝ 10.00 J/(mol·K)',mint,3)
        info80(502,'摩尔体积也相等',ice,4)
        info80(662,'热容　8 → 5 J/(mol·K)',gold,-1)


def s08():
    tangent80(8)


def s09():
    tangent80(9)


def s10():
    u=cue(2,.9);v=cue(3,1.);w=cue(4)
    line(150,600,800,600,gray,4);line(150,600,150,190,gray,4)
    tag(480,706,'温度 / K',gray,300,z=40);tag(240,160,'摩尔熵',gray,260,z=40)
    path([(170,520),(470,470)],mint,8);path([(470,310),(780,262)],gold,8,.3+.7*u)
    if u>.02:line(470,470,470,470-160*u,HOT,9)
    dash(470,470,470,600,gray,3);tag(470,646,'300',ice,140,z=46)
    tag(300,440,'固体 10.00',mint,300,z=42);tag(640,236,'液体 10.10',gold,300,u,42)
    tag(360,360,'＋0.10',HOT,200,u,50)
    box(950,250,90,330,gold,4,a=.2)
    if v>.02:box(950,580-330*v,90,330*v,gold,4,a=.9)
    bracket(916,250,916,580,ice,3);tag(870,214,'300 K',ice,170,v,42)
    tag(995,626,'0.10',HOT,160,z=46)
    tag(1290,250,'300 × 0.10',ice,440,v,52)
    tag(1290,346,'＝ 30 J/mol',gold,460,w,58)
    tag(1290,500,'熵跳了一步',HOT,460,cue(5),52)
    tag(1290,600,'潜热就留下来',gold,460,cue(6),52)
    tag(1230,706,'熵的单位　J/(mol·K)',gray,600,z=36)


def s11():
    tangent80(11)


def s12():
    tag(797,145,'定压　·　右侧样品　·　熵连续的模型',ice,1495,z=47)
    xy=graph(230,610,692,341,[(299,'299'),(300,'300'),(301,'301')],[(9.98,'9.98'),(10,'10.00'),(10.02,'10.02')],xi=298.9,xf=301.1,yi=9.97,yf=10.025,fs=36)
    tag(342,217,'摩尔熵 / [J/(mol·K)]',ice,605,z=41)
    tag(583,718,'温度 / K',ice,452,z=43)
    def f(x):
        return m.state(x,False,x>300)[1]
    for u,v,q in [(299,300,mint),(300,301,gold)]:
        curve(xy,f,u,v,q,7)
    dash(*xy(300,9.97),*xy(300,10),gray,4)
    x=299+cue(2,2.62,.38)+cue(4,2.49,.34)
    point(*xy(x,f(x)),ice,13)
    info80(256,'熵在 10.00 接上',ice)
    info80(411,'左极限　8 / 300',mint,2)
    info80(533,'右极限　5 / 300',gold,4)
    info80(665,'斜率　J/(mol·K²)',ice,2)


def s13():
    u=cue(1,.9);v=cue(4,.9);w=cue(5)
    for j,(t,q,fn) in enumerate((('自由能',ice,None),('摩尔熵',blue,None),('热容',gold,None))):
        y=270+190*j
        a=(1,.35+.65*max(u,v),max(.15,u))[j]
        line(260,y+62,780,y+62,gray,3,a)
        tag(160,y,t,q,200,a,46)
        if j==0:path([(260+8*k,y-44+ .00018*(8*k)**2) for k in range(65)],q,8,a)
        if j==1:path([(260,y+50),(520,y-14),(780,y-52)],q,8,a)
        if j==2:
            line(260,y-36,518,y-36,q,8,a);line(522,y+12,780,y+12,q,8,a)
            dash(520,y-36,520,y+12,q,3,a)
            tag(380,y-4,'8',q,90,a,46);tag(650,y-22,'5',q,90,a,46)
    dash(520,196,520,712,gray,3)
    for j,k in ((0,v),(1,max(u,v))):
        if k>.05:
            arr(850,300+190*j,850,420+190*j,mint,8)
            tag(960,360+190*j,'求导',mint,160,k,44)
    tag(850,718,'300 K',gray,160,z=38) if False else None
    tag(1290,246,'熵的斜率 × 温度',blue,480,u,50)
    tag(1290,346,'＝ 定压摩尔热容',gold,480,cue(2),52)
    tag(1290,490,'自由能很平顺',ice,480,v,46)
    tag(1290,570,'求两次导数才看见跳',gold,480,w,46)
    tag(1290,676,'Cₚ,ₘ ＝ −T (∂²μ/∂T²)ₚ',mint,480,w,42)


def s14():
    tag(796,148,'图 6.57　·　定压示意　·　横轴温度　虚线处转变',ice,1473,z=45)
    for j,name in enumerate(['摩尔体积','摩尔焓','化学势 μ','摩尔熵','定压热容']):
        x=223+273*j
        tag(x+115,231,name,ice,265,z=43)
        for i in [0,1]:
            y=457+222*i
            q=gold if not i else mint
            if j==0:tag(119,y-72,'一级' if not i else '二级',q,158,z=45)
            u=cue(3 if i==0 else 6,.51,.71)
            with layer(x,y,1,opacity=.54+.46*u):
                arr(0,0,239,0,gray,3)
                arr(0,0,0,-176,gray,3)
                dash(115,0,115,-167,ice,3)
                if j==2:
                    def f(a):
                        b=(a-115)/100
                        return -110+39*b+(0 if i or b<0 else 35*b)+(16 if b<0 else 9)*b*b
                    path([(a,f(a)) for a in range(15,217)],q,5)
                elif j==4:
                    line(14,-122,115,-122,q,6)
                    line(115,-65,218,-65,q,6)
                    for d in (65,122):point(115,-d,q,6,True)
                else:
                    b=72 if not i else 92
                    c=b+45 if not i else b
                    line(14,-24,115,-b,q,5)
                    line(115,-c,216,-c-24,q,5)
                    if not i:
                        for d in (b,c):point(115,-d,q,6,True)
                tag(244,21,'T',ice,51,z=34)
    tag(801,737,'只画两侧单相热容　·　熔化潜热另计　·　纵轴各取量程',ice,1401,z=39)


def s15():
    tag(797,145,'经典二级相变　·　沿转变线看两侧极限',ice,1496,z=46)
    arr(191,611,778,611,ice,4)
    arr(191,611,191,227,ice,4)
    tag(139,221,'压力',ice,164,z=39)
    tag(670,679,'温度',ice,205,z=43)
    line(238,551,722,287,mint,6)
    v=cue(-2,2.33,.29)
    point(316+302*v,551-78*264/484-302*v*264/484,mint,13)
    tag(1153,254,'ΔH ＝ 0　　ΔV ＝ 0',gold,745,z=49)
    tag(1152,379,'ΔH / (TΔV)　得到 0 / 0',ice,795,cue(2,.5,.6),44)
    tag(1152,512,'V₁ ＝ V₂　沿线保持',mint,695,cue(-2,.58,.7),45)
    tag(1154,641,'S₁ ＝ S₂　沿线保持',blue,696,cue(-1,.58,.7),45)


def s16():
    tag(801,145,'液氦 ⁴He　·　图 6.58 示意　·　不读峰高',ice,1493,z=47)
    xy=graph(223,603,736,349,[(1,'1'),(2.17,'2.17'),(3,'3')],[],xi=.85,xf=3.15,yi=0,yf=1.08,fs=38)
    tag(262,215,'定压热容',ice,402,z=44)
    tag(578,715,'温度 / K',ice,455,z=44)
    def cp(t):
        if t<=2.17:return .11+.88*(1-((2.17-t)/1.17)**.36)
        return .15+.84*exp(-11*(t-2.17)**.72)+.15*(t-2.17)
    for a,b,q in [(1,2.17,mint),(2.17,3,gold)]:
        curve(xy,cp,a,b,q,6)
    dash(*xy(2.17,0),*xy(2.17,.99),ice,3)
    x=3-.83*cue(4,2.11,.34)
    point(*xy(x,cp(x)),ice,12)
    info80(281,'沿饱和线冷却',ice)
    info80(424,'约 2.17 K',mint,-2)
    info80(584,'λ 形异常',gold,-1)
    info80(703,'没有熔化',ice,-1)


def s17():
    tag(796,145,'⁴He　·　图 6.59 拓扑示意　·　坐标非等比例',ice,1488,z=47)
    arr(152,625,989,625,ice,4)
    arr(152,625,152,215,ice,4)
    tag(99,220,'压力',ice,169,z=40)
    tag(864,702,'温度',ice,209,z=41)
    path([(155,309),(255,331),(431,299),(511,266),(592,211)],ice,5)
    line(431,299,547,568,mint,6)
    path([(155,587),(331,584),(547,568),(720,513),(860,421)],gold,6)
    point(860,421,gold,10)
    tag(871,378,'临界点',gold,211,z=39)
    tag(305,242,'固体',ice,177,z=43)
    tag(309,411,'氦 Ⅱ',mint,186,z=47)
    tag(677,383,'氦 Ⅰ',gold,205,z=47)
    tag(853,566,'气体',ice,172,z=43)
    tag(425,520,'λ 线',mint,123,z=36)
    point(547,568,mint,11)
    tag(513,673,'λ 点　2.17 K',mint,321,z=41)
    t=cue(2,1.42,.22)
    line(738,479,329,479,gray,2)
    point(738-409*t,479,ice,13)
    info80(266,'换较高恒压　向左降温',ice)
    info80(395,'氦 Ⅰ　→　氦 Ⅱ',mint,3)
    info80(520,'超流转变',mint,3)
    info80(650,'交点温度随压力变',ice,4)


def s18():
    tag(801,145,'超导转变示意　·　零外场　·　极弱探测电流',ice,1508,z=46)
    arr(194,612,936,612,ice,4)
    arr(194,612,194,247,ice,4)
    tag(172,204,'直流电阻',ice,266,z=43)
    tag(832,691,'温度',ice,245,z=43)
    line(217,612,538,612,mint,9)
    line(538,471,884,295,gold,7)
    dash(538,611,538,239,ice,3)
    tag(535,677,'Tc',mint,166,z=42)
    t=cue(-3,3.2,.29)
    x=853-551*t
    point(x,612 if x<538 else 471-(x-538)*176/346,ice,13)
    info80(307,'正常态　有电阻',gold,2)
    info80(485,'超导态　零电阻',mint,-2)
    info80(634,'低于临界温度',ice,-1)


def s19():
    tag(798,146,'铁磁体升温　·　零外场　·　微观示意',ice,1471,z=47)
    t=cue(1,5.23,.12)
    for i in range(24):
        x=246+i%6*113
        y=279+i//6*102
        a=t*(i*2.399+sin(g.T+i)*.91)
        arr(x-30*cos(a),y+30*sin(a),x+30*cos(a),y-30*sin(a),mint,6)
    tag(537,686,'局部磁矩仍在',ice,746,z=45)
    info80(271,'低温　磁畴内有序',mint)
    info80(418,'居里点　自发磁化消失',gold,3)
    info80(570,'高温　顺磁体',ice,-1)
    info80(693,'仍是固体',ice,4)


def s20():
    tag(798,147,'等原子比铜锌合金　·　两种位置的占位示意',ice,1509,z=45)
    t=cue(2,4.63,.21)
    for k in range(24):
        a=k%6
        b=k//6
        x=229+111*a
        y=268+112*b
        q=(a+b)%2
        dot(x,y,42,ice if q==0 else gray,3)
        u=k//2
        flip=u in (0,2,4,7,9,10)
        c=q^int(flip and u/14<t)
        dot(x,y,29,gold if c else mint)
    tag(509,695,'铜　12　　　锌　12',ice,736,z=43)
    info80(252,'亮圈、暗圈　两套位置',ice)
    info80(389,'绿色　铜　　金色　锌',ice)
    info80(529,'升温　长程有序减弱',gold,3)
    info80(661,'占位趋于随机',ice,-1)


def s21():
    tag(797,142,'恒压模型　·　各 1 mol　·　299 K → 301 K',ice,1473,z=47)
    tag(292,222,'累计吸热 / J',ice,514,z=42)
    xy=graph(196,605,678,329,[(299,'299'),(300,'300'),(301,'301')],[(0,'0'),(13,'13'),(43,'43')],xi=298.92,xf=301.1,yi=-2,yf=46,fs=39)
    tag(537,713,'温度 / K',ice,424,z=43)
    line(*xy(299,0),*xy(300,8),ice,7)
    line(*xy(300,8),*xy(300,38),gold,8)
    line(*xy(300,38),*xy(301,43),gold,7)
    line(*xy(300,8),*xy(301,13),mint,7)
    u=cue(2,1.94,.25)
    point(*xy(300,8+u*30),gold,13)
    x,y=xy(300,23)
    tag(x-142,y,'30 J',gold,194,cue(2,.53,.68),49)
    v=cue(-2,3.16,.17)*2
    point(*xy(299+v,8*min(1,v)+5*max(0,v-1)),mint,13)
    for j,q in enumerate([gold,mint]):
        a=267+j*154
        box(992,a-57,507,112,'2e5267',14)
        tag(1244,a,'熔化　43.0 J' if j==0 else '连续　13.0 J',q,476,z=51)
    info80(556,'右侧　8 → 5 J/K',mint,-2)
    info80(691,'热容改变　曲线拐弯',ice,-1)


def s22():
    tag(796,144,'下一集　·　同一份铁碳合金',ice,1471,z=48)
    for j,q in enumerate([mint,gold]):
        x=441+710*j
        box(x-227,257,454,223,'346081',17)
        for i in range(7):
            u=x-173+59*i
            y=315+78*(i%2)
            if not j:line(u,y,u+29,y+41,navy,16)
            else:box(u,y,23,47,q,5)
        tag(x,568,'石墨' if not j else '渗碳体',q,637,cue(3+j,.48,.64),49)
    closing_note()


def poster():
    arr(882,610,1463,610,ice,5)
    arr(882,610,882,240,ice,5)
    for y,q in [(388,gold),(498,mint)]:
        poly([(899,596),(1148,498),(1148,y),(1430,y-74)],q,8)
    tag(1150,705,'一段跳跃　·　一处拐弯',ice,716,z=45)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
