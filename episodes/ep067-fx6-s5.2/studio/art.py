"""Episode 067 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import gasboard
import model as m

PAPER_SHOTS = set()


def gauge(x,y,r,value,lo=0,hi=150,unit='kPa',ticks=6,hidden=False,integer=False,labels=None):
    """Shared dial, with scale numbers large enough to read."""
    names=labels or [f'{mix(lo,hi,k/ticks):g}' for k in range(ticks+1)]
    gasboard.gauge(x,y,r,value,lo,hi,unit,ticks,hidden,integer,['']*(ticks+1))
    for k,t in enumerate(names):
        a=3.14159*(.78+1.44*k/ticks)
        txt(x+r*.56*cos(a),y+r*.56*sin(a),t,max(28,.2*r),ice,b=1,maxw=r*.5)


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


def line67(x=230,y=590,w=660,h=330,lo=-2.3,hi=.5,num=True):
    """Reaction free energy against ln Q is a straight line; it crosses zero at ln K."""
    xy=graph(x,y,w,h,[(-2,'−2'),(-1,'−1'),(0,'0')] if num else [(0,'0')],[(0,'0')],xi=lo,xf=hi,yi=-7.4,yf=5.4,fs=38)
    G=lambda v:m.step(50)+m.step(100)+m.step(100)*v/.6931
    curve(xy,lambda v:0,lo,hi,ice,3)
    curve(xy,G,lo,hi,blue,7)
    tag(x+w/2,y+92,'ln Q　气体越多越往右',ice,w,z=42)
    tag(x+40,y-h-32,'ΔᵣGₘ',ice,240,z=44)
    return xy,G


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
    tag(800,145,'500 K　·　8.314 L 的空罐子',ice,1400,z=48)
    u=cue(3,.9)
    cell67(330,420,0,0,1.05)
    q=cue(2,1.2)
    dot(330+110*cos(1.3*g.T)*q,mix(190,400,q)+70*sin(1.9*g.T)*q,20,mint,a=q)
    for k in range(40):
        on=clamp(during(2,3)*1-0) if k<1 else clamp(40*during(4,4)*(cue(4)>.02)-k)
        X,Y=650+46*(k%10),300+46*(k//10)
        box(X,Y,38,38,g.sub,6,a=.25)
        if on>.01:
            box(X,Y,38,38,gold if k<1 and cue(4)<.5 else ice if cue(4)>.5 else mint,6,a=on)
    tag(858,252,'一格是 1 毫摩尔',ice,560,z=42)
    tag(858,530,'一勺　40 mmol 甲',ice,560,cue(4),48)
    tag(1330,300,'1 mmol',gold,360,cue(1),56)
    arr(1330,344,1330,410,gold,7) if u>.05 else None
    tag(1330,458,'0.50 kPa',gold,400,u,64)
    tag(1330,600,'Δp ＝ Δn RT / V',ice,460,cue(2),46)
    tag(330,650,'压强多 0.50 kPa',ice,560,u,42)


def s06():
    pair67(6)


def s07():
    pair67(7)


def s08():
    a=cue(2,.9);b=cue(3,.9);c=cue(4)
    tag(802,147,'甲 (s)  ⇌  乙 (s) ＋ 丙 (g)',ice,1464,z=54)
    def pile(x,y,q,n=12):
        for j in range(n):box(x-96+(j%6)*33,y-32*(j//6),28,27,q,3)
    u=b
    px=mix(420,930,u)
    pile(mix(420,960,u),mix(430,330,u),blue)
    for j in range(7):
        dot(mix(660,1230,u)-80+(j%4)*50,mix(420,316,u)-44*(j//4)+5*sin(2*g.T+j),9,mint)
    pile(mix(170,1100,u),mix(430,520,u),ice)
    tag(mix(420,960,u),mix(496,390,u),'乙　活度 1',blue,300,a,40)
    tag(mix(660,1240,u),mix(496,390,u),'丙　看分压',mint,300,a,40)
    tag(mix(170,1100,u),mix(496,586,u),'甲　活度 1',ice,300,a,40)
    if b>.5:
        tag(690,430,'Q ＝',gold,200,2*b-1,68)
        line(800,430,1420,430,ice,5,2*b-1)
        tag(1100,320,'×',ice,70,2*b-1,56)
    tag(360,630,'固体几乎不改变 Q',ice,640,c,46)
    tag(1100,690,'气体多了，Q 才变大',mint,700,c,48)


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
    tag(800,145,'直线跨过零的地方，就是平衡',ice,1400,z=48)
    xy,G=line67(num=False)
    K=-.6931
    a,b,c=cue(2,.9),cue(3),cue(5)
    v=mix(-2.1,K,during(1,2))
    point(*xy(v,G(v)),mint,15)
    if a>.5:
        dash(*xy(K,0),*xy(K,-7.4),gold,5)
        tag(xy(K,-7.4)[0],625,'ln K°',gold,220,2*a-1,42)
    if b>.03:
        X,_=xy(0,0)
        bracket(X+26,xy(0,0)[1],X+26,mix(xy(0,0)[1],xy(0,G(0))[1],b),blue,6)
        txt(X+14,xy(0,0)[1]+40,'ΔG°',44,blue,-1,b=1,a=b,maxw=200)
    tag(1265,290,'平衡时 ΔᵣGₘ ＝ 0',mint,560,cue(2),48)
    tag(1265,420,'ln K° ＝ −ΔG° / RT',ice,580,b,50)
    tag(1265,560,'K° ＝ exp(−ΔG° / RT)',gold,600,c,50)


def s11():
    tag(800,145,'直线抬高，交点就往左退',ice,1400,z=48)
    d=cue(4,1.2)
    xy=graph(230,590,660,330,[(-2,'−2'),(-1,'−1'),(0,'0')],[(0,'0')],xi=-2.3,xf=.5,yi=-7.4,yf=5.4,fs=38)
    s=m.step(100)/.6931
    h=m.step(100)*cue(1,1.2)
    curve(xy,lambda v:0,-2.3,.5,ice,3)
    curve(xy,lambda v:s*v,-1.75,.5,g.sub,4,.6,dotted=True)
    curve(xy,lambda v:h+s*v,-2.3,.45,blue,7)
    dash(*xy(0,-7.4),*xy(0,5),g.sub,3)
    X0,Y0=xy(0,0)
    if h>.1:
        bracket(X0+26,Y0,X0+26,xy(0,h)[1],blue,6)
    point(*xy(-h/s,0),gold,15)
    dash(*xy(-h/s,0),*xy(-h/s,-7.4),gold,5)
    tag(560,682,'ln Q',ice,400,z=42)
    tag(270,226,'ΔᵣGₘ',ice,240,z=44)
    tag(1265,262,'ΔG° ＝ ＋2.88 kJ/mol',blue,600,max(.3,cue(4)),48)
    z=cue(5,.8)
    box(1050,420,420,60,g.sub,6,a=.3)
    box(1050,420,210*max(.01,z),60,gold,6)
    line(1470,404,1470,496,ice,5)
    tag(1470,530,'1',ice,80,z=44)
    tag(1260,366,'K° 比 1 小',ice,460,cue(2),46)
    tag(1160,540,'0.50',gold,300,z,60)
    tag(1265,660,'2.88 ＝ RT ln 2',ice,520,z,42)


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
    tag(800,146,'30 kPa 是用光了停下的，不是平衡',ice,1400,z=48)
    cell67(330,420,0,60,1.05)
    f=.5+.5*sin(4*g.T)
    a=cue(4)
    dashed_box(130,484,180,76,gold,5,max(.25,a)*(.6+.4*f),8)
    tag(225,618,'甲　没有了',gold,380,a,46)
    tag(460,618,'乙',blue,180,z=46)
    gauge(790,400,180,30,hi=80,ticks=4,integer=True)
    tag(790,640,'停在 30 kPa',mint,500,z=48)
    tag(1275,290,'30 ÷ 100 ＝ 0.30',blue,560,cue(1),52)
    b=cue(3)
    line(1080,290,1080+390*b,290,HOT,8,b) if b>.03 else None
    tag(1275,420,'它不是 K°',HOT,520,b,56)
    tag(1275,560,'分解压仍是 50 kPa',ice,560,cue(5),46)
    tag(1275,650,'K° 仍是 0.50',gold,520,cue(6),52)


def s17():
    tag(800,147,'单位换了，两根条的长短比没换',ice,1400,z=48)
    for i,(y,p,ref,q) in enumerate([(270,'50 kPa','100 kPa',blue),(500,'50000 Pa','100000 Pa',mint)]):
        a=1 if not i else max(.2,cue(3,.8))
        W=800
        box(130,y,W*.5,66,q,6,a=a)
        tag(330,y+35,p,navy,380,a,46)
        b=1 if not i else max(.2,cue(4,.8))
        box(130,y+84,W,66,ice,6,a=.85*b)
        tag(530,y+119,'标准压力　'+ref,navy,760,b,46)
        dash(530,y-16,530,y+74,gold,5)
        tag(1240,y+74,'÷　＝　0.50',gold,520,(1 if not i else 0)*cue(1)+i*cue(6),60)
    tag(800,710,'两个压力一起换单位，比值不动',ice,1300,cue(5),42)


def s18():
    tag(800,146,'写法翻倍，常数变成平方',ice,1400,z=48)
    gauge(250,400,165,50,hi=80,ticks=4,integer=True)
    tag(250,622,'分解压没动',ice,420,cue(5),46)
    tag(250,690,'50 kPa',mint,420,cue(5),50)
    S=330
    x,y=620,262
    a,b=cue(1),cue(3,.9)
    box(x,y,S,S,ice,0,4)
    tag(x+S/2,222,'边长 1，就是 100 kPa',ice,560,z=40)
    box(x,y+S-16,S/2,16,blue,0)
    tag(x+S/4,y+S+44,'0.50',blue,220,z=50)
    if b>.02:
        box(x,y+S-S/2*b,S/2,S/2*b,gold,0,a=.85)
        tag(x+S/4,y+S*.75,'0.25',navy,160,cue(4),56)
    tag(1275,290,'甲 ⇌ 乙 ＋ 丙',blue,520,1,50)
    tag(1275,376,'K° ＝ 0.50',blue,520,1,54)
    tag(1275,522,'2甲 ⇌ 2乙 ＋ 2丙',gold,560,cue(2),50)
    tag(1275,608,'K° ＝ 0.25',gold,520,cue(4),54)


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
