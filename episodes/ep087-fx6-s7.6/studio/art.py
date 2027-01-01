"""Episode 087 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


from math import exp,expm1,sin,cos,pi

COP87='ef9c6b'
AL87='b8d6e5'
INK87='16354b'
SOFT87='93afc3'


def top87(s):
    tag(800,143,s,ice,1488,z=47)


def say87(x,y,s,q=ice,n=0,w=605,z=46):
    tag(x,y,s,q,w,cue(n,.41,.56),z)


def ball87(x,y,r,q):
    dot(x,y,r,q)
    dot(x-r*.14,y-r*.17,.74*r,ice,0,.11)
    dot(x-r*.32,y-r*.34,.25*r,ice,0,.53)


def block87(x,y,w,h,q,s):
    box(x-w/2,y-h/2,w,h,q,9)
    line(x-w/2+9,y-h/2+10,x+w/2-9,y-h/2+10,ice,4,.5)
    tag(x,y,s,navy,w-9,z=48)
    box(x-.5*w-24,y+h/2+5,w+48,13,SOFT87,5)


def compare87(mode):
    end=mode==2
    intro=mode==0
    a=0 if intro else cue(-3 if end else 1,1.08,.36)
    drop=10*(cue(5,1.49,.24) if intro else 1)
    top87('高温晶格近似　·　定容　·　相同温降' if mode!=1 else '高温晶格近似　·　定容　·　铝加到 63.5 g')
    tag(797,231,f'温降   {drop:.1f} K',ice,826,z=52)
    tag(1343,227,'量热表　J',ice,375,z=41)
    for j in range(2):
        x=416+761*j
        mass=(27+36.5*a if j else 63.5)
        q=AL87 if j else COP87
        Q=m.released(mass,m.AL if j else m.CU,drop)
        block87(x,364,(223+139*a if j else 196),114,q,'铝' if j else '铜')
        tag(x,486,f'{mass:.1f} g',q,452,z=49)
        for v in range(4):
            u=x-276+184*v
            line(u,547,u,566,ice,3)
            tag(u,597,str(200*v),ice,118,z=35)
        line(x-276,537,x+276,537,SOFT87,6)
        if Q>.3:line(x-276,537,x-276+Q*.92,537,q,22)
        tag(x,652,f'放热　{Q:.0f} J',q,546,z=55)
    if end:say87(799,724,'等原子数时接近　·　等质量时铝更多',gold,-1,1440,43)
    elif intro:say87(797,724,'换成一样重呢？',gold,-1,1392,44)
    else:say87(797,724,'放热之比　铝 / 铜 ≈ 2.35',gold,-1,1294,44)


def s01():
    compare87(0)


def s02():
    compare87(1)


def s03():
    top87('从上一集的伸缩振动说起')
    box(868,214,640,504,PAPER,26)
    for j,t in enumerate(['上册　§7.6','晶体的热容问题','472–475 页']):
        tag(1188,326+j*135,t,TEAL if j==1 else navy,601,z=55)
    z=54*cos(4*g.T)
    line(307-z,279,607+z,279,ice,6)
    for j in range(2):ball87([307-z,607+z][j],279,53,[NEUT87,COP87][j])
    say87(453,383,'一氧化碳',ice,0)
    v=cue(3,.63,.43)
    with layer(opacity=v):
        centres=[(163+j*115+21*sin(3*g.T-.74*j),535) for j in range(6)]
        line(*centres[0],*centres[-1],SOFT87,6)
        for x,y in centres:ball87(x,y,34,mint)
        tag(451,642,'晶体里的一排原子',mint,724,z=45)


NEUT87='9aadc2'


def s04():
    top87('摩尔质量取近似值　·　质量除以摩尔质量')
    for j,q in enumerate((COP87,AL87)):
        x=430+735*j
        M=m.AL if j else m.CU
        block87(x,274,216,101,q,['铜','铝'][j])
        say87(x,415,f'{M:.1f} g ÷ {M:.1f} g/mol',ice,1+j,669,45)
        say87(x,535,'1 mol',q,j+2,526,65)
    say87(799,680,'两边各有约 6.02 × 10²³ 个原子',gold,-1,1447,51)


def s05():
    top87('三维晶格　·　N 个原子共同振动')
    a=cue(4,1.81,.38)
    for i in range(4):
        for j in range(5):
            x=149+139*j+29*sin(4.2*g.T-.55*j+.78*i)
            y=269+115*i+11*cos(2.17*g.T-.54*i+j)
            if j<4:line(x,y,149+139*(j+1)+29*sin(4.2*g.T-.55*(j+1)+.78*i),269+115*i+11*cos(2.17*g.T-.54*i+j+1),SOFT87,4)
            if i<3:line(x,y,149+139*j+29*sin(4.2*g.T-.55*j+.78*(i+1)),269+115*(i+1)+11*cos(2.17*g.T-.54*(i+1)+j),SOFT87,4)
            ball87(x,y,26,COP87 if (i,j)==(1,2) else AL87)
    with layer(opacity=a):
        for i,q in enumerate([blue,mint,gold]):
            y=289+122*i
            line(884,y,1480,y,SOFT87,2,.49)
            pts=[(887+4*j,y+39*sin(j*(1+i)*.046-2.8*(i+1)*g.T)) for j in range(148)]
            poly(pts,q,6)
        tag(1175,644,'约 3N 种独立振动',ice,690,z=48)
    say87(796,738,'宏观晶体　·　忽略整块平移等边界修正',ice,-1,1461,42)


def spring87(x,y,X,q):
    pts=[(x,y),(x+16,y)]
    for j in range(23):pts.append((x+18+(X-x-36)*j/22,y+19*(-1)**j))
    pts.extend([(X-16,y),(X,y)])
    poly(pts,q,5)


def s06():
    top87('只看一个简谐模式　·　总能量不变')
    u=cue(2,.91,.89)
    b=cue(5,1.37,.13)
    a=pi/2*(-1+u+b)
    x=802+387*sin(a)
    line(224,255,224,412,ice,11)
    line(802,233,802,409,SOFT87,3)
    spring87(224,327,x-48,AL87)
    ball87(x,327,48,COP87)
    if cos(a)>.05:arr(x+52,326,x+52+163*cos(a),326,mint,7)
    tag(1251,237,'速度为零' if cos(a)<.05 else '速度最大' if cos(a)>.999 else '向右运动',ice,520,z=43)
    tag(802,455,'平衡位置',ice,441,z=40)
    for j,q in enumerate((mint,gold)):
        y=554+105*j
        v=[cos(a)**2,sin(a)**2][j]
        tag(216,y,['动能','势能'][j],q,231,z=47)
        line(393,y,1230,y,SOFT87,4)
        if v>.001:box(393,y-22,837*v,44,q,6)
        tag(1388,y,f'{100*v:.0f}%',q,222,z=50)


def s07():
    top87('高温　·　三维谐振晶格　·　能量均分')
    for j,s in enumerate(('振动坐标','平均动能','平均势能')):
        tag(400+409*j,246,s,ice,367,z=45)
    for i in range(3):
        y=342+82*i
        with layer(opacity=cue(2 if i==0 else 5,.48+i*.2,.33)):
            tag(400,y,str(i+1),ice,136,z=45)
            for k in range(2):
                x=809+409*k
                box(x-132,y-36,264,72,INK87,9)
                tag(x,y,'kT / 2',[mint,gold][k],235,z=47)
    say87(802,601,'每摩尔晶格热能　3RT',ice,-3,1400,46)
    say87(802,690,'杜隆–珀蒂定律　　摩尔定容热容 ≈ 3R ≈ 24.94 J/(mol·K)',gold,-2,1476,49)


LABEL87=['铅 Pb','镉 Cd','银 Ag','铜 Cu','硅 Si','铍 Be','金刚石 C']
CLR87=[GRAPE,'e7cc8c',mint,COP87,blue,'9bdce5',ice]
AMP87=[28,27,26.4,24.7,21.3,27.8,18.2]
BASE87=[44,63,81,100,153,275,420]
POWER87=[0.84,0.92,1.03,1.11,1.36,1.72,2.23]


def cp87(j,T):
    return AMP87[j]*(1-exp(-(T/BASE87[j])**POWER87[j]))


def fig87(scene):
    top87('图 7.2　·　简单晶体的定压摩尔热容　·　实验趋势重绘')
    X=lambda t:204+t*2.77
    Y=lambda y:644-y*12.93
    tag(581,217,'定压摩尔热容　J/(mol·K)',ice,927,z=41)
    arr(205,644,1094,644,ice,4)
    arr(205,644,205,237,ice,4)
    for t in (0,100,200,300):
        line(X(t),644,X(t),654,ice,3)
        tag(X(t),687,str(t),ice,153,z=38)
    for y in (10,20,30):
        line(198,Y(y),1036,Y(y),SOFT87,2,.4)
        tag(147,Y(y),str(y),ice,82,z=39)
    tag(631,731,'温度 / K',ice,639,z=41)
    T=300*(1-cue(-2,3.38,.16)) if scene==8 else 150
    for j,q in enumerate(CLR87):
        if scene==8 and j!=3:continue
        v=1 if scene!=9 or j==3 else cue(1,.56+.61*j,.19)
        y=235+63*j
        with layer(opacity=v):
            poly([(X(t),Y(cp87(j,t))) for t in range(301)],q,6 if j==3 else 4)
            line(X(300)+4,Y(cp87(j,300)),1154,y,q,2)
            tag(1315,y,LABEL87[j],q,294,z=42)
            if scene!=8:dot(X(150),Y(cp87(j,150)),8,q)
    line(X(T),644,X(T),252,gold,3,.64)
    if scene!=8:tag(X(150),691,'150',gold,118,z=37)
    if scene==8:
        dot(X(T),Y(cp87(3,T)),14,COP87)
        tag(1318,563,f'{T:.0f} K',ice,365,z=43)
    else:tag(1310,723,'只读相对趋势',ice,432,z=40) if scene!=10 else None


def s08():
    fig87(8)


def s09():
    fig87(9)


def s10():
    fig87(10)
    with layer(opacity=cue(2,.75,.35)):
        box(851,712,687,58,INK87,10)
        tag(1194,739,'图中测定压　·　模型算定容',gold,683,z=41)

def forks87(x,y,q):
    box(x-7,y+21,14,93,q,6)
    line(x-42,y+29,x+42,y+29,q,12)
    z=6*cos(8*g.T)
    for s in (-1,1):
        line(x+42*s,y+31,x+(42+z)*s,y-91,q,13)


def s11():
    top87('爱因斯坦模型　·　简谐近似')
    for j,q in enumerate((gold,mint,blue)):
        x=337+465*j
        forks87(x,311,q)
        with layer(opacity=cue(4,.77,.55)):
            for k in range(3):line(x-118,670-k*82,x+118,670-k*82,q,5)
            line(x+148,588,x+148,670,ice,3)
            for y in [588,670]:line(x+134,y,x+162,y,ice,3)
            dot(x,652,16,q)
    say87(798,738,'能级间距　hν　·　特征温度　ΘE ＝ hν / k',ice,-1,1448,43)


def steps87(x,T,q):
    r=exp(-300/T)
    tag(x,234,f'{T:.0f} K',q,445,z=53)
    for j in range(5):
        y=621-78*j
        p=(1-r)*r**j
        line(x-255,y+18,x+240,y+18,SOFT87,3)
        if p>.0001:box(x-249,y-14,482*p,26,q,3)
        tag(x-306,y,str(j),ice,71,z=37)
    tag(x,714,f'激发占比　{100*r:.3f}%',q,594,z=48)


def s12():
    top87('单频振子　·　ΘE ＝ 300 K　·　横条长表示各级概率')
    steps87(456,300,gold)
    steps87(1198,round(300-270*cue(3,2.8,.47)),mint)


def frac87(t):
    return m.einstein(t)/(3*m.R) if t>0 else 0


def s13():
    top87('爱因斯坦模型　·　ΘE ＝ 300 K')
    X=lambda T:213+T*2.27
    Y=lambda v:600-323*v
    tag(582,215,'晶格定容热容 / 高温极限',ice,915,z=42)
    arr(211,600,1002,600,ice,4)
    arr(213,600,213,251,ice,4)
    for j in range(3):
        tag(147,Y(j*.5),['0','0.5','1'][j],ice,121,z=37)
        line(214,Y(j*.5),966,Y(j*.5),SOFT87,2,.49)
    for t in [30,100,200,300]:
        tag(X(t),651,str(t),ice,126,z=38)
    tag(596,733,'温度 / K',ice,573,z=44)
    poly([(X(t),Y(frac87(t))) for t in range(331)],mint,6)
    a=cue(-2,.99,.98)
    t=300-270*a
    line(X(t),600,X(t),Y(frac87(t)),gold,4)
    dot(X(t),Y(frac87(t)),14,gold)
    for i,T in enumerate((300,30)):
        y=321+190*i
        with layer(opacity=1 if not i else cue(-2,.19,.14)):
            box(1059,y-73,426,162,INK87,16)
            tag(1272,y-32,str(T)+' K',ice,384,z=45)
            tag(1272,y+47,f'{100*frac87(T):.3f}%',gold if i else mint,411,z=54)


def s14():
    top87('低温比较　·　两个模型各取特征温度 300 K')
    tag(797,251,'温度 6 K　·　晶格摩尔定容热容　mJ/(mol·K)',ice,1427,z=47)
    for j,q in enumerate((mint,gold)):
        x=453+695*j
        with layer(opacity=cue(1+j,.44,.59)):
            tag(x,372,['单一频率','三维低频近似'][j],q,635,z=48)
            tag(x,495,['小于 0.0001',f'{1000*m.low(6):.1f}'][j],ice,665,z=64)
            line(x-239,568,x+239,568,q,4)
    say87(799,683,'低频振动从哪里来？',gold,-1,1404,51)


def chain87(y,lam,q,levels=False):
    size=10 if levels else 15
    dx=75 if levels else 86
    phase=-4.9*m.normal(lam)*g.T
    pp=[(177+dx*i+18*sin(2*pi*i/lam+phase),y) for i in range(size)]
    for u,v in zip(pp,pp[1:]):line(*u,*v,SOFT87,5)
    for i,(x,Y) in enumerate(pp):
        line(177+dx*i,y-36,177+dx*i,y+36,SOFT87,2,.62)
        ball87(x,Y,22,q if i in (4,5) else AL87)
    if levels:
        for j in range(3):
            a=y+55-66*m.normal(lam)*j
            line(1094,a,1418,a,q,5)
        tag(1251,y+112,['间距小','间距大'][int(lam==2)],q,422,z=43)


def s15():
    top87('同一条链　·　振幅相同　·　灰线表示平衡位置')
    for j,q in enumerate((mint,gold)):
        y=327+j*282
        with layer(opacity=1 if not j else cue(5,.41,.43)):
            tag(792,y-96,['长波　·　相邻两颗几乎同行','短波　·　相邻两颗方向相反'][j],q,1413,z=47)
            chain87(y,[16,2][j],q)
    say87(800,726,'橙色和青色各标同一对邻居',ice,-1,1450,40)


def s16():
    top87('相同原子　·　相邻弹簧相同　·　能级间距 hν')
    for j,q in enumerate((mint,gold)):
        y=298+j*267
        chain87(y,[16,2][j],q,True)
        tag(509,y+93,['长波　·　频率低','短波　·　频率高'][j],q,792,z=46)
    say87(802,729,'只改变波长　·　比较同一条单原子链',ice,1,1361,39)


def density87(v,end=False):
    X=lambda x:205+747*x
    Y=lambda a:625-352*a
    tag(545,225,'模式密度 ∝ 频率²',ice,758,z=44)
    arr(206,625,1022,625,ice,4)
    arr(205,625,205,269,ice,4)
    tag(182,669,'0',ice,99,z=36)
    for j in range(1,150):
        f=j/150
        z=f/v
        h=(1 if z<=1 else 0) if end else (z/-expm1(-z))**2*exp(-z)
        line(X(f),625,X(f),Y(f*f),mint,5,.73*h)
    poly([(X(k/150),Y((k/150)**2)) for k in range(151)],blue,6)
    line(X(1),626,X(1),Y(1),SOFT87,3)
    tag(X(1),673,'上限',ice,213,z=40)
    tag(579,733,'频率',ice,492,z=45)
    if end:
        line(X(v),626,X(v),Y(v*v),gold,6)
        dot(X(v),Y(v*v),10,gold)
        if v<.51:tag(X(v),669,'一半',gold,190,z=38)
    else:tag(1276,711,'随温度平滑变化',ice,571,z=40)


def s17():
    top87('三维德拜模型　·　低频模式也在内')
    density87(.73-.637*cue(3,4.8,.21))
    say87(1277,327,'同一频率下',blue,1,502,48)
    say87(1277,400,'越亮贡献越大',mint,1,502,47)
    say87(1277,506,'温度降低',ice,-2,491,49)
    say87(1277,600,'高频贡献减小',mint,-2,508,44)


def s18():
    top87('热能 kT 减半　·　频率尺度 kT / h 也减半')
    a=cue(2,1.47,.11)
    density87(1-.5*a,True)
    tag(1277,243,'频率尺度 ∼ kT / h',ice,514,z=42)
    tag(1277,321,'模式数 ∝ ν³',mint,509,z=47)
    say87(1277,389,'(1/2)³ ＝ 1/8',gold,-3,527,46)
    say87(1278,510,'低温　T ≪ ΘD',ice,-2,523,44)
    say87(1279,627,'晶格热容 ∝ T³',gold,-1,562,47)
    say87(1275,739,'ΘD 是德拜温度',ice,-1,557,40)


def s19():
    top87('绝缘晶体算例　·　三维德拜低温近似　·　ΘD ＝ 300 K')
    tag(800,243,'晶格摩尔定容热容　mJ/(mol·K)',ice,1248,z=47)
    for j,T in enumerate((6,3)):
        y=378+154*j
        val=1000*m.low(T)
        tag(216,y,str(T)+' K',ice,211,z=52)
        for tick in (0,4,8,12,16):
            tag(365+50*tick,y+66,str(tick),ice,98,z=34)
        line(367,y,1145,y,SOFT87,4)
        q=[mint,gold][j]
        with layer(opacity=cue(-3+j,.48,.49)):
            box(365,y-32,50*val,64,q,6)
            tag(1342,y,f'{val:.{1+j}f}',q,243,z=54)
    say87(795,667,'舍入前的比值为 8　·　只计晶格项',gold,-1,1491,43)
    say87(796,727,'若是金属，还要考虑电子等贡献',ice,-1,1442,40)


def s20():
    compare87(2)


def s21():
    top87('下一集　·　二氧化碳　·　观察两个弯曲方向')
    for i,q in enumerate((mint,gold)):
        x=447+715*i
        y=363
        u=86*sin(3*g.T)
        dx=0 if i==0 else 1.07*u
        dy=u if not i else .34*u
        for j in (-1,1):
            line(x-8*dx/11,y-8*dy/11,x+j*219+3*dx/11,y+3*dy/11,ice,7)
            ball87(x+j*219+3*dx/11,y+3*dy/11,45,COP87)
        ball87(x-8*dx/11,y-8*dy/11,47,q)
        tag(x,561,['沿上下弯','朝前后弯　·　投影'][i],q,635,z=43)
    closing_note()


def poster():
    for i,q in enumerate((COP87,AL87)):
        block87(1140,356+257*i,263+50*i,132,q,['铜　63.5 g','铝　27.0 g'][i])
    tag(1153,175,'各降温 10 K',gold,680,z=58)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
