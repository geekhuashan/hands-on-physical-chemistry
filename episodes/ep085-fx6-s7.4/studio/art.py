"""Episode 085 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


BACK85='18394f'
SOFT85='a9c6d9'
RIM85='53778e'


def top85(s):
    tag(799,143,s,ice,1501,z=47)


def tell85(x,y,s,q=ice,n=0,w=657,z=48):
    tag(x,y,s,q,w,cue(n,.45,.56),z)


def seat85(x,y,w=233,q=mint):
    box(x-w/2,y-37,w,74,BACK85,14)
    box(x-w/2,y-37,w,74,q,14,3)
    line(x-w*.39,y+48,x+w*.39,y+48,q,5)


def atom85(x,y,r=22,q=gold):
    dot(x,y,r,q)
    dot(x-r*.25,y-r*.3,r*.48,ice,0,.2)
    dot(x-r*.32,y-r*.39,r*.21,ice,0,.6)


def bar85(x,y,length,q,h=56,a=1):
    if length>1:
        box(x,y-h/2,length,h,q,5,0,a)
        line(x+6,y-h*.31,x+length-6,y-h*.31,ice,2,.29*a)


def aperture85(done=False):
    top85('这副卡　·　能隙不变　·　上下各一态' if done else '只升温　·　同一个能隙　·　上下各一态')
    for j in range(2):
        x=432+733*j
        t=300*(j+1)
        tag(x,236,f'{t} K',ice,440,z=54)
        therm(x+219,498,191,t,0,750,ticks=5,labels=False)
        for k in range(2):
            q=gold if k else mint
            y=502-174*k
            seat85(x-49,y,232,q)
            tag(x-49,y,'上层' if k else '下层',q,210,z=43)
        line(x-229,332,x-229,504,SOFT85,4)
        for y in [332,504]:line(x-249,y,x-209,y,SOFT85,4)
        if done:
            if j and cue(4,.41,.51)<.91:tell85(x,613,'上层权重　0.5',gold,3,620,46)
            else:tell85(x,613,['0.25 ÷ 1.25','0.5 ÷ 1.5'][j],ice,4 if j else 0,609,48)
            tell85(x,711,'上层　'+['1 / 5','1 / 3'][j],gold,-2 if j else 0,609,55)
        else:
            tell85(x,661,['上层　1 / 5','上层　？'][j],gold,4 if not j else -2,608,60)
    if not done:tell85(804,346,'同能隙',SOFT85,2,184,40)


def s01():
    aperture85()


def s02():
    top85('一个粒子　·　一次只能坐一张卡')
    box(221,221,1157,470,BACK85,36)
    box(221,221,1157,470,blue,36,6,cue(-2,.62,.55))
    for j in range(2):
        y=540-205*j
        q=gold if j else mint
        seat85(633,y,297,q)
        tag(353,y,'上层' if j else '下层',q,162,z=46)
    u=cue(-2,.92,.48)
    v=cue(-1,.94,.55)
    atom85(633+111*sin(pi*(u+v)),540-205*(u-v),30,ice)
    tell85(1062,312,'恒温环境',blue,-2,473,51)
    tell85(1062,472,'交换能量',ice,-2,469,45)
    with layer(opacity=cue(-2,.51,.41)):
        arr(955,399,780,399,gold,6)
        arr(780,547,955,547,mint,6)
    tell85(1054,623,'热平衡',mint,-1,457,50)


def s03():
    top85('热平衡以后　·　多次观察　·　逐次记录')
    box(927,228,596,439,PAPER,21)
    for j,s in enumerate(('上册　§7.4','配分函数','455–460 页')):
        tag(1225,313+134*j,s,TEAL if j==1 else navy,565,z=54)
    for h,s in enumerate(('低','高')):
        tag(139,497-141*h,s,mint if not h else gold,106,z=46)
        line(204,497-141*h,840,497-141*h,gray,3)
    n=1+int(9.99*during(1,-2))
    for j in range(n):
        y=356 if j in (1,6,9) else 497
        atom85(239+62*j,y,23,gold if y==356 else mint)
    tag(480,249,'示例　·　短记录会波动',ice,804,z=42)
    tell85(484,631,'上层次数 ÷ 总次数',gold,-1,780,53)


def s04():
    top85('300 K　·　下层能量取零　·　上下各一态')
    for j in range(2):
        y=520-205*j
        q=gold if j else mint
        seat85(246,y,225,q)
        tag(246,y,'上层' if j else '下层',q,210,z=45)
        line(433,y+52,1213,y+52,gray,4)
        t=cue(-2 if j else -3,.62,.74)
        bar85(436,y,772*t*(.25 if j else 1),q,68)
        for k in range(5):
            u=435+193*k
            line(u,y+41,u,y+63,SOFT85,3)
        tag(1362,y,'1 / 4' if j else '1',q,254,cue(-2 if j else -3,.22,.13),56)
    tell85(804,701,'相对权重　·　还没有除以总和',ice,-1,1356,49)


def s05():
    top85('先固定在 300 K　·　试着拉开两层')
    v=cue(2,1.96,.14)-cue(-2,1.38,.34)
    x=1+v*.82
    h=172*x
    for j in range(2):
        y=587-h*j
        seat85(355,y,287,gold if j else mint)
        tag(355,y,'上层' if j else '下层',gold if j else mint,253,z=45)
    line(585,587-h,585,587,ice,4)
    for y in (587-h,587):line(563,y,607,y,ice,5)
    tag(697,581-h/2,'能隙',ice,152,z=42)
    tell85(388,704,f'Δ ＝ {m.GAP*x/300:.3f} k T',ice,-2,650,46)
    tag(1122,273,'上层相对权重',gold,683,z=49)
    bar85(847,377,610,gold,71,.14)
    bar85(847,377,610*.25**x,gold,71)
    tag(1132,478,f'{.25**x:.3f}',gold,493,z=56)
    tell85(1140,612,'一份热能尺度　k T',mint,-2,685,47)
    with layer(opacity=cue(-2,.54,.51)):
        h0=172*300/m.GAP
        line(99,587-h0,99,587,mint,6)
        for u in [587-h0,587]:line(79,u,119,u,mint,5)
        tag(99,401,'k T',mint,117,z=41)


def s06():
    u=cue(4,.9);a=cue(3,.9);b=cue(5,.9);c=cue(6,.9)
    seat85(300,270,300,gold);tag(300,270,'上层',gold,260,z=46)
    seat85(300,590,300,mint);tag(300,590,'下层',mint,260,z=46)
    bracket(520,270,520,590,ice,4)
    tag(620,430,'能隙 Δ',ice,190,z=46)
    v=max(u,b)
    for j in range(2):
        if v>.02:
            arr(112,590-160*j,112,590-160*(j+v)+4,(blue,GRAPE)[j],9)
            tag(216,510-160*j,'ln 2 份',(blue,GRAPE)[j],190,v,40)
    tag(400,690,'一份 ＝ k 乘 300 K',gray,620,cue(1),40)
    tag(1160,180,'每爬 ln 2 份，权重减半',ice,780,a,48)
    for j,(w,q,k) in enumerate(((1,mint,a),(.5,blue,b),(.25,gold,c))):
        y=282+124*j
        box(800,y-38,560,76,GLASS,5,l=2,a=.25)
        if k>.01:box(800,y-38,560*w*k,76,q,5)
        tag(1450,y,('1','1/2','1/4')[j],q,160,k,56)
    tag(1160,650,'exp[−Δ / (kT)] ＝ 1/4',gold,780,c,56)
    tag(1160,724,'这个能隙是特意挑的',gray,700,cue(4),38)


def s07():
    top85('能隙固定　·　温度不断升高　·　各点都取平衡值')
    t=cue(2,1.92,.46)
    T=300*(1+t)
    therm(230,534,255,T,0,750,ticks=5,labels=False)
    tag(243,669,f'{T:.0f} K',ice,360,z=56)
    for j in range(2):
        y=503-183*j
        tag(557,y,'上层' if j else '下层',gold if j else mint,218,z=47)
        bar85(695,y,668*(m.site(T)[0] if j else 1),gold if j else mint,71)
    tag(1318,320,f'{m.site(T)[0]:.3f}',gold,289,z=53)
    tag(1445,503,'1',mint,140,z=49)
    tell85(930,658,'指数　−2 ln 2　→　−ln 2',ice,3,1082,49)
    tell85(927,735,'权重　0.25　→　0.50',gold,-2,1082,43)


def s08():
    top85('300 K　·　放大标尺　·　上层占整根的多少？')
    t=cue(2,2.28,.28)
    x=242+876*clamp(t/.69)
    y=281+204*clamp((t-.69)/.31)
    bar85(242,485,876,mint,79)
    tag(680,485,'下层　1',navy,716,z=49)
    bar85(x,y,219,gold,79)
    tag(x+109,y,'1 / 4',navy,208,z=45)
    a=cue(-2,.45,.28)
    line(1118,396,1337,396,gold,5,a)
    tell85(1225,316,'上层这一截',gold,-2,506,47)
    line(242,584,1337,584,ice,5,cue(-1,.48,.59))
    tell85(792,675,'分母用整根的长度',ice,-1,1308,50)


def s09():
    top85('缩短标尺　·　两行用同一把尺　·　都从零起')
    for j in range(2):
        y=330+255*j
        x=361
        a=cue(0 if not j else -3,.57,.58)
        with layer(opacity=a):
            tag(200,y,f'{(j+1)*300} K',ice,295,z=51)
            unit=153*(1+j)
            count=[5,3][j]
            for k in range(count):
                bar85(x+k*unit,y,unit-4,mint if k<count-1 else gold,83)
            tell85(742,y-89,['合计 1.25','合计 1.5'][j],ice,2 if not j else -2,706,45)
            tell85(1393,y,['1 / 5','1 / 3'][j],gold,4 if not j else -1,297,54)
    tell85(788,705,'金色长度 ÷ 全长 ＝ 上层概率',gold,-1,1486,47)


def s10():
    top85('回到 300 K　·　每一张卡按自己的能量分到权重')
    tag(799,265,'权重相加　1 ＋ 0.25 ＝ 1.25',ice,1443,z=51)
    tell85(801,370,'配分函数　q ＝ Σ exp[−ε / (k T)]',gold,2,1440,54)
    tell85(800,442,'ε　每个状态的能量',ice,2,1392,41)
    tell85(802,512,'逐个状态求和　·　每态的概率 ＝ 权重 / q',ice,-2,1489,46)
    v=cue(-2,.84,.46)
    with layer(opacity=v):
        for j in range(5):
            bar85(315+194*j,589,191,mint if j<4 else gold,62)
    tell85(795,706,'概率条　4 / 5 ＋ 1 / 5 ＝ 1',gold,-1,1288,55)


def s11():
    top85('改成 600 K　·　上层有三个同能态　·　下层不变')
    for j in range(3):
        x=477+j*320
        seat85(x,267,252,gold)
        tag(x,267,'0.5',gold,198,cue(4,.44+.36*j,.42),46)
    bar85(303,438,396,mint,76)
    tag(501,438,'1',navy,322,z=52)
    for j in range(3):
        x=703+200*j
        with layer(opacity=cue(-2,.7+.35*j,.53)):
            bar85(x,438,196,gold,76)
            tag(x+98,438,'0.5',navy,164,z=46)
    tell85(796,574,'q ＝ 1 ＋ 3 × 0.5 ＝ 2.5',ice,-2,1479,50)
    tell85(799,697,'上层占比　1.5 / 2.5 ＝ 60%',gold,-1,1428,53)

def s12():
    top85('600 K　·　上下各一态　·　同时把两种能量加上 Δ')
    v=cue(2,2.47,.26)
    a=.5**v
    for j in range(2):
        y=560-169*j
        q=gold if j else mint
        seat85(315,y-106*v,266,q)
        tag(315,y-106*v,f'{j+v:.2f} Δ',q,238,z=41)
        bar85(648,y,685*(.5 if j else 1),q,72,.2)
        bar85(648,y,685*(.5 if j else 1)*a,q,72)
        tag(1427,y,f'{a*(.5 if j else 1):.3f}',q,238,z=47)
    line(511,391-106*v,511,560-106*v,ice,5)
    tag(579,476-106*v,'Δ',ice,83,z=50)
    tag(1011,256,f'q ＝ {1.5*a:.3f}',ice,747,z=53)
    tell85(815,700,'共同移动　·　上层始终占 1 / 3',gold,-2,1377,50)


def s13():
    top85('两根都缩短到一半　·　分子分母一起变')
    for j in range(2):
        y=296+j*134
        tag(192,y,'上层' if not j else '总和',gold if not j else mint,261,z=46)
        tag(468,y,['0.5','1.5'][j],ice,198,z=51)
        tell85(809,y,'× 0.5',gold,2,321,52)
        tell85(1194,y,['＝ 0.25','＝ 0.75'][j],ice,2,389,53)
        line(693,y+49,932,y-49,red,6,cue(3,.47,.32))
    line(336,362,1366,362,SOFT85,3)
    tell85(801,548,'0.25 ÷ 0.75 ＝ 1 / 3',gold,-2,1328,50)
    tell85(800,682,'平均能量　Δ / 3 ＋ Δ ＝ 4 Δ / 3',mint,-1,1393,49)


def plot85(showSlope=False):
    top85('上下各一态　·　固定体积和能隙　·　按粒子计' if showSlope else '下层能量 0　·　上层能量 Δ　·　各一态')
    X=lambda t:233+758*(t-100)/650
    Y=lambda v:598-819*v
    tag(559,220,'平均能量 / Δ',ice,756,z=44)
    for j in [100,300,600,750]:
        x=X(j)
        line(x,598,x,609,ice,3)
        tag(x,646,str(j),ice,136,z=40)
    for v,s in [(0,'0'),(.2,'1/5'),(1/3,'1/3')]:
        line(225,Y(v),999,Y(v),gray,3)
        tag(143,Y(v),s,ice,136,z=39)
    line(232,608,232,270,ice,4)
    tag(619,722,'温度 / K',ice,453,z=41)
    z=1 if showSlope else cue(2,3.31,.39)
    for h in range(int(130*z)):
        t=100+h*5
        line(X(t),Y(m.site(t)[2]),X(t+5),Y(m.site(t+5)[2]),blue,6)
    for j,t in enumerate([300,600]):
        x,y=X(t),Y(m.site(t)[2])
        q=gold if not j else mint
        with layer(opacity=cue(1+j, .59,.35) if showSlope else cue(3+2*j,.51,.65)):
            line(x,598,x,y,q,3)
            dot(x,y,13,q)
        if showSlope:
            with layer(opacity=cue(2+j,1.11,.61)):
                f=lambda h:Y(m.site(t)[2]+h*m.site(t)[4]/m.GAP)
                line(X(t-120),f(-120),X(t+120),f(120),q,5)
    if not showSlope:
        tell85(1284,312,'平均能量',ice,0,502,49)
        tell85(1282,423,'上层概率 × Δ',gold,3,526,48)
        tell85(1286,563,'300 K　Δ / 5',gold,3,528,46)
        tell85(1286,669,'600 K　Δ / 3',mint,5,528,46)
    else:
        tell85(1261,271,'每粒子定容热容 / k',ice,1,563,45)
        tell85(1264,387,'＝ 斜率 × (Δ / k)',ice,-1,565,45)
        for j,t in enumerate([300,600]):
            tell85(1271,500+104*j,f'{t} K　{m.site(t)[4]:.3f}',mint if j else gold,-1,555,44)
        tell85(1262,707,'只做体积功',ice,4,565,43)


def s14():
    plot85()


def s15():
    plot85(True)


def sites85(weigh):
    top85('600 K　·　能量相加　·　权重相乘' if weigh else '600 K　·　两个独立定位粒子')
    for j in range(4):
        x=278+343*j
        a=cue([1,2,3,4][j],.73+j*.19,.43) if not weigh else 1
        left,right=j//2,j%2
        with layer(opacity=.18+.82*a):
            for k,v in enumerate((left,right)):
                xx=x-68+136*k
                for h in range(2):
                    y=438-125*h
                    q=gold if h else mint
                    box(xx-54,y-45,108,90,BACK85,9)
                    line(xx-43,y+31,xx+43,y+31,q,3)
                    if v==h:atom85(xx,y,22,q)
                tag(xx,224,'左' if k==0 else '右',ice,113,z=39)
            tag(x,527,'低高'[left]+'低高'[right],ice,293,z=45)
        if weigh:
            tell85(x,607,['1 × 1','1 × 0.5','0.5 × 1','0.5 × 0.5'][j],gold,[3,4,4,5][j],311,40)
            tell85(x,664,['＝ 1','＝ 0.5','＝ 0.5','＝ 0.25'][j],ice,[3,4,4,6][j],273,41)
    if weigh:tell85(790,733,'系统配分函数　Q ＝ 2.25 ＝ 1.5²',mint,-2,1398,44)
    else:tell85(803,672,'左边 2 种　×　右边 2 种　＝　4 种',mint,-1,1399,48)


def s16():
    sites85(False)


def s17():
    sites85(True)


def modes85(broken):
    """Weights are lengths, so each joint weight is an area."""
    k=300
    xs=((0,1,'1'),(1,.5,'0.5'),(1.5,.25,'0.25'))
    ys=((0,1,'1'),(1,.5,'0.5'))
    a=1 if broken else cue(3,.8)
    b=1 if broken else cue(5,1.1)
    x0,y0=230,236
    for p,w,s in xs:tag(x0+k*(p+w/2),y0-34,s,gold,160,a,46)
    for p,w,s in ys:tag(x0-54,y0+k*.95*(p+w/2),s,mint,100,a,46)
    line(x0,y0-8,x0+k*1.75,y0-8,gold,8,a);line(x0-8,y0,x0-8,y0+k*.95*1.5,mint,8,a)
    for i,(p,w,s) in enumerate(xs):
        for j,(q,h,t) in enumerate(ys):
            v=clamp(6*b-i-3*j)
            last=broken and i==2 and j==1
            z=cue(3,.8) if last else 0
            X,Y,W,H=x0+k*p,y0+k*.95*q,k*w-6,k*.95*h-6
            if v>.01:
                box(X,Y,W,H,(blue,GRAPE)[j] if not last else HOT,4,a=.85*v*(1-.7*z))
                if i<2:tag(X+W/2,Y+H/2,f'{w*h:g}',navy,W-4,v,(54,46)[i])
                else:tag(x0+k*1.75+68,Y+H/2,f'{w*h:g}',(blue,GRAPE)[j] if not last else HOT,140,v,40)
            if z>.02:
                line(X,Y,X+W,Y+H,red,6,z);line(X,Y+H,X+W,Y,red,6,z)


def s18():
    modes85(False)
    tag(1200,214,'横向一种运动',gold,620,cue(2),46)
    tag(1200,290,'竖向另一种运动',mint,620,cue(2),46)
    tag(1200,410,'能量相加，权重相乘',ice,620,cue(4),46)
    tag(1200,520,'六块面积合起来',blue,620,cue(5),46)
    tag(1200,620,'1.75 × 1.5 ＝ 2.625',gold,640,cue(7),56)
    tag(490,710,'每一块，是一种组合的权重',gray,700,cue(5),38)


def s19():
    modes85(True)
    a=cue(1)
    tag(1200,214,'横向　平动',gold,620,a,46)
    tag(1200,290,'竖向　转动',mint,620,a,46)
    tag(1200,410,'这种搭配不允许',HOT,620,cue(3),50)
    tag(1200,520,'长乘宽就多算了 0.125',ice,620,cue(4),46)
    tag(1200,630,'逐块相加 ＝ 2.5',gold,640,cue(5),58)
    tag(490,710,'只数允许的那几块',gray,700,cue(5),38)


def s20():
    aperture85(True)


def s21():
    top85('下一集　·　两种核自旋取向　·　能量视为相同')
    for j in range(2):
        for k in range(j+1):
            for h in range(2):
                x=396+j*730+(k-j*.5)*261
                y=445-153*h
                q=gold if h else mint
                with layer(opacity=cue(2,.82,.44) if k else 1):
                    seat85(x,y,217,q)
                    if j:arr(x,y+(1-2*k)*25,x,y-(1-2*k)*25,q,6)
        tell85(392+j*732,584,['q','2 q'][j],ice,3 if j else 0,386,55)
    arr(648,355,832,355,ice,5)
    closing_note()


def poster():
    for j in range(2):
        x=1040+304*j
        y=582
        therm(x,y,330,300+300*j,0,750,ticks=5,labels=False)
        tag(x,714,str(300+300*j)+' K',ice,247,z=48)
    tag(1201,167,'热平衡',mint,571,z=55)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
