"""Episode 069 · original animation. Render from the episode folder."""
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


def chamber69(x,y,locked,u=0,w=0,s=1):
    # Equal initial volume, at fixed total pressure V tracks total molecule count.
    local(x,y,s)
    alpha=.5 if locked else .5+.125*w
    P=100*(1+u) if locked else 100
    vol=1 if locked else (1+alpha+1.5*u)/1.5
    top=147-146*vol
    box(-182,-202,364,350,GLASS,15,5)
    box(-179,top,358,146*vol,'153d52',7,a=.82)
    for i in range(24):
        r=8.5
        # Display 8 groups per mole. 4 + 8 initial and up to 12 inert units.
        if i<4: kind=0
        elif i<12:kind=1
        else:kind=2
        if kind==2 and 12*u<=i-12:continue
        j=(i*11+5)%27
        X=-144+36*(j%9)+4*sin(1.35*g.T+3*i)
        Y=top+(147-top)*(.19+.31*(j//9)) +4*cos(1.15*g.T+i)
        if kind==0:
            t=0 if i or locked else w
            x1=X-8-3*t
            x2=X+8+3*t
            dot(x1,Y,r,blue if t<.5 else mint)
            dot(x2,Y,r,blue if t<.5 else mint)
        elif kind==1:dot(X,Y,r,mint)
        elif kind==2:dot(X,Y,r*sqrt(clamp(12*u-i+12)),gold)
    box(-185,top-17,370,17,sheen(-185,370),4)
    if locked:
        box(-200,top-32,56,21,gold,6)
        box(143,top-32,56,21,gold,6)
    else:
        box(-82,top-52,164,35,ice,6)
        line(-45,top-41,45,top-41,navy,5)
    gauge(303,0,115,P,hi=200,ticks=4,integer=True)
    g.c.restore()


def pair69(final=False):
    tag(794,145,'理想气体模型　·　同温　·　两边各加 1.5 mol 惰性气体',ice,1476,z=46)
    for j,x in enumerate([437,1167]):
        q=blue if not j else mint
        tag(x,218,'右缸　恒总压' if j else '左缸　恒容',q,587,z=46)
        chamber69(x-130,465,not j,int(final),int(final),.85)
        tag(x+127,349,('200' if final and not j else '100')+' kPa',ice,247,z=40)
        if final:
            tag(x,643,['解离度 50%','解离度 62.5%'][j],q,685,z=50)
            tag(x,719,['体积不变','体积变为 25/12 倍'][j],ice,665,z=42)
        else:
            tag(x,643,'解离度　50%  →  ？',q,658,z=48)
            for k in range(12):
                dot(x+63+26*(k%6),270+23*(k//6),8,gold,a=cue(3,.49,.62))
            dashed_box(x+35,254,184,57,gold,3,cue(3,.49,.62),10)
    if not final:tag(806,724,'加气前　·　金色在缸外　·　哪边会多拆开？',gold,1422,z=46)


def grid69(x,y,n,step,fill,q,u):
    """A unit square cut into n by n cells; fill cells are coloured."""
    for j in range(n*n):
        X=x+(j%n)*step;Y=y+(j//n)*step
        box(X,Y,step-5,step-5,GLASS,3,l=2,a=.28)
    for j,(a,b) in enumerate(fill):
        v=clamp(len(fill)*u-j)
        if v>.01:box(x+a*step,y+b*step,step-5,step-5,q,3,a=.95*v)


def s01():
    pair69()


def s02():
    tag(796,144,'模型　·　甲 (g)  ⇌  2乙 (g)',ice,1455,z=52)
    f=cue(2,2.11,.26)
    for j in (-1,1):
        dot(494+j*(46+79*f),364,47,blue if f<.45 else mint)
    tag(492,497,'蓝双球甲　⇌　青单球乙',ice,743,z=49)
    dot(237,656,28,gold)
    tag(549,656,'惰性　·　不参加反应',gold,541,z=45)
    box(966,225,522,422,PAPER,15)
    for j,l in enumerate(['上册 §5.4','温度、压力和惰性','气体对平衡的影响','323–329 页']):
        tag(1228,298+90*j,l,TEAL if j in (1,2) else navy,478,z=46)


def s03():
    tag(797,146,'模型　·　甲 ⇌ 2乙　·　初装甲 1 mol　·　温度固定',ice,1470,z=45)
    u=cue(4,1.75,0)
    for j in range(8):
        x=315+319*(j%4)
        y=299+158*(j//4)
        s=u if j>=4 else 0
        for i in [-1,1]:
            dot(x+i*(43+38*s),y,42,mint if s>.55 else blue)
    tag(782,605,'每个双球或单球　代表 ⅛ mol',ice,1456,z=43)
    tag(798,703,'平衡　甲 0.5 mol　　乙 1 mol　　共 1.5 mol',gold,1435,cue(-2,.49,.72),47)


def bar69(x,y,pp,width=1000,height=48,lim=200):
    for i,v in enumerate(pp):
        if v>0:
            w=width*v/lim
            box(x,y,w,height,[blue,mint,gold][i],2)
            x+=w


def pressure69(header):
    tag(799,144,header,ice,1470,z=46)
    for i,x in enumerate([356,805,1225]):
        tag(x,245,['● 甲','● 乙','● 惰性气体'][i],[blue,mint,gold][i],321,z=44)


def s04():
    tag(800,145,'模型　·　总压 100 kPa　·　理想气体　·　加气前平衡',ice,1470,z=47)
    tag(408,263,'甲　0.5 mol',blue,373,z=49)
    tag(991,263,'乙　1 mol',mint,515,z=49)
    bar69(225,345,m.parts(),1150,79,100)
    tag(405,385,'⅓',navy,235,cue(2,.45,.61),48)
    tag(988,385,'⅔',navy,281,cue(3,.45,.61),48)
    tag(802,534,'pᵢ ＝ xᵢ p　　·　　0.5 ＋ 1 ＝ 1.5 mol',ice,1452,z=51)
    tag(797,688,'甲　100/3 kPa　　乙　200/3 kPa',ice,1454,cue(-1,.43,.57),52)


def s05():
    a=cue(1,.9);b=cue(3,.9);c=cue(4)
    grid69(150,230,3,104,[(i,j) for j in range(2) for i in range(2)],mint,a)
    grid69(640,230,3,104,[(0,j) for j in range(3)],blue,b)
    tag(304,188,'乙占 2/3，平方',mint,460,a,44)
    tag(794,188,'甲占 1/3',blue,460,b,44)
    tag(304,590,'4 格',mint,300,a,56);tag(794,590,'3 格',blue,300,b,56)
    tag(548,386,'÷',ice,80,b,70)
    tag(548,690,'把一大格看成标准压力下的 1',gray,960,z=38)
    tag(1270,250,'系数是 2，所以平方',mint,560,cue(2),44)
    tag(1270,410,'Q ＝ 4/3',gold,560,c,76)
    tag(1270,540,'起初就平衡',ice,560,cue(5),48)
    tag(1270,640,'所以 K° ＝ 4/3',gold,560,cue(6),54)


def single69(locked):
    u=cue(2 if locked else 4,1.85,.5)
    a,p,v,b=m.state(u,locked)
    tag(802,145,'模型　·　同温　·　反应暂时冻结　·　'+('恒容' if locked else '恒总压'),ice,1464,z=46)
    chamber69(391,485,locked,u,0,1.12)
    for i,(q,l) in enumerate([(gold,f'惰性　{1.5*u:.2f} mol'),(ice,f'总量　{1.5+1.5*u:.2f} mol'),(mint,f'体积　{v:.2f} 倍'),(ice,f'总压　{p:.0f} kPa')]):
        tag(1168,283+112*i,l,q,692,z=52)
    tag(606,721,'甲 0.5 mol　·　乙 1 mol',ice,1005,z=47)


def s06():
    single69(True)


def pressure_bars69(locked):
    pressure69('同温模型　·　刚加完气　·　先冻结反应　·　'+('左缸恒容' if locked else '右缸恒总压'))
    for j,label in enumerate(['加前','加后']):
        y=316+145*j
        tag(213,y+35,label,ice,201,z=45)
        v=m.state(j,locked)[3]
        bar69(341,y,v,1035,70)
        for k in range(2):
            a=341+sum(v[:k])*5.175
            w=5.175*v[k]
            s=cue(1+k if locked else 3+k,.96,.21)
            if s>0:line(a+2,y+79,a+2+(w-4)*s,y+79,ice,5)
        if j and locked:
            line(865,y+3,1368,y+3,gold,6,cue(2,.62,.7))
        tag(343+sum(v)*5.175+87,y+35,f'{sum(v):.0f}',ice,146,z=42)
    tag(815,586,('甲 100/3　　乙 200/3　　惰性 100' if locked else '甲 100/6　　乙 100/3　　惰性 50')+'　kPa',ice,1445,z=45)
    tag(796,704,'pᵢ ＝ nᵢ RT / V　·　Q ＝ K° ＝ 4/3' if locked else '体积翻倍　·　甲、乙分压都减半',ice,1455,cue(3 if locked else 2,.5,.71),51)


def s07():
    pressure_bars69(True)


def s08():
    single69(False)


def s09():
    pressure_bars69(False)


def s10():
    a=cue(2,1.);b=cue(3,1.);c=cue(4)
    s=54
    for x,q,lab,old,new,u,t0,t1 in ((150,mint,'乙的平方',[(i,j) for j in range(4) for i in range(4)],[(i,j) for j in range(2) for i in range(2)],a,'16 格','4 格'),(640,blue,'甲',[(i,j) for j in range(6) for i in range(2)],[(0,j) for j in range(6)],b,'12 格','6 格')):
        grid69(x,230,6,s,[],q,0)
        for i,j in old:
            v=1 if (i,j) in new else 1-.86*u
            box(x+i*s,230+j*s,s-5,s-5,q,3,a=.95*v)
        tag(x+160,188,lab,q,400,z=44)
        tag(x+160,600,t0 if u<.5 else t1,q,300,z=56)
    tag(552,390,'÷',ice,80,z=70)
    tag(310,674,'只剩四分之一',mint,420,a,42);tag(800,674,'剩一半',blue,420,b,42)
    tag(1270,240,'分压都减半',ice,560,cue(1),50)
    tag(1270,380,'原来　16 ÷ 12 ＝ 4/3',gray,560,z=44)
    tag(1270,490,'现在　4 ÷ 6 ＝ 2/3',gold,560,c,50)
    tag(1270,630,'反应商只剩一半',gold,560,cue(5),54)


def s11():
    tag(799,144,'右缸模型　·　同温同压　·　先加气，后反应',ice,1456,z=46)
    tag(793,275,'Q　4/3  →  2/3　　 K° ＝ 4/3',mint,1432,z=57)
    arr(323,414,1271,414,ice,5)
    f=cue(1,1.88,.16)
    point(mix(1051,689,f),414,blue,16)
    dash(1051,337,1051,450,gold,5)
    tag(1139,361,'K°',gold,135,z=43)
    tag(690,488,'2/3',blue,193,z=46)
    tag(1051,488,'4/3',gold,191,z=46)
    tag(800,608,'ΔᵣGₘ ＝ RT ln (Q/K°) ＜ 0',ice,1470,cue(2,.47,.69),51)
    tag(795,718,'正向　·　甲继续解离',gold,1441,cue(-1,.46,.6),49)



def s12():
    tag(801,146,'模型　·　初装甲 1 mol　·　惰性气体 1.5 mol',ice,1470,z=46)
    tag(796,245,'α　初装的甲已解离的比例',gold,1460,z=50)
    for j,(label,num,q) in enumerate([('甲','1 − α',blue),('乙','2α',mint),('惰性气体','1.5',gold),('合计','2.5 ＋ α',ice)]):
        x=278+348*j
        tag(x,362,label,q,314,z=45)
        line(x-152,415,x+152,415,q,4)
        tag(x,492,num,q,319,cue(2+j,.5,.7),52)
    tag(796,599,'单位 mol　·　从最初投料算起',ice,1470,z=42)
    tag(798,710,'甲每少 α mol，乙增加 2α mol',mint,1450,cue(-1,.5,.69),48)


def s13():
    tag(800,144,'右缸模型　·　同温　·　总压 100 kPa　·　惰性 1.5 mol',ice,1460,z=46)
    xy=graph(195,620,749,362,[(a/100,f'{a}') for a in [40,50,60,70]],[(i,i) for i in (0,1,2,3)],xi=.38,xf=.75,yi=0,yf=3,fs=34)
    tag(232,214,'反应商',ice,325,z=41)
    tag(579,719,'解离度　%',ice,645,z=45)
    v=lambda a:m.quotient(a,1.5,100)
    curve(xy,v,.38,.75,mint,6)
    line(*xy(.38,m.K),*xy(.75,m.K),gold,5)
    a=round(mix(.5,.625,cue(-2,2.06,2.2)),3)
    dash(*xy(a,v(a)),*xy(a,0),mint,4)
    point(*xy(a,v(a)),mint,15)
    tag(1252,268,'4α²',ice,475,z=50)
    line(1004,313,1501,313,ice,4)
    tag(1252,368,'(1 − α)(2.5 ＋ α)',ice,494,z=48)
    tag(1260,486,f'Q ＝ {v(a):.3f}',mint,489,z=49)
    tag(1261,584,'K° ＝ 4/3',gold,495,z=51)
    tag(1253,701,f'α ＝ {100*a:.1f}%',ice,492,z=51)


def s14():
    tag(799,144,'右缸模型　·　八个拆了五个　·　解离度 62.5%',ice,1470,z=46)
    chamber69(379,471,False,1,1,1.05)
    p=m.parts(.625,1.5)
    bar69(853,239,p,607,50,100)
    for i,q in enumerate((blue,mint,gold)):
        tag(1163,357+97*i,['甲','乙','惰性'][i]+f'　{p[i]:g} kPa',q,577,cue(min(3,i+2),.4,.59),49)
    tag(788,708,'Q ＝ (40/100)² ÷ (12/100) ＝ 4/3',gold,1442,cue(-2,.44,.71),53)


def s15():
    tag(799,145,'另做对照　·　等温压缩　·　无惰性气体　·　反应暂时冻结',ice,1465,z=44)
    f=1+9*cue(4,2.12,.32)
    for j,p in enumerate([100,100*f]):
        y=285+j*182
        tag(268,y+35,['初态','压缩'][j],ice,250,z=48)
        bar69(459,y,m.parts(p=p),757,68,1000)
        tag(1372,y+35,f'{p:.0f} kPa',ice,296,z=47)
    tag(795,603,'甲　蓝色　　·　　乙　青色　　·　　同一把尺',ice,1425,z=44)
    tag(799,713,f'甲、乙分压各为原来的 {f:.1f} 倍',gold,1455,z=50)


def s16():
    tag(802,145,'等温模型　·　恒定终压 1000 kPa　·　无惰性气体',ice,1472,z=46)
    u=cue(3,3.55,0)
    a=mix(.5,m.equilibrium(0,1000),u)
    tag(795,266,'刚压完　·　Q′ / Q ＝ 10² ÷ 10 ＝ 10',gold,1450,z=51)
    tag(802,380,'反向结合　·　2乙 → 甲' if u<1 else 'Q ＝ K°　·　无净变化',mint,1450,cue(3,.43,.44),48)
    line(273,513,1318,513,ice,3)
    for i in range(6):
        x=273+209*i
        line(x,504,x,525,ice,3)
        tag(x,565,str(10*i)+'%',ice,172,z=41)
    point(273+2090*a,513,blue,16)
    tag(789,690,f'解离度　{100*a:.2f}%　·　Q ＝ {m.quotient(a,0,1000):.3f}',ice,1450,z=54)


def s17():
    tag(800,144,'另取两个模型　·　278–298 K　·　标准反应焓近似不变',ice,1460,z=46)
    u=cue(2,3.13,0)
    t=round(278+20*u,1)
    tag(797,250,f'升温至　{t:.1f} K　·　各自除以在 278 K 的常数',ice,1453,z=48)
    for i,h in enumerate((40000,-19000)):
        y=363+151*i
        q=[gold,mint][i]
        tag(314,y+27,['吸热　＋40','放热　−19'][i],q,438,z=46)
        v=m.ratio(t,278,h)
        box(576,y,623,56,'18415b',8)
        box(576,y,178*v,56,q,6)
        dash(754,y-21,754,y+78,ice,4)
        tag(1346,y+27,f'{v:.3f} 倍',q,311,z=47)
    tag(799,699,'反应焓用 kJ/mol　·　白线是 1 倍',ice,1456,z=44)


def s18():
    tag(795,143,'范特霍夫方程　·　恒焓近似　·　以 278 K 的常数为基准',ice,1466,z=46)
    xy=graph(220,608,755,355,[(v,f'{v:.2f}') for v in [3.36,3.44,3.52,3.60]],[(i,f'{i:g}') for i in (-.5,0,.5,1)],xi=3.34,xf=3.61,yi=-.7,yf=1.32,fs=33)
    tag(424,203,'ln [ K°(T) / K°(278 K) ]',ice,739,z=41)
    tag(608,709,'1000 K / T　·　数值增大 →',ice,865,z=40)
    t=round(278+20*during(2,-2),1)
    for i,h in enumerate([40000,-19000]):
        q=[gold,mint][i]
        line(*xy(1000/278,0),*xy(1000/298,log(m.ratio(298,278,h))),q,6)
        point(*xy(1000/t,log(m.ratio(t,278,h))),q,13)
        tag(1256,272+i*89,['吸热　斜率负','放热　斜率正'][i],q,472,z=44)
    tag(1252,465,f'← 升温至 {t:.1f} K',ice,489,z=45)
    tag(1251,562,'此轴下斜率',ice,457,z=43)
    tag(1250,654,'−ΔᵣH°ₘ / (1000 K·R)',ice,521,z=43)


def s19():
    tag(798,145,'等体积稀溶液模型　·　固定 CO₂ 分压　·　溶解焓取 −19 kJ/mol',ice,1480,z=46)
    for j,t in enumerate((278,288,298)):
        x=310+j*486
        tag(x,249,f'{t} K',ice,409,z=47)
        box(x-144,328,288,236,'123b54',9)
        line(x-144,328,x+144,328,blue,6)
        path([(x-144,298),(x-144,565),(x+144,565),(x+144,298)],ice,5)
        f=m.ratio(t)
        for b in range(40):
            xx=x-113+32*(b%8)+4*sin(g.T+b)
            yy=355+45*((b*3)%5)+4*cos(1.3*g.T+2*b)
            dot(xx,yy,10,mint,a=clamp(f*40-(b*13)%40))
        tag(x,634,f'{100*f:.1f}%',mint,455,z=52)
    tag(799,721,'相对 278 K　·　密封瓶内分压会变',gold,1476,z=45)


def s20():
    pair69(True)


def s21():
    tag(798,143,'下一集　·　两条反应共用同一份甲',ice,1460,z=51)
    for j in range(8):
        dot(621+118*(j%4),254+69*(j//4),28,blue)
    for j,x in enumerate((395,1207)):
        u=cue(1+j,1.29,0)
        if u>.05:arr(709+177*j,375,mix(709+177*j,x,u),375+107*u,mint if j else gold,5)
        path([(x-177,509),(x-169,551),(x+169,551),(x+177,509)],ice,5)
        tag(x,607,['反应一','反应二'][j],ice,448,cue(j+1,.6,0),45)
    closing_note()


def poster():
    for j,x in enumerate([945,1337]):
        chamber69(x-69,418,not j,1,0,.607)
        tag(x,605,['锁住','能动'][j],mint,344,z=51)
    tag(1139,714,'同温加气　·　哪边会变？',ice,747,z=48)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
