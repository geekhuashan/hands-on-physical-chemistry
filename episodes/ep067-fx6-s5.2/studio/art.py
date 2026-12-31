"""Episode 067 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def cell67(x,y,a,v,mag=1,holder=False,flip=0):
    s=mag
    X=lambda i:x+s*i
    Y=lambda j:y+s*j
    box(X(-209),Y(-147),418*s,299*s,GLASS,20*s,5)
    box(X(-215),Y(-159),430*s,27*s,sheen(X(-215),430*s),6)
    for j in range(32):
        f=clamp(v/5-(j*13)%32)
        if f>0:
            dot(X(-172+49*(j%8)+7*cos(g.T*.95+j)),Y(-101+27*(j//8)+7*sin(g.T+j)),8.8*s*sqrt(f),mint)
    for i,(u,q) in enumerate([(a,ice),(v,blue)]):
        for j in range(30):
            f=clamp(u/5-j)
            if f>0:box(X(-186+186*i+(j%5)*34),Y(122-(j//5)*22),30*s*f,19*s,q,3*s)
    if holder:
        local(X(110),Y(-95),s)
        g.c.rotate(-1.38*flip)
        line(-1,0,90,0,gray,9)
        ellipse(-32,3,40,14,gold)
        for j in range(8):
            dot(-51+13*(j%4),-18+12*(j//4),6,ice,a=clamp(1-2.5*flip))
        g.c.restore()
        for j in range(8):
            if .4<flip<.88:
                dot(X(66-j*8),Y(-70+310*(flip-.4)+6*sin(j*2)),5*s,ice)


def pair67(mode):
    opening=mode==1
    old=mode==7
    masked=mode in (1,6,20)
    tag(802,145,'模型　·　500 K　·　气相等体积　·　各加 40 mmol 甲' if masked else '模型　·　500 K　·　气相各 8.314 L　·　加料前',ice,1464,z=45)
    f=cue(2,1.74,.26) if opening else 0 if old else 1
    for i,(x,base) in enumerate([(424,200),(1181,20)]):
        u=cue(2,1.71,1.95) if mode==6 else cue(-2,1.61,1.85) if mode==20 else 0
        a,v,p=m.reach(base,40,u) if not old else m.state(base)
        if mode==20:
            a-=40*(1-cue(-2 if i else 3,1.08,3.05 if i else 1.32))
        if opening:a=m.state(base)[0]+40*clamp((f-.88)/.12)
        cell67(x-109,420,a,v,.88,opening,f)
        gauge(x+207,409,130,p,hi=80,ticks=4,integer=True,hidden=opening and i)
        tag(x,212,'右罐' if i else '左罐',ice,610,z=41)
        info='50 → 50 kPa' if not i else '10 → ？ kPa' if opening else f'10 → {p:.0f} kPa'
        if old:info=f'甲 {a:.0f}　乙 {v:.0f} mmol'
        tag(x,623,info,mint if i else blue,666,z=51)
    msg={1:'右罐会到多少？　·　颗粒仅作示意',6:'若左罐只多分解这 40 mmol　50 ＋ 20 ＝ 70 kPa　？',7:'白色　甲　·　蓝色　乙　·　青点　气体丙',20:'左罐两种固体都在　·　右罐补的甲全分解'}[mode]
    tag(803,719,msg,gold,1461,cue(-1,.4,.59) if mode==6 else cue(-1,.44,.6) if mode==20 else 1,44)


def s01():
    pair67(1)


def s02():
    tag(792,146,'模型　·　两种纯固体　·　一种理想气体',ice,1470,z=47)
    cell67(549,425,100,100,1.27)
    tag(435,690,'甲',ice,176,z=51)
    tag(655,690,'乙',blue,176,z=51)
    tag(888,324,'丙',mint,121,z=50)
    box(1043,249,427,353,PAPER,13)
    for j,t in enumerate(['上册 §5.2','化学反应的','平衡常数','307–315 页']):
        tag(1256,313+77*j,t,TEAL if j in (1,2) else navy,389,z=46)


def s03():
    tag(805,148,'模型　·　甲 (s)  ⇌  乙 (s) ＋ 丙 (g)',ice,1470,z=53)
    u=cue(2,1.65,.48)-cue(-1,2.78,.7)
    for i in range(5):
        x=318+239*i
        box(x-54,502,108,98,blue,10)
        box(x-54,502,108,98,ice,10,a=1-u)
        dot(x+8*sin(g.T+i),493-198*u,22*sqrt(u),mint)
    tag(800,689,'一份甲　⇌　一份乙和一份丙',gold,1470,z=51)
    if u>.66:tag(799,213,'气体丙',mint,682,z=43)


def s04():
    tag(799,146,'模型　·　加料前　·　密闭刚性罐　·　500 K',ice,1456,z=50)
    for x,z in [(442,200),(1161,20)]:
        cell67(x,425,*m.state(z)[:2],1.02)
        tag(x,640,'气相 8.314 L',blue,673,z=51)
    tag(799,727,'无空气　·　只读丙的绝对压力',mint,1440,cue(-1,.44,.62),46)


def s05():
    tag(800,145,'理想气体　·　500 K　·　8.314 L　·　1 mmol ＝ 0.001 mol',ice,1492,z=48)
    tag(802,280,'Δp ＝ Δn RT / V',mint,1426,z=56)
    tag(801,423,'0.001 × 8.314 × 500 / 8.314',ice,1467,cue(2,.47,.61),55)
    tag(798,561,'每 1 mmol 丙　增加 0.50 kPa',gold,1464,cue(3,.52,.66),54)
    tag(804,702,'一勺　40 mmol 甲',ice,1455,cue(-1,.45,.62),49)


def s06():
    pair67(6)


def s07():
    pair67(7)


def s08():
    tag(802,147,'甲 (s)  ⇌  乙 (s) ＋ 丙 (g)',ice,1464,z=54)
    tag(463,431,'Q ＝',gold,299,z=61)
    tag(856,347,'a乙 × a丙',mint,700,cue(2,.51,.65),65)
    line(593,433,1117,433,ice,5)
    tag(856,515,'a甲',ice,612,cue(2,.51,.65),62)
    tag(800,697,'当前组成的反应商　·　活度无量纲',ice,1446,cue(-1,.47,.64),48)


def s09():
    tag(801,149,'平衡条件　·　正逆两向都可行',ice,1454,z=47)
    for i in range(2):
        y=348+172*i
        u=mix([.2,.7][i],.5,cue(3,2.06,2.34))
        line(292,y,1299,y,gray,5)
        point(mix(292,1299,u),y,blue if i else mint,15)
    dash(795,246,795,589,gold,5)
    tag(796,220,'K°',gold,311,z=49)
    tag(149,348,'Q',mint,194,z=43)
    tag(149,520,'Q',blue,194,z=43)
    tag(800,679,'Q 平衡 ＝ K°　·　反应写法和标准态固定',gold,1450,cue(3,.46,.52),46)


def s10():
    tag(801,146,'等温式　·　内部平衡　·　ΔᵣGₘ ＝ 0',ice,1473,z=48)
    tag(800,288,'0 ＝ ΔᵣG°ₘ ＋ RT ln K°',mint,1440,z=57)
    tag(799,461,'ln K° ＝ − ΔᵣG°ₘ / (RT)',ice,1495,cue(3,.49,.61),57)
    tag(799,641,'K° ＝ exp[− ΔᵣG°ₘ / (RT)]',gold,1473,cue(4,.47,.61),62)


def s11():
    tag(798,145,'模型设定　·　500 K　·　甲 (s) ⇌ 乙 (s) ＋ 丙 (g)',ice,1480,z=45)
    tag(797,272,'ΔᵣG°ₘ ＝ RT ln 2',blue,1475,z=55)
    tag(802,400,'约 ＋2.88 kJ/mol',blue,1475,cue(-2,.57,.77),54)
    tag(799,560,'K° ＝ exp(−ln 2) ＝ 0.50',gold,1455,cue(-1,.55,.7),59)
    tag(799,700,'正的标准自由能变　·　常数小于一',ice,1458,z=45)


def s12():
    tag(799,145,'左罐模型　·　两纯固相共存　·　忽略压力修正',ice,1470,z=46)
    u=cue(-2,1.37,.46)
    cell67(509,437,100+40*u,100,1.18)
    tag(507,700,f'甲 {100+40*u:.0f} mmol　·　乙 100 mmol',ice,844,z=45)
    tag(1177,321,'甲　a甲 ＝ 1',ice,659,z=51)
    tag(1177,452,'乙　a乙 ＝ 1',blue,651,z=51)
    tag(1177,592,'纯固体作参照',gold,653,z=47)


def s13():
    tag(798,146,'模型　·　500 K　·　两纯固体共存　·　丙为理想气体',ice,1474,z=45)
    gauge(410,450,215,50,hi=80,ticks=4,integer=True)
    tag(1081,271,'K° ＝ p丙 / p°',mint,822,z=55)
    tag(1085,407,'100 kPa × 0.50',ice,828,cue(3,.47,.65),54)
    tag(1087,535,'＝ 50 kPa',gold,809,cue(-2,.43,.64),60)
    tag(1085,675,'分解压',ice,794,cue(-1,.44,.65),53)


def pressure67(front=False):
    tag(798,144,'另设两罐　·　模型 500 K　·　两种固体充足' if front else '右罐　·　模型 500 K　·　用纯固体作参考',ice,1466,z=45)
    xy=graph(251,599,792,341,[(v,str(v)) for v in (10,30,50,70)],[(-6,'−6'),(-4,'−4'),(-2,'−2'),(0,'0'),(2,'2')],xf=82,yi=-7.4,yf=2.6,fs=34)
    tag(334,213,'ΔᵣGₘ　kJ/mol',ice,537,z=43)
    tag(634,714,'丙的分压　kPa →',ice,855,z=45)
    curve(xy,lambda p:0,0,80,ice,3)
    curve(xy,m.step,9,79,blue,7)
    dash(*xy(50,0),*xy(50,-7.4),gold,3)
    point(*xy(50,0),gold,11)
    if front:
        for i,s in enumerate([30,70]):
            t=mix(s,50,cue(-1 if i else -4,2.31,2.51))
            point(*xy(t,m.step(t)),mint if i else ice,12)
        tag(1284,269,'高于 50 kPa',mint,477,z=45)
        tag(1284,372,'有乙　← 结合',mint,467,z=43)
        tag(1283,523,'低于 50 kPa',ice,485,z=45)
        tag(1284,624,'有甲　分解 →',ice,488,z=43)
    else:
        u=cue(2,1.57,1.81)
        a,v,p=m.reach(20,40,u)
        point(*xy(p,m.step(p)),mint,12)
        dash(*xy(p,-7.4),*xy(p,m.step(p)),mint,3)
        tag(1296,281,'补入 40 mmol 甲',ice,495,z=48)
        tag(1296,388,f'{p:.1f} kPa',mint,460,z=52)
        tag(1296,498,f'甲余 {a:.1f} mmol',ice,492,z=42)
        tag(1296,623,'甲已耗尽',gold,465,cue(4,.46,.66),48)


def s14():
    pressure67(True)


def s15():
    pressure67()


def s16():
    tag(798,146,'模型　·　500 K　·　右罐只剩乙和丙',ice,1471,z=47)
    tag(793,298,'分压比　30 / 100 ＝ 0.30',blue,1441,z=55)
    tag(797,455,'同温标准平衡常数　K° ＝ 0.50',mint,1450,cue(3,.47,.67),54)
    tag(797,638,'甲耗完　·　不能从这一次读出分解压',gold,1475,cue(-2,.44,.66),48)


def s17():
    tag(801,147,'模型　·　两纯固相和丙共存　·　500 K',ice,1480,z=46)
    for i,(y,s) in enumerate([(318,'50 kPa / 100 kPa'),(478,'50 000 Pa / 100 000 Pa')]):
        tag(656,y,s,blue if not i else mint,901,cue(2+i,.45,.66),53)
        tag(1248,y,'＝ 0.50',gold,433,cue(-1,.48,.65),54)
    tag(801,668,'此例 Kₚ 带压力单位　·　标准 K° 无量纲',ice,1456,z=47)


def s18():
    tag(800,146,'模型　·　500 K　·　两纯固相和气体共存',ice,1474,z=46)
    for i,x in enumerate([445,1159]):
        q=[blue,mint][i]
        tag(x,278,['甲 ⇌ 乙 ＋ 丙','2甲 ⇌ 2乙 ＋ 2丙'][i],q,663,z=50)
        tag(x,411,['p丙 / p°','(p丙 / p°)²'][i],ice,650,cue(2,.49,.67),51)
        tag(x,531,['K° ＝ 0.50','K° ＝ 0.25'][i],q,654,cue(-2,.45,.61),54)
    tag(799,693,'两边的分解压都是 50 kPa',gold,1464,cue(-1,.49,.67),52)


def s19():
    tag(801,147,'模型　·　500 K　·　两种纯固体一直共存',ice,1484,z=47)
    for i,x in enumerate([435,1168]):
        p=mix(30+40*i,50,cue(4,2.49,2.78))
        gauge(x,413,172,p,hi=80,ticks=4,integer=True)
        tag(x,647,['30 → 50 kPa','70 → 50 kPa'][i],blue if not i else mint,629,z=48)
    tag(804,727,'另备两罐　·　从丙偏少和偏多两侧核验',ice,1454,z=42)


def s20():
    pair67(20)


def s21():
    tag(801,149,'下一集　·　从表值比较氧化物',ice,1464,z=49)
    for i,x in enumerate([451,1144]):
        q=blue if not i else mint
        for j in range(12):
            xx=x-133+89*(j%4)
            yy=299+j//4*66
            dot(xx,yy,24,q)
            dot(xx+27,yy+6*sin(.85*g.T+j),14,ice)
        tag(x,576,'氧化物 '+['一','二'][i]+' ＋ 碳　？',q,650,z=48)
    closing_note()


def poster():
    for i,x in enumerate([985,1374]):
        gauge(x,373,158,[50,30][i],hi=80,ticks=4,integer=True)
        tag(x,592,['50 kPa','30 kPa'][i],mint,290,z=51)
    tag(1177,714,'同温　·　同体积　·　模型',ice,768,z=44)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
