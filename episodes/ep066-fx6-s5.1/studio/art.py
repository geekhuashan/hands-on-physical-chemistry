"""Episode 066 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def flasks66(x,y,b,v=25,scale=1):
    s=scale
    a,h,e,w=m.amounts(v,b)
    def X(i):return x+s*i
    def Y(i):return y+s*i
    box(X(-222),Y(-129),444*s,250*s,GLASS,27*s,4)
    box(X(-216),Y(-50),432*s,165*s,blue,20*s,a=.21)
    box(X(-219),Y(-143),438*s,24*s,sheen(X(-219),438*s),6*s)
    for k in range(26):
        i=(k*7)%26
        u=clamp((e if k<13 else h)/4-(k%13))
        if u>.001:
            xx=X(-184+i%7*61+6*sin(k*2.2+g.T))
            yy=Y(-23+i//7*38+6*cos(g.T+k*.76))
            dot(xx,yy,10*sqrt(u)*s,mint if k<13 else gold)
    for i,(q,amount,n) in enumerate([(mint,e,'酯'),(gold,h,'醇')]):
        u=Y(183+i*72)
        tag(X(-229),u,n,q,85*s,z=46*s)
        box(X(-174),u-10*s,251*s,20*s,ice,9*s,a=.18)
        box(X(-174),u-10*s,251*s*amount/50,20*s,q,9*s)
        if i==0:line(X(1.7),u-20*s,X(1.7),u+21*s,ice,3)
        tag(X(187),u,f'{amount:.1f}' if abs(v-25)>1e-6 else f'{amount:.0f}',q,177*s,z=55*s)


def front66(answer=False):
    tag(800,143,'理想液相模型　·　298.15 K　·　100 kPa　·　读数 mmol',ice,1460,z=46)
    if answer:
        tag(800,636,'已平衡',ice,245,cue(2,.33,.36),44)
    for i,x in enumerate([448,1152]):
        b=[60,30][i]
        u=cue(2,1.08,1.34) if answer else 0
        v=mix(25,m.eq(b),u)
        tag(x,214,'左瓶' if not i else '右瓶',ice,484,z=43)
        if not answer:
            a=cue(3+i,.5,.62)-cue(4+i,.42,.45)
            if a>0:box(x-249,560,491,72,gold,13,4,a=a)
        flasks66(x,371,b,v,.88)
        txt='比起初多' if i==0 else '比起初少'
        tag(x,710,txt if answer else '酯　？',mint if answer else gold,560,1 if not answer else u,53)
    tag(801,415,'起初的酯' if answer else '两瓶的酯',ice,226,z=39)
    tag(801,484,'35 mmol',mint,211,z=40)


def s01():
    front66()


def s02():
    tag(755,151,'液相　·　一条可逆反应',ice,1380,z=47)
    box(1113,208,405,416,PAPER,15)
    for i,t in enumerate(['上册 §5.1','化学反应的方向','与限度','化学反应等温式','297–306 页']):
        tag(1315,268+76*i,t,navy if i in (0,4) else TEAL,372,z=41)
    tag(562,266,'乙酸　 ＋　 乙醇',blue,901,z=54)
    arr(508,324,508,459,gold,7)
    arr(606,459,606,324,gold,7)
    tag(556,542,'乙酸乙酯　 ＋　 水',mint,921,z=53)
    for i in range(4):
        a=.7*g.T+i*1.46
        dot(389+52*i+3*cos(a),618+10*sin(a),14,mint)
    tag(552,711,'果香不能直接换算成酯量',ice,1008,cue(2,.43,.64),45)


def s03():
    tag(797,150,'模型　·　298.15 K　·　100 kPa　·　只做体积功',ice,1478,z=48)
    for j,x in enumerate([417,1183]):
        h=274+18*sin(.65*g.T+j*.96)
        box(x-218,227,436,379,GLASS,13,5)
        box(x-213,601-h,426,h,blue,10,a=.31)
        for i in range(30):
            X=x-177+(i%6)*71+10*sin(g.T*.8+i)
            Y=601-h*(.13+.177*(i//6))+7*cos(i+g.T*.8)
            dot(X,Y,10,[mint,gold,ice,blue][(3*i+j)%4])
        box(x-217,576-h,434,30,sheen(x-217,434),6)
        for i in [-1,0,1]:
            arr(x+i*110,202,x+i*110,558-h,ice,6)
    tag(800,707,'封闭　·　四种成分在同一个理想液相',mint,1472,z=49)


def amounts66(v,setup=False):
    tag(799,144,'理想液相模型　·　物质的量　mmol' if setup else '理想液相模型　·　目标 ξ ＝ 25 mmol　·　各量 mmol',ice,1455,z=46)
    for x,t in [(408,'成分'),(834,'左瓶'),(1263,'右瓶')]:
        tag(x,241,t,ice,352,z=45)
    for i,(q,n) in enumerate(zip([blue,gold,mint,ice],['乙酸','乙醇','乙酸乙酯','水'])):
        y=335+87*i
        tag(402,y,n,q,533,z=46)
        if setup:
            order=[2,5,3,4][i]
            alpha=cue(order,.44,.59)-(0 if i==1 else cue(order+1,.43,.57))
        else:
            alpha=cue(3 if i<2 else 4,.41,.52)
        if alpha>.01:box(649,y-40,818,80,q,19,4,a=alpha)
        for j,b in enumerate([60,30]):
            z=m.amounts(v,b)[i]
            tag(832+428*j,y,f'{z:.0f}' if v in (0,25) else f'{z:.1f}',q,363,z=50)
    tag(800,707,'参考配料　·　进度为零' if setup else f'当前组成坐标　ξ ＝ {v:.1f} mmol',ice,1478,z=46)


def s04():
    amounts66(0,True)


def s05():
    amounts66(25*cue(3,2.71,3.03))


def s06():
    tag(801,146,'模型　·　从参考配料算起的进度　mmol',ice,1471,z=46)
    for i,(y,b) in enumerate([(331,60),(530,30)]):
        q=[blue,mint][i]
        x=359
        tag(211,y,['左瓶','右瓶'][i],ice,282,z=46)
        line(x,y,x+16*b,y,q,8)
        for j in [0,b]:
            line(x+16*j,y-15,x+16*j,y+15,q,4)
            tag(x+16*j,y+64,str(j),q,128,z=42)
        tag(x+16*b+(144 if i else 0),y-66,'醇耗尽',q,307,z=41)
        tag(x+400-17*i,y-60,'25',gold,139,z=43)
        point(x+400,y,gold,12)
    tag(805,712,'右瓶还剩 5 mmol 醇　·　耗尽处只是界限',gold,1462,cue(-2,.48,.65),46)


def reaction66(b,zoom=False):
    isleft=b==60
    q=blue if isleft else mint
    L,H=(14,41) if isleft else (6,30)
    lo,hi=((-95,-53) if isleft else (-38,22))
    if not zoom:
        L,H,lo,hi=0,60,-95,45
    xx=[(v,str(v)) for v in ([15,25,30,40] if isleft else [6,15,25,30])]
    yy=[(v,str(v)) for v in ([-85,-75,-65] if isleft else [-30,-10,10])]
    if not zoom:
        xx=[(i,str(i)) for i in (0,15,30,45,60)]
        yy=[(i,str(i)) for i in (-80,-40,0,40)]
    tag(793,143,'理想液相模型　·　G − G参考　J　·　'+('左瓶' if isleft else '右瓶')+(('　局部放大' if isleft else '　换尺放大') if zoom else ''),ice,1480,z=44)
    xy=graph(208,602,830,353,xx,yy,xi=L,xf=H,yi=lo,yf=hi,fs=35)
    end=H if zoom else 60*during(1,-2)
    f=lambda v:m.curve_j(v,b)
    curve(xy,f,L,end,q,7,steps=105)
    tag(627,713,'反应进度 ξ　mmol →',ice,963,z=45)
    if not zoom:
        point(*xy(end,f(end)),gold,12)
        tag(1293,322,'整瓶',ice,472,z=46)
        tag(1293,438,'G − G参考',q,446,z=51)
        tag(1292,563,'起点差值为零',gold,467,cue(-1,.44,.7),45)
        return
    slope=m.slope(25,b)
    a,c=(17,34) if isleft else (20,30)
    line(*xy(a,f(25)+slope*(a-25)),*xy(c,f(25)+slope*(c-25)),gold,5)
    dash(*xy(25,lo),*xy(25,f(25)),gold,3)
    point(*xy(25,f(25)),gold,12,True)
    u=mix(25,m.eq(b),during(-2,-1))
    point(*xy(u,f(u)),ice,9)
    tag(1296,274,'切点 25 mmol',ice,491,z=43)
    tag(1295,380,'切线斜率',gold,482,z=45)
    tag(1294,472,'负' if isleft else '正',gold,462,z=58)
    tag(1298,597,'正向　→' if isleft else '←　逆向',q,483,cue(-1,.48,.71),51)


def s07():
    reaction66(60)


def s08():
    reaction66(60,True)


def s09():
    reaction66(30,True)


def s10():
    tag(797,142,'图 5.1　·　等温等压　·　仅做体积功　·　示意',ice,1467,z=46)
    xy=graph(265,589,1090,326,[(0,'0'),(.6,'ξ平衡'),(1,'1')],[],yf=1.18,fs=36)
    f=lambda t:.12+2.39*(t-.6)**2
    curve(xy,f,0,1,ice,6)
    for i,t in enumerate([0,.26,.6,.88,1]):
        x,y=xy(t,f(t))
        q=[ice,blue,gold,mint,ice][i]
        if i in (1,2,3):
            d=4.78*(t-.6)
            line(*xy(t-.105,f(t)-d*.105),*xy(t+.105,f(t)+d*.105),q,5)
        point(x,y,q,10)
        label=['R','斜率负','E　斜率零','斜率正','P'][i]
        tag(x+(-78 if i==3 else 30 if i==4 else 0),y-(110 if i==3 else 57),label,q,292,z=42)
    tag(173,232,'G',ice,143,z=53)
    tag(799,708,'从反应物 R 到生成物 P　·　进度 ξ / mol',ice,1422,z=45)
    for i in [0,1]:
        x=mix([.08,.96][i],.6,cue(-3,6.62,6.91))
        point(*xy(x,f(x)),gold,11)


def gasCells66(start):
    tag(796,142,'另一例　·　理想气体　·　标准压力　·　D ＋ E ⇌ 2F',ice,1490,z=46)
    f=0 if start else during(3,-1)
    x0=115 if start else 952
    w=566 if start else 515
    box(x0,265,w,308,GLASS,12,5)
    for i in range(30):
        j=i//15
        u=(i%5+.5)/10+.5*j
        u=mix(u,(i*7%10+.5)/10,f)
        v=(i%15//5+.5)/3
        dot(x0+w*u+9*sin(g.T+i),265+v*308+10*cos(g.T+i),12,blue if j==0 else mint)
    if f<1:
        line(x0+w/2,265,x0+w/2,573-308*f,gold,8)
    if start:
        tag(256,645,'1 mol D',blue,338,z=45)
        tag(540,645,'1 mol E',mint,338,z=45)
        arr(712,415,888,415,gold,6)
        box(919,265,566,308,GLASS,11,5)
        for i in range(30):
            dot(966+i%6*94+8*sin(g.T+i),303+i//6*55+8*cos(g.T+i),12,GRAPE)
        tag(1202,646,'2 mol F',GRAPE,374,z=45)
    else:
        xy=graph(203,566,577,279,[(0,'1'),(1,'0')],[(-2.4,'−2.4'),(0,'0')],yi=-3.43,yf=.27,fs=35)
        curve(xy,lambda t:m.gas(t)[0],0,1,ice,5)
        tag(494,233,'分开　G 相对值 / (RT × 1 mol)',ice,738,z=37)
        tag(503,685,'剩余 D　mol　向右减少',ice,762,z=42)
        tag(1214,682,'D、E 之间移去隔板',mint,707,z=41)


def s11():
    gasCells66(True)


def s12():
    gasCells66(False)


def s13():
    tag(799,144,'图 5.2　·　理想气体　·　标准压力　·　ΔᵣG°ₘ 设为 −2.4 RT',ice,1468,z=45)
    xy=graph(245,598,810,343,[(0,'1'),(.5,'0.5'),(1,'0')],[(-3,'−3'),(-2,'−2'),(-1,'−1'),(0,'0')],yi=-3.65,yf=.29,fs=35)
    tag(390,212,'相对 G / (RT × 1 mol)',ice,650,z=37)
    tag(649,717,'剩余 D　mol　向右减少 →',ice,959,z=44)
    for k,c in enumerate([ice,mint]):
        curve(xy,lambda x:m.gas(x)[k],0,1,c,5)
    u=m.gas_eq()
    for x,y,s,dx,dy in [(0,0,'R',34,-28),(0,m.gas(0)[1],'P',-42,1),(1,-2.4,'S',40,0),(u,m.gas(u)[1],'T',-4,-51)]:
        point(*xy(x,y),gold,9)
        X,Y=xy(x,y)
        tag(X+dx,Y+dy,s,gold,65,z=37)
    a=.044+.91*during(1,-1)
    j,k=m.gas(a)
    arr(*xy(a,j),*xy(a,k),gold,5)
    for i,(t,q) in enumerate([('RS　分开时的直线',ice),('P　原料混合',mint),('T　平衡',gold),('↓　混合使 G 降低',gold)]):
        tag(1303,300+109*i,t,q,484,z=41)


def s14():
    tag(798,145,'回到单一液相　·　等温等压　·　只做体积功',ice,1460,z=47)
    for i,t in enumerate(['乙酸','乙醇','酯','水']):
        x=275+346*i
        q=blue if i<2 else mint
        tag(x,268,t,q,302,z=47)
        tag(x,389,['− μ酸','− μ醇','＋ μ酯','＋ μ水'][i],q,328,cue(-3 if i>=2 else -2,.49,.64),56)
    tag(799,565,'ΔᵣGₘ ＝ Σ νᵢ μᵢ',gold,1450,cue(-1,.46,.61),60)
    tag(799,706,'切线斜率　·　单位 kJ/mol　·　计量数带正负号',ice,1447,z=44)


def s15():
    tag(801,143,'各成分　μᵢ ＝ μᵢ° ＋ RT ln aᵢ',ice,1482,z=54)
    tag(800,294,'ln Q ＝ ln a酯 ＋ ln a水 − ln a酸 − ln a醇',mint,1482,cue(2,.47,.67),50)
    tag(469,495,'Q ＝',gold,287,cue(-2,.45,.62),62)
    line(604,499,1084,499,ice,5)
    tag(841,427,'a酯 × a水',mint,497,z=58)
    tag(841,567,'a酸 × a醇',blue,497,z=58)
    tag(800,702,'反应商　·　无量纲',gold,1434,cue(-1,.45,.62),52)


def s16():
    tag(797,147,'等温式　·　固定反应写法与标准态',ice,1475,z=47)
    tag(800,287,'ΔᵣGₘ ＝ ΔᵣG°ₘ ＋ RT ln Q',mint,1453,z=62)
    tag(800,441,'亲和势　A ＝ − ΔᵣGₘ',gold,1447,cue(-4,.46,.62),56)
    for i,(t,q) in enumerate([('A ＞ 0',blue),('A ＝ 0',ice),('A ＜ 0',mint)]):
        x=364+i*438
        tag(x,589,t,q,380,cue(-2,.44,.66),49)
        tag(x,695,['正向','平衡','逆向'][i],q,380,cue(-1,.44,.67),46)


def ratio66(b):
    a,h,e,w=m.amounts(25,b)
    left=b==60
    tag(799,145,('左瓶' if left else '右瓶')+'　·　理想混合　·　活度取摩尔分数',ice,1477,z=48)
    for i,(v,t) in enumerate(zip((e,w,a,h),['酯','水','酸','醇'])):
        q=mint if i<2 else gold if i==3 else blue
        tag(261+358*i,275,f'{t}　{v}',q,328,z=50)
    tag(388,492,'Q ＝',ice,308,z=61)
    tag(765,417,'35 × 525',mint,497,z=58)
    line(546,493,989,493,ice,5)
    tag(766,570,'75 × '+str(h),blue if left else gold,500,z=58)
    if left:
        if cue(3)>.04:
            tag(1241,374,'约去总量平方',ice,489,cue(3,.54,.75),39)
        box(560,366,411,93,mint,13,3,a=cue(5)-cue(-2))
        box(560,524,411,93,blue,13,3,a=cue(-2)-cue(-1))
    else:
        tag(1243,376,'乙醇　35 → 5',gold,452,cue(2,.47,.63),44)
        box(554,525,411,93,gold,12,3,a=cue(2)-cue(4))
    tag(1196,491,'＝ '+str(int(m.ratio(25,b))),gold,389,cue(-1 if left else -3,.52,.81),70)
    tag(797,708,'各量单位 mmol　·　ξ ＝ 25 mmol　·　Q 无量纲',ice,1478,z=44)


def s17():
    ratio66(60)


def s18():
    ratio66(30)


def s19():
    tag(799,146,'液相教学模型　·　298.15 K　·　常数为教学设定',ice,1470,z=46)
    tag(799,294,'ΔᵣG°ₘ ＝ − RT ln 10',blue,1452,z=59)
    tag(799,437,'ΔᵣGₘ ＝ RT ln (Q / 10)',ice,1457,cue(2,.49,.68),57)
    tag(799,582,'Q ＝ 10　时　ΔᵣGₘ ＝ 0',gold,1456,cue(3,.48,.72),55)
    tag(800,709,'标准平衡常数　K° ＝ 10',mint,1479,cue(-1,.48,.68),50)


def s20():
    tag(803,146,'理想液相模型　·　298.15 K　·　K° 设为 10',ice,1478,z=46)
    for i,(x,b) in enumerate([(427,60),(1172,30)]):
        q=blue if i==0 else mint
        v=mix(25,m.eq(b),cue(-1,2.51,1.07))
        tag(x,257,'左瓶起点　7 ＜ 10' if not i else '右瓶起点　49 ＞ 10',q,661,z=49)
        tag(x,373,f'出发时斜率　{m.slope(25,b):+.3f}'.replace('-','−'),ice,713,z=44)
        tag(x,492,f'Q　{m.ratio(v,b):.2f}',gold,673,z=57)
        tag(x,599,'→　酯增加' if i==0 else '←　酯减少',q,686,z=51)
    tag(797,716,'斜率单位　kJ/mol　·　进度从 25 mmol 出发',ice,1447,z=43)


def s21():
    front66(True)


def s22():
    tag(798,147,'下一集　·　固体分解　·　同温同容',ice,1466,z=48)
    for i,x in enumerate([429,1167]):
        box(x-259,251,518,318,GLASS,13,5)
        box(x-268,240,536,25,sheen(x-266,532),8)
        for j in range(16):
            dot(x-218+62*(j%8)+10*cos(g.T+j),306+57*(j//8)+8*sin(g.T+j),10,mint)
        for j in range(30+19*i):
            a=(j%10-4.5)*42
            y=534-j//10*32
            box(x+a-17,y-13,34,26,blue if j<10 else gold,5)
        tag(x,621,'气压　？',ice,600,z=49)
    closing_note()


def poster():
    for i,x in enumerate([999,1393]):
        flasks66(x,305,[60,30][i],25,.68)
        tag(x,566,['左瓶','右瓶'][i],ice,282,z=47)
    tag(1195,702,'酯相同　·　醇不同　　mmol',mint,736,z=43)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
