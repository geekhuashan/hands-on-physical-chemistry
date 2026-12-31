"""Episode 070 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def sweet70(x,y,c,r=32,a=1):
    box(x-r,y-r+4,2*r,2*r,navy,10,a=a*.79)
    box(x-r,y-r,2*r,2*r,c,10,a=a)
    line(x-r*.65,y-r*.68,x+r*.46,y-r*.68,ice,4,a*.48)


def jar70(x,y,b=0,c=0,s=1):
    # Exactly twelve equal cells on a common basis.
    local(x,y,s)
    path([(-155,-235),(-155,-184),(-213,-149),(-213,176),(-190,201),(190,201),(213,176),(213,-149),(155,-184),(155,-235)],ice,6)
    box(-209,-132,418,326,'153d52',15,a=.76)
    box(-173,-258,346,39,sheen(-173,346),8)
    for j in range(12):
        row,col=divmod(j,4)
        p=clamp(b-j)
        q=clamp(c-11+j)
        X=-144+96*col
        Y=127-99*row
        sweet70(X,Y,gold)
        sweet70(X,Y,blue,33,p)
        sweet70(X,Y,mint,33,q)
    g.c.restore()


def first70(end=False):
    tag(797,145,'理想溶液模型　·　初装原料糖 12 mmol',ice,1476,z=49)
    jar70(394,462,6 if end else 0,4 if end else 0,.94)
    tag(391,716,'同瓶平衡' if end else '一瓶原料',ice,611,z=49)
    tag(1076,232,'同瓶共用一份甲' if end else '分开计算',ice,727,z=47)
    for i in range(2):
        q=[blue,mint][i]
        when=i+(3 if end else 2)
        u=cue(when,1.14,1.35)
        n=[6,4][i] if end else [9,8][i]
        y=333+153*i
        tag(851,y,['蓝糖　','青糖　'][i]+str(n)+' mmol',q,443,cue(when,.31,.42),46)
        for j in range(n):
            sweet70(1130+43*j,y,q,17,clamp(u*n-j))
    line(670,566,1489,566,gray,3)
    if end:
        tag(1077,637,'原料糖还剩 2 mmol',gold,835,cue(-2,.55,.67),51)
        tag(1070,721,'6 ＋ 4 ＋ 2 ＝ 12',ice,809,cue(-1,.5,.71),48)
    else:
        tag(1079,669,'9 ＋ 8 ＝ 17　·　多出 5 ？',gold,833,cue(-1,.47,.8),52)


def s01():
    first70()


def s02():
    tag(801,146,'模型　·　每条路都是一颗换一颗',ice,1453,z=50)
    sweet70(298,402,gold,68)
    tag(300,532,'甲　原料',gold,353,z=48)
    for j,q in enumerate((blue,mint)):
        y=272+307*j
        u=cue(4+j,1.24,.58)
        if u>.1:
            arr(408,384+j*37,mix(408,612,u),mix(384+j*37,y,u),q,5)
            if cue(-1,.5,.66)>.5:
                arr(612,y+39,423,422+39*j,q,4)
        sweet70(735,y,q,55,u)
        tag(734,y+109,['乙　蓝糖','丙　青糖'][j],q,359,u,45)
    box(972,245,510,402,PAPER,14)
    for i,s in enumerate(['上册 §5.5','同时化学平衡','329–332 页']):
        tag(1223,329+115*i,s,TEAL if i==1 else navy,451,z=51)


def single70(j):
    k=[3,2][j]
    a,n=m.single(12,k)
    label=['乙','丙'][j]
    q=[blue,mint][j]
    tag(792,144,'理想模型　·　另取 12 mmol 甲　·　只开'+['蓝路','青路'][j],ice,1477,z=46)
    u=cue(2 if not j else 3,1.53,1.64)
    jar70(369,484,0 if j else n*u,n*u if j else 0)
    tag(1078,256,'甲　⇌　'+label,q,759,z=55)
    tag(1083,394,f'平衡　{label} / 甲 ＝ {k}',ice,819,cue(3 if not j else 4,.47,.72),51)
    tag(1054,525,f'{label}　{n:.0f} mmol',q,785,cue(-2,.43,.65),55)
    tag(1054,648,f'甲剩　{a:.0f} mmol',gold,784,cue(-1,.49,.69),50)
    tag(375,733,'每格 1 mmol',ice,546,z=43)


def s03():
    single70(0)


def s04():
    single70(1)


def s05():
    tag(799,146,'对照两次单算　·　若在同一瓶里，两条路能这样相加吗？',ice,1446,z=47)
    for j,q in enumerate((blue,mint)):
        x=419+753*j
        jar70(x-121,447,0 if j else 9,8 if j else 0,.62)
        tag(x+172,326,'只开'+('青' if j else '蓝')+'路',q,345,z=49)
        tag(x+172,447,'剩甲 '+str(3+j),gold,308,z=56)
        tag(x+172,537,'mmol',gold,303,z=44)
        ellipse(x+167,447,155,64,gold,5,cue(2+j,.68,.67))
    tag(799,680,'同一瓶余量　·　不能同时是 3 和 4 mmol',ice,1453,cue(-2,.55,.75),52)


def s06():
    tag(802,145,'同时化学平衡　·　同温　·　同一瓶理想溶液',ice,1470,z=48)
    for j,q in enumerate((blue,mint)):
        x=454+692*j
        tag(x,257,['甲 ⇌ 乙','甲 ⇌ 丙'][j],q,620,z=51)
        tag(x-97,371,['乙的量','丙的量'][j],q,309,cue(1+j,.61,.6),51)
        line(x-269,427,x+72,427,ice,5)
        tag(x-97,492,'甲的量',gold,338,z=51)
        tag(x+190,427,['＝ 3','＝ 2'][j],ice,197,cue(1+j,.61,.6),55)
    u=cue(-2,.81,.53)
    line(355,556,355+692*u,556,gold,5,u)
    tag(790,663,'同一份甲　·　两式的分母相同',gold,1424,u,50)


def s07():
    tag(797,146,'理想模型　·　两路都开　·　合计 12 mmol',ice,1468,z=46)
    for j in range(6):
        x=257+218*j
        q=gold if not j else blue if j<4 else mint
        f=cue(1 if not j else 2 if j<4 else 3,.65,.53)
        box(x-91,245,182,244,'173f56',12,a=f)
        tag(x,306,'甲' if j==0 else '乙' if j<4 else '丙',q,141,f,54)
        for z in [-1,1]:
            sweet70(x+36*z,414,q,27,cue(-1,.66,.97))
    tag(804,576,'1 ＋ 3 ＋ 2 ＝ 6 份',gold,1328,cue(-2,.41,.69),56)
    tag(800,706,'12 mmol ÷ 6 ＝ 2 mmol / 份',ice,1363,cue(-1,.55,.74),52)


def s08():
    tag(797,145,'理想模型　·　初装甲 12 mmol　·　进度用 mmol',ice,1461,z=45)
    x=6*cue(4,1.27,1.48)
    y=4*cue(5,1.13,1.23)
    jar70(399,477,x,y)
    tag(1075,263,'甲 ⇌ 乙　·　x ＝ 6',blue,749,cue(4,.41,.54),48)
    tag(1075,374,'甲 ⇌ 丙　·　y ＝ 4',mint,749,cue(5,.41,.54),48)
    tag(1078,503,'剩甲　12 − x − y',gold,758,z=53)
    tag(1075,652,'12 − 6 − 4 ＝ 2 mmol',ice,761,cue(-1,.47,.69),52)


def zone70(i):
    tag(795,142,'同瓶模型　·　初装甲 12 mmol　·　两条一比一反应',ice,1459,z=46)
    xy=graph(205,625,682,371,[(j,str(j)) for j in (0,3,6,9,12)],[(j,str(j)) for j in [0,2,4,6,8,10,12]],xi=0,xf=12,yi=0,yf=12,fs=33)
    tag(373,206,'青路进度 y　mmol',mint,621,z=43)
    tag(563,718,'蓝路进度 x　mmol',blue,848,z=43)
    poly([xy(0,0),xy(0,12),xy(12,0)],'34728b',0,.78 if i==9 else .58)
    line(*xy(0,12),*xy(12,0),ice,4)
    if i==9:
        u=cue(3,1.53,.68)
        line(*xy(0,12),*xy(12*u,12-12*u),gold,6,u)
    if i==9:
        point(*xy(9,8),gold,13)
        dash(*xy(9,8),*xy(9,0),gold,4)
        dash(*xy(0,8),*xy(9,8),gold,4)
        tag(1260,264,'x ≥ 0　　y ≥ 0',ice,521,cue(2,.47,.61),48)
        tag(1256,372,'x ＋ y ≤ 12',ice,527,cue(3,.5,.78),51)
        tag(1256,497,'(9, 8) 在外面',gold,521,z=49)
        tag(1263,627,'剩甲 −5 mmol ？',gold,517,cue(-1,.55,.81),52)
        return
    for j,q in enumerate([blue,mint]):
        k=[3,2][j]
        u=1 if i==11 else cue(2 if not j else 3,1.62,.78)
        a,b=[(0,12),(0,8)][j]
        X,Y=[(9,0),(12,0)][j]
        if u>0:
            line(*xy(a,b),*xy(mix(a,X,u),mix(b,Y,u)),q,7)
            if not j or u>.99:
                x0,y0=xy(*[(0,12),(12,0)][j])
                dot(x0,y0,13,navy)
                dot(x0,y0,13,q,4)
        if i==10:
            tag(1253,308+142*j,['4x ＋ 3y ＝ 36','2x ＋ 3y ＝ 24'][j],q,559,clamp(u*3),51)
    if i==10:
        tag(1252,537,'空圈处　甲为零',ice,550,z=41)
        tag(1253,633,'两条线在哪里相交？',gold,585,cue(-1,.55,.77),46)
    else:
        x,y=6,4
        X,Y=xy(x,y)
        dash(X,Y,X,625,gold,5,cue(2,.44,.69))
        dash(X,Y,205,Y,gold,5,cue(3,.44,.67))
        point(X,Y,gold,15)
        for j,(s,q) in enumerate([('x ＝ 6　 y ＝ 4',ice),('甲剩 12 − 6 − 4 ＝ 2',gold),('乙 / 甲 ＝ 6/2 ＝ 3',blue),('丙 / 甲 ＝ 4/2 ＝ 2',mint)]):
            tag(1240,262+117*j,s,q,567,cue([1,4,5,6][j],.5,.66),46)


def s09():
    zone70(9)


def s10():
    zone70(10)


def s11():
    zone70(11)


def s12():
    tag(797,146,'同瓶模型　·　新的路线一定独立吗？',ice,1455,z=49)
    for j,(s,v,q) in enumerate([('甲 ⇌ 乙','乙 / 甲 ＝ 3',blue),('甲 ⇌ 丙','丙 / 甲 ＝ 2',mint)]):
        y=275+j*132
        tag(457,y,s,q,562,z=51)
        tag(1092,y,v,q,682,z=53)
    u=cue(3,.55,.83)
    line(220,501,1374,501,gold,4,u)
    tag(446,596,'乙 ⇌ 丙',gold,569,u,53)
    tag(1092,596,'丙 / 乙 ＝ 2/3',gold,704,u,53)
    tag(800,714,'第二式减第一式　·　常数相除',ice,1456,cue(-1,.54,.75),46)


def s13():
    tag(799,145,'例 5.6　·　600 K　·　理想气体　·　两步共用甲醇',ice,1475,z=46)
    for j,(s,v,q) in enumerate([('CH₃Cl ＋ H₂O ⇌ CH₃OH ＋ HCl','第一步　进度 x　·　每步生成 1 份甲醇',blue),('2 CH₃OH ⇌ CH₃OCH₃ ＋ H₂O','第二步　进度 y　·　每步消耗 2 份甲醇',mint)]):
        y=262+j*253
        a=cue(1+j,.65,.41)
        tag(797,y,s,q,1447,a,57)
        tag(784,y+105,v,ice,1411,a,48)
    tag(799,724,'反应进度要分开记',gold,1457,cue(-1,.55,.7),45)


def s14():
    x,y,w=m.chain()
    tag(797,143,'例 5.6　·　600 K　·　初装氯甲烷和水各 1 mol',ice,1457,z=45)
    tag(793,265,'甲醇余量 ＝ x − 2y　·　x、y 为两步进度',gold,1450,z=58)
    tag(807,378,'K₁ ＝ 0.00154　　K₂ ＝ 10.6',ice,1451,z=47)
    for j,(label,v,q) in enumerate([('生成　x',x,blue),('用掉　2y',2*y,mint),('余量',w,gold)]):
        a=cue(j+2,.57,.81)
        X=318+481*j
        tag(X,521,label,q,431,a,49)
        tag(X,641,f'{1000*v:.3f} mmol',q,442,a,50)


def s15():
    tag(799,143,'例 5.7　·　同分异构体　·　分子式 C₈H₁₀',ice,1460,z=47)
    tag(335,409,'乙苯',gold,426,z=64)
    for j,(s,q) in enumerate([('邻二甲苯',blue),('间二甲苯',mint),('对二甲苯',GRAPE)]):
        y=251+160*j
        a=clamp(3*cue(3,3.51,.44)-j)
        if a>.1:
            line(490,410,mix(490,957,a),mix(410,y,a),q,6)
        tag(1217,y,s,q,474,a,51)
    tag(802,704,'3 条独立平衡关系　＋　摩尔分数之和为 1',ice,1466,cue(-1,.55,.71),48)


def plot70(i):
    tag(802,142,'图 5.4　·　混合二甲苯和乙苯的平衡组成　·　近似读图',ice,1474,z=44)
    xy=graph(165,629,843,380,[(v,str(v)) for v in range(200,1701,200)],[(j/5,f'{j/5:.1f}') for j in range(6)],xi=200,xf=1700,yi=0,yf=1,grid=False,fs=32)
    tag(298,204,'累计摩尔分数',ice,525,z=39)
    tag(594,721,'温度　T / K',ice,729,z=44)
    t=600 if i!=19 else 600+600*cue(1,2.4,.06)
    if i==16:t=200+400*cue(3,1.82,.65)
    t=round(t)
    bounds=m.bounds(t)
    colors=[gold,blue,mint,GRAPE]
    ts=[x[0] for x in m.KNOTS]
    for j,q in enumerate(colors):
        a=[xy(w,m.bounds(w)[j]) for w in ts]
        b=[xy(w,m.bounds(w)[j+1]) for w in ts]
        poly(a+b[::-1],q,0,.72 if i not in (17,18) or j==1 else .33)
        path(b,q,3)
    X=xy(t,0)[0]
    line(X,240,X,632,ice,4)
    tag(1264,228,f'{t} K',ice,458,z=49)
    if i==19:
        X0=xy(600,0)[0]
        dash(X0,244,X0,630,ice,3,.73)
        for j,q in [(0,gold),(2,mint)]:
            for X1,T in ((X0,600),(X,1200)):
                b=m.bounds(T)
                y0=xy(T,b[j])[1]
                y1=xy(T,b[j+1])[1]
                if cue(2 if j==0 else 3,.62,.39)>.03:
                    line(X1,y0,X1,mix(y0,y1,cue(2 if j==0 else 3,.62,.39)),q,12)
    for j in range(4):
        y=617-94*j
        s=['乙苯','邻二甲苯','间二甲苯','对二甲苯'][j]
        q=colors[j]
        tag(1173,y,s,q,225,z=41)
        if i!=16:
            v=m.bands(t)[j]
            if i==19:
                v=(round(bounds[j+1]*100)-round(bounds[j]*100))/100
            label=f'≈ {100*v:.0f}%'
            if i==17 and j==1:label='35% ？'
            if i!=17 or j<2:
                a=1 if i==19 or (i==18 and j==0) else cue([3,5][j],.42,.69) if i==17 else cue([0,2,3,4][j],.42,.69)
                tag(1403,y,label,ice,203,a,43)
    for v in bounds:
        point(*xy(t,v),ice,8)
    if i==16:
        for j in range(4):
            w=clamp(during(-1,-1)*4-j)
            if w>0:
                _,Y=xy(t,bounds[j])
                _,y2=xy(t,bounds[j+1])
                line(X,Y,X,mix(Y,y2,w),colors[j],9)
    if i in [17,18]:
        for j,label in [(1,'0.07'),(2,'0.35'),(3,'0.77')]:
            if i==17 and j==3:continue
            f=cue(2 if j==1 else 4,.45,.67) if i==17 else 1 if j<3 else cue(-2,.52,.78)
            Y=xy(t,bounds[j])[1]
            box(X+16,Y-21,130,42,navy,8,a=.76*f)
            tag(X+80,Y,label,ice,126,f,38)
        for j in range(4):
            if i==17 and j>1:continue
            f=cue(2 if not j else 4,.69,.27) if i==17 else cue([0,1,3,4][j],.65,.33)
            if f>.06:
                Y=xy(t,bounds[j])[1]
                Y2=xy(t,bounds[j+1])[1]
                bracket(X-27,Y,X-27,mix(Y,Y2,f),ice,4,9)
    tag(1276,722,{16:'四种成分',17:'看第二段',18:'35% − 7% ＝ 28%',19:'虚线为 600 K'}[i],ice,474,z=42)


def s16():
    plot70(16)


def s17():
    plot70(17)


def s18():
    plot70(18)


def s19():
    plot70(19)


def s20():
    first70(True)


def s21():
    tag(800,146,'下一集　·　生成的乙能到另一边吗？',ice,1468,z=51)
    for j,q in enumerate([blue,mint]):
        x=457+677*j
        tag(x,278,['反应一','反应二'][j],q,563,z=52)
        v=cue(2+j,1.32,.56)
        box(x-278,347,556,122,'193951',12,a=.78)
        tag(x,405,['甲 → 乙','乙 ＋ 丙 → 丁'][j],q,460,v,55)
        tag(x,563,['正向不利','正向有利'][j],ice,548,v,47)
    tag(795,403,'？',gold,112,z=57)
    closing_note()


def poster():
    jar70(1109,437,0,0,.83)
    tag(1109,697,'12 mmol　能分出 17 ？',gold,753,z=48)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
