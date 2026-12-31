"""Episode 015 · original vector animation. Run from the episode folder."""
from pathlib import Path
import sys
from math import atan2, cos, exp, floor, hypot, log, pi, sin, sqrt

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from gasboard import *
import model as m

PAPER_SHOTS = set()


def roll(x,y,s):
    local(x,y,s)
    ellipse(0,120,164,35,'061528',a=.61)
    for X,Y,c in ((41,-31,'579da6'),(0,0,'b8ebdf')):
        dot(X,Y,151,c)
        for k in range(96,150,8):
            dot(X,Y,k,'407c88',2.3,.37)
        dot(X,Y,88,'f2dfab')
        dot(X,Y,77,'ac814a')
        dot(X,Y,71,'274758')
    poly([(-30,145),(207,141),(278,85),(163,89)],'a1e2df',a=.54)
    path([(-30,145),(207,141),(278,85)],'cdf8ed',3)
    dot(0,0,73,'f8e4b1',3)
    g.c.restore()

def side_section(x,y,w,h=65,speck=True,peel=0,light_up=0):
    """A local cross-section. Transparent film follows the edge of a paper speck."""
    local(x,y,w/602)
    box(0,0,602,41,grad(0,0,0,41,'599cb4','183a56','24657e'),5)
    line(0,0,602,0,'a7e9ec',3)
    if speck:
        poly([(279,-6),(281,-h*.69),(311,-h*.93),(337,-h*.56),(351,-6)],'edb555')
        line(292,-h*.53,323,-h*.58,'ffe8b6',4)
    def gap(z):
        k=exp(-((z-313)/87)**2)
        return -10-h*k*(1 if speck else 0)-min(192,max(0,z-600+peel*190))
    pts=[(i*6,gap(i*6)) for i in range(101)]
    if light_up>.01:
        poly(pts+[(600,0),(0,0)],ice,a=light_up*.22)
    path(pts,'67dad9',15)
    path([(x,y-7) for x,y in pts],ice,3,.89)
    g.c.restore()

def question(n):
    a,b,o,d=colors()
    if n==3:
        box(103,177,637,494,'faefd8',14)
        tag(417,267,'§1.11　分子间的相互作用力',navy,579,z=42)
        tag(417,366,'第 61 页　·　图 1.22',navy,573,z=44)
        xy=graph(201,593,422,163,[],[],'','',.285,.59,-1.3,1.3,grid=False)
        line(*xy(.285,0),*xy(.59,0),'776f5d',3)
        curve(xy,lambda x:m.pair(x)[0],.29,.58,TEAL,5)
        v=.56-(.56-m.EQ)*during(1,-2)-.037*cue(-1,1.42)
        point(*xy(v,m.pair(v)[0]),BRICK,9)
        x=1021+756*v
        for X,q in ((1021,b),(x,o)):g.ball(X,405,46,q)
        bracket(1021,300,x,300,ice)
        tag((1021+x)/2,249,'中心距 r',ice,379,z=44)
        tag(1177,583,'右边这颗会往哪儿走？',mint,677,z=43)
        return
    if n==1 or cue(2)<.04:
        box(114,211,658,397,'325872',23,a=.88)
        box(114,211,658,397,'b3dadf',23,3)
        for j in range(2):
            y=288+j*165
            if j:
                dot(451,y+41,16,gold)
                ellipse(451,y+41,113,47,ice,4,.8)
            box(172,y,536,82,'bfe7e6',9,a=.48)
            line(172,y+9,708,y+9,ice,3,.76)
        tag(451,681,'同一块玻璃　·　只垫一粒纸屑',b,744,z=39)
    else:
        box(123,219,645,152,'1f4c63',17)
        ellipse(470,296,133,62,'ecffff',a=.53)
        ellipse(433,287,125,55,'1f4c63')
        dot(474,293,17,gold)
        box(126,219,640,149,'a9e0df',14,a=.24)
        side_section(131,595,640,84,light_up=cue(3))
        dash(470,380,470,488,g.sub)
        tag(455,695,'侧面　·　胶层被纸屑顶起',b,723,cue(3),40)
    if n==2 and cue(-2)>.02:
        tag(1193,275,'白边宽度',ice,645,z=52)
        tag(1193,388,'≠',gold,255,z=63)
        tag(1193,507,'粒子中心距',ice,631,z=51)
        tag(1193,636,'数值取自一对粒子的模型',mint,665,cue(-1),39)
        return
    tag(1185,176,'单对粒子模型　·　同尺',ice,703,z=41)
    for j,r in enumerate((.60,1.20)):
        x=962
        y=287+141*j
        X=x+365*r
        for p,q in ((x,mint),(X,gold)):g.ball(p,y,27,q)
        bracket(x,y-39,X,y-39,gray,3)
        tag(1176,y+58,f'{r:.2f} nm',ice,406,z=39)
    tag(1186,572,'拉力还剩多少？',gold,658,z=46)
    tag(1187,676,'一半　　还是　　不到 1%？',mint,749,z=46)
    if n==1:
        y=287+141*during(4,5)
        arr(794,y,901,y,ice,5)


