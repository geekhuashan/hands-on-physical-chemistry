"""Episode 064 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def marble64(x,y,b,r=24):
    c=ice if b else blue
    dot(x+3,y+4,r+1,navy,.0,.77)
    dot(x,y,r,c)
    dot(x-r*.32,y-r*.37,r*.23,ice if not b else blue,0,.47)


def row64(x,y,step,p,slots=True):
    for j,v in enumerate(p):
        X=x+(j-(len(p)-1)/2)*step
        if slots:
            box(X-step*.46,y-step*.46,step*.92,step*.92,GLASS,6,2,.48)
        marble64(X,y,v,step*.324)


def boards64(end):
    tag(801,144,'六格模型　·　三蓝三白　·　允许的换位均不改变能量',ice,1477,z=46)
    rows=m.patterns()
    for i,x in enumerate([415,1180]):
        pool=[p for p in rows if m.allowed(p)] if i else rows
        tag(x,268,['任意排','相邻必须异色'][i],ice,626,z=48)
        row64(x,389,99,pool[int(g.T*.62)%len(pool)])
        tag(x,551,f'{len(pool)} 种',mint if i==0 else gold,639,z=66)
    tag(805,698,'能量相同　·　可用排法差 10 倍' if end else '能量没变　·　排法也会一样吗？',ice,1465,z=51)


def s01():
    boards64(False)


def s02():
    tag(803,147,'六格模型　·　每格一颗　·　同色不分',ice,1487,z=46)
    for i in range(6):
        tag(158+148*i,297,str(i+1),mint,136,z=42)
    row64(528,437,148,(1,0,0,1,1,0))
    box(1036,230,489,378,PAPER,18)
    for i,t in enumerate(['上册 §4.14','理想液态混合物和','理想稀溶液的','微观说明','279–284 页']):
        tag(1281,285+67*i,t,navy if i in (0,4) else TEAL,448,z=43)
    tag(807,688,'同色珠互换　·　仍是同一种排法',ice,1446,cue(-2),46)


def pairs64(x,y,swap,labels=False,w=240):
    for i in [0,1]:
        v=(i-.5)*161
        A=x-w/2
        B=x+w/2+67*sin(pi*swap)*(-1 if not i else 1)
        if swap<.32 or swap>.68:
            line(A,y+v,B,y+v,gold,12,abs(2*swap-1))
        marble64(A,y+v,i,44)
        marble64(B,y+v*(1-2*swap),i,44)
        if labels:
            tag(x,y+v-41,('−4' if not i else '−8') if swap<.5 else '−6',ice,165,z=44)


def s03():
    tag(803,145,'同一组珠子　·　换位前后对照',ice,1469,z=46)
    f=cue(3,1.9,.68)
    pairs64(410,433,0)
    pairs64(1207,433,f)
    arr(669,443,921,443,gold,7)
    tag(410,245,'原来',ice,626,z=44)
    tag(1205,245,'还是这四颗',ice,644,z=43)
    tag(410,658,'蓝蓝 ＋ 白白',ice,690,z=50)
    tag(1204,658,'两对蓝白',mint,662,f,53)


def s04():
    tag(805,148,'模型　·　每摩尔接触对的能量　kJ/mol 对',ice,1466,z=46)
    pairs64(439,425,0,True)
    tag(1161,281,'同色接触各一份',ice,684,z=48)
    tag(1161,415,'[−4 ＋ (−8)] / 2',blue,687,cue(-3),59)
    tag(1161,553,'＝ −6',mint,629,cue(-1,.48,.63),65)
    tag(800,710,'取平均　·　两种旧接触各失去相同的量',ice,1467,z=44)


def s05():
    tag(803,147,'模型　·　旧对各取 1 mol　·　新对合计 2 mol',ice,1465,z=46)
    for i,x in enumerate([419,1187]):
        pairs64(x,414,i,True)
        tag(x,620,['−4 ＋ (−8) ＝ −12 kJ','2 × (−6) ＝ −12 kJ'][i],ice,692,z=45)
    tag(805,722,'交换代价为零　·　三种能量并不全相同',mint,1445,cue(-2),45)


def s06():
    tag(803,148,'模型　·　每摩尔蓝白接触　·　单位 kJ/mol 对',ice,1471,z=45)
    u=cue(3,.43,.68)
    v=-8
    for i,x in enumerate([313,804,1284]):
        q=[gold,ice,mint][i]
        tag(x,291,['蓝白接触','旧接触平均','交换代价'][i],q,454,z=45)
        tag(x,444,['−8.0','(−6.0)','−2.0'][i],q,464,u if i==2 else 1,62)
    for x,t in [(570,'−'),(1047,'＝')]:
        tag(x,444,t,ice,146,z=57)
    tag(806,623,'ω ＝ εAB − (εAA ＋ εBB) / 2',ice,1485,cue(-2,.46,.67),56)
    tag(802,727,'换成蓝白　·　内能下降',mint,1470,u,41)


def neighbors64(x,y,r,white=0,centre=False):
    # Orthographic projection of three mutually perpendicular pairs.
    def pos(i):
        axis=i//2
        phi=.54+.43*during(1,-1)
        theta=.51
        dx,dz=[(cos(phi),sin(phi)),(0,0),(-sin(phi),cos(phi))][axis]
        dy=int(axis==1)
        k=1 if i%2 else -1
        return x+r*k*dx,y+r*k*(dy*cos(theta)-dz*sin(theta)),k*(dy*sin(theta)+dz*cos(theta))
    pts=sorted([(pos(i),i) for i in range(6)])
    for (a,b,c),i in pts:
        line(x,y,a,b,GLASS,5,.49+.36*c)
    for (a,b,c),i in sorted(pts,key=lambda pt:pt[0][-1]):
        marble64(a,b,i in (0,3,5) and white,34+7*c)
    marble64(x,y,centre,43)


def s07():
    tag(801,145,'立方格架　·　只看最近邻　·　忽略边界',ice,1461,z=48)
    neighbors64(456,448,232)
    for i,t in enumerate(['上、下','左、右','前、后']):
        tag(1147,285+94*i,t,ice,555,z=47)
    tag(1147,624,'配位数 z ＝ 6',mint,630,cue(-1,.41,.55),52)


def s08():
    tag(801,144,'大体系　·　指定随机占位　·　共 1 mol　·　蓝白各半',ice,1468,z=43)
    neighbors64(447,426,213,1)
    tag(1137,270,'每颗蓝珠的白邻居',ice,696,z=48)
    tag(1137,381,'平均　6 × 0.5 ＝ 3',ice,692,cue(-2,.43,.64),53)
    tag(1137,516,'0.5 mol × 3',mint,676,cue(-1,.5,.61),56)
    tag(1137,630,'蓝白　1.5 mol 对',gold,682,cue(-1,.5,.61),52)
    tag(486,726,'只画一种局部排法',ice,827,z=36)


def s09():
    tag(800,148,'只数蓝白对　·　每对正好一个蓝端',ice,1461,z=47)
    line(475,412,1118,412,gold,16)
    marble64(475,412,0,72)
    marble64(1118,412,1,72)
    tag(475,257,'登记 1 次',blue,551,cue(2),48)
    tag(1118,257,'再记就重复',ice,581,cue(-2),45)
    if cue(-1)>.1:
        line(1092,525,1146,579,red,7)
        line(1092,579,1146,525,red,7)
    tag(804,683,'蓝端量 × 每个蓝端的平均白邻居数',mint,1461,z=46)


def s10():
    tag(806,143,'指定随机终点　·　蓝白各半　·　共 1 mol　·　六个近邻',ice,1488,z=44)
    xy=graph(223,598,787,312,[(v,str(v)) for v in (0,.5,1,1.5)],[(v,str(v).replace('-','−')) for v in (-3,-2,-1,0)],xf=1.57,yi=-3.24,yf=.31,fs=36)
    tag(467,232,'混合内能差　kJ',ice,670,z=42)
    u=cue(2,2.52,2.68)
    for i,c in enumerate([mint,gold]):
        if i and cue(-1,.46,.71)<.15:
            continue
        a,b=m.heat(i,u)
        curve(xy,lambda v:-2*i*v,0,a,c,6)
        point(*xy(a,b),c,12)
        tag(1290,294+194*i,['零代价','每摩尔对 −2 kJ'][i],c,482,z=42)
        tag(1290,366+193*i,f'{b if b<-.005 else 0:.2f} kJ'.replace('-','−'),c,484,z=54)
    tag(640,718,'新增蓝白接触　mol 对',ice,847,z=42)


def s11():
    tag(800,145,'撤掉随机限制　·　异类接触更有利',ice,1473,z=46)
    for i,x in enumerate([416,1181]):
        for j in range(4):
            row64(x,268+82*j,81,tuple((a+j)%2 if i else int(('100101','011100','100011','011010')[j][a]) for a in range(6)),False)
        tag(x,625,['随机样本','偏好异色示意'][i],mint if not i else gold,669,z=46)
    tag(805,719,'排布示意　·　实际接触量要重新数',ice,1454,z=44)


def all64(fixed):
    tag(801,140,'六个编号位置　·　三蓝三白　·　每小行是一种排法',ice,1487,z=46)
    for j,p in enumerate(m.patterns()):
        x=290+(j%4)*342
        y=249+(j//4)*87
        good=m.allowed(p)
        if fixed or (1+int(cue(-1,5.6,5.98)*19)>j):
            f=1 if good or not fixed else 1-.91*cue(2,1.65,.13)
            with layer(opacity=f):
                row64(x,y,43,p,False)
            if fixed and good:
                box(x-144,y-32,288,64,mint,10,4,cue(2))
    tag(798,712,'只剩严格交替的 2 种' if fixed else '六个位置任选三个　·　共 20 种',mint,1468,cue(-1,.49,.71),49)


def s12():
    all64(False)


def s13():
    all64(True)


def s14():
    tag(800,148,'六格等概率模型　·　条长表示构型熵　·　k 是玻尔兹曼常数',ice,1483,z=48)
    for i,x in enumerate([437,1168]):
        q=[mint,gold][i]
        tag(x,277,['任意排　20 种','严格交替　2 种'][i],q,664,z=47)
        bar(x-304,356,610,53,log(20 if not i else 2)/log(20),q)
        tag(x,506,['k ln 20','k ln 2'][i],q,640,cue(2),60)
    tag(802,665,'左减右　·　构型熵差 ＝ k ln 10',ice,1462,cue(-1,.48,.61),55)


def s15():
    tag(800,144,'理想混合　·　1 mol　·　各半　·　298 K　·　等压',ice,1470,z=46)
    for i,(t,s,c) in enumerate([('体积可加','ΔV ＝ 0',ice),('内能、焓','ΔU ＝ ΔH ＝ 0',ice),('混合熵',f'+{m.entropy():.2f} J/K',mint),('混合吉布斯自由能',f'−{.298*m.entropy():.2f} kJ',gold)]):
        v=cue([3,4,-2,-1][i],.51,.72)
        tag(438,267+i*115,t,c,728,v,47)
        tag(1127,267+i*115,s,c,742,v,53)
    tag(806,724,'ΔG ＝ ΔH − TΔS',mint,1376,cue(-2),49)


def s16():
    tag(800,142,'随机格架模型　·　白珠是溶质　·　从一个白端看',ice,1467,z=48)
    u=cue(2,3.3,.37)
    f=round(.5-.49*u,3)
    neighbors64(430,431,214,int(u<.46),True)
    tag(1153,265,'白珠占比',ice,652,z=45)
    tag(1153,367,f'{100*f:.1f}%',ice,664,z=55)
    tag(1153,489,'平均白邻居数',mint,661,z=44)
    tag(1153,591,f'6 × {f:.3f} ＝ {6*f:.3f}',mint,724,z=44)
    tag(799,720,'局部示意　·　近邻数按大量白珠取平均',ice,1448,z=39)


def s17():
    tag(800,146,'极稀模型　·　按每摩尔白珠计　·　体积可加',ice,1475,z=45)
    neighbors64(445,418,215,0,True)
    tag(1159,264,'交换代价',gold,644,z=47)
    tag(1159,372,'−2 kJ/mol 对',gold,638,cue(2),54)
    tag(1159,478,'近似新增 6 mol 蓝白对',ice,724,cue(-2),41)
    tag(1159,604,'6 × (−2) ＝ −12',mint,715,cue(-1,.45,.69),51)
    tag(799,721,'每摩尔白珠　·　混合内能约降 12 kJ',ice,1465,cue(-1),44)


def s18():
    tag(801,145,'极稀模型　·　同温同压　·　按每摩尔白珠计',ice,1472,z=45)
    tag(431,270,'纯液参考值',ice,639,z=48)
    tag(1180,270,'亨利标准值',mint,643,z=48)
    line(209,354,646,354,ice,8)
    f=cue(2,2.4,.26)
    y=354+196*f
    line(946,y,1406,y,mint,8)
    if f>.07:
        arr(650,354,936,y,gold,6)
    tag(464,557,'修正　−12 kJ/mol',gold,652,f,44)
    tag(801,715,'溶质标准值 ＝ 纯液值 ＋ 每摩尔修正',ice,1476,cue(-1),47)


def s19():
    tag(803,149,'低压理想气相　·　份额指液相摩尔分数',ice,1473,z=47)
    for i,x in enumerate([423,1176]):
        q=[blue,ice][i]
        v=1 if not i else cue(-2,.53,.77)
        tag(x,285,['溶剂　蓝珠','溶质　白珠'][i],q,644,v,48)
        tag(x,408,['拉乌尔定律','亨利定律'][i],q,697,v,57)
        tag(x,541,['分压 ＝ 纯液蒸气压 × 蓝的份额','分压 ＝ 亨利系数 × 白的份额'][i],mint,693,v,44)
    tag(804,696,'理想稀溶液的混合热可以不为零',gold,1460,cue(-1,.51,.63),50)


def s20():
    boards64(True)


def s21():
    tag(799,146,'下一集　·　同温　·　同一种分子　·　同一能量零点',ice,1482,z=45)
    xy=graph(284,553,730,319,[(0,'0')],[(1,'1')],xi=-1.55,xf=1.35,yi=0,yf=3.65,fs=36)
    curve(xy,exp,-1.55,1.27,mint,6)
    u=cue(-2,3.1,2.92)
    for i,q in enumerate([gold,blue]):
        v=mix([-.97,1.05][i],.23,u)
        point(*xy(v,exp(v)),q,12,not i)
    tag(225,222,'指数值',ice,306,z=41)
    tag(877,613,'μ / RT',ice,290,z=42)
    tag(1269,323,'若化学势相等',ice,471,z=44)
    tag(1269,467,'指数值呢？',gold,469,cue(-2),50)
    closing_note()


def poster():
    for i,x in enumerate([1000,1381]):
        for j,p in enumerate([m.patterns()[k] for k in (1,7,11,16)] if not i else [p for p in m.patterns() if m.allowed(p)]):
            row64(x,255+77*j,51,p)
        tag(x,634,['20 种','2 种'][i],mint if not i else gold,354,z=63)
    tag(1181,728,'同样三蓝三白',ice,714,z=46)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
