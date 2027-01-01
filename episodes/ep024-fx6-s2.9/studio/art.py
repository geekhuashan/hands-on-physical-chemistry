"""Episode 024 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import gasboard
import thermal
import model as m

PAPER_SHOTS = set()


def graph(*a,fs=30,**k):
    """Shared axes, with tick labels large enough to read on a phone."""
    return gasboard.graph(*a,fs=max(30,fs),**k)


def therm(x,y,h,level,lo=0,hi=100,q=None,ticks=5,labels=True):
    """Shared thermometer, with larger tick labels."""
    thermal.therm(x,y,h,level,lo,hi,q,ticks,False)
    for k in range(ticks+1) if labels else ():
        txt(x+48,y-h*k/ticks,f'{mix(lo,hi,k/ticks):g}',30,g.sub,-1)


def fridge(x,y,s=1,cold='277 K',warm='298 K',power=1):
    """Shared refrigerator, with larger names on it."""
    thermal.fridge(x,y,s,cold,'',power)
    with layer(x,y,s):
        box(-88,-80,176,53,navy,17)
        tag(0,-53,'压缩机',ice,166,z=min(34/s,46))
        if warm:txt(176,-388,warm,min(34/s,46),colors()[2],-1)


def yog(x,y,s=1):
    with layer(x,y,s):
        ellipse(0,0,103,15,navy,a=.31)
        poly([(-111,-203),(111,-203),(84,-5),(-84,-5)],grad(-111,0,111,0,'7cabad','fcffe6','c9e9e0','6e9ca5'))
        box(-119,-210,238,24,grad(0,-210,0,-186,'d6eff5','307ba2'),8)
        for i in [-1,1]:
            dot(27*i,-89,31,'be544e')
            ellipse(21*i,-132,21,9,'569857')
        line(-79,-41,79,-41,TEAL,5)


def start_fridge(show=False):
    fridge(384,642,1.02)
    tag(415,716,'可逆制冷　·　两端恒温',gray,646,z=35)
    tag(1210,224,'从 277 K 向 298 K 搬热',ice,641,z=39)
    tag(1210,354,'冷端交出 2770 J',blue,638,z=50)
    tag(1210,471,'最低输入 210 J',gold,639,z=51)
    if show:
        tag(1210,609,'热原本就来自冷端',mint,615,z=43)
    else:
        tag(1210,609,'一份电搬走十几份热？',mint,615,cue(3),41)


def twice(y,lo,hi,q,lab,a,b0):
    """A volume bar that doubles; lengths are to the same scale."""
    k=210
    tag(1210,y-58,lab,q,600,a,38)
    box(960,y-24,k*lo,48,q,5,a=.45*a)
    if b0>.01:box(960,y-24,k*mix(lo,hi,b0),48,q,5,a=.9)
    dash(960+k*lo,y-34,960+k*lo,y+34,ice,3,a)


def s01():
    start_fridge()


def s02():
    for x,tc in [(243,277),(657,274)]:
        fridge(x,548,.64,f'{tc} K')
        tag(x,607,f'{tc} K',blue,262,z=32)
        tag(x,682,('210 J' if tc==277 else '约 243 J'),gold,356,z=43)
    tag(1202,240,'热端都是 298 K',ice,613,z=40)
    tag(1202,364,'都要搬走 2770 J',mint,625,z=47)
    tag(1202,494,'最低功多约 33 J',gold,620,cue(3,.38,.46),47)
    tag(1202,621,'理想可逆　·　为什么？',gray,602,1,36)


def s03():
    fridge(398,631,1.)
    tag(410,716,'固定冷负荷　·　酸奶示意',gray,673,z=31)
    tag(1208,219,'可逆制冷机',mint,622,z=44)
    tag(1208,334,'298 K　和　277 K',ice,624,cue(2),46)
    tag(1208,451,'冷端送出 2770 J',blue,630,cue(-2),44)
    with layer(opacity=cue(2)):
        box(913,539,590,151,PAPER,12)
        tag(1208,590,'§2.9　上册第 95–100 页',navy,544,z=32)
        tag(1208,648,'卡诺循环',navy,539,z=39)


def circuit(qin='',work='',out='',a=1,b=1,c=1):
    blueq,green,warm,p=colors()
    tank(165,416,176,117,blueq,'冷端')
    tank(761,416,177,117,warm,'热端')
    dot(463,416,97,green,a=.13)
    dot(463,416,97,green,4)
    tag(463,416,'工质',green,146)
    flow(260,416,361,416,blueq,a,5,2)
    flow(567,416,666,416,warm,c,5,2)
    flow(463,634,463,531,p,b,5,2)
    tag(287,297,qin,blueq,297,a)
    tag(626,297,out,warm,297,c)
    tag(457,687,work,p,490,b)


def s04():
    b,c,r,p=colors()
    dot(450,412,180,c,5)
    t=during(1,4)*2*pi
    path([(450+180*sin(t*j/100),412-180*cos(t*j/100)) for j in range(101)],b,8)
    point(450+180*sin(t),412-180*cos(t),r,15)
    tag(448,412,'工质走一圈',c,277,z=34)
    tag(451,679,'状态复原',r,348,cue(4))
    side('先看一整个周期',2,5)


def s05():
    circuit('吸热 Qc','输入功 W','放热 Qh',cue(1),cue(2),cue(4))
    side('第一定律',4,5)


def s06():
    circuit('2770 J','要做多少功？','？',cue(2),cue(3),cue(3))
    side('收支里有两个未知量',1,4)


def cycle(number,reverse=False,finished=False):
    b,c,r,p=colors()
    colors4=[r,p,b,c]
    xy=graph(147,608,653,383,[(1,'1'),(2,'2')],[(.5,'0.5'),(1,'1')],'相对体积 V/V₁','相对压强 p/p₁',.85,2.53,.29,1.12,fs=22)
    coord=lambda i,t:xy(*m.coordinate(i,t))
    pts=[coord(i,j/50)for i in range(4) for j in range(51)]
    t=during(1 if number!=1 else 3,-2)
    if reverse:
        t=(during(3,3)+during(4,5)+during(6,6)+during(7,7))/4
    elif number==4:
        t=1 if finished else during(1,5)
    if number==4 or reverse:poly(pts,c,a=.24)
    for i in range(4):
        q=colors4[i]
        path(pts[i*51:(i+1)*51],q,3,.41 if reverse or i>=number else .98)
        if reverse:
            u=clamp(t*4-(3-i))
        else:
            u=1 if i<number-1 else t if i==number-1 else 0
        if u>0:
            along=lambda k:coord(i,1-k if reverse else k)
            path([along(u*j/51) for j in range(52)],q,5)
            if u>.33:arr(*along(u*.45),*along(u*.64),q,4)
            point(*along(u),q,8)
        X,Y=coord(i,0)
        dx,dy=[(0,-34),(30,-29),(31,15),(-34,14)][i]
        tag(X+dx,Y+dy,'ABCD'[i],g.ink,70,z=32)
    tag(429,714,'A、B、C、D　对应状态 1、2、3、4',g.sub,697,z=27)


def machinery(reverse):
    tag(1207,173,'图 2.7　逆向制冷' if reverse else '图 2.7　正向热机',mint,597,z=37)
    tank(1203,276,464,80,gold,'热端　298 K')
    tank(1203,597,464,80,blue,'冷端　277 K')
    dot(1203,438,49,mint,a=.2)
    dot(1203,438,49,mint,4)
    tag(1203,438,'工质',mint,100,z=30)
    for a,b,q in [(321,382,gold),(494,552,blue)]:
        flow(1203,b if reverse else a,1203,a if reverse else b,q,1,4,1)
    flow(1457 if reverse else 1260,438,1260 if reverse else 1457,438,ice,1,5,2)
    tag(1079,351,'放热' if reverse else '吸热',gold,152,z=30)
    tag(1079,527,'吸热' if reverse else '放热',blue,152,z=30)
    tag(1369,397,'输入功' if reverse else '输出功',ice,182,z=32)
    caption='反向　外界输入净功' if reverse else '净输出功 = 面积 × p₁V₁'
    tag(1206,702,caption,ice,614,z=35)


def s07():
    cycle(1)
    side('正向卡诺循环',3,4)


def s08():
    cycle(2)
    side('热源已经移开',1,5)


def s09():
    cycle(3)
    side('压缩，温度不变',1,4)


def s10():
    cycle(4)
    machinery(False)


def s11():
    back=g.T>=g.playing[2][0]
    cycle(4,back,True)
    machinery(back)


def s12():
    b,c,r,p=colors()
    cycle(4,False,True)
    u=cue(5,.8);v=cue(6,.8)
    twice(286,1,2,r,'高温膨胀　A 到 B',cue(2),u)
    twice(446,1.2,2.4,b,'低温压缩　C 回 D',cue(3),v)
    tag(1480,286,'2 倍',r,130,cue(7),44)
    tag(1526,446,'2 倍',b,100,cue(7),44)
    tag(1210,574,'Qh / Th ＝ Qc / Tc',gold,620,cue(9),58)
    tag(1210,674,'以后讲熵，还会碰到',g.ink,600,cue(11),38)


def s13():
    b,c,r,p=colors()
    k=1.18
    for x,T,q,name,a,when in ((140,277,b,'冷端　277 K',cue(1),2),(540,298,r,'热端　298 K',cue(4),5)):
        h=T*k
        box(x,620-h,220,h,q,4,l=3,a=.35+.65*a)
        u=cue(when,.9)
        for j in range(20):
            yy=620-h*(j+1)/20
            if u>j/20:box(x+3,yy+2,214,h/20-3,q,2,a=.72)
        tag(x+110,672,name,q,320,max(.4,a),42)
        arr(x+6,620-h-24,x+214,620-h-24,g.ink,4) if u>.5 else None
        tag(x+110,620-h-56,'10 J/K',g.ink,220,u,40)
    dash(360,620-277*k,540,620-277*k,g.sub,2)
    tag(1210,230,'每 1 K 摊到的热一样多',ice,600,cue(3),42)
    tag(1210,352,'2770 ÷ 277 ＝ 10',b,600,cue(3),54)
    tag(1210,476,'10 × 298 ＝ 2980 J',r,600,cue(7),54)
    tag(1210,620,'面积就是热量',mint,560,cue(7),44)


def s14():
    b,c,r,p=colors()
    ledger([('热端收到',2980,r,0),('冷端交出',2770,b,0),('外界输入',210,c,0)],unit='J',full=2980)
    side('可逆循环　·　两笔热量之差',3,5)


def s15():
    b,c,r,p=colors()
    a=during(1,2)
    for j in range(14):
        f=clamp(m.fridge_cost()[2]*a-j)
        X=134+(j%7)*95;Y=293+(j//7)*103
        box(X,Y,84,88,b,6,2,.56)
        if f:box(X,Y,84*f,88,b,6)
    tag(449,214,'每格 210 J',g.ink,371)
    tag(447,594,'相当于约 13.2 格',c,574,cue(3,.3,.4),38)
    side('理想可逆　·　制冷系数无单位',2,3)


def s16():
    engine=g.playing[2][0]<=g.T<g.playing[4][0]
    if engine:
        with layer(x=-748):
            machinery(False)
    else:
        circuit('2770 J','输入 210 J','2980 J',1,1,1)
    tag(1213,208,'同一对热源　·　可逆',mint,603,z=36)
    tag(1213,330,'制冷　2770 ÷ 210 ≈ 13.2',blue,642,z=39)
    tag(1213,457,'热机　210 ÷ 2980 ≈ 7.0%',ice,647,cue(3,.35,.36),39)
    tag(1213,584,'供暖　2980 ÷ 210 ≈ 14.2',gold,648,cue(5),39)


def s17():
    b,c,r,p=colors()
    T=277-3*during(3,3)
    for x,y,k,q in [(261,417,T,b),(666,417,298,r)]:
        therm(x-33,570,290,k,270,300,q,3)
        number(x,665,f'{k:.0f} K',q=q,size=40)
    tag(455,192,f'相差 {298-T:.0f} K',g.ink,452,z=41)
    tag(1212,263,'只调冷端',mint,619,z=41)
    tag(1212,410,'277 K → 274 K',blue,619,cue(3),56)
    tag(1212,550,'温差　21 K → 24 K',gold,619,cue(5),46)


def s18():
    b,c,r,p=colors()
    xy=graph(165,591,615,308,[(0,'0'),(1400,'1400'),(2770,'2770')],[(0,'0'),(100,'100'),(210,'210'),(243,'243')],'从冷端搬走的热 / J','最低功 / J',0,2960,0,263)
    for j,tc in enumerate([277,274]):
        val=m.fridge_cost(tc)[0]
        q=[b,r][j]
        curve(xy,lambda x:x*val/2770,0,2770*(1 if not j else during(1,1)),q,5)
        tag(390+j*272,211,f'{tc} K',q,205)
    X,Y=xy(2770,210)
    y1=xy(2770,m.fridge_cost(274)[0])[1]
    for fy in (Y,y1):
        line(X,fy,X+48,fy,ice,3,cue(6,.35,.35))
    line(X+48,Y,X+48,y1,ice,5,cue(6,.35,.35))
    tag(1211,195,'可逆下限　·　热端 298 K',mint,630,z=36)
    tag(1211,320,'2770 × 24 ÷ 274',gold,619,cue(2,.36,.43),51)
    tag(1211,424,'≈ 243 J',gold,618,cue(5,.36,.43),54)
    tag(1211,540,'比 210 J 多约 33 J',ice,608,cue(6,.36,.43),43)
    tag(1211,653,'制冷系数约 11.4',blue,618,cue(7,.36,.43),40)


def s19():
    fridge(390,655,1.01)
    tag(423,715,'温度均为理想热源的设定值',g.sub,660,cue(3))
    side('耗电还受多种因素影响',1,4)


def s20():
    fridge(395,645,1.03)
    flow(127,424,292,424,gold,cue(-2))
    tag(429,714,'开门会增加冷负荷',gold,608,cue(-2),36)
    side('先比冷端的总负荷',3,4)


def s21():
    if g.T<g.playing[3][0]:
        start_fridge(True)
    else:
        throttle(1193,416,.89,cue(4))
        tag(443,238,'下一集　·　让气体节流',mint,720,z=43)
        tag(443,373,'同样穿过细孔',ice,709,cue(4),48)
        tag(443,522,'怎么有的冷，有的热？',gold,721,cue(5),48)
        closing_note()


def poster():
    fridge(1126,783,1.15)
    tag(1188,240,'搬走 2770 J',ice,530,z=42)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