def attraction():
    for i,name in enumerate(('取向　·　永久偶极','诱导　·　邻居极化','色散　·　瞬时相关')):
        y=228+164*i
        tag(322,y,name,ice,493,z=41)
        u=cue((4,6,8)[i],1.14)
        for j in range(2):
            x=747+260*j
            ellipse(x,y,112,62,'76cdd8',a=.17)
            angle=pi*(1-u)*.44 if not i and j else 0
            amount=1 if not i or i==1 and not j else u if i==1 else u*cos(1.82*(g.T-g.playing[7][0]))
            if abs(amount)<.52:
                dot(x,y,11,ice)
                continue
            for k in (-1,1):
                X=x+53*amount*k*cos(angle)
                Y=y+35*amount*k*sin(angle)
                dot(X,Y,24,gold if k>0 else mint)
                tag(X,Y,'+' if k>0 else '−',navy,52,z=35)
        if u>.81 and abs(amount)>=.52:
            arr(1181,y,1262,y,mint,5)
            arr(1467,y,1386,y,gold,5)
            tag(1323,y,'吸引',ice,122,z=34)
    tag(788,696,'示意正负电荷中心　·　实际还存在短程排斥',gray,1354,z=38)


def tape(n):
    a,b,o,d=colors()
    if n in (1,2,3):question(n)
    elif n==19 and cue(-2)<.05:
        attraction()


    elif n==19:
        side_section(113,493,705,134,light_up=cue(1))
        for j in range(3):
            for k in (1,-1):
                X=456+k*(226+38*j)
                dot(X,476,7,o,a=cue(4))
                dot(X,502,7,b,a=cue(4))
        tag(465,274,'纸屑周围的间隙',o,645,cue(2),37)
        tag(470,615,'许多粒子共同作用',b,628,cue(5))
        side('从两个点回到一整片',3,5)
    else:
        for j in range(2):
            X=166+708*j
            t=cue(2,1.02 if j else 3.77)
            side_section(X,480,545,0,False,t)
            tag(X+269,227,'快揭' if j else '慢慢揭',[o,b][j],259,z=38)
            tag(X+272,563,'同样的材料和剥离角',g.sub,472,cue(2))
        foot(2,-1)

