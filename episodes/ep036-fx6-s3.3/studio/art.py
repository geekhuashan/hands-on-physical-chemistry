"""Episode 036 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def lift(x,h,q=gold):
    yy=561-h*117
    line(x-115,307,x-115,561,gray,3)
    for j in range(5):
        y=561-j*58.5
        line(x-123,y,x-101,y,gray,2)
        if j%2==0:tag(x-160,y,str(j//2),gray,49,z=29)
    tag(x-153,265,'m',gray,65,z=27)
    dash(x-97,561,x+133,561,gray,2)
    line(x,229,x,yy-73,q,4)
    brass(x,yy,.87)
    tag(x+151,yy-36,f'{h:.1f} m',q,182,z=40)


def lifts(answer=False):
    tag(800,176,'同吸 320 J　·　热端 320 K　·　同提 10 N，忽略摩擦',ice,1383,z=38)
    for j,x in enumerate([432,1186]):
        h=[2,1][j]
        lift(x,h*(1 if answer else during(1,2)),[mint,gold][j])
        tag(x,626,f'冷端 {300+10*j} K',[mint,gold][j],523,z=38)
    line(798,235,798,623,gray,2,.46)
    tag(800,707,'换工质也越不过上限' if answer else '最多 2 m 和 1 m，换工质能拿回那一米吗？',ice,1428,z=44)


def s01():
    lifts()


def bath(x,y,w,t,c):
    box(x-w/2,y-40,w,80,c,12,a=.28)
    tag(x,y,t,c,w-36,z=42)


def baths(w=683):
    bath(454,184,w,'热端 320 K',gold)
    bath(454,675,w,'冷端 300 K',blue)


def s02():
    baths()
    Y=419+56*sin(g.T*1.9)
    K=677+56*cos(g.T*1.9)
    X=K-sqrt(234**2-(Y-419)**2)
    gas(194,353,X-207,145,28,r=6)
    box(190,342,317,165,ALLOY,6,a=.16)
    line(X,347,X,505,ice,14)
    ellipse(677,419,86,86,mint,6)
    line(X,419,K,Y,ALLOY,9)
    dot(K,Y,14,gold)


    tag(309,278,'工质　·　运动示意',mint,451,z=34)
    side('恒温槽的温度不变',1,-3)


def s03():
    f=during(2,-2)
    tag(453,202,'累计吸热　/　J',ice,611,z=39)
    for j,c in enumerate([mint,gold]):
        y=338+168*j
        tag(177,y-34,['甲','乙'][j],c,120,z=38)
        tag(620,y-30,f'{320*f:.0f} J',c,308,z=40)
        bar(134,y,646,49,f,c)
    side('先固定同样的输入',-1,-1)


def s04():
    lift(440,2*during(1,1))
    tag(453,166,'10 N × 2 m = 20 J',gold,635,z=43)
    tag(449,683,'砝码的势能增加 20 J',g.ink,642,z=37)
    tag(1202,217,'热效率　·　η',mint,655,z=42)
    tag(1202,347,'20 J ÷ 320 J',ice,654,1 if g.T>=g.playing[3][0] else 0,54)
    tag(1202,469,'= 6.25%',gold,684,1 if g.T>=g.playing[4][0] else 0,61)
    tag(1202,604,'净输出功占吸热的比例',ice,675,cue(-1),36)


def reference(back):
    baths()
    dot(340,425,76,ALLOY)
    tag(340,425,'可逆机',navy,131,z=33)
    for x,y,X,Y,c in [(340,233,340,337,gold),(340,516,340,619,blue),(431,425,745,425,mint)]:
        if back:flow(X,Y,x,y,c)
        else:flow(x,y,X,Y,c)
    tag(497,279,'320 J',gold,240,z=42)
    tag(497,565,'300 J',blue,240,z=42)
    tag(618,374,'功 20 J',mint,291,z=41)
    tag(177,426,'逆转' if back else '正转',ice,158,z=38)


def s05():
    reference(False)
    side('每轮回到原态',2,-2)


def s06():
    reference(True)
    side('沿原路返回',1,2)


def twin(mode=0):
    # Mode 0 fixes Q_h. Modes 1 and 2 follow Fig. 3.2 (a), (b) at equal W.
    const=mode>0
    both=mode==1 or g.i==7
    baths(750)
    for j,x in enumerate([252,662]):
        q=mint if j else red
        dot(x,427,72,'277572' if j else '914134')
        tag(x,427,'可逆' if j else '假设',ice,134,z=36)
        back=j and not both
        for a,b,c in [(234,342,gold),(510,620,blue)]:
            if back:flow(x,b,x,a,c)
            else:flow(x,a,x,b,c)
        labelX=x+(111 if j else -106)
        tag(labelX,282,('310 J' if const and not j else '320 J'),gold,155,z=34)
        tag(labelX,562,('300 J' if j else '290 J' if const else '296 J'),blue,159,z=34)
    if both:
        flow(337,426,403,426,mint)
        flow(578,426,511,426,mint)
        tag(455,329,'各输出 20 J' if const else '24 J　对　20 J',ice,332,z=32)
        tag(455,489,'两台正转',ice,244,z=32)
    else:
        flow(337,426,581,426,mint)
        tag(455,368,'功 20 J',mint,206,z=34)
        if not const:
            flow(456,435,456,545,mint)
            tag(456,587,'余功 4 J',mint,211,z=36)
        else:
            tag(451,544,'外功 0 J',mint,217,z=34)


def s07():
    twin()
    side('同吸 320 J　·　假设待检验',1,-1)


def s08():
    twin()
    side('让可逆机倒转',1,-1)


def s09():
    twin()
    side('先查高温端',1,-2)


def s10():
    twin()
    side('一整轮之后',1,4)


def s11():
    bath(452,654,663,'冷端　300 K',blue)
    flow(339,602,339,454,blue)
    tag(523,529,'吸热 4 J',blue,326,z=43)
    dot(339,356,84,ALLOY)
    tag(339,356,'循环',navy,136,z=38)
    flow(438,356,710,356,mint)
    tag(584,300,'功 4 J',mint,256,z=40)
    tag(435,174,'假设推出的不可能结果',red,650,z=39)
    side('其他部分无净变化',1,-2)


def s12():
    twin(1)
    tag(1202,229,'图 3.2（a）　两台正转',mint,639,z=36)
    tag(1202,346,'输出功各 20 J',gold,645,z=49)
    tag(1202,443,'另设一台，效率约 6.45%',red,653,z=38)
    with layer(opacity=cue(1)*(1-cue(-1))):
        box(892,524,622,162,PAPER,13)
        tag(1202,569,'§3.3　上册第 150–153 页',navy,568,z=36)
        tag(1202,634,'卡诺定理',navy,548,z=35)


def s13():
    twin(2)
    side('图 3.2（b）　可逆机逆转',2,-2)


def s14():
    twin(2)
    tag(1215,222,'假设　·　外界不供功',mint,640,z=38)
    tag(1215,352,'高温端净得 10 J',gold,652,z=47)
    tag(1215,462,'低温端净失 10 J',blue,652,z=47)
    tag(1215,622,'违反克劳修斯表述',red,654,cue(-2),43)


def s15():
    baths()
    for i,x in enumerate((283,624)):
        q=[mint,blue][i]
        dot(x,430,90,q)
        tag(x,430,'甲乙'[i],navy,112,z=52)
        for y,Y in [(236,327),(531,626)]:
            if (g.T<g.playing[-2][0])==bool(i):y,Y=Y,y
            flow(x,y,x,Y,q)
    side('两台都可逆，就能交换角色',1,-3)


def s16():
    entries([('先让乙倒转','甲的效率 ≤ 乙',gold,0),('再让甲倒转','乙的效率 ≤ 甲',mint,2),('所以','两者相等',ice,3)])
    side('同一对恒温热源',3,-2)


def s17():
    tag(458,172,'两热库间的可逆循环',mint,665,z=39)
    tag(449,296,'Q排 / Q吸 = T冷 / T热',ice,672,z=50)
    tag(455,393,'两个热量都取正的大小',gray,642,z=35)
    tag(449,525,'η = 1 − T冷 / T热',gold,660,cue(-1),53)
    tag(448,684,'温度用 K',mint,630,z=39)
    side('先算排热的比例',2,-1)


def s18():
    tag(463,172,'总吸热 320 J　·　热端 320 K',ice,692,z=37)
    for i,T in enumerate([300,310]):
        y=310+i*201
        a,q,w,h=m.engine(320,T,320)
        tag(265,y-49,f'冷端 {T} K',blue,325,z=38)
        tag(611,y-49,f'排热 {q:.0f} J',mint,305,z=36)
        box(130,y,q*2,58,mint,3)
        box(130+q*2,y,w*2,58,gold,3)
        tag(636,y+99,f'功 {w:.0f} J',gold,286,z=37)
    side('黄色段是能做的功',0,-1)


def s19():
    lifts(True)


def s20():
    if g.T<next(c[0] for c in g.playing if '小圈' in c[2] or '一圈切' in c[2]):
        tag(802,230,'可逆循环　·　只看第一台',mint,1012,z=43)
        tag(800,372,'320 J ÷ 320 K = 1 J/K',gold,1141,z=59)
        tag(800,522,'300 J ÷ 300 K = 1 J/K',blue,1115,cue(3),59)
        tag(803,687,'取吸热和排热的大小',ice,726,z=36)
        return
    for j in range(5):
        with layer(937+j*102,391,1,.3):
            ellipse(0,0,47,161,mint,4)
    tag(464,210,'下一集　·　熵的引入',mint,670,z=41)
    tag(444,369,'换一条回路',ice,672,z=56)
    tag(443,504,'这个关系还在吗？',gold,669,z=48)
    closing_note()


def poster():
    with layer(397,98,.84):
        lift(774,2,mint)
        lift(1192,1,gold)
    tag(1206,678,'同样的重物',ice,537,z=43)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
