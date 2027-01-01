"""Episode 079 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


W79,G79,E79=(1,0,0),(0,1,0),(0,0,1)
A79=m.recipe()
R79=(.3,.7,0)
P79=m.split()[0]


def tri79(names=('水','甘油','乙醇'),x=470,y=644,l=465,clr=GLASS,alpha=1):
    def xy(z):
        u,v=m.coord(z)
        return x+l*(u-.5),y-l*v
    a,b,c=map(xy,(W79,G79,E79))
    poly([b,a,c,b],clr,5,alpha)
    for j,(p,cc) in enumerate([(a,mint),(b,gold),(c,blue)]):
        tag(p[0],p[1]+(49 if j else -42),names[j],cc,l*.48,alpha,42)
    return xy


def annotation79(y,s,q=ice,at=0):
    tag(1190,y,s,q,706,cue(at,.48,.61),48)


def join79(xy,a,b,q=ice,t=1):
    if t>0:line(*xy(a),*xy(m.mix3(a,b,t)),q,5)


def level79(xy,k,v,q,t=1):
    a,b=[m.mix3(p,(W79,G79,E79)[k],v) for j,p in enumerate((W79,G79,E79)) if j!=k]
    join79(xy,a,b,q,t)


def cup79(x,y,q,t=1):
    box(x-111,y-212,222,216,'34617f',20)
    box(x-99,y-123-19*t,198,117+19*t,'538da4',10)
    for j in range(4):line(x-98,y-46-38*j,x-63,y-46-38*j,GLASS,5)
    line(x-122,y-212,x+122,y-212,ice,8)
    if 0<t<1:
        line(x+46,y-244,x+46,y-104,q,14)
        ellipse(x+42,y-131,29+15*sin(12*t),8,GLASS,3)
    box(x-145,y+6,290,85,'40617c',16)
    box(x-119,y+17,238,62,'173145',9)
    tag(x,y+46,f'{100+20*t:.0f} g',ice,210,z=45)


def pairs79(answer):
    tag(801,144,'配方按质量计　·　不计损耗　·　两杯各从 100 g 出发',ice,1511,z=45)
    for j,q in enumerate([mint,gold]):
        x=571+730*j
        t=1 if answer else cue(4+j,1.68,0)
        t=round(20*t)/20
        a=m.recipe(100,(1-j)*20*t,j*20*t)
        cup79(x-361,522,q,t)
        tag(x-361,224,'甘油 ＋20 g' if j else '水 ＋20 g',q,321,z=43)
        xy=tri79(x=x,y=591,l=344)
        dash(*xy(A79),*xy(G79 if j else W79),q,4)
        if answer:level79(xy,2,1/12,blue)
        point(*xy(A79),ice,11,True)
        join79(xy,A79,a,q)
        point(*xy(a),q,12)
        if t==1:
            dx,dy=xy(a)
            X,Y=xy(G79 if j else W79)
            h=hypot(X-dx,Y-dy)
            arr(dx+(X-dx)*17/h,dy+(Y-dy)*17/h,dx+(X-dx)*78/h,dy+(Y-dy)*78/h,q,5)
        tag(x-347,664,('水　1/2' if j else '水　2/3') if answer else f'水 {a[0]*100:.1f}%',q,326,z=44)
    tag(798,734,'乙醇　10 / 120 ＝ 1/12　·　连线平行于水和甘油的边' if answer else '两个点为什么一上一下？',ice,1421,cue(4 if answer else -2,.46,.7),43)


def s01():
    pairs79(False)


def s02():
    tag(801,147,'乙醇都没添　·　比较它在两杯里的质量分数',ice,1492,z=47)
    for j,q in enumerate([mint,gold]):
        x=439+714*j
        tag(x,232,'左　加水' if not j else '右　加甘油',q,621,z=53)
        cup79(x-107,518,q)
        tag(x+147,381,'乙醇',blue,181,z=43)
        tag(x+149,481,'10 g',ice,221,z=49)
        tag(x,684,'原来 10%　→　？',q,635,cue(2,.56,.52),49)


def s03():
    tag(797,147,'组成图　·　从两个组分到三个组分',ice,1463,z=48)
    line(237,630,683,630,GLASS,5)
    tag(240,683,'甘油',gold,241,z=42)
    tag(681,683,'乙醇',blue,241,z=42)
    t=cue(2,2.8,.44)
    if t>0:
        poly([(237,630),(460,630-223*sqrt(3)*t),(683,630)],GLASS,5)
        tag(460,586-223*sqrt(3)*t,'水',mint,223,t,44)
    point(399,630-193*t,mint,10)
    box(916,219,619,448,PAPER,17)
    for j,s in enumerate(['上册　§6.6','三组分系统的','相图及其应用','402–414 页']):
        tag(1224,292+j*98,s,TEAL if j in (1,2) else navy,554,z=49)


def s04():
    tag(801,146,'每杯的起始配方　·　总质量 100 g',ice,1451,z=49)
    for j,(s,k,q) in enumerate([('水',60,mint),('甘油',30,gold),('乙醇',10,blue)]):
        y=281+155*j
        tag(219,y,s,q,221,z=49)
        bar(356,y-26,584,54,k/60,q)
        tag(1054,y,str(k)+' g',ice,211,cue(j+2,.55,.72),50)
        tag(1353,y,f'{k/100:.2f}',q,247,cue(-2,.52,.71),52)
    tag(800,722,'质量分数 ＝ 这份质量 ÷ 合计质量',ice,1424,cue(-1,.54,.66),46)


def s05():
    tag(796,147,'质量分数　·　水从底边到顶点',ice,1457,z=48)
    xy=tri79()
    p=cue(-2,1.45,.22)
    line(*xy(G79),*xy(E79),blue,9)
    tag(800,644,'0',ice,110,z=44)
    tag(648,241,'1',mint,109,z=44)
    dash(470,644,470,241,mint,4)
    line(470,644,470,644-465*.8660254*p,mint,7)
    point(470,644-465*.8660254*p,mint,12)
    annotation79(297,'顶角　纯水',mint)
    annotation79(456,'底边　没有水',blue,2)
    annotation79(627,'水占比　'+f'{p:.2f}',ice,2)


def s06():
    tag(796,145,'平行于底边　·　水的质量分数相同',ice,1468,z=48)
    xy=tri79()
    level79(xy,0,.6,mint)
    y=xy(A79)[1]
    dash(176,y,xy((.6,.4,0))[0],y,gray,3)
    bracket(181,644,181,y,mint,5)
    tag(109,(644+y)/2,'0.60',mint,136,z=42)
    v=cue(-2,4,.36)
    a=(.6,.4*(1-v),.4*v)
    point(*xy(a),ice,12)
    for j,(s,q) in enumerate([('水',mint),('甘油',gold),('乙醇',blue)]):
        annotation79(290+j*157,s+'　'+f'{a[j]:.2f}',q)


def s07():
    tag(793,144,'定温定压　·　两条线就够了',ice,1473,z=47)
    xy=tri79()
    level79(xy,0,.6,mint)
    level79(xy,1,.3*cue(3,2.08,2.22),gold)
    v=cue(-1,1.44,.12)
    if v>0:level79(xy,2,.1,blue,v)
    if cue(3,2.08,2.22)==1:point(*xy(A79),ice,13)
    annotation79(262,'水　0.60',mint)
    annotation79(394,'甘油　0.30',gold,3)
    annotation79(527,'乙醇　0.10',blue,-1)
    annotation79(663,'三份相加等于 1',ice,-1)


def s08():
    tag(797,146,'只添水　·　甘油和乙醇的质量比不变',ice,1498,z=46)
    xy=tri79()
    b=(0,.75,.25)
    point(*xy(b),gold,12)
    t=cue(3,2.1,.24)
    join79(xy,b,W79,blue,t)
    point(*xy(A79),ice,13)
    annotation79(270,'甘油　30 g',gold,2)
    annotation79(410,'乙醇　10 g',blue,2)
    annotation79(559,'30 ∶ 10 ＝ 3 ∶ 1',ice,-2)
    annotation79(691,'沿这条线走',mint,-1)


def add79(side=0,amount=1,showfirst=False):
    xy=tri79()
    corner=G79 if side else W79
    q=gold if side else mint
    dash(*xy(A79),*xy(corner),q,4)
    a=m.mix3(A79,corner,amount/6)
    join79(xy,A79,a,q)
    if showfirst:
        join79(xy,A79,m.recipe(100,20),mint)
        point(*xy(m.recipe(100,20)),mint,11)
        level79(xy,2,1/12,blue,cue(-2,1.42,.19))
    point(*xy(A79),ice,9,True)
    point(*xy(a),q,11)
    return xy


def s09():
    tag(793,145,'从原配方出发　·　加水 20 g',ice,1483,z=48)
    xy=tri79()
    p=cue(2,1.84,.12)
    join79(xy,A79,W79,mint,p)
    point(*xy(A79),ice,14)
    annotation79(285,'原配液　100 g',ice)
    annotation79(434,'混合后　120 g',ice,2)
    annotation79(574,'20/100　还是　20/120？',gold,-2)
    for j in (5,6):
        for k in range(j):
            box(907+k*540/j,627+(j-5)*62,540/j-9,33,gold if not k else '355570',4,a=cue(-2 if j==5 else -1,.45,.67))


def s10():
    tag(790,142,'按质量混合　·　走新增质量占合计的比例',ice,1468,z=46)
    xy=add79(amount=cue(4,1.74,.33))
    annotation79(248,'20 / 120 ＝ 1/6',mint)
    annotation79(388,'水　60 ＋ 20 ＝ 80 g',ice,-2)
    annotation79(532,'水　80 / 120 ＝ 2/3',mint,-1)
    for j in range(6):
        box(921+90*j,651,77,45,mint if not j else '3d566f',7)


def s11():
    tag(793,145,'换成加甘油 20 g　·　仍走全程的 1/6',ice,1488,z=47)
    add79(1,cue(2,1.96,.26),True)
    annotation79(270,'水　60 / 120 ＝ 1/2',gold,2)
    annotation79(411,'左杯加水　2/3',mint,-2)
    annotation79(545,'右杯加甘油　1/2',gold,-2)
    annotation79(681,'两个终点的连线',blue,-1)


def s12():
    tag(799,143,'换体系　·　定温定压　·　假设萃取例',ice,1489,z=47)
    for j,(q,t,f) in enumerate([(mint,'溶质',30),(gold,'载体',70),(blue,'萃取剂',50)]):
        x=310+486*j
        tag(x,249,t,q,438,z=48)
        a=cue(j+3,.53,.69)
        box(x-86,311,172,249,'36546c',9)
        box(x-77,549-3.2*f,154,3.2*f,q,6,a=.35+.65*a)
        tag(x,616,str(f)+' g',q,321,a,48)
    tag(797,709,'前两份是原料　·　第三份另加',ice,1404,cue(-2,.51,.65),43)


def extraction79():
    return tri79(('溶质','载体','萃取剂'),x=460,y=639,l=449)


def mixline79(xy,t):
    dash(*xy(R79),*xy(E79),GRAPE,5)
    for z in [R79,E79]:
        a,b=xy(z)
        box(a-12,b-12,24,24,GRAPE,3)
        box(a-7,b-7,14,14,navy,2)
    x,y=xy(R79)
    tag(x-102,y-20,'原料',GRAPE,179,z=42)
    join79(xy,R79,P79,GRAPE,t)
    point(*xy(m.mix3(R79,P79,t)),ice,13)


def s13():
    tag(799,143,'混合线　·　假设例　·　质量分数',ice,1489,z=47)
    xy=extraction79()
    mixline79(xy,cue(2,1.51,1.6))
    annotation79(272,'50 / 150 ＝ 1/3',GRAPE,2)
    annotation79(418,'合计　150 g',ice,3)
    annotation79(564,'溶质　30 / 150 ＝ 0.20',mint,4)
    annotation79(681,'白点　总组成',ice,3)


def two79(i):
    tag(800,145,'定温定压　·　假设萃取相图　·　质量分数',ice,1481,z=45)
    xy=extraction79()
    pts=[xy(m.boundary(j/64)) for j in range(-64,65)]
    poly(pts,'294d63')
    path(pts,blue,6)
    tag(460,395,'单相',ice,128,z=40)
    if i==14:tag(536,559,'两相',ice,110,z=36)
    h,k=xy(m.boundary(0))
    point(h,k,blue,10)
    line(h,k,h-147,k-65,blue,3)
    tag(h-202,k-72,'褶点',blue,156,z=42)
    if i in (14,15):
        mixline79(xy,1)
    if i==14:
        dot(*xy(P79),26,ice,4,a=cue(1,1.92,.42))
        annotation79(277,'蓝线　双结线',blue)
        annotation79(423,'白点在两相区',ice)
        annotation79(577,'分层后自由能更低',gold,-2)
    if i==20:
        for j in (.88,.6,.42,.21):
            a,b=m.tie(j)
            line(*xy(a),*xy(b),gray,3,.7)
    if i in (15,16,17,20):
        v=.6*(1-cue(1,5.16,.18)) if i==20 else .6
        a,b=m.tie(v)
        if i!=15 or cue(3)>.01:
            join79(xy,a,b,gold,cue(3,1.39,.2) if i==15 else 1)
        point(*xy(a),mint,11)
        point(*xy(b),gold,11)
        if i!=20:point(*xy(P79),ice,12)
        if i==15:
            annotation79(241,'紫　投料混合线',GRAPE)
            annotation79(377,'绿点　萃余相',mint,2)
            annotation79(501,'金点　萃取相',gold,2)
            annotation79(651,'金　平衡系线',gold,4)
        if i in (16,17):
            t=(1,1,1) if i==17 else (cue(2,.55,.67),cue(4,.5,.66),cue(3,.55,.67))
            tag(1177,245,'溶质的质量分数',ice,724,z=46)
            for j in range(3):
                x=906+[0,180,540][j]
                q=[mint,ice,gold][j]
                if j<2:line(x,398,x+180*(j+1),398,gray,6)
                point(x,398,q,11)
                tag(x,329,['左相','总','右相'][j],q,148,z=41)
                tag(x,458,['0.10','0.20','0.40'][j],q,161,t[j],46)
            if i==16:
                annotation79(603,'左段 ∶ 右段 ＝ 1 ∶ 2',ice,-2)
                annotation79(703,'左相较多',mint,-1)
            else:
                annotation79(591,'右相　150 × 1/3 ＝ 50 g',gold,3)
                annotation79(692,'左相　100 g',mint,-1)
        if i==20:
            annotation79(280,'同一体系　另选系线',gold)
            annotation79(429,'两相组成趋同',mint,2)
            annotation79(565,'在褶点　两端合一',blue,3)
            annotation79(686,'无法借分层富集',ice,-1)


def s14():
    two79(14)


def s15():
    two79(15)


def s16():
    two79(16)


def s17():
    two79(17)


def account79(i):
    tag(800,145,'定温定压假设例　·　两相分层以后的质量账',ice,1492,z=46)
    for j,row in enumerate([(10,68,22),(20,2,28)]):
        y=292+226*j
        tag(234,y,'萃取相' if j else '萃余相',gold if j else mint,276,z=48)
        x=445
        for k,(v,q) in enumerate(zip(row,[mint,gold,blue])):
            box(x,y-35,8*v,70,q,3,a=1 if i==19 or k==0 else .35)
            x+=8*v
        tag(1384,y,str(sum(row))+' g',ice,317,z=48)
        if i==18:
            tag(785,y+87,'溶质　'+('50 × 0.40 ＝ 20 g' if j else '100 × 0.10 ＝ 10 g'),mint,829,1 if j else cue(4,.43,.62),45)
        else:
            for k,name in enumerate(('溶质','载体','萃取剂')):
                tag(517+321*k,y+95,name+' '+str(row[k])+' g',(mint,gold,blue)[k],312,1 if not j else cue(k+3,.45,.64),43)
    if i==18:
        tag(799,704,'溶质合计　20 ＋ 10 ＝ 30 g',mint,1272,cue(-1,.5,.62),45)
    else:
        tag(800,713,'萃取相有 50 g　其中萃取剂 28 g',gold,1365,cue(-1,.6,.53),45)


def s18():
    account79(18)


def s19():
    account79(19)


def s20():
    two79(20)


def s21():
    pairs79(True)


def s22():
    tag(801,143,'下一集　·　相变时的热量',ice,1477,z=48)
    for j,q in enumerate((mint,gold)):
        x=323+j*759
        tag(x+81,283,'有潜热' if not j else '无潜热',q,614,z=52)
        arr(x-178,492,x+333,492,ice,3)
        arr(x-178,492,x-178,271,ice,3)
        line(x-146,464,x+80,414,q,6)
        if j==0:line(x+80,414,x+80,345,q,7)
        line(x+80,345 if not j else 414,x+299,311 if not j else 380,q,6)
        tag(x+83,548,'热量跳了一截' if not j else '热量连续拐弯',q,629,cue(2,.5,.65),47)
        tag(x+83,619,'横轴温度　纵轴吸热',ice,620,z=38)
    closing_note()


def poster():
    xy=tri79(x=1151,y=609,l=456)
    level79(xy,0,.6,mint)
    level79(xy,1,.3,gold)
    level79(xy,2,.1,blue)
    point(*xy(A79),ice,15)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