def dual(n):
    a,b,o,d=colors()
    tag(811,156,'图 1.22　·　Lennard–Jones 12–6　·　两图共用中心距 r',ice,1471,z=40)
    left,right=.287,.50
    U=graph(178,409,708,202,[],[(e,e)for e in (-1,0,1)],
            '','',left,right,-1.3,1.6,fs=30)
    F=graph(178,657,708,207,[(v,f'{v:.2f}')for v in (.30,.35,.40,.45,.50)],
            [(e,e)for e in (-10,0,20)],'','',left,right,-17,28,fs=27)
    tag(74,262,'U / ε',ice,115,z=30)
    tag(70,483,'F / pN',ice,125,z=29)
    tag(605,733,'中心距 r / nm',ice,606,z=33)
    u=cue(-4,1.82) if n==9 else 1-cue(1,.94)
    off=.46*u
    def pot(x):return m.pair(x)[0]+off
    def force(x):return m.pair(x)[1]
    # In pN: 24 ε/r times the two terms; curves clipped at the frame limits.
    def rep(x):return 48*(m.SIGMA/x)**12/x
    def pull(x):return -24*(m.SIGMA/x)**6/x
    for xy in (U,F):line(*xy(left,0),*xy(right,0),ice,2,.75)
    g.c.save()
    g.c.rectangle(178,207,708,202)
    g.c.clip()
    if off>.01:curve(U,lambda x:m.pair(x)[0],left,right,g.sub,3,.71,251,True)
    curve(U,pot,left,right,mint,5,steps=249)
    if n==9:
        v=m.SIGMA
    else:
        v=m.SIGMA+(m.EQ-m.SIGMA)*during(2,2)-.011*cue(-4,.58)+.031*cue(-2,.69)
    f=force(v)
    span=min(.031,.74/max(.01,abs(f)))
    curve(U,lambda x:pot(v)-f*(x-v),v-span,v+span,gold,6)
    g.c.restore()
    g.c.save()
    g.c.rectangle(178,450,708,207)
    g.c.clip()
    curve(F,rep,left,right,blue,3.2,.85,184,True)
    curve(F,pull,left,right,GRAPE,3.2,.92,184,True)
    curve(F,force,left,right,gold,5,steps=227)
    g.c.restore()
    dash(*U(v,1.46),*F(v,-16),ice,3)
    point(*U(v,pot(v)),gold,10)
    if off>.0001:
        # Both finite roots of 4(q² − q) + offset = 0, on top of the tangent.
        for sign in (-1,1):
            z=m.SIGMA/((1+sign*sqrt(1-off))/2)**(1/6)
            if left<=z<=right:
                point(*U(z,0),GRAPE,9)
    if f<=28:point(*F(v,f),gold,10)
    else:arr(*F(v,14),*F(v,27),gold,5)
    tag(1220,235,'势能 U　·　绿线',mint,618,z=41)
    if n==9:tag(1220,296,'井深 ε = 10⁻²¹ J',ice,619,z=39)
    if n==9:
        tag(1220,358,'r = σ = 0.300 nm',ice,642,z=44)
        tag(1220,419,'U = 0' if off<.001 else f'上移 {off:.2f} ε　·　紫点过零',GRAPE if off>.001 else mint,680,z=38)
        tag(1220,492,'力超出图框上限　↑',gray,600,cue(5,.25,.21),36)
        tag(1220,574,'F = +80 pN　向外',gold,668,cue(5,.25,.21),46)
        tag(1220,673,'斜率没变　·　力也没变',ice,668,cue(-2),40)
    else:
        tag(1220,321,'排斥分力',blue,605,z=36)
        tag(1220,384,'吸引分力',GRAPE,605,z=36)
        tag(1220,459,'合力　F = −dU / dr',gold,660,z=44)
        tag(1220,563,'谷底　r₀ ≈ 0.337 nm',ice,667,cue(3),44)
        label='F = 0　平衡' if abs(f)<1.e-6 else ('向外推　→' if f>0 else '←　向内拉')
        tag(1220,665,label,gold,627,z=50)


