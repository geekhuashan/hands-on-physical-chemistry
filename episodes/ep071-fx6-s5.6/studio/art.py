"""Episode 071 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def valve71(x,y,opened,a=1):
    box(x-56,y-24,112,48,'20475c',7)
    line(x-56,y-23,x+56,y-23,ice,3)
    line(x-56,y+23,x+56,y+23,ice,3)
    line(x,y-18,x,y-73,gray,8)
    box(x-42,y-86,84,17,blue if opened else gold,7)
    if not opened:box(x-10,y-33,20,66,gold,4)
    else:
        box(x-10,y-60,20,37,blue,4)
        for j in range(2):
            dot(x-44+88*((.36*g.T+.5*j)%1),y-9,8,mint,a=a)
            dot(x+44-88*((.32*g.T+.5*j)%1),y+10,7,mint,a=a*.72)


def vessel71(x,y,opened,d=0,flowing=True,s=1):
    # Pictogram of a gate and selective passage. Dots do not encode concentrations.
    local(x,y,s)
    for j,x0 in enumerate([-153,153]):
        box(x0-108,-138,216,279,'2e566a',26)
        box(x0-102,-132,204,267,'12374d',22)
        box(x0-80,-165,160,32,sheen(x0-74,153),8)
        for i in range(9):
            X=x0-66+66*(i%3)+7*sin(1.34*g.T+i)
            Y=-71+69*(i//3)+9*cos(1.85*g.T+i)
            if not j:q=blue if i%2 else mint
            else:q=GRAPE if i%2 else mint
            dot(X,Y,14,q)
    valve71(0,0,opened,int(flowing))
    g.c.restore()


def pair71(end=False):
    tag(803,144,('双室模型　·　右室乙的化学势降幅 d ＝ 6 kJ/mol' if g.T>1.5 else '双室模型　·　右室乙的化学势降幅 d → 6 kJ/mol') if end else '两套双室模型　·　哪一套开了阀？',ice,1468,z=47)
    for j,x in enumerate((446,1169)):
        u=cue(1,1.36,.14) if end else 0
        d=6*u
        v1,v2=m.forces(d,0,bool(j))
        if end:tag(x,235,['关阀　·　隔开','开阀　·　乙可通过'][j],mint if j else gold,615,z=46)
        else:tag(x,235,['第一套','第二套'][j],ice,614,z=47)
        vessel71(x,423,j,d,end,.83)
        if not end:
            box(x-49,341,98,126,'193a51',11)
            tag(x,406,'？',gold,89,z=56)
        tag(x-132,584,'左室',ice,233,z=44)
        tag(x+122,584,'右室',ice,235,z=44)
        if end:
            tag(x-132,654,f'{v1:+.1f}',mint if v1<0 else gold,237,z=55)
            tag(x+122,654,f'{v2:+.1f}',mint,235,z=54)
        else:
            tag(x-135,654,(['+5 → +5','+5 → −1'][j] if cue(4+j,.29,.66)>.97 else '+5 → ？'),gold,311,z=52)
            tag(x+135,654,'消耗乙',mint,269,cue(3,.48,.76),47)
    tag(799,730,'同温同压　·　读数 kJ/mol　·　开阀后左室正向有利' if end else '同温同压　·　左室读数用 kJ/mol',ice,1482,z=42)


def s01():
    pair71()


def s02():
    tag(799,146,'同温同压模型　·　当前反应方向',ice,1460,z=50)
    tag(515,291,'ΔᵣGₘ　＝　+5 kJ/mol',gold,825,z=58)
    arr(139,455,899,455,ice,5)
    for v in [-5,0,5]:
        x=507+60*v
        line(x,437,x,475,gray,4)
        tag(x,523,f'{v:+d}' if v else '0',ice,127,z=44)
    point(807,455,gold,15)
    tag(333,637,'正向有利',mint,361,cue(-2,.45,.66),46)
    tag(719,637,'逆向有利',gold,362,cue(-2,.47,.55),46)
    tag(515,723,'读数 ＝ 0　·　该步无净驱动力',ice,804,cue(-1,.41,.56),40)
    box(962,218,532,464,PAPER,14)
    for i,z in enumerate(['上册 §5.6','反应的耦合','332–337 页']):
        tag(1226,317+121*i,z,TEAL if i==1 else navy,436,z=53)


def s03():
    tag(803,146,'两室模型　·　阀关着　·　乙分处两边',ice,1471,z=49)
    vessel71(794,449,False,s=1.31)
    tag(267,299,'左室',blue,288,z=49)
    tag(1329,299,'右室',GRAPE,289,z=49)
    tag(262,442,'甲 ⇌ 乙',ice,330,z=50)
    tag(1325,442,'乙 ＋ 丙',ice,324,z=46)
    tag(1324,529,'⇌ 丁',ice,319,z=46)
    tag(797,715,'青球是乙　·　小球只示意种类',mint,1468,cue(2,.51,.72),47)


def split71(opened):
    d=6*cue(4 if opened else 1,2.24,.14)
    v1,v2=m.forces(d,0,opened)
    tag(798,145,'同温同压模型　·　其余物质化学势保持不变',ice,1465,z=47)
    vessel71(458,462,opened,d,s=1.10)
    if not opened:tag(448,700,'关阀　·　不交换乙',gold,704,z=46)
    if opened:
        w=cue(4,2.42,.59)
        line(310,222,310+284*w,222,mint,5,w)
        if w>.98:arr(528,222,605,222,mint,6)
        tag(452,705,'开阀　·　只许乙快速交换',mint,648,1,45)
    else:
        tag(454,217,'右室的变化传不过来',gold,652,cue(2,.49,.68),43)
    tag(1156,249,'右室乙的化学势降低',ice,665,z=46)
    tag(1155,359,f'{d:.1f} kJ/mol',mint,658,z=54)
    for i,(label,v) in enumerate([('左室',v1),('右室',v2)]):
        tag(1147,493+111*i,label+f'　{v:+.1f} kJ/mol',mint if v<0 else gold,698,z=52)
    tag(1153,721,'各步当前 ΔᵣGₘ',ice,671,z=42)


def s04():
    split71(False)


def s05():
    split71(True)


def rows71():
    tag(800,144,'共用模型　·　每步按正向走 1 mol',ice,1450,z=48)
    for j,q in enumerate([blue,mint]):
        y=258+134*j
        tag(408,y,['第一步','第二步'][j],q,535,z=49)
        cells=[(857,'甲'),(1025,'→'),(1193,'乙')] if not j else [(741,'乙'),(880,'＋'),(1019,'丙'),(1158,'→'),(1297,'丁')]
        for x,label in cells:
            tag(x,y,label,mint if label=='乙' else ice,103,z=54)
            if label=='乙':line(x-39,y,x+39,y,gold,6,cue(-1,.52,.73))
    line(226,483,1382,483,gray,3)
    a=cue(-1,.58,.76)
    tag(405,583,'净反应',gold,475,a,48)
    tag(1029,583,'甲 ＋ 丙　→　丁',ice,854,a,55)
    tag(801,708,'乙　·　生成与消耗相等',mint,1420,a,46)


def s06():
    rows71()


def s07():
    a=cue(2,1.1);b=cue(4,1.1)
    d=6
    for x,q,lab,l0,l1,y0,y1,u,k in ((400,blue,'第一步　甲 → 乙','甲','乙',500,425,a,1),(1180,GRAPE,'第二步　乙 ＋ 丙 → 丁','乙 ＋ 丙','丁',395,530,b,2)):
        tag(x,160,lab,q,720,z=48)
        Y=lambda v:v
        s=15*d*u
        left,right=(y0,y1+s) if k==1 else (y0+s,y1)
        for X,y,t,m0 in ((x-170,left,l0,k==2),(x+170,right,l1,k==1)):
            line(X-110,y,X+110,y,mint if m0 else ice,9)
            tag(X,y+44,t,mint if m0 else ice,240,z=46)
            if m0:dash(X-110,y-s,X+110,y-s,gray,3)
        if u>.05:
            X=x+170 if k==1 else x-170
            y=right if k==1 else left
            if s>24:arr(X+130,y-s,X+130,y-3,mint,7)
        dash(x-60,left,x+60,left,gray,3)
        if abs(right-left)>26:arr(x,left,x,right,q,9)
        v=(5-d*u) if k==1 else (-9+d*u)
        tag(x+(-46 if k==1 else 50),min(left,right)-46,f'{v:+.0f}'.replace('-','−').replace('+','＋'),q,160,z=60)
    dash(800,210,800,640,gray,3)
    tag(400,650,'乙降多少，读数就减多少',blue,720,cue(3),44)
    tag(1180,650,'乙在减号后面，读数反而加',GRAPE,720,cue(5),44)
    tag(800,722,'青线是同一份乙，例子里降 6 kJ/mol',mint,1300,a,40)


def forces71(i):
    c=5*int(cue(2,.3,.53)>.98) if i==12 else (5 if i==13 else 0)
    if i==9:d=5*cue(1,1.84,.07)+.7*cue(-2,.96,.01)
    elif i==10:d=6
    elif i==11:d=6+3*cue(1,1.73,.18)
    elif i==13:d=4.5
    else:d=0
    d=round(d,1)
    v=m.forces(d,c)
    tag(791,140,'共用乙　·　同温同压　·　'+(f'丙的化学势比原来低 {c:g} kJ/mol' if c else '甲、丙、丁的化学势固定'),ice,1468,z=44)
    xy=graph(202,618,804,368,[(a,str(a)) for a in (0,2,4,5,6,8,9,10,12)],[(a,str(a).replace('-','−')) for a in (-8,-4,0,4,8)],xi=0,xf=12,yi=-10,yf=9,fs=31)
    tag(334,202,'ΔᵣGₘ　kJ/mol',ice,549,z=40)
    tag(610,721,'乙的化学势降幅 d　kJ/mol',ice,930,z=43)
    if i==11:
        x1,y1=xy(5,9)
        x2,y2=xy(9,-10)
        box(x1,y1,x2-x1,y2-y1,mint,a=.18)
        for value in [5,9]:dash(*xy(value,9),*xy(value,-10),ice,3)
    if i==13:
        line(*xy(0,-9),*xy(3.85,-9),GRAPE,8)
        line(*xy(5.15,-9),*xy(12,-9),blue,8)
        point(*xy(4,-9),GRAPE,9,True)
        point(*xy(5,-9),blue,9,True)
        for v0,q in [(4,GRAPE),(5,blue)]:dash(*xy(v0,0),*xy(v0,-9),q,3)
    line(*xy(0,0),*xy(12,0),ice,4)
    for j,q in enumerate([blue,GRAPE]):
        u=12*cue(1+j,2.43,.3) if i==8 else 12
        line(*xy(0,m.forces(0,c)[j]),*xy(u,m.forces(u,c)[j]),q,6)
    dash(*xy(d,-10),*xy(d,9),ice,3)
    for j,q in enumerate([blue,GRAPE]):
        point(*xy(d,v[j]),q,13)
    if i in [11,13]:
        for r,q in [(5,blue),(9-c,GRAPE)]:point(*xy(r,0),q,12,True)
    def fmt(z):return '0' if abs(z)<1e-8 else f'{z:+g}'.replace('-','−')
    tag(1248,235,f'd ＝ {d:g}',ice,492,z=47)
    for j,q in enumerate([blue,GRAPE]):
        tag(1254,345+99*j,['第一步','第二步'][j]+f'　{fmt(v[j])}',q,500,cue(2+j,.46,.66) if i==8 else 1,47)
    tag(1258,555,f'合计　{fmt(round(sum(v),2))}',gold,488,cue(4,.47,.67) if i==8 else 1,49)
    end={8:'第一步仍不利',9:'过 5 才变负',10:'都在零线下',11:'5 ＜ d ＜ 9',12:'第二步上移',13:'无共同有利区间'}
    tag(1252,686,end[i],ice,528,cue(-2 if i in (10,11,13) else -1,.51,.7),46)


def s08():
    forces71(8)


def s09():
    forces71(9)


def s10():
    forces71(10)


def s11():
    forces71(11)


def s12():
    forces71(12)


def s13():
    forces71(13)


def s14():
    tag(801,145,'反应的耦合　·　一步的进行会影响另一步',ice,1466,z=48)
    vessel71(451,437,False,s=.89)
    vessel71(1141,437,True,s=.89)
    tag(451,219,'彼此隔开',gold,551,z=45)
    tag(1141,219,'乙可以交换',mint,547,cue(2,.55,.49),45)
    tag(450,622,'两张式子仍可相加',ice,649,cue(2,.45,.55),46)
    tag(1140,622,'实际的物质联系',mint,674,cue(-2,.45,.54),47)
    tag(797,717,'还要有反应途径　·　单凭放热不能判方向',gold,1451,cue(-1,.49,.65),45)


def s15():
    a=cue(2,.8);b=cue(3,.9);c=cue(4);z=cue(5,1.)
    X=lambda v:450+46*v
    tag(450,190,'标准反应值，相加',ice,760,cue(2),46)
    line(70,420,830,420,gray,4)
    for v in (-5,0,5):line(X(v),408,X(v),432,gray,4);tag(X(v),462,str(v).replace('-','−'),gray,100,z=40)
    if a>.03:arr(X(0),330,X(5.7*a),330,blue,11)
    tag(X(2.9),284,'＋5.7',blue,200,a,50)
    if b>.03:arr(X(5.7),384,X(5.7-11.4*b),384,GRAPE,11)
    tag(X(-4.4),340,'−11.4',GRAPE,220,b,50)
    dot(X(-5.7),420,17,mint,a=b)
    tag(450,560,'＋5.7 − 11.4 ＝ −5.7 kJ',mint,760,b,50)
    dash(868,180,868,650,gray,3)
    tag(1220,190,'平衡常数，相乘',ice,620,c,46)
    for j in range(100):
        v=clamp(100*z-j)
        on=j<10
        box(970+(j%20)*26,262+(j//20)*38,22,32,GRAPE,3,l=2,a=.5*c)
        if on and v>.01:box(970+(j%20)*26,262+(j//20)*38,22,32,mint,3,a=v)
    tag(1220,500,'100 格里取十分之一',gray,620,z,38)
    tag(1220,576,'0.1 × 100 ＝ 10',mint,620,z,58)
    tag(800,706,'298 K 的举例数字；往哪边走，还要看当时的组成',gold,1400,cue(1),40)


def s16():
    tag(801,140,'教材生化简式　·　298 K　·　组内标准值 kJ/mol',ice,1472,z=45)
    for i,(label,v,q) in enumerate([
        ('葡萄糖 ＋ 无机磷酸 → 葡萄糖-6-磷酸 ＋ 水','+13.8',blue),
        ('ATP ＋ 水 → ADP ＋ 无机磷酸','−30.5',GRAPE),
        ('葡萄糖 ＋ ATP → 葡萄糖-6-磷酸 ＋ ADP','−16.7',mint)]):
        a=1 if i==0 else cue(2 if i==1 else -2,.57,.54)
        y=273+153*i
        tag(686,y,label,q,1118,a,46)
        tag(1367,y,v,q,260,a,50)
    line(136,497,1465,497,gray,3,cue(-2,.46,.63))
    tag(800,714,'水和无机磷酸抵消　·　实际需酶催化',gold,1456,cue(-1,.58,.72),46)


def s17():
    tag(797,145,'磷酸基团的转移　·　教材简式　·　两边都需酶',ice,1463,z=45)
    for j,(x,q,u,v) in enumerate([(328,blue,'葡萄糖','葡萄糖-6-磷酸'),(1273,GRAPE,'磷酸烯醇式丙酮酸','丙酮酸')]):
        a=1 if not j else cue(4,.56,.53)
        tag(x,282,u,q,519,a,47)
        tag(x,567,v,q,518,a,48)
        if a>.74:arr(x,331,x,503,q,5)
    tag(797,278,'ADP',mint,219,z=56)
    tag(797,568,'ATP',mint,217,z=56)
    for i,sign in enumerate([-1,1]):
        pts=[(797+sign*(118+110*sin(pi*k/40)),426+144*(-1)**i*cos(pi*k/40)) for k in range(41)]
        if i==1 and cue(4,.51,.65)<.58:continue
        path(pts,mint,5)
        arr(*pts[37],*pts[-1],mint,6)
        v=cue(4 if i else 1,3.32,.24)
        if v>.035:path(pts[:max(2,int(v*40)+1)],gold,6)
        if v>.97:arr(*pts[36],*pts[-1],gold,8)
    tag(797,702,'左侧 ATP → ADP　　右侧 ADP → ATP',ice,1410,cue(-2,.48,.62),47)
    tag(797,427,'酶催化',ice,277,cue(2,.51,.65),42)


def s18():
    tag(801,143,'另设紧密耦合　·　两步必须一起走',ice,1473,z=50)
    tag(789,270,'亲和势　A ＝ −ΔᵣGₘ',mint,1334,z=55)
    for j,(q,word,expr) in enumerate([(blue,'第一步','亲和势 × 进度变化率'),(GRAPE,'第二步','亲和势 × 进度变化率')]):
        x=437+721*j
        tag(x,400,word,q,537,cue(2,.41,.44),49)
        tag(x,501,expr,q,656,cue(2,.47,.49),48)
    tag(795,497,'＋',ice,77,cue(-2,.44,.5),47)
    line(145,574,1453,574,gray,3,cue(-2,.4,.48))
    tag(799,639,'两项之和 ÷ 绝对温度 ＝ 熵产生率',gold,1465,cue(-2,.57,.62),48)
    tag(795,720,'只计两反应　·　总熵产生率 ≥ 0',mint,1471,cue(-1,.42,.49),45)


def s19():
    tag(798,144,'紧密耦合模型　·　300 K　·　各步正向 1 mmol/s',ice,1469,z=46)
    for i,(q,word,aff,val) in enumerate([(blue,'第一步','−5 kJ/mol','−5 W'),(GRAPE,'第二步','+9 kJ/mol','+9 W'),(mint,'合计','','+4 W')]):
        x=375+425*i
        a=cue(i+2,.42,.67)
        tag(x,260,word+('亲和势' if aff else ''),q,407,1 if aff else a,43)
        if aff:tag(x,366,aff,q,403,1,48)
        tag(x,484,val,q,379,a,55)
    tag(1228,368,'功率相加',ice,372,cue(4,.52,.68),45)
    line(164,558,1443,558,gray,3,cue(-2,.44,.62))
    tag(798,638,'4 W ÷ 300 K ≈ 0.0133 W/K',mint,1464,cue(-2,.52,.55),55)
    tag(799,723,'合计符合第二定律　·　仍需实际机制',ice,1468,cue(-1,.51,.62),43)


def s20():
    pair71(True)


def s21():
    tag(802,143,'下一集　·　只知道室温下的焓差和熵差',ice,1475,z=49)
    box(157,253,458,324,PAPER,13)
    tag(387,341,'298 K',navy,396,z=58)
    for j in range(3):
        line(204,413+54*j,567,413+54*j,TEAL,4)
    arr(692,490,1431,490,ice,5)
    x=736+543*cue(2,2.11,.43)
    point(x,490,gold,14)
    tag(737,559,'室温',ice,156,z=47)
    tag(1324,559,'高温',ice,184,z=47)
    tag(1216,345,'能估出转折点吗？',gold,544,cue(-1,.54,.68),53)
    closing_note()


def poster():
    vessel71(1135,429,True,s=1.17)
    tag(1141,701,'+5　能降到零以下吗？',mint,703,z=50)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
