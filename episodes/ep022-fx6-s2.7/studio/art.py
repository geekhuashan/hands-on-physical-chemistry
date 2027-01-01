"""Episode 022 · original animation. Render from the episode folder."""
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


def pistons(delta=0,free=None,move=True):
    for j,x in enumerate([246,668]):
        rise=free if j and free is not None else delta
        start=606-160*1.36
        v=1+(4*rise/300 if j and move else 0)
        load_piston(x,606,.85,v*1.6,100,bath=False)
        dash(x-143,start,x+143,start,g.sub)
        if j==0:
            y=start-8
            box(x-150,y-7,300,14,sheen(x-150,300),7)
            dot(x-151,y,15,colors()[2])
        number(x,189,f'{300+rise:.1f} K',q=colors()[j],w=326,size=37)
        tag(x,667,['锁住','恒压'][j],g.ink,270)


def ends():
    pistons(20,m.energy(1,20)[3])
    tag(450,729,'各 1 mol 理想双原子气体　·　右侧位移放大 4 倍',gray,832,z=30)


def s01():
    ends()
    tag(1208,206,'起初都是 300 K',mint,617,z=41)
    tag(1208,337,'各吸热 415.5 J',gold,608,z=57)
    tag(1208,475,'320 K　和　314.3 K',ice,618,z=45)
    tag(1208,612,'为什么右边少升约 5.7 K？',blue,648,cue(3),39)


def s02():
    if g.T < g.playing[3][0]:
        ends()
        tag(1208,311,'右侧少升约 5.7 K',gold,622,z=50)
        tag(1208,467,'跟砝码有关系吗？',ice,629,cue(2),43)
    else:
        pistons(20)
        tag(450,729,'各 1 mol 理想双原子气体　·　右侧位移放大 4 倍',gray,832,z=30)
        tag(1208,265,'换个问法',mint,585,z=40)
        tag(1208,399,'都升 20 K',gold,585,z=58)
        tag(1208,537,'各需要多少热？',ice,627,cue(-1),47)


def s03():
    pistons()
    for x in [245,667]:
        tag(x,733,'1 mol',mint,196)
    tag(1209,220,'同一种理想双原子气体',ice,630,z=41)
    tag(1209,340,'初温、体积、气量相同',mint,631,cue(3),39)
    tag(1209,449,'无相变　·　只有体积功',gold,621,cue(5),38)
    with layer(opacity=cue(2)):
        box(910,537,590,153,PAPER,10)
        tag(1207,585,'§2.7　上册第 87 页',navy,546,z=32)
        tag(1207,644,'热容',navy,520,z=41)


def s04():
    b,c,r,p=colors()
    a=during(1,3)
    therm(209,572,301,300+a,300,302,r,2)
    blocks(358,366,5,b,a,80,97,11)
    tag(573,284,'这一格要多少热？',g.ink,493,cue(2))
    tag(557,578,'J/K',b,249,cue(5),49)
    side('这里从 300 K 升到 301 K',4,3,extra='温差 1 K')


def s05():
    b,c,r,p=colors()
    compare([('1 mol，定容升 1 K','20.775 J',.5,b,0),
             ('2 mol，定容升 1 K','41.550 J',1,c,0)],'同一种气体，取本集数据',gap=184)
    side('先固定温升，再问气量',2,5)


def s06():
    pistons(20*during(3,4))
    tag(247,737,'Cᵥ',blue,179,cue(2),35)
    tag(672,737,'Cₚ',mint,179,cue(5),35)
    side('右侧位移放大 4 倍',2,4,extra='忽略振动，理想双原子气体')


def s07():
    b,c,r,p=colors()
    load_piston(402,645,1.07,1.46,100,bath=False)
    box(198,372,408,19,sheen(198,408),8)
    dot(200,381,20,r)
    for j in range(3):flow(337+j*66,569,337+j*66,439,c,cue(2))
    dash(573,382,781,382,r)
    tag(684,338,'锁销',r,178,cue(1))
    side('有力，位移为零',3,5)


def s08():
    b,c,r,p=colors()
    a=20.775*during(1,3)
    compare([('吸热量',f'{a:.3f} J',a/20.775,b,0),('内能增加',f'{a:.3f} J',a/20.775,c,0)],'目标升温 1 K　·　1 mol 理想双原子气体',gap=180)
    side('不做其他功',2,5)


def s09():
    b,c,r,p=colors()
    count=20*during(1,2)
    for j in range(4):
        blocks(160,215+82*j,5,b,(count-5*j)/5,111,70,11)
    number(456,626,f'{m.CV*count:.1f} J',q=c)
    tag(456,708,'每格 20.775 J',g.sub,521)
    side('一共二十格',2,4)


def s10():
    pistons(20*during(1,4))
    side('同升 20 K　·　位移放大 4 倍',4,5,extra='两边 ΔU 都是 415.5 J')


def s11():
    t=during(1,2)
    pistons(20*t)
    if t>.12:flow(833,388,833,388-58*t,gold,1.)
    tag(813,287,'上移',gold,149,cue(2),28)
    side('位移放大 4 倍',2,4)


