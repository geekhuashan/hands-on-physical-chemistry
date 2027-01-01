"""Episode 081 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


STEEL81='99b5c3'
DK81='071421'
ML81='a56430'
GAMMA81='4cb7be'


def cast81(x,y,j,t=1,w=1):
    with layer(x,y,w):
        poly([(-246,112),(246,112),(219,147),(-272,147),(-272,-81),(-246,-120)],'516476')
        box(-246,-120,492,235,STEEL81,13)
        for k in range(5):
            for i in range(10):
                a,b=-221+45*i+15*((k+i)%3),-98+k*43+9*((k+i)%2)
                line(a,b,a+13,b-8,'d9e6e5',3,.55)
        g.c.save()
        g.c.rectangle(-246,-120,492*t,235)
        g.c.clip()
        if j==1:
            for k in range(-2,3):
                a=k*93
                path([(a-10,-109),(a+17,-51),(a-13,53),(a+32,99)],'eef6f0',22)
                for i in range(2):
                    b=-51+104*i
                    line(a+16-28*i,b,a+81,b-27,'eef6f0',16)
        else:
            for a,b,l,d in [(-197,-84,111,49),(-169,30,65,55),(-60,16,98,-74),(38,-83,88,33),(182,-61,25,78),(67,11,96,64),(-67,77,86,-61),(-106,-5,43,-25),(-213,58,42,-67),(48,92,69,0),(95,-39,32,34)]:
                poly([(a,b),(a+.37*l-6,b+.47*d+9),(a+l,b+d),(a+.46*l+8,b+.44*d-11)],DK81)
        g.c.restore()
        if t<1:line(-246+492*t,-110,-246+492*t,107,ice,8)


def twins81(answer=False):
    tag(795,147,'同炉两样　·　截面示意　·　忽略基体固溶碳' if answer else '同炉两样　·　同倍率截面示意　·　两种极限',ice,1485,z=47)
    for j,q in enumerate((mint,gold)):
        x=419+751*j
        t=1 if answer else cue(5,1.34,.34)
        cast81(x,411,j,t)
        tag(x,226,'全样 100 g　碳 3 g',ice,642,z=49)
        s=['黑片成群','找不到黑片'][j] if not answer else ['缓冷　易石墨化','快冷　抑制石墨化'][j]
        tag(x,625,s,q,615,cue(((2 if j==0 else 4) if answer else 6+j),.52,.63),50)
        if answer:
            tag(x,712,['灰口　石墨 3 g','白口　渗碳体约 45 g'][j],q,669,cue(-2,.47,.62),46)
    if not answer:tag(799,724,'右边的碳去哪儿了？',ice,1343,cue(-2,.48,.64),53)


def s01():
    twins81()


def weight81(x,y,s,q):
    box(x-230,y-31,460,129,'204b62',15)
    box(x-215,y-13,430,96,navy,13)
    box(x-252,y-48,504,29,STEEL81,8)
    tag(x,y+37,s,q,419,z=58)


def s02():
    tag(801,144,'只称含碳的相　·　两份各含碳 3 g',ice,1499,z=49)
    for j,q in enumerate((mint,gold)):
        x=428+j*740
        tag(x,249,'单质碳' if not j else '铁的化合物',q,637,z=54)
        t=cue(2,1.52,.16)
        for k in range(4+j*3):
            a=x-87-74*j+k*51
            box(a,442-55*(1-t)-62*j,38,65+j*62,q,5)
        weight81(x,555,('3 g' if t>.998 else '…') if not j else '？',q)
    tag(801,726,'右盘要把多少铁也称进去？',ice,1456,cue(-1,.45,.61),47)


def s03():
    tag(801,143,'从磁性到晶格　·　加进碳后会怎样？',ice,1496,z=46)
    box(882,217,658,483,PAPER,16)
    for i,s in enumerate(['上册　§6.8','铁–碳系统的相图','418–421 页']):
        tag(1211,305+149*i,s,TEAL if i==1 else navy,618,z=52)
    t=cue(2,2.2,.3)
    for j in range(4):
        for i in range(5):
            a,b=210+i*123,249+j*112
            dot(a,b,29,STEEL81)
            if i<4 and j<3 and (i+j)%4==0:point(a+61,b+56-94*(1-t),gold,17)
    tag(457,699,'占位示意　·　大铁　小碳',ice,710,z=43)


def read81(y,s,q=ice,k=0,z=48):
    tag(1218,y,s,q,668,cue(k,.42,.59),z)


def s04():
    tag(793,144,'室温极限　甲　·　忽略铁素体里的碳',ice,1473,z=49)
    for j in range(3):
        u=cue(2+j,1.41,.35)
        s=54
        cy=242+147*j+29*(1-u)
        for i in range(6):
            cx=187+sqrt(3)*s*i+42*j
            pts=[(cx+s*cos(pi/6+k*pi/3),cy+.78*s*sin(pi/6+k*pi/3)) for k in range(6)]
            path(pts+[pts[0]],mint,5)
            for x,y in pts:dot(x,y,10,mint)
    tag(469,707,'石墨片层　·　每层只画一行',ice,790,z=41)
    read81(288,'黑片放大',ice)
    read81(414,'层状的石墨',mint,4)
    read81(562,'碳　100%',mint,-2)
    read81(684,'石墨　3 g',mint,-1,55)


def s05():
    tag(802,148,'换到乙　·　按化学式计数　·　用教材近似值',ice,1469,z=46)
    for i in range(4):
        x,y=312+i%2*292,337+i//2*228
        q=gold if not i else STEEL81
        t=cue(2 if not i else 3,.56+i*.12,.39)
        dot(x,y,85,q,0,.36+.64*t)
        tag(x,y,'C' if not i else 'Fe',DK81,153,z=55)
    tag(444,724,'计数图　·　不表示晶格',ice,756,z=40)
    read81(250,'1 个碳　＋　3 个铁',ice,2)
    read81(392,'渗碳体　Fe₃C',gold,-3,58)
    read81(518,'12 ÷ (3 × 56 ＋ 12)',ice,-2)
    read81(653,'碳占质量约 6.67%',gold,-1,53)


def s06():
    tag(797,144,'室温极限　乙　·　碳全在渗碳体里',ice,1446,z=49)
    tag(801,254,'3 g ÷ 6.67% ≈ 45 g',gold,1360,z=65)
    cm=m.inventory()[1]/100
    x,w,y=191,1214,433
    box(x,y,w,98,STEEL81,4)
    box(x,y,w*cm,98,gold,4)
    box(x,y,w*.03,98,'db6b32',4)
    tag(x+17,368,'碳 3 g','ffba8b',238,z=41)
    tag(x+w*(cm+.03)/2,y+51,'铁约 42 g',navy,412,cue(3,.43,.59),49)
    tag(x+w*(cm+1)/2,y+51,'其余铁约 55 g',navy,554,cue(-2,.43,.64),49)
    bracket(x,567,x+w*cm,567,gold,5)
    tag(x+w*cm/2,637,'渗碳体约 45 g',gold,592,z=48)
    tag(804,729,'总质量　100 g　·　铁合计 97 g',ice,1183,cue(-1,.48,.65),46)


def s07():
    tag(798,144,'常压低温　·　终态示意　·　比较同量的铁和碳',ice,1490,z=45)
    arr(199,654,199,234,gray,4)
    tag(430,218,'吉布斯自由能',ice,554,z=41)
    line(257,355,830,355,gold,8)
    line(257,576,830,576,mint,8)
    tag(553,306,'含渗碳体　亚稳',gold,612,z=47)
    tag(553,653,'含石墨　稳定',mint,654,z=47)
    arr(521,387,521,544,ice,6)
    read81(270,'石墨怎样长大？')
    read81(368,'先成核　再聚碳',mint,5)
    r=cue(5,.94,.38)
    dot(1213,523,19,mint,0,r)
    dot(1213,523,27,ice,3,r)
    t=cue(-3,2.19,.26)
    for i in range(6):
        a=i*pi/3
        point(1213+(221-167*t)*cos(a),523+(110-56*t)*sin(a),mint,16)
    read81(709,'冷得快　可能来不及',gold,-1)


def full81(i):
    caption={8:'铁–渗碳体　·　排除石墨　·　常压亚稳平衡示意',9:'图 6.60　·　常压亚稳相区　·　按教材近似重绘',12:'换回图 6.60　·　含碳 3%　·　常压亚稳平衡'}
    tag(801,141,caption[i],ice,1476,z=46)
    xy=graph(231,654,1205,420,[(0,'0'),(.8,'0.8'),(1.7,'1.7'),(3,'3.0'),(4.3,'4.3'),(6.67,'6.67')],[(400,'400'),(700,'700'),(1145,'1145'),(1494,'1494')],xi=0,xf=6.67,yi=400,yf=1650,fs=39,grid=False)
    tag(136,215,'℃',ice,151,z=40)
    tag(813,738,'全样含碳量　质量 %',ice,758,z=44)
    tag(226,740,'Fe',ice,171,z=41)
    tag(1423,740,'Fe₃C',gold,231,z=42)
    def seg(p,q=ice,w=5,a=1):
        path([xy(*v) for v in p],q,w,a)
    liq=[(0,1540),(.71,1494),(1.7,1494-349*(1.7-.71)/3.59),(3,m.tie(0)[2]),(4.3,1145),(4.93,1275),(5.85,1417),(6.67,1500)]
    if i==8:
        for j,(a,b) in enumerate(liq):
            X,Y=xy(a,b)
            t=cue(-2,.55,1.07-j*.24)
            dash(X,Y+12,X,564,gray,2,.51)
            box(X-33,569,66,64,STEEL81,7)
            box(X-27,576,54,51,ML81,4)
            box(X-27,624-38*t,54,4+38*t,mint,4)
            dot(X,Y,10+3*t,gold,0,.25+.75*t)
        seg(liq,gold,6,cue(-1,1.47,.15))
        box(428,454,715,67,navy,14,0,cue(-1,.51,.6))
        tag(786,487,'开始凝固　·　液相线',gold,685,cue(-1,.52,.62),45)
        tag(934,203,'图 6.60　·　按教材近似重绘',ice,1035,z=38)
        return
    seg(liq,ice)
    seg([(6.67,400),(6.67,1500)],gold,4)
    seg([(0,1540),(.1,1494),(0,1400)])
    seg([(0,1400),(.2,1494),(1.7,1145),(.8,700),(0,910)])
    for j,(a,b,y) in enumerate([(.1,.71,1494),(1.7,6.67,1145),(.02,6.67,700)]):
        seg([(a,y),(b,y)],gold if j==0 else mint,5)
    seg([(0,910),(.02,700),(0,411)],ice,3)
    def name(x,y,s,q=ice,w=192,z=39):tag(*xy(x,y),s,q,w,z=z)
    name(4.04,1549,'液体')
    name(1.932,1275,'γ＋液',ice,159,36)
    name(5.998,1241,'液＋Fe₃C',ice,222,36)
    name(.739,1138,'γ',gold)
    name(5.17,911,'γ ＋ Fe₃C',ice,335)
    name(5.17,534,'α ＋ Fe₃C',ice,363)
    name(.229,776,'α+γ',ice,77,31)
    for x,y,n in [(1.7,1145,'E'),(4.3,1145,'C'),(.8,700,'S'),(6.67,1145,'F'),(6.67,700,'K'),(.02,700,'P')]:
        X,Y=xy(x,y)
        point(X,Y,mint,8)
        tag(X+(49 if n in 'FK' else 36),Y+(0 if n in 'FK' else 36),n,mint,61,z=37)
    if i==9:
        t=cue(-1,.69,.77)
        dashed_box(221,229,194,121,gold,4,t,8)
        tag(1005,193,'低碳区另放大　·　左边缘有极窄 α 区',ice,1043,t,36)
    else:
        X,Y=xy(3,m.tie(0)[2])
        u=cue(-3,1.78,.27)
        dash(X,223,X,652,gold,4)
        point(X,246+(Y-246)*u,gold,12)
        tag(912,195,'初生 γ 奥氏体',gold,933,cue(-1,.48,.68),43)


def s08():
    full81(8)


def s09():
    full81(9)


def s10():
    tag(796,146,'图 6.61　·　放大低碳区　·　按正文近似重绘',ice,1453,z=45)
    xy=graph(184,625,801,388,[(0,'0'),(.1,'0.1'),(.2,'0.2'),(.71,'0.71'),(1,'1')],[(1200,'1200'),(1400,'1400'),(1494,'1494'),(1600,'1600')],xi=0,xf=1,yi=1200,yf=1600,grid=False,fs=35)
    tag(144,199,'℃',ice,137,z=36)
    tag(561,726,'含碳量　质量 %',ice,631,z=44)
    for pol,q in [([(0,1540),(.1,1494),(0,1400)],mint),([(0,1540),(.1,1494),(.71,1494)],blue),([(0,1400),(.1,1494),(.2,1494)],GRAPE)]:
        poly([xy(*v) for v in pol],q,0,.78)
    for a in [[(0,1540),(.71,1494),(1,1465.8)],[(0,1540),(.1,1494),(0,1400),(.2,1494), (1,1307.87)]]:
        path([xy(*v) for v in a],ice,5)
    line(*xy(.1,1494),*xy(.71,1494),gold,7)
    for x,n in [(.1,'H'),(.2,'J'),(.71,'B')]:
        X,Y=xy(x,1494)
        point(X,Y,gold,9)
        tag(X+(9 if n=='H' else 0),Y+116 if n=='H' else Y-82 if n=='J' else Y-59,n,gold,54,z=36)
        dash(X,Y+12 if n=='H' else Y-12,X,Y+96 if n=='H' else Y-59 if n=='J' else Y-27,gold,2)
    for x,y,n in [(.59,1564,'液体'),(.788,1410,'γ＋液'),(.41,1272,'γ')]:
        tag(*xy(x,y),n,ice,224,z=38)
    tag(196,461,'N',ice,38,z=34)
    tag(213,270,'A',ice,43,z=34)
    tag(1297,247,'约 1494 ℃',gold,472,z=47)
    for k,(q,s) in enumerate([(mint,'AHN　δ 高温铁'),(blue,'AHB　δ ＋ 液'),(GRAPE,'NHJ　δ ＋ γ')]):
        tag(1298,315+67*k,s,q,475,z=43)
    tag(1298,536,'H ＋ B　→　J',gold,468,cue(2,.44,.56),44)
    tag(1298,612,'J　γ 奥氏体',ice,462,cue(-2,.42,.61),45)
    tag(1297,703,'δ ＋ 液 → γ',gold,485,cue(-2,.46,.58),51)


def s11():
    tag(802,148,'包晶　·　高温铁和液体的接触面',ice,1468,z=49)
    box(168,215,630,470,'225478',23)
    a=cue(2,2.99,.24)
    dot(481,445,143+53*a,mint)
    dot(481,445,143-47*a,'637a86')
    tag(482,441,'δ',ice,200,z=67)
    tag(261,265,'液体',ice,172,z=43)
    tag(631,437,'γ',navy,73,a,64)
    read81(289,'δ ＋ 液',ice)
    read81(445,'界面长出 γ',mint,2)
    read81(613,'包晶反应',gold,-1,58)


def s12():
    full81(12)

def s13():
    tag(801,145,'放大 γ ＋ 液　·　总含碳量 3%　·　相界线简化',ice,1506,z=46)
    xy=graph(173,611,785,321,[(1.7,'1.7'),(3,'3.0'),(4.3,'4.3')],[(1145,'1145')],xi=1,xf=4.7,yi=1125,yf=1300,fs=38)
    tag(129,238,'℃',ice,141,z=40)
    tag(559,710,'各相含碳量　质量 %',ice,693,z=42)
    for j,q in enumerate([mint,blue]):
        p=m.tie(0)
        a=m.tie(1)
        line(*xy(p[j],p[2]),*xy(a[j],a[2]),q,7)
    dash(*xy(3,1125),*xy(3,1300),ice,4)
    v=cue(1,5.5,.14)
    a,b,h=m.tie(v)
    line(*xy(a,h),*xy(b,h),gold,6)
    point(*xy(a,h),mint,13)
    point(*xy(b,h),blue,13)
    point(*xy(3,h),gold,7)
    tag(562,223,'初生 γ　　｜　　余液',ice,639,z=43)
    read81(241,'目标　1145 ℃',ice,0,44)
    read81(381,f'γ　{a:.2f}%',mint,0,49)
    read81(502,f'液　{b:.2f}%',blue,0,49)
    read81(655,'共晶前一刻',gold,-2,46)


def s14():
    tag(795,149,'共晶前一刻　·　按图 6.60 近似成分',ice,1484,z=46)
    for j,(s,q) in enumerate([('γ　1.7%',mint),('全样　3.0%',gold),('液　4.3%',blue)]):
        x=286+513*j
        tag(x,269,s,q,448,z=54)
        if j:line(x-513,353,x,353,ice,6)
    for j,q in enumerate([mint,gold,blue]):point(286+513*j,353,q,15)
    for j in range(2):
        x=286+513*j
        t=cue(2,1.37,.19)
        bracket(x,415,x+513,415,gold,5)
        dot(x+(t if j==0 else 1-t)*513,415,12,gold)
        tag(x+256,478,'1.3 个百分点',gold,486,z=42)
    bar(185,572,1230,55,1,blue)
    bar(185,572,1230,55,.5,mint,False)
    tag(490,702,'初生 γ　50 g',mint,598,cue(-2,.46,.59),52)
    tag(1111,702,'剩余液体　50 g',blue,613,cue(-1,.46,.59),52)


def melt81(t):
    box(170,243,687,390,GAMMA81,13)
    box(509,243,348,390,'4168a3',12)
    for i in range(7):
        a=513+i*49
        if t>0:
            box(a,243,49,390*t,GAMMA81 if i%2 else gold,2)
    tag(335,438,'初生 γ',DK81,317,z=51)
    if t<.62:tag(684,543,'余液',ice,273,z=45)
    if t>.98:
        box(538,384,293,99,navy,12)
        tag(685,435,'γ ＋ Fe₃C',ice,282,z=43)
    tag(337,706,'50 g',mint,337,z=48)
    tag(683,706,'原余液 50 g',ice,349,z=42)
    bracket(511,651,855,651,gold,4)


def s15():
    tag(798,145,'约 1145 ℃　·　共晶线 E C F　·　宽度按质量分半',ice,1462,z=46)
    melt81(cue(3,2.29,.33))
    read81(295,'原余液　4.3% 碳',blue)
    read81(417,'液 → γ ＋ Fe₃C',gold,3)
    read81(546,'共晶反应',ice,4)
    read81(692,'右半　莱氏体',gold,-1,54)


def s16():
    tag(799,144,'再降温　·　已全凝固　·　沿 E 到 S 读 γ',ice,1483,z=46)
    xy=graph(195,618,735,348,[(.8,'0.8'),(1.7,'1.7'),(3,'3.0'),(6.67,'6.67')],[(700,'700'),(1145,'1145')],xi=0,xf=6.82,yi=642,yf=1190,fs=36)
    tag(159,214,'℃',ice,121,z=39)
    tag(541,717,'含碳量　质量 %',ice,677,z=44)
    line(*xy(.8,700),*xy(1.7,1145),mint,7)
    line(*xy(6.67,700),*xy(6.67,1145),gold,7)
    dash(*xy(3,644),*xy(3,1181),ice,4)
    t=cue(1,5.54,.25)
    w=1.7-.9*t
    h=1145-445*t
    line(*xy(w,h),*xy(6.67,h),gray,5)
    for x,q in [(w,mint),(3,ice),(6.67,gold)]:point(*xy(x,h),q,12)
    tag(*xy(1.34,1169),'E',mint,81,z=36)
    tag(*xy(.49,751),'S',mint,58,z=36)
    read81(249,f'γ 中碳　{w:.2f}%',mint,0,45)
    read81(363,'析出更多渗碳体',gold,3)
    cm=m.lever(3,w,6.67)[1]
    read81(472,f'Fe₃C　{cm:.1f} g',gold,0,47)
    bar(970,547,507,43,1,mint)
    bar(970,547,507,43,cm/100,gold,False)
    read81(691,'全样　仍是 3%',ice,-1)


def s17():
    tag(802,144,'约 700 ℃　·　共析线 P S K　·　按教材简图',ice,1498,z=46)
    box(166,253,643,364,GAMMA81,16)
    t=cue(5,2.29,.41)
    for j in range(6):
        y=255+j*60
        if t>.001:
            box(166,y,643*t,60,STEEL81,2)
            line(167,y+28,167+638*t,y+28,gold,10)
    box(263,372,448,107,navy,13)
    tag(488,428,'γ　约 0.8% 碳' if t<.015 else 'γ 正在分解' if t<.99 else 'α ＋ Fe₃C',ice,431,z=48)
    tag(487,704,'只跟踪原来的 γ 区',ice,743,z=42)
    read81(280,'奥氏体　γ',mint)
    read81(418,'α 铁素体 ＋ Fe₃C',gold,5)
    read81(562,'三相都是固体',ice,6)
    read81(685,'共析反应',gold,-1,57)


def s18():
    tag(796,144,'共析后　·　箭头表示片层生长时碳的迁移',ice,1471,z=48)
    box(136,228,689,450,STEEL81,10)
    for j in range(7):
        a=258+57*j
        path([(139,a),(356,a+12),(523,a+6),(691,a+14)],gold,13)
    box(695,228,130,450,gold,8)
    t=cue(2,2.5,.25)
    for j in range(5):
        a=223+99*j
        b=322+57*(j%4)
        arr(a,b+32,a,b+7,navy,4)
        dot(a+21,b+32-25*t,7,'aa4e36')
    bracket(138,701,687,701,mint,5)
    tag(423,748,'这片叫珠光体',mint,598,cue(3,.48,.62),39)
    read81(269,'浅色　铁素体 α',ice)
    read81(378,'金色　渗碳体',gold,2)
    read81(516,'珠光体是一种组织',mint,3)
    read81(653,'相只有两种',ice,-1,55)


def s19():
    tag(796,144,'换钢样　·　从奥氏体区快淬　·　晶格示意',ice,1474,z=45)
    t=cue(3,2.32,.25)
    for j in range(4):
        for i in range(5):
            x=221+118*i+j*24*t
            y=270+j*(108+12*t)
            dot(x,y,36,STEEL81)
            if i<4 and j<3 and i==j:point(x+59+12*t,y+54+6*t,gold,16)
    tag(498,715,'碳还在晶格的间隙里',gold,742,z=42)
    read81(277,'碳来不及扩散',ice,3)
    read81(398,'晶格改变',ice,4)
    read81(536,'马氏体',gold,-2,59)
    read81(642,'相图算不出含量',mint,-1,45)
    read81(719,'还需冷却和转变数据',ice,-1,43)


def s20():
    tag(793,142,'换回铸铁　·　同基体　·　等面积截面示意',ice,1501,z=44)
    for j in [0,1]:
        x=411+772*j
        box(x-236,284,472,286,STEEL81,12)
        if j:dot(x,427,sqrt(177*20),DK81)
        else:ellipse(x,427,177,20,DK81)
        t=cue(2,1.67,.29)
        for k in [-1,1]:
            arr(x,427+k*167,x,427+k*(190+25*t),ice,6)
            if j:dot(x+k*59,427,27,'cd6626',0,.49*t)
            else:dot(x+k*177,427,43,'cd4026',0,.85*t)
        tag(x,689,['片尖　应力集中','球状　集中减弱'][j],gold if not j else mint,657,cue(2+j,.47,.59),47)
    tag(798,750,'红色标出应力集中处',ice,1254,z=39)


def s21():
    twins81(True)


def s22():
    tag(802,147,'下一章　·　数一数微观状态',ice,1414,z=51)
    for j in [0,1]:
        x=182+724*j
        for k in range(4):box(x+138*k,338,132,141,GLASS,6,4)
        t=cue(2,1.35,.24)
        dot(x+66+138*t*j,408,33,gold)
        dot(x+342+138*cue(4,1.28,.39)*j,408,33,mint)
        tag(x+269,558,'四格　两个粒子',ice,564,z=49)
    closing_note()


def poster():
    cast81(1167,327,0,1,.86)
    cast81(1167,604,1,1,.86)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