def potential(n):
    if n in (9,10):
        return dual(n)
    a,b,o,d=colors()
    xy=graph(216,582,628,369,[(r,r) for r in (.3,.4,.5,.6)],[(u,u) for u in (-1,0,1)],
             '中心距 r / nm','势能 U / ε',.26,.65,-1.31,1.49)
    offset=0
    F=lambda r:m.pair(r)[0]+offset
    dash(*xy(.26,0),*xy(.65,0),g.sub,2.7)
    if n==6:
        for sign,power,q in ((1,12,a),(-1,6,d)):
            x_min=.3*(4/(1.45 if sign==1 else 1.25))**(1/power)
            curve(xy,lambda x:4*sign*(.3/x)**power,x_min,.65,q,3.5,.8,130,True)
        tag(654,246,'十二次项',a,318,cue(3),37)
        tag(665,531,'减去六次项',d,316,cue(4),36)
    curve(xy,F,.288+.004*offset/.64,.65,b,5,steps=264)
    if n==4:v=.641-.198*during(2,5)
    elif n==5:v=.443-(.443-m.EQ)*during(1,2)-(m.EQ-.289)*cue(3,1.43)
    elif n in (6,7):v=.3
    elif n==8:v=.308+.081*cue(4,.66,.63)
    U,force=m.pair(v)
    if n in (7,8):
        span=min(.052,.865/max(.001,abs(force)))
        curve(xy,lambda x:F(v)-(x-v)*force,v-span,v+span,o,5)
    guides(xy,v,F(v),o,.26,-1.31)
    if n in (4,5,7,8):
        X=281+590*v
        dot(281,713,17,b)
        dot(X,713,17,o)
        tag(175,712,'r',g.ink,87)
        line(301,713,X-20,713,gray,2,.57)
        if n==4:tag(1208,633,'画面放大到亚纳米范围',gray,641,cue(3),39)
        if n>=8 and abs(force)>.3:
            direction=1 if force>0 else -1
            arr(X+21*direction,713,X+(42+min(71,abs(force)*2.9))*direction,713,o,4)
            tag(772,712,'力向右' if force>0 else '力向左',o,201)
    side({4:'给势能选个零点',5:'从右往左走',6:'Lennard–Jones 12–6',7:'球站在斜坡上',8:'看右侧粒子受力'}[n],2 if n!=4 else 1,-1)

def valley(n):
    a,b,o,d=colors()
    if n==11:
        v=.85-.35*during(1,4)
        for j,z in enumerate((v*v,v)):
            Y=320+170*j
            tag(181,Y,'q²' if not j else 'q',[b,o][j],109,z=39)
            box(274,Y-30,601*z,60,[b,o][j],6,a=.83)
            tag(573,Y+61,f'{z:.3f}',g.ink,314,z=29)
        tag(452,658,f'q = {v:.2f}',g.sub,306)
        side('把六次方先记作 q',3,-1)
    elif n==12:
        xy=graph(223,580,610,352,[(v,v) for v in (0,.5,1)],[(0,'0'),(-.25,'−0.25')],
                 'q','q² − q',0,1.1,-.33,.15)
        curve(xy,lambda q:q*q-q,0,1.1,b,5)
        t=1-.5*during(1,3)
        dash(*xy(0,-.25),*xy(1.1,-.25),g.sub)
        guides(xy,t,t*t-t,o,0,-.33)
        tag(464,698,'U 最小值为 −ε',o,599,cue(4,.22,.18),34)
        side('平方项总是非负',2,4)
    else:
        X=lambda r:178+(r-.28)*5410
        line(115,464,846,464,g.sub,3)
        for j in range(13):
            r=.28+.01*j
            line(X(r),464,X(r),446 if j%2==0 else 454,g.sub,3)
            if j%2==0:tag(X(r),518,f'{r:.2f}',g.sub,92,z=25)
        for j,(r,q) in enumerate(((m.SIGMA,b),(m.EQ,o))):
            point(X(r),464,q,11)
            dash(X(r),449,X(r),269 if not j else 346,q)
            tag(X(r),223 if not j else 304,'U = 0' if not j else 'F = 0',q,213,cue(2+j),38)
        tag(456,671,'中心距 / nm',g.sub,557)
        side('把间距放大看',2,4)