def s12():
    b,c,r,p=colors()
    entries([('初态','pV₁ = nRT₁',b,2),('终态','pV₂ = nRT₂',c,2),('两式相减','pΔV = nRΔT',r,3)])
    side('R ≈ 8.31 J/(mol·K)',3,5,extra='1 mol 理想气体，恒压升温')


def s13():
    b,c,r,p=colors()
    ledger([('内能增加',415.5,c,0),('向外做功',166.2,r,0),('定压总吸热',581.7,b,0)],full=581.7,unit="J")
    side('相同的温升',1,4)


def s14():
    b,c,r,p=colors()
    entries([('焓变','ΔU + pΔV',c,1),('供热','581.7 J',b,3),('每升一度','581.7 ÷ 20',r,4)])
    side('恒压下核对',3,5)


def energy_plot(x,reverse=False):
    b,c,r,p=colors()
    xy=graph(182,584,587,322,[(j,str(j)) for j in (0,5,10,15,20)],[(0,'0'),(415.5,'415.5'),(581.7,'581.7')],'温升 / K','吸热 / J',0,21,0,615)
    for j,(cp,q) in enumerate([(m.CV,b),(m.CP,c)]):
        curve(xy,lambda d:cp*d,0,20,q,5)
        endx=x/cp if reverse else x
        endy=x if reverse else cp*x
        guides(xy,endx,endy,q)
    tag(395,708,'定容 Cᵥ',b,214,z=34)
    tag(633,708,'定压 Cₚ',c,211,z=34)
    tag(642,290,'定压',c,135,z=30)
    tag(667,502,'定容',b,144,z=30)
    if reverse:
        Y=xy(0,415.5)[1]
        line(*xy(0,415.5),*xy(20,415.5),r,3)
        tag(583,211,'共同吸热 415.5 J',r,446,z=31)
        tag(xy(415.5/m.CP,0)[0]-76,Y-52,'14.3 K',c,164,z=31)
        tag(xy(20,0)[0]+33,Y+58,'20 K',b,115,z=30)



def s15():
    energy_plot(20*during(1,4))
    side('定量理想双原子气体',1,5)


def s16():
    b,c,r,p=colors()
    compare([('1 mol，热容差','8.31 J/K',.5,c,0),('2 mol，热容差','16.62 J/K',1,b,0)],'理想气体',gap=167)
    side('整份和每摩尔',3,5)


def s17():
    energy_plot(415.5,True)
    side('定量理想双原子气体',0,5,extra='相同初温 300 K')


def s18():
    ends()
    tag(1208,224,'定压吸热 415.5 J',ice,618,z=43)
    box(905,324,596,51,gold,6)
    box(905,324,596*5/7,51,mint,6)
    tag(1208,456,'内能增加约 296.8 J',mint,613,z=42)
    tag(1208,552,'对外做功约 118.7 J',gold,615,z=42)
    tag(1208,673,'同一热源 ≠ 吸热相同',ice,622,cue(-2),33)


def s19():
    a=during(1,2)
    x=420
    ellipse(x,464,201+a*80,144+a*67,TEAL,a=.56)
    ellipse(x,464,201+a*80,144+a*67,GLASS,5+6*a)
    gas(255,347,321,217,22,r=8)
    for j in range(8):
        t=pi*j/4
        v=cos(t);w=sin(t)
        flow(x+(191+a*80)*v,464+(134+a*67)*w,x+(250+a*80)*v,464+(193+a*67)*w,gold,cue(2))
    side('气袋的边界有弹性',2,4)


def s20():
    b,c,r,p=colors()
    xy=graph(181,579,598,316,[],[(0,'0')],'温度（示意）','给定条件下的热容',0,1,0,1)
    fn=lambda x:.42+.17*x+.27*x*x
    n=3+int(23*during(2,5))
    for i in range(n):
        X,Y=xy(i/n,fn((i+.5)/n))
        box(X,Y,598/n-2,579-Y,b,a=.35)
    curve(xy,fn,0,1,c,5)
    tag(374,676,'逐段算热，再相加',c,432,cue(4))
    side('温区变宽时',2,5)


def s21():
    if g.T < g.playing[4][0]:
        ends()
        tag(1208,231,'都吸热 415.5 J',gold,621,z=44)
        tag(1208,355,'右边还得推起砝码',ice,629,cue(2),48)
        tag(1208,496,'内能增加少，温升也小',mint,630,cue(3),41)
        tag(1208,632,'定压　·　理想气体',gray,580,z=34)
    else:
        t=during(5,-1)
        pump(1179,578,.81,1-.45*t,t)
        tag(440,260,'下一集　·　压打气筒',mint,686,z=45)
        tag(440,402,'来不及传热',ice,646,cue(-2),43)
        tag(440,523,'怎么还会升温？',gold,647,cue(-1),52)
        closing_note()


def poster():
    with layer(303,73,1):
        load_piston(735,641,.93,1.50,100,bath=False,temp='定容')
        line(582,410,898,410,gold,15)
        load_piston(1072,641,.93,1.90,100,bath=False,temp='定压')
        dash(915,418,1236,418,mint,3)
        flow(1214,418,1214,358,gold)
    tag(1191,246,'同样吸热 415.5 J',mint,515,z=43)
    tag(1191,309,'右侧位移放大 4 倍',ice,498,z=30)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
