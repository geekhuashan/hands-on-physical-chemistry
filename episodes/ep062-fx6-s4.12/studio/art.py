"""Episode 062 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def dial62(x,y,r,q,f,high=4):
    # Unit scale is common to the two instruments.
    ellipse(x,y,r,r,GLASS,0,.08)
    ellipse(x,y,r,r,q,4,.8)
    for j in range(21):
        t=(.75+1.5*j/20)*pi
        dx,dy=cos(t),sin(t)
        u=.77 if not j%5 else .84
        line(x+u*r*dx,y+u*r*dy,x+.94*r*dx,y+.94*r*dy,q,4)
    t=(.75+1.5*f/high)*pi
    arr(x,y,x+.72*r*cos(t),y+.72*r*sin(t),q,7)
    dot(x,y,14,q)
    tag(x,y+.49*r,str(high)+' 满量程',ice,1.35*r,z=r*.18)


def two62(last):
    q=m.solvent(.98,.975)
    tag(802,145,'模型甲　·　298 K　·　水的活度因子 ≈ 0.995',ice,1460,z=47)
    for i,x in enumerate([423,1177]):
        c=[blue,gold][i]
        tag(x,242,['理想混合','给定活度'][i],c,649,z=48)
        f=q[5-i]
        dial62(x,437,146,c,f)
        tag(x,638,f'{f:.2f} MPa',c,631,z=59)
    tag(805,722,'偏摩尔体积均取 18 cm³/mol　·　压差比约 1.25' if last else '止住过膜净流　·　两次估计差多少？',ice,1471,z=42)


def s01():
    two62(False)


def s02():
    tag(805,155,'模型甲　·　糖浆　·　298 K',ice,1400,z=47)
    box(121,228,867,352,GLASS,13,5)
    box(132,254,845,315,blue,4,a=.16)
    for j in range(50):
        x=181+83*(j%10)+4*cos(g.T+j)
        y=294+60*(j//10)+3*sin(g.T+j)
        if j==26:
            box(x-23,y-23,46,46,gold,8)
        else:
            dot(x,y,18,blue)
    box(1073,224,431,366,PAPER,15)
    for i,t in enumerate(['上册 §4.12','渗透因子和','超额函数','273–276 页']):
        tag(1288,293+76*i,t,navy if i in [0,3] else TEAL,380,z=44)
    tag(534,628,'49 份水　·　1 份糖',mint,831,z=40)
    tag(807,716,'水的摩尔分数 0.98　　假设水活度 0.975',ice,1458,cue(3,.42,.52),49)


def s03():
    tag(800,152,'同温同压下的纯水作参照　·　模型甲',ice,1471,z=48)
    for i,t in enumerate(['水活度','水的摩尔分数']):
        q=[gold,blue][i]
        y=286+130*i
        f=[.975,.98][i]
        tag(290,y,t,q,471,z=45)
        bar(541,y-22,705,44,f,q)
        tag(1384,y,str(f),q,244,z=49)
    tag(803,562,'活度因子　γ ＝ 0.975 / 0.98 ≈ 0.995',ice,1371,cue(3,.39,.49),59)
    tag(803,695,'比 1 小约 0.51%',mint,1440,cue(-1,.47,.61),48)


def membrane62(msg,f,target,show=True):
    tag(801,145,msg,ice,1470,z=48)
    for i,x in enumerate([414,1186]):
        q=blue if not i else gold
        h=315+(34*f/target if i else 0)
        tag(x,234,['纯水','糖浆'][i],q,499,z=45)
        box(x-181,h,362,593-h,GLASS,13,a=.21)
        box(x-17,270,34,h-258,ice,5)
        box(x-185,h,370,24,sheen(x-185,370),7)
        if i and f>.01:
            arr(x+98,260,x+98,h-5,q,6)
        for j in range(15):
            X=x-143+71*(j%5)+6*sin(j+g.T)
            Y=h+58+(j//5)*(484-h)*.5+4*cos(j+g.T)
            if i and j in (1,8,12):
                box(X-15,Y-15,30,30,gold,5)
            else:
                dot(X,Y,13,blue)
    box(585,448,430,100,GLASS,6,a=.20)
    for i in range(8):
        box(791,441+i*14,18,10,mint,4)
    for i in range(2):
        d=1 if not i else -1
        dot(800+d*((131*g.T+138*i)%334-167),472+50*i,12,blue)
    if show:
        if f<target-.001:
            arr(627,362,969,362,mint,9)
            tag(800,294,'水的净流向',mint,413,z=40)
        else:
            tag(801,317,'仍双向交换',ice,401,z=41)
            tag(801,392,'净流为零',mint,400,z=43)
            tag(802,233,'水的化学势相等',mint,457,z=37)
    tag(801,604,'膜只让水过　·　粒子示意',ice,880,z=36)
    tag(805,699,f'右侧压强 − 左侧压强 ＝ {f:.2f} MPa',gold,1464,z=50)


def s04():
    membrane62('模型甲　·　同温　·　膜两侧起初等压',0,3.485,cue(-2,.4,.55)>.2)


def s05():
    tag(803,145,'模型甲　·　同一杯糖浆　·　两个问题',ice,1451,z=46)
    with layer(402,384,1,-.72):
        box(-158,-130,316,278,GLASS,21,6)
        box(-148,-70,296,208,gold,12,a=.57)
    for j in range(3):
        y=380+77*((g.T*.46+j)%3)
        droplet(588,y,18,gold)
    tag(403,693,'流得慢　·　黏度大',gold,667,z=48)
    dial62(1151,403,174,blue,2+1.47*sin(.59*g.T))
    tag(1154,693,'平衡压差　·　多少 MPa？',blue,712,cue(-2),45)


def s06():
    q=m.solvent(.98,.975)
    f=q[5]*cue(3,2.35,2.55)
    if round(f,2)==round(q[5],2):
        f=q[5]
    tag(800,148,'模型甲　·　右侧加压　·　水的偏摩尔体积近似不变',ice,1480,z=45)
    tag(804,247,f'两种估计共用压差　{f:.2f} MPa',gold,1451,z=51)
    for i,c in enumerate([blue,gold]):
        y=391+182*i
        tag(305,y,['理想混合','给定活度'][i],c,449,z=45)
        if i and cue(-3,.44,.57)<.1:
            continue
        bar(565,y-24,536,48,f/q[5-i],c)
        line(1101,y-48,1101,y+48,ice,4)
        if f<q[5-i]-.001:
            arr(1202,y,1467,y,mint,9)
            tag(1336,y+63,'净流向糖浆',mint,379,z=39)
        else:
            tag(1338,y,'净流为零',mint,394,z=45)
    tag(807,713,'每条填到白线　·　对应预测恰好平衡',ice,1454,z=42)


def s07():
    q=m.solvent(.98,.975)
    f=mix(q[5],q[4],cue(2,1.85,2.04))
    membrane62('模型甲　·　按给定活度计算',q[4] if round(f,2)==round(q[4],2) else f,q[4])


def drop62(k):
    q=m.solvent(.98,.975)
    tag(806,149,'模型甲　·　同温同压　·　水相对纯水的化学势差',ice,1489,z=45)
    line(203,292,1470,292,ice,4)
    tag(804,234,'纯水　0 J/mol',ice,821,z=41)
    for i,x in enumerate([455,1113][:1 if k==0 else 2]):
        c=[blue,gold][i]
        v=q[3-i]*(1 if k and not i else cue(2 if k else -1,2.01,2.31))
        h=-v*4.36
        box(x-200,292,400,h,c,0,a=.48)
        tag(x,293+h+48,f'{v:.2f} J/mol'.replace('-','−'),c,596,z=51)
        if h>95:
            tag(x,385,['理想混合','给定活度'][i],ice,366,z=44)
    if k==0:
        tag(1131,429,'理想估计',blue,542,z=47)
        tag(1131,534,'RT ln 0.98',ice,591,z=56)
    elif k==1 and cue(-2)>.1:
        dash(650,510,911,510,blue,3)
        bracket(805,510,805,566,mint,5)
    tag(800,712,['水的摩尔分数　0.98','多降约 12.7 J/mol　·　跟 50.05 J/mol 比','降幅之比　62.7 / 50.1 ≈ 1.25'][k],mint,1473,cue(-2,.4,.61) if k else 1,44)


def s08():
    drop62(0)


def s09():
    drop62(1)


def s10():
    tag(800,146,'模型甲　·　两个降幅相除　·　同一温度',ice,1468,z=46)
    for i,t in enumerate(['−RT ln 0.975','−RT ln 0.98']):
        tag(806,300+153*i,t,[gold,blue][i],939,z=62)
    line(489,379,1111,379,ice,4)
    tag(798,575,'＝ ln 0.975 / ln 0.98 ≈ 1.253',mint,1453,cue(3,.41,.51),60)
    tag(801,701,'式（4.104）与（4.105）　·　渗透因子 φ',ice,1438,cue(-1,.43,.61),45)


def s11():
    tag(802,152,'模型甲　·　同一对输入　·　0.975 与 0.98',ice,1444,z=50)
    for i,x in enumerate([422,1179]):
        q=[blue,gold][i]
        tag(x,288,['活度因子 γ','渗透因子 φ'][i],q,627,z=49)
        tag(x,406,['0.975 / 0.98','ln 0.975 / ln 0.98'][i],ice,699,z=49)
        tag(x,536,['≈ 0.995','≈ 1.253'][i],q,665,1 if not i else cue(2),61)
    tag(805,697,'比值的分母　−ln 0.98 ≈ 0.0202',mint,1454,cue(-2),46)


def volume62(full):
    p=m.solvent(.98,.975)[4]
    f=p*cue(3,2.44,2.65) if full else 1.45+.52*during(1,3)
    tag(801,146,'模型甲　·　同温、同组成　·　给糖浆加压',ice,1445,z=47)
    tag(492,236,'水的偏摩尔体积　cm³/mol',ice,856,z=42)
    line(218,583,882,583,ice,3)
    line(218,583,218,274,ice,3)
    dash(218,331,883,331,blue,3)
    tag(155,331,'18',blue,102,z=42)
    box(218,331,f*175,252,blue,0,a=.42)
    if not full:
        box(218+f*175,331,39,252,gold,0,a=.78)
        tag(522,681,'压差　MPa →',ice,822,z=41)
    else:
        if f>.42:
            tag(218+f*175,633,f'{f:.2f}',blue,258,z=41)
        tag(542,704,'压差　MPa →',ice,816,z=41)
    tag(171,602,'0',ice,76,z=35)
    tag(1225,320,'抬升的化学势',ice,629,z=45)
    tag(1225,435,f'{f*18:.1f} J/mol' if full else '看黄色窄条',mint if full else gold,601,z=51)
    tag(1225,565,'由未取整的数计算' if full else '条高 × 这步压差',ice,613,z=44)


def s12():
    volume62(False)


def s13():
    volume62(True)


def s14():
    q=m.solvent(.95,.93)
    membrane62('模型乙　·　298 K　·　水的摩尔分数 0.95　·　活度 0.93',m.solvent(.98,.975)[4],q[4])


def s15():
    q=m.solvent(.95,.93)
    p=mix(m.solvent(.98,.975)[4],q[4],cue(2,2.8,3.05))
    tag(806,146,'模型乙　·　右侧水相对左侧的化学势差　J/mol',ice,1489,z=42)
    xy=graph(228,604,820,362,[(u,str(u)) for u in range(0,11,2)],[(u,str(u).replace('-','−')) for u in range(-180,61,60)],xf=10.5,yi=-185,yf=68,fs=34)
    for i,c in enumerate([gold,blue]):
        if not i or cue(-2,.56,.8)>.1:
            f=lambda z:q[i+2]+18*z
            curve(xy,f,0,10.4,c,6)
            point(*xy(q[4+i],0),c,12)
            if not i:
                dash(*xy(p,-185),*xy(p,0),c,3)
                point(*xy(p,f(p)),ice,8)
            tag(1288,263+162*i,['给定活度平衡','理想混合平衡'][i],c,440,z=42)
            tag(1288,333+162*i,f'{q[i+4]:.2f} MPa',c,438,z=50)
    tag(624,714,f'当前压差　{p:.2f} MPa →',ice,894,z=43)
    tag(1266,645,'过零点时',ice,443,z=40)
    tag(1266,711,'净流停止',mint,449,z=44)


def s16():
    tag(803,149,'回到模型甲　·　从水到整杯',ice,1482,z=48)
    box(177,244,532,332,GLASS,14,5)
    box(184,284,518,284,blue,12,a=.16)
    for j in range(50):
        x=210+52*(j%10)+4*cos(g.T+j)
        y=318+52*(j//10)+5*sin(g.T+j)
        if j!=16:
            dot(x,y,14,blue)
        else:
            box(x-17,y-17,34,34,gold,3)
            ellipse(x,y,32,32,gold,3,cue(-2))
    tag(1100,291,'水的贡献',blue,619,z=52)
    tag(1100,409,'＋',ice,213,cue(-2),53)
    tag(1100,522,'糖的贡献',gold,634,cue(-2),53)
    tag(801,690,'还要知道各自有多少　·　再按物质的量相加',ice,1478,cue(-1),45)


def mix62(k):
    q=m.mix()
    tag(799,145,'另设模型丙　·　双液共 1 mol　·　298 K　·　B 占 20%',ice,1480,z=44)
    line(122,298,1485,298,ice,4)
    tag(777,236,'混合前纯液的总自由能作零点',ice,1197,z=41)
    for i,x in enumerate([410,1190]):
        v=q[i]*(cue(3,1.84,2.03) if k==0 and i else 1)
        c=[blue,gold][i]
        h=-.205*v
        emphasis=cue(2+i,.42,.68)*(1-cue(3+i,.43,.47)) if k==1 else 0
        box(x-215,298,430,h,c,0,a=.38+.42*emphasis)
        if k==2 and i:
            dash(1397,455,1462,455,gold,3)
            if cue(2)>.2:
                arr(1450,301,1450,452,gold,7)
            line(122,298,1485,298,mint,6,cue(2)*(1-cue(-2)))
        if h>99:
            tag(x,382,['理想混合','模型混合'][i],ice,377,z=45)
        tag(x,298+h+49,f'{v:.0f} J'.replace('-','−'),c,543,z=55)
    if k==2 or cue(-2,.49,.62)>.1:
        dash(619,552,985,552,blue,3)
        dash(616,455,988,455,gold,3)
        arr(800,550,800,457,mint,7+5*cue(-2))
        tag(801,617,'+476 J',mint,383,z=45)
    tag(799,713,['超额 G ＝ 模型的混合 G − 理想混合 G','少降 476 J　·　超额值为正','仍低于混合前　·　高于理想混合'][k],ice,1481,cue(-2) if k!=2 else cue(2),47)


def s17():
    mix62(0)


def s18():
    mix62(1)


def s19():
    mix62(2)


def s20():
    tag(801,151,'同温同压　·　组成、总量相同　·　与理想相比',ice,1485,z=46)
    tag(800,266,'超额 G ＝ 超额 H − T × 超额 S',mint,1462,z=58)
    for i,x in enumerate([418,1182]):
        c=[gold,blue][i]
        v=cue(2 if not i else -3,.45,.56)
        tag(x,401,['正规溶液','无热溶液'][i],c,633,v,52)
        tag(x,515,['超额 S ＝ 0','超额 H ＝ 0'][i],ice,667,v,48)
        tag(x,642,['超额 G ＝ 超额 H','超额 G ＝ −T × 超额 S'][i],c,695,v,53)


def s21():
    two62(True)


def funnel62(x,y,level):
    poly([(x-166,y),(x+166,y),(x+163,y+172),(x+24,y+275),(x+22,y+354),(x-22,y+354),(x-24,y+275),(x-163,y+172),(x-166,y)],GLASS,5)
    poly([(x-154,y+116),(x+154,y+116),(x+154,y+169),(x+14,y+269),(x+14,y+336),(x-14,y+336),(x-14,y+269),(x-154,y+169)],blue,0,.45)
    box(x-154,y+116-level,308,level,gold,0,a=.61)
    box(x-74,y+298,148,24,sheen(x-74,148),6)
    for j in range(8):
        t=(g.T*.37+j*.19)%1
        dot(x+116*cos(j*1.84),y+139-(10+level)*.85*t,9,mint)


def s22():
    tag(799,142,'下一集　·　油的总量相同　·　从水中萃取香料',ice,1473,z=45)
    for i,x in enumerate([393,1156]):
        funnel62(x,201,94 if not i else 47)
        tag(x,611,['一次加完','每次加一半'][i],gold,591,z=46)
    closing_note()


def poster():
    for i,x in enumerate([976,1363]):
        f=m.solvent(.98,.975)[5-i]
        c=[blue,gold][i]
        dial62(x,346,158,c,f)
        tag(x,591,f'{f:.2f} MPa',c,375,z=48)
    tag(1173,697,'理想混合　与　给定活度',ice,754,z=47)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
