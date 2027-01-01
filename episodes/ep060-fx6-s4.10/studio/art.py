"""Episode 060 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def vessel60(x,y,w,b,seed=0):
    h=w*.65
    box(x-w/2,y,w,h,GLASS,17,4)
    box(x-w/2+6,y+.43*h,w-12,h*.57-7,blue,14,a=.31)
    line(x-w/2,y+.43*h,x+w/2,y+.43*h,mint,3)
    box(x-w/2-4,y-9,w+8,27,sheen(x-w/2-4,w+8),6)
    for j in range(11):
        u=sin(.9*g.T+j+seed)
        dot(x-w*.42+j*w*.083+u*6,y+h*(.25+.053*u),w*.018,mint if j%3 else blue)
    for j in range(100):
        dx=.046*w*(j%20-9.5)
        dy=h*(.517+.095*(j//20))
        dot(x+dx+2*sin(g.T+j),y+dy+2*cos(g.T+j),w*.016,mint if (j*37)%100<b else blue)
    tag(x,y+h+58,'水占 '+str(b)+'%',ice,w+99,z=44)


def two60(i):
    tag(808,142,['同温平衡　·　两瓶酒精水　·　右瓶和左瓶比','模型甲　·　相对左瓶各自分压的变化','液相水从 80% 到 81%　·　比较两套模型'][i],ice,1471,z=45)
    if i==2:
        for j,x in enumerate([291,719]):
            vessel60(x,276,312,80+j,j)
        tag(1160,249,'酒精分压',blue,314,z=42)
        tag(1431,249,'水分压',mint,254,z=42)
        for j,y in enumerate([371,526]):
            v=m.change(.8,2+j,.01)
            tag(926,y,['甲','乙'][j],ice,93,z=44)
            tag(1160,y,f'{v[1]:+.2f}%'.replace('-','−'),blue,328,cue(2,.45,.53),51)
            tag(1431,y,f'{v[2]:+.2f}%',mint,276,cue(3,.45,.52),51)
        tag(805,678,'同温平衡　·　忽略液体压力修正　·　水分压都升高',ice,1449,z=43)
        return


    for j,x in enumerate([413,1174]):
        vessel60(x,222,401,80+j,j)
        if not j:
            tag(x,654,'各自的起点',ice,584,z=44)
        else:
            tag(x,611,'酒精分压　'+('更低' if not i else '−1.98%'),blue,668,z=46)
            lift=cue(3,.88) if i else 0
            if i and lift>.95:
                tag(x,699,'水分压　+0.49%',mint,628,z=51)
            else:
                X=x+.4*307*lift
                box(X-186,663,372,70,PAPER,13,a=1-lift)
                tag(X,698,'水分压　？',navy,369,1-lift,44)
    tag(424,719,'液相摩尔分数' if not i else '理想蒸气　·　忽略液体压力修正',gray,719,z=35)


def s01():
    two60(0)


def s02():
    tag(800,155,'模型甲　·　只数液相　·　每点代表液相的 1%',ice,1395,z=46)
    for i,x in enumerate([340,836]):
        vessel60(x,285,368,80+i,i)
    box(1101,252,418,362,PAPER,16)
    for i,t in enumerate(['上册 §4.10','杜亥姆','马居耳公式','262–266 页']):
        tag(1310,321+74*i,t,navy if i in (0,3) else TEAL,394,z=42)
    tag(807,705,'蓝色　酒精　　·　　绿色　水　　·　　只比较平衡态',mint,1465,z=40)


def s03():
    two60(1)


def s04():
    tag(800,151,'同温平衡　·　每一瓶都读两种分压',ice,1457,z=46)
    for i in range(5):
        x=217+291*i
        if i in (0,4) or during(1,2)>i/4-.15:
            box(x-83,284,166,191,GLASS,12,4)
            box(x-91,261,182,38,sheen(x-91,182),9)
            box(x-78,358,156,111,blue,9,a=.34)
            box(x-73,400,146,36,blue,4)
            box(x-73,400,146*(.8+i*.0025),36,mint,4)
            for j in range(4): dot(x-52+34*j,331+5*sin(j+g.T),6,blue if j==0 else mint)
            tag(x,560,f'{.8+i*.0025:.4f}',ice,275,z=41)
    arr(126,619,1470,619,mint,4)
    tag(801,704,'平衡液相　·　水的摩尔分数 x',mint,1379,z=47)


def curves60(kind):
    d=3 if kind==3 else 2
    t=during(4,4) if kind>=2 else (during(2,2) if kind==1 else during(2,-1))
    xy=graph(156,622,804,371,[],[],grid=False)
    u=.904*t
    h=lambda r:.74-d*r/.040*.01
    v=lambda r:.74+(0 if kind==1 else d*(m.log(1+.01*r/.8)-.01*r)/.040)
    tag(792,147,['对数分压比　·　各自和起点相比','试一试　·　水的分压保持不变？','模型甲　·　酒精斜率 −2　·　比较切线与曲线','模型乙　·　酒精斜率 −3　·　相同横坐标范围'][kind],ice,1438,z=46)
    tag(341,214,'ln(分压 / 起点分压)',ice,552,z=38)
    for y in [0,-.02]:
        Y=.74+y/.04
        dash(*xy(0,Y),*xy(1,Y),gray,2)
        tag(71,xy(0,Y)[1],str(y).replace('-','−'),ice,131,z=35)
    for x in [0,.904]:
        tag(xy(x,0)[0],664,'0.80' if x==0 else '0.81',ice,196,z=36)
    tag(518,704,'液相水的摩尔分数',ice,551,z=37)
    for i,q in enumerate([blue,mint]):
        if i and not kind:continue
        f=[h,v][i]
        end=.904 if not i and kind==1 else u
        curve(xy,lambda a:f(a/.904),0,.904,q,4,.36)
        curve(xy,lambda a:f(a/.904),0,end,q,7)
        point(*xy(end,f(end/.904)),q,10)
    dash(*xy(u,.98),*xy(u,0),gold,3)
    if kind<2:
        tag(1273,312,'酒精　向下',blue,502,z=47)
        tag(1273,457,'水　画平线？' if kind else '起点均为零',mint,502,z=45)
        tag(1265,605,'先猜再验' if kind else '横轴往右走',ice,551,z=41)
    else:
        s,a,b,c=m.change(.80,d,.01*t)
        tag(1249,241,'起点水斜率　'+f'{s:.2f}',mint,571,z=42)
        f=1 if t>.993 else 0
        if f:
            v=m.change(.8,d,.01)
            tag(1249,356,'酒精　'+f'{v[1]:+.2f}%'.replace('-','−'),blue,581,z=49)
            tag(1249,456,'水　'+f'{v[2]:+.2f}%',mint,577,z=49)
        else:
            tag(1249,365,'沿曲线走到邻瓶',ice,583,z=42)
            tag(1249,450,'水的升幅　？',mint,553,z=43)
        tag(1251,594,'右端切线估计　+'+f'{.25*d:.2f}%',gold,580,z=40)
        tag(1251,674,'右端相对起点　·　走 0.01',gray,558,z=35)


def s05():
    curves60(0)


def s06():
    curves60(1)


def balance60(mode):
    tag(804,148,['定温定压　·　液相摩尔分数作权重','模型甲　·　起点对数斜率　·　同一横轴','模型甲　·　水的斜率有多大？'][mode],ice,1448,z=44)
    tag(543,232,'酒精　20%　　　　水　80%',ice,850,z=46)
    line(109,394,965,394,ice,3)
    f=1 if mode==2 else (.17+.83*during(1,3) if mode==0 else during(2,3))
    h=f if mode==0 else (0 if mode==1 else during(1,1))
    if f>.01:
        box(148,394,154,189*f,blue,1,a=.84)
    if h>.01:
        box(302,394-47.25*h,616,47.25*h,mint,1,a=.86)
    tag(235,633,'向下',blue,241,z=40)
    if mode!=1:tag(623,300,'向上',mint,333,z=40)
    if mode==0:
        tag(1231,335,'酒精化学势变化 × 0.20',blue,633,z=43)
        tag(1231,445,'水化学势变化 × 0.80',mint,633,z=43)
        tag(1231,578,'两项之和 ＝ 0',ice,542,z=45)
    else:
        tag(1231,344,'0.20 × (−2) ＝ −0.40',blue,599,cue(4,.45,.55) if mode==1 else 1,42)
        if mode==2:
            tag(1231,456,'+0.40 ÷ 0.80',mint,581,z=44)
            tag(1231,571,'水斜率　+0.50',mint,561,cue(-2,.48,.58),52)
    tag(803,714,'宽度是液相份额　·　高度是'+('化学势微小变化的大小' if mode==0 else '对数分压斜率的大小'),gray,1445,z=37)


def s07():
    balance60(0)


def s08():
    tag(800,146,'分压往哪边走，化学势就跟到哪边',ice,1440,z=46)
    u=.5-.5*cos(1.1*max(0,g.T-g.playing[1][0]))
    k=cue(-1,.9)
    for i,x in enumerate([150,870]):
        q=[blue,mint][i]
        d=[-1,.5][i]
        tag(x+290,234,['酒精','水'][i],q,420,z=50)
        for j,(X,n) in enumerate([(x+60,'液体里'),(x+270,'气体里'),(x+500,'ln 分压')]):
            a=1 if j<2 else max(.25,k)
            line(X,290,X,620,g.sub,5,a)
            for h in range(7):
                line(X-11,300+52*h,X+11,300+52*h,g.sub,3,a)
            Y=455-d*120*u
            line(X-50,Y,X+50,Y,[q,q,gold][j],10,a)
            tag(X,664,n,[ice,ice,gold][j],230,a,40)
        Y=455-d*120*u
        tag(x+165,Y-2,'＝',ice,90,cue(2),54)
        if k>.03:
            tag(x+385,Y-44,'× RT',gold,170,k,42)
            arr(x+440,Y,x+330,Y,gold,6)
    tag(800,724,'同一种物质，两相一样高　·　蒸气近似理想',ice,1400,cue(3),38)


def s09():
    tag(800,146,'两边都乘着 RT，一起拿掉',ice,1440,z=46)
    f=cue(2,.9)
    base=392
    line(110,base,960,base,ice,4)
    w=780
    d=cue(3,.8)
    h=40
    box(140,base,w*.2,4*h,blue,2,a=.9)
    box(140+w*.2,base-h,w*.8,h,mint,2,a=.9)
    tag(140+w*.1,base+2*h,'酒精',navy,150,z=44)
    tag(140+w*.6,base-h/2+1,'水',navy,300,z=33)
    for X,Y in((140+w*.1,base-64-150*f),(140+w*.6,base-h-60-110*f)):
        if f<.98:
            box(X-62,Y-36,124,72,gold,10,a=1-f)
            tag(X,Y+2,'RT',navy,110,1-f,48)
    a=cue(4)
    tag(140+w*.1,base+4*h+46,'宽 1 − x',blue,260,a,40)
    tag(140+w*.6,base+46,'宽 x，水的份额',mint,520,a,40)
    tag(560,655,'高就是各自的斜率',ice,760,d,42)
    z=cue(5)
    tag(1270,300,'向下的一块',blue,480,a,46)
    tag(1270,390,'向上的一块',mint,480,a,46)
    tag(1270,510,'一样大',gold,420,z,62)
    tag(1270,630,'加起来是 0',gold,460,z,50)


def s10():
    tag(800,146,'同样 1 摩尔，液体比气体小得多',ice,1440,z=46)
    a=cue(2,.9)
    S=372
    box(140,240,S*a+.1,S*a+.1,mint,6,a=.18)
    box(140,240,S*a+.1,S*a+.1,mint,6,4)
    for j in range(25):
        if a>.95:
            dot(190+(j%5)*67+22*sin(j*2.4)+9*cos(g.T+j),288+(j//5)*66+20*cos(j*3.7)+9*sin(1.1*g.T+j),8,mint)
    tag(326,664,'气体　约 25 L',mint,420,a,46)
    box(640,602,10,10,blue,1)
    glow(645,607,54,blue,.5)
    arr(645,520,645,584,blue,6)
    tag(660,480,'液体　18 mL',blue,330,z=46)
    tag(660,664,'1 摩尔水',blue,330,z=42)
    z=cue(3,1.)
    p=.5-.5*cos(1.4*max(0,g.T-g.playing[2][0]))
    for X,n,m_,q in((1040,'液体',.02,blue),(1290,'气体',1.,mint)):
        line(X,260,X,560,g.sub,5,max(.3,z))
        for h in range(7):
            line(X-11,270+47*h,X+11,270+47*h,g.sub,3,max(.3,z))
        line(X-52,520-210*p*m_*z,X+52,520-210*p*m_*z,q,10,max(.3,z))
        tag(X,600,n,q,220,max(.3,z),44)
    tag(1165,216,'压力动一下，化学势动多少',ice,640,z,40)
    tag(1165,690,'液体这点变化可以略掉',gold,640,z,46)


def s11():
    balance60(1)


def s12():
    balance60(2)


def s13():
    curves60(2)


def s14():
    curves60(3)


def diagram60(mode):
    tag(800,147,['图 4.12　·　普通分压　·　横轴为 B 的摩尔分数','图 4.12　·　沿各自份额增加的方向读','图 4.11　·　丙酮和二硫化碳　·　两端趋势'][mode],ice,1452,z=46)
    basic=mode!=2
    A=1.2 if basic else 1.66
    h=.58 if basic else .62
    k=.87 if basic else .886
    F=lambda x:h*(1-x)*m.exp(A*x*x)
    G=lambda x:k*x*m.exp(A*(1-x)**2)
    xy=graph(166,593,735,353,[],[],grid=False)
    tag(162,201,'分压',ice,226,z=36)
    for i,name in enumerate(['纯 A','纯 B'] if basic else ['纯丙酮','纯二硫化碳']):
        tag(xy(i,0)[0],639,name,ice,276,z=36)
    tag(560,715,'液相 B 摩尔分数 →' if basic else '液相二硫化碳摩尔分数 →',mint,839,z=39)
    curve(xy,F,0,1,blue,6)
    curve(xy,G,0,1,mint,6)
    if basic:
        x=.4 if mode else .151+.249*during(1,2)
        X=xy(x,0)[0]
        dash(X,212,X,593,ice,3)
        tag(X,633,'M',gold,92,z=36)
        for j,f in enumerate([F,G]):
            y=f(x)
            s=(f(x+.0001)-f(x-.0001))/.0002
            line(*xy(x-.13,y-.13*s),*xy(x+.13,y+.13*s),gold,4)
            point(*xy(x,y),[blue,mint][j])
            sx=X+(42 if j else -44)
            sy=xy(x,y)[1]+(-47 if j else 47)
            line(X,xy(x,y)[1],sx,sy,ice,2)
            tag(sx+(19 if j else -19),sy+(-6 if j else 6),'QR'[j],ice,66,z=36)
            tag(1228,254+92*j,['A 增大　←　Q','R　→　B 增大'][j],[blue,mint][j],573,z=44)
        if mode:
            tag(1228,458,'斜率 × 自身份额 ÷ 分压',ice,637,z=42)
            tag(1228,556,'两项都约为 0.424',gold,652,cue(-1),47)
            tag(1228,686,'B 占 40%　·　示例系数 1.2',gray,620,z=37)
        else:
            tag(1228,478,'纵轴换回普通分压',ice,650,z=43)
            tag(1228,581,'同一条竖线找 Q、R',gold,649,z=43)
            tag(1228,686,'两条切线　·　模型示意',gray,620,z=36)
    else:
        for i in [0,1]:
            dash(*xy(i,0),*xy(1-i,[k,h][i]),gray,3)
            if i==0:
                dash(*xy(0,0),*xy(.15,.15*k*m.exp(A)),mint,4)
            else:
                dash(*xy(1,0),*xy(.82,.18*h*m.exp(A)),blue,4)
        pos=.06+.88*during(-2,-1)
        dash(*xy(pos,0),*xy(pos,.99),gold,3)
        point(*xy(pos,F(pos)),blue)
        point(*xy(pos,G(pos)),mint)
        tag(1223,239,'丙酮分压',blue,612,z=45)
        tag(1223,326,'二硫化碳分压',mint,617,z=45)
        tag(1223,458,'多的　·　近拉乌尔极限',ice,612,z=41)
        tag(1223,555,'少的　·　近亨利极限',gold,612,z=41)
        tag(1223,683,'曲线示意　·　不作实测值',gray,664,z=36)


def s15():
    diagram60(0)


def s16():
    diagram60(1)


def s17():
    tag(797,146,'同一稀端区间　·　分别沿各自横轴读',ice,1477,z=45)
    for j,q in enumerate([blue,mint]):
        x=158+742*j
        xy=graph(x,557,493,302,[],[],grid=False)
        tag(x+187,209,['溶剂分压','溶质分压'][j],q,440,z=40)
        curve(xy,lambda z:.85*z if not j else 3.1*z,.69 if not j else 0,1 if not j else .26,q,7)
        if not j:
            dash(*xy(0,0),*xy(.69,.85*.69),gray,3)
        p=.91+.09*during(1,3) if not j else .09-.09*during(1,3)
        point(*xy(p,.85*p if not j else 3.1*p),gold,9)
        tag(x+239,610,'自身摩尔分数 →',ice,527,z=37)
        tag(x+239,703,['拉乌尔　p(A) ≈ p*(A) x(A)','亨利　p(B) ≈ k x(B)'][j],q,665,z=40)


def s18():
    diagram60(2)


def top60(show):
    tag(802,151,'等温对称模型　·　两种纯液体蒸气压各 10 kPa',ice,1441,z=44)
    xy=graph(146,605,774,361,[],[],grid=False)
    tag(203,210,'压力 / kPa',ice,343,z=37)
    for k in [0,5,10,15]:
        tag(86,xy(0,k/15)[1],str(k),ice,80,z=34)
    for x in [0,.5,1]:
        tag(xy(x,0)[0],650,str(x),ice,141,z=36)
    tag(529,722,'液相水的摩尔分数',ice,866,z=39)
    u=.5 if show else .02+.48*during(1,-2)
    for j,q in enumerate([blue,mint,gold]):
        f=lambda x:(m.peak(x)[j] if j!=2 else sum(m.peak(x)))/15
        curve(xy,f,0,1,q,6)
        point(*xy(u,f(u)),q,9)
    dash(*xy(u,0),*xy(u,.955),ice,3)
    tag(1246,256,'总压　'+f'{sum(m.peak(u)):.2f} kPa',gold,586,z=44)
    tag(1246,363,'蓝色为另一组分　·　绿为水',ice,635,z=42)
    if show:
        line(*xy(.27,sum(m.peak(.5))/15),*xy(.73,sum(m.peak(.5))/15),gold,4)
        for j,q in enumerate([blue,mint]):
            p=m.peak(.5)[j]/15
            a=(m.peak(.5001)[j]-m.peak(.4999)[j])/.0002/15
            r=.22*during(1,2)
            line(*xy(.5-r,p-a*r),*xy(.5+r,p+a*r),q,6)
        point(*xy(.5,p),ice,8)
        tag(1246,505,'水分压占总压一半',mint,583,cue(-2),47)
        tag(1246,622,'气液各有 50% 水',ice,609,cue(-1),46)
    else:
        tag(1246,502,'峰顶的气相里',ice,587,z=43)
        tag(1246,610,'水占多少？',mint,571,z=50)


def s19():
    top60(False)


def s20():
    top60(True)


def s21():
    two60(2)


def s22():
    tag(800,150,'下一集　·　同样浓的香料　·　分压相同吗？',ice,1480,z=46)
    xy=graph(283,572,734,320,[],[],grid=False)
    curve(xy,lambda x:.81*x,0,1,blue,5)
    curve(xy,lambda x:.81*x*m.exp(1.2*(1-x)**2),0,1,mint,6)
    x=.24+.24*during(1,2)
    lo=.81*x
    hi=lo*m.exp(1.2*(1-x)**2)
    dash(*xy(x,0),*xy(x,hi),gold,3)
    point(*xy(x,hi),mint)
    point(*xy(x,lo),blue)
    tag(170,236,'分压',ice,244,z=39)
    tag(758,618,'摩尔分数 →',ice,459,z=36)
    tag(1270,320,'实际趋势',mint,483,z=44)
    tag(1270,433,'理想直线',blue,484,z=44)
    closing_note()


def poster():
    vessel60(989,241,359,80)
    vessel60(1396,241,359,81,1)
    tag(1198,652,'酒精分压 ↓　水分压 ？',gold,758,z=50)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