def strength(n):
    a,b,o,d=colors()
    if 16<=n<=18:
        tag(1211,164,'12–6　·　σ = 0.30 nm　·　ε = 1 zJ',mint,690,z=35)
    if n in (3,14,16,17):
        v=.6+.6*(cue(3 if n==3 else 1,1.68) if n in (3,17) else 0)
        X,x=177,177+494*v
        for pos,q in ((X,b),(x,o)):g.ball(pos,410,51,q)
        bracket(X,283,x,283,g.ink)
        tag((X+x)/2,233,f'{v:.2f} nm',g.ink,326,z=36)
        if n==16:
            arr(x-56,410,X+83,410,o,6)
            tag(426,602,'负号代表向内',o,561,cue(2))
        if n==17:tag(458,611,'只把中心距加倍',b,604,cue(2))
        if n==3:tag(473,609,'右边这颗，还能拉回来吗？',g.sub,730,cue(4))
        side({3:'用一对粒子想一想',14:'给模型选一组数',16:'只看右边粒子',17:'先重算括号里面'}[n],2,-1)
    elif n==15:
        tag(452,245,'U = 4ε (q² − q)',b,682,cue(1),49)
        tag(452,418,'dq / dr = −6q / r',a,758,cue(2),48)
        tag(452,582,'F = −4ε (2q − 1) dq/dr',b,716,cue(3),41)
        side('势能斜率添一个负号',2,3)
        tag(1212,658,'r = 0.60 nm',mint,616,cue(1),41)
    else:
        ratio=m.pair(1.2)[1]/m.pair(.6)[1]
        for j,z in enumerate((1,ratio)):
            y=253+j*172
            tag(224,y,'1.20 nm' if j else '0.60 nm',g.ink,218)
            bar(351,y-24,491,48,z,[b,o][j])
            tag(590,y+79,'约 0.81%' if j else '100%',[b,o][j],288,cue(j+2),35)
        for j in range(10):
            x=144+66*j
            box(x,581,52,54,g.sub,4,a=.25)
            if not j:box(x,581,52*ratio*100,54,o,4,a=cue(3))
        tag(481,697,'放大头 10 格　·　每格占原来的 1%',g.ink,741,cue(3))
        side('用力的大小作比',1,-1)

def return_desk(n):
    a,b,o,d=colors()
    if n==21:
        box(96,503,1408,46,grad(96,503,96,549,'c58548','5f381f'),8)
        dot(303,376,126,grad(221,233,334,571,'ffaf54','d3571f','953c27'))
        dot(303,376,126,navy,6)
        line(179,376,428,376,navy,6)
        for k in (-1,1):
            path([(303+k*(56+.003*y*y),376+y) for y in range(-91,92)],navy,5)
        line(303,251,303,502,navy,5)
        box(561,306,109,193,grad(561,0,678,0,'577285','d4e6dd','597989'),9)
        box(606,209,19,112,ice,3)
        box(521,183,189,32,'dc773b',7)
        box(527,484,185,23,'486376',7)
        for j in range(2):
            x=795+j*136
            box(x,296,107,202,[b,o][j],32)
            box(x+44,256,28,45,gray,4)
            gauge(x+51,252,43,100+100*j,0,250,'bar',5,False,True)
            box(x+6,355,95,48,ice,4)
            tag(x+55,379,'AIR',navy,87,1,24)
        roll(1272,397,.68)
        for j,(x,label) in enumerate(((300,'碰壁'),(615,'压缩'),(914,'储量'),(1268,'吸引'))):
            tag(x,572,label,mint,260,cue(min(4,2+j)))
        foot(2,4)
    else:
        for j,(s,label) in enumerate((('表压','绝对压强'),('路程','位移'),('势能','力'))):
            x=331+477*j
            tag(x,206,s,b,330,cue(1+j),38)
            tag(x,551,label,o,331,cue(2 if j<2 else 3),39)
            if j==0:
                for k in range(2):
                    X=x-146+63*(1-k)
                    y=323+k*112
                    line(X,y,x+169,y,g.sub,3)
                    for i in range(5+k):
                        X1=x+169-i*63
                        line(X1,y,X1,y-16,g.ink,3)
                    point(X,y,[b,o][k])
                dash(x+169,293,x+169,471,gray,2)
                tag(x-96,490,'相差一个当地大气压',ice,383,z=29)
            elif j==1:
                P=[(x-172,428),(x-66,302),(x+63,411),(x+132,287),(x+168,439)]
                path(P,b,5)
                arr(*P[0],*P[-1],o,5)
            else:
                path([(x-166+i*4,366-74*cos(i/13)) for i in range(85)],b,5)
                X=x-166+26*pi
                # dy/dx = (74/52) sin((x−left)/52) in screen coordinates.
                slope=74/52
                line(X-61,366-61*slope,X+61,366+61*slope,o,5)
                point(X,366,b)
        foot(1,-1)

def scene(n):
    if n in (1,2,3,19,20):tape(n)
    elif 14<=n<=18:strength(n)
    elif n<=10:potential(n)
    elif n<=13:valley(n)
    else:return_desk(n)

def closing():
    # A constant cross-section cup pivots about its lip. The free surface stays
    # horizontal. Once it reaches the lip the remaining area is a trapezoid or triangle.
    t=g.T-g.playing[-3][0]
    w,h,initial=118,103,72
    start=atan2(2*(h-initial),w)
    turn=.46
    drained=2.14
    if t<turn:
        theta=start*ease(t/turn)
    elif t<drained:
        theta=mix(start,pi/2,(t-turn)/(drained-turn))
    else:
        theta=pi/2*(1-ease((t-drained)/.73))
    def fraction(t):
        if t<turn:return 0
        if t>=drained:return 1
        tilt=mix(start,pi/2,(t-turn)/(drained-turn))
        slope=sin(tilt)/cos(tilt)
        area=w*h-w*w*slope/2 if w*slope<h else h*h/(2*slope)
        return clamp(1-area/(w*initial))
    poured=fraction(t-.21)
    surface=469-64*poured
    left=945+63*(surface-347)/205
    right=1444-54*(surface-347)/205
    poly([(left,surface),(1008,552),(1390,552),(right,surface)],blue,a=.53)
    waterline(left,surface,right-left,mint,3)
    path([(945,347),(1008,552),(1390,552),(1444,347)],ice,7)
    for i in range(3):
        path([(1050+64*i+8*sin(j/9+g.T*3),surface-32-j*1.64) for j in range(73)],gray,4,.66-.42*poured)
    # The thermometer is deliberately ungraduated. The next chapter needs the heat balance.
    line(1345,240,1345,502,ice,22)
    line(1345,240,1345,502,'294e60',12)
    dot(1345,502,20,ice)
    dot(1345,502,15,red)
    line(1345,302+66*poured,1345,502,red,9)
    for j in range(10):
        line(1367,260+j*21,1367+(22 if j%3==0 else 10),260+j*21,gray,3)
    tag(1172,509,'多少度？',ice,313,cue(-2),36)
    sx,sy=1198,276
    local(sx,sy)
    g.c.rotate(theta)
    if t<drained:
        g.c.save()
        g.c.rectangle(-w,0,w,h)
        g.c.clip()
        g.c.rotate(-theta)
        y=max(0,(h-initial)*cos(theta)-.5*w*sin(theta))
        box(-200,y,210,163,mint,a=.6)
        g.c.restore()
    path([(-w,0),(-w,h),(0,h),(0,0)],ice,5)
    for j in range(4):
        line(-w,18*j+26,-w+22,18*j+26,gray,3)
    g.c.restore()
    if turn<t<drained+.21:
        a,b=clamp((t-drained)/.21),clamp((t-turn)/.21)
        flight=[mix(a,b,i/50) for i in range(51)]
        path([(sx+78*f,sy+(surface-sy)*f*f) for f in flight],mint,6)

def poster():
    roll(1133,418,1.02)
    side_section(922,718,579,84,light_up=1)
    dot(1224,670,96,gold,4)
    path([(1289,600),(1417,511),(1479,511)],gold,3)
    tag(1430,466,'纸屑',gold,148,z=37)


def frame(row,t,burn=True):
    if row['id']==23:
        def last():
            tag(483,228,'Lennard–Jones 模型　·　一对粒子',ice,812,z=41)
            ratio=m.pair(1.2)[1]/m.pair(.6)[1]
            for i,(r,val) in enumerate(((.6,1),(1.2,ratio))):
                y=331+116*i
                tag(210,y,f'{r:.2f} nm',ice,273,z=42)
                bar(360,y-19,442,38,val,mint if not i else gold)
            tag(479,555,'拉力只剩约 0.81%',gold,704,cue(2),49)
            if cue(-5)>.01:
                closing()
            else:
                side_section(942,484,545,109,light_up=.85)
                tag(1206,596,'白边只提示接触改变',ice,600,z=38)
            endline()
        return g.compose(row,t,TITLES[-1],last,paper=False,burn=burn)
    return compose(row,t,scene,PAPER_SHOTS,closing,burn)

if __name__=='__main__':
    g.main(TITLES,frame)
