"""Episode 053 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def glass53(x,y,q,f,h=304,w=109):
    if f>0:
        box(x-w+4,y-h*f,2*w-8,h*f,q,5,a=.63)
        ellipse(x,y-h*f,w-4,6,GLASS,0,.95)
    path([(x-w,y-h-34),(x-w,y),(x+w,y),(x+w,y-h-34)],ice,5)
    ellipse(x,y-h-34,w,9,GLASS,4)
    for i in range(1,11):
        Y=y-h*i/10
        line(x+w-(39 if i%5==0 else 22),Y,x+w,Y,ice,3)
    line(x-w+15,y-h+5,x-w+15,y-23,ice,4,.43)


def halves53(final):
    tag(800,145,'同温同压　·　防挥发　·　等体积示意',ice,1472,z=44)
    u=during(2,3) if final else during(3,3)
    for j,x in enumerate((237,651)):
        glass53(x,597,[blue,GRAPE][j],.5)
        tag(x,676,['水　半杯','乙醇　半杯'][j],ice,354,z=40)
    tag(448,442,'＋',gold,119,z=54)
    tag(919,437,'→',ice,171,z=72)
    glass53(1230,597,mint,.96*u)
    dash(1045,293,1457,293,gold,4)
    tag(1230,211,'满杯线',gold,445,z=39)
    if u>.995:
        bracket(1391,293,1391,597-304*.96*u,gold,3,8)
    tag(1230,676,'质量未减　·　体积收缩' if final else '质量没少，液面却低了',mint,617,cue(-2,.47,.58),39)


def s01():
    halves53(False)


def table53(result):
    tag(791,155,'上册　表 4.1　·　改成各 50 g',ice,1470,z=44)
    for j,x in enumerate((290,715)):
        glass53(x,593,[blue,GRAPE][j],[.502,.6335][j],263)
        tag(x,226,['水','乙醇'][j],blue if not j else GRAPE,386,z=39)
        tag(x,660,['50.20 mL','63.35 mL'][j],ice,413,z=46)
    tag(502,434,'＋',gold,117,z=53)
    tag(1191,244,'相加　113.55 mL',ice,651,1 if result else cue(5,.52,.48),45)
    v=1 if result else during(4,5)
    if v>.001:
        box(904,291,571*.502/1.1355*v,28,blue,3,a=.94)
        box(904+571*.502/1.1355*v,291,571*.6335/1.1355*v,28,GRAPE,3,a=.93)
    if result:
        box(904,457,571,26,ice,3,a=.12)
        box(904,457,571*109.43/113.55*cue(1,.96,.18),26,mint,3,a=.9)
        dash(1475,328,1475,523,gold,3)
    if result:
        tag(1191,404,'混后　109.43 mL',mint,651,cue(1,.38,.45),45)
        with layer(opacity=cue(-2,.46,.55)):
            bracket(904+571*109.43/113.55,513,1475,513,gold,3,7)
            tag(1193,578,'少了 4.12 mL',gold,639,z=52)
    else:
        tag(1199,438,'还没混合',gold,617,z=47)
        tag(1199,589,'等质量　·　体积不同',mint,662,cue(3),40)
    tag(795,729,'同一行比较　·　正文与表题的温度标注不同',gray,1443,z=33)


def s02():
    table53(False)


def s03():
    table53(True)


def positions53(u,t):
    lane=clamp(u*6)*clamp((.81-u)*6)
    move=clamp((u-1/6)/(.81-2/6))
    squeeze=clamp((u-.81)/.19)
    for j in range(6):
        for i in range(8):
            k=j*8+i
            purple=int(i>=4)
            dest=2*(i%4)+(purple+j)%2
            x=mix(133+79*i+36*purple,151+79*dest,move)
            x=mix(x,193+67*dest,squeeze)
            y=272+70*j+(1-2*purple)*17.5*lane
            y=mix(y,302+58*j,squeeze)
            yield x+.85*sin(k+2*t),y+.85*cos(k-2*t),16 if purple else 13,purple


def s04():
    tag(434,152,'邻居换了　·　排列改变',ice,764,z=43)
    u=during(1,3)
    h=clamp((u-.81)/.19)
    for x,y,r,b in positions53(u,g.T):
        dot(x,y,r,GRAPE if b else blue)
    dashed_box(91+61*h,222+31*h,672-122*h,450-62*h,GLASS,3,.8,14)
    tag(429,712,'蓝、紫各 24 个　·　排列示意',mint,788,z=37)
    box(898,267,597,291,PAPER,12)
    tag(1200,333,'上册　§4.3',navy,570,z=44)
    tag(1200,409,'偏摩尔量',TEAL,545,z=55)
    tag(1200,493,'226–233 页',navy,551,z=40)


def tube53(d):
    v=m.needle(d)[0]
    y=455-242*v/.541
    poly([(216,616),(216,509),(376,469),(376,y),(463,y),(463,469),(623,509),(623,616)],blue,0,.66)
    path([(372,184),(372,466),(211,506),(211,620),(628,620),(628,506),(467,466),(467,184)],GLASS,6)
    line(346,183,492,183,ice,6)
    line(373,y,465,y,gold,7)
    dash(309,455,578,455,ice,4)
    for i in range(11):
        Y=455-242*i/10
        line(467,Y,492+(15 if not i%5 else 0),Y,ice,3)
    tag(638,454,'初线',ice,166,z=38)
    tag(415,558,'相同底液',ice,372,z=43)
    tag(430,689,'细管局部放大',blue,620,z=39)


def s05():
    tube53(0)
    tag(1145,156,'每次都从原杯出发',ice,759,z=45)
    for i,l in enumerate(('温度、压力','水的物质的量','乙醇的物质的量')):
        y=302+i*148
        tag(960,y,l,ice,349,z=43)
        tag(1356,y,'固定' if i<2 else '增加',mint if i<2 else gold,286,cue(3+i,.48,.54),44)


def s06():
    d=.01*during(3,3)
    tube53(d)
    tag(1148,156,'假设模型　·　同温同压',mint,776,z=43)
    tag(1149,287,'底液　100.000 mL',ice,736,z=47)
    tag(1145,412,'添加目标　0.010 mol',gold,737,cue(3,.51,.55),43)
    tag(1146,544,'净增　'+f'{m.needle(d)[0]:.3f} mL',ice,758,z=52)
    tag(1145,683,'水的量固定',mint,714,z=39)


def small53(mode):
    tag(811,150,'局部假设模型　·　固定温度、压力和水量',ice,1434,z=43)
    tag(392,224,'体积增量 / mL',mint,683,z=38)
    xy=graph(226,578,550,300,[(0,'0'),(.005,'0.005'),(.010,'0.010')],[(0,'0'),(.25,'0.25'),(.5,'0.50')],
             xi=0,xf=.0105,yi=0,yf=.568,fs=31)
    tag(507,691,'乙醇加量 / mol',ice,713,z=38)
    curve(xy,lambda x:m.needle(x)[0],0,.01,blue,7)
    h=.01 if not mode else .005 if mode==1 else .005*(1-during(2,3))
    if mode:
        dash(*xy(0,0),*xy(.01,.54),mint,4)
        if mode==1:
            dot(*xy(.01,.541),11,ice,4)
            tag(845,282,'整针',ice,111,z=32)
    dv,q=m.needle(h)
    if h>0:
        guides(xy,h,dv,gold)
        line(*xy(0,0),*xy(h,dv),gold,5)
    point(*xy(h,dv),gold,12)
    tag(1157,255,['先看整针','另取一杯　·　半针','向起点收拢'][mode],ice,674,z=47)
    if mode==2:
        tag(1158,361,'青色切线与割线几乎重合',ice,693,z=39)
        tag(1158,459,f'超出切线　{1000*(dv-54*h):.3f} μL',mint,709,z=41)
    else:
        tag(1158,368,f'{dv:.5f} mL' if mode else '0.541 mL',mint,612,z=46)
        line(960,432,1351,432,ice,4)
        tag(1158,498,f'{h:.3f} mol',ice,643,z=45)
    tag(1158,653,f'{q:.2f} mL/mol',gold,707,1 if mode==2 else cue(-1,.51,.56),57)


def s07():
    small53(0)


def s08():
    small53(1)


def s09():
    small53(2)


def s10():
    u=cue(5,1.)
    tube53(.0035*u)
    if u<.98:dot(419,130+110*u,13,GRAPE)
    tag(1150,176,'乙醇的偏摩尔体积',gold,800,cue(2),54)
    tag(880,366,'V',gold,120,cue(2),84);tag(922,396,'B',gold,70,cue(2),40)
    tag(1000,368,'＝',ice,100,cue(2),60)
    line(1050,368,1330,368,ice,4,cue(2))
    tag(1190,306,'整杯多出的体积',mint,420,u if u>.02 else 0,44)
    tag(1190,430,'添进的乙醇',GRAPE,420,cue(5),44)
    tag(1150,556,'从现在这个配比出发',ice,760,cue(4),46)
    tag(1150,664,'温度、压力、水量都不动',blue,760,cue(4),44)


def s11():
    tag(797,144,'另设两种起始组成　·　同温同压',ice,1458,z=43)
    for j,x in enumerate((426,1152)):
        tag(x,212,['富水','富乙醇'][j],mint if not j else gold,667,z=45)
        line(x-205,552,x+211,552,gray,2)
        tag(x,586,'乙醇加量 / mol',gray,553,z=32)
        tag(x,267,'体积增量 / mL',gray,493,z=31)
        line(x-205,552,x-205,282,gray,2)
        u=during(1,2)
        end=x-205+392*u
        rise=(54+3*j)*4.4*u
        if u>.013:
            dash(end,552,end,552-rise,ice,3)
            arr(x-205,552,end,552-rise,mint if not j else gold,6)
        tag(x-65,377,'等量添加',ice,288,cue(3),34)
        tag(x,656,['54 mL/mol','57 mL/mol'][j],ice,584,z=48)
    tag(787,719,'假设局部斜率　·　只作小量估计',gray,1436,z=34)


def s12():
    tag(801,154,'换加法　·　恒温恒压，组成固定',ice,1432,z=44)
    t=1+during(2,-2)
    for j,y in enumerate([341,531]):
        c=[blue,GRAPE][j]
        tag(246,y,['水','乙醇'][j],c,331,z=48)
        box(430,y-43,704,86,c,4,a=.09)
        box(430,y-43,352*t,86,c,4,a=.86)
        dash(782,y-64,782,y+64,ice,4)
        tag(1335,y,f'× {t:.2f}',ice,321,z=46)
    tag(790,694,'条长各以原量为基准　·　各自偏摩尔体积不变',mint,1434,cue(-2),39)


def s13():
    a=cue(2,.8);b=cue(3,.9);c=cue(4,1.);bad=cue(5,.9)
    for x,w,h,q,lab in ((110,300,150,blue,'水'),(510,120,420,GRAPE,'乙醇')):
        y=610
        box(x,y-h*max(.02,b),w,h*max(.02,b),q,4,a=.75)
        line(x,y,x+w*a,y,q,8)
        tag(x+w/2,656,f'{lab}有多少摩尔',q,360,a,38)
    tag(260,420,'高：每摩尔占多少',blue,420,b,36)
    tag(260,520,'水那份',navy,280,b,44)
    tag(570,400,'乙醇',navy,112,b,44)
    x=900
    line(x-30,610,x+230,610,gray,4)
    k=430/113.55
    hw=48.4*k;he=61.03*k
    if c>.02:
        box(x,610-hw*c,200,hw*c,blue,4,a=.85)
        box(x,610-(hw+he)*c,200,he*c,GRAPE,4,a=.85)
        tag(x+100,656,'实际 109.43 mL',ice,360,c,38)
    if bad>.02:
        box(1260,610-430*bad,200,430*bad,HOT,4,a=.55)
        dash(x+200,610-109.43*k,1470,610-109.43*k,ice,3)
        tag(1360,656,'按纯液体 113.55',HOT,400,bad,38)
        tag(1360,390,'多算 4.12',ice,196,cue(6),40)
    tag(560,718,'面积就是各自的一份（宽高示意）',gray,900,b,34)
    tag(1190,718,'两份相加，才是整杯',mint,640,c,40)


def intercept53(mode):
    tag(798,143,'图 4.1　·　另设二元模型　·　同温同压',ice,1441,z=43)
    tag(495,212,'平均摩尔体积 / (mL/mol)',mint,805,z=35)
    x=.4+.2*during(1,3) if mode==5 else .4
    v,s,a,b,total=m.intercept(x)
    xy=graph(196,581,639,326,[(0,'0'),(.4,'0.4'),(.6,'0.6'),(1,'1')],
             [(0,'0'),(10,'10'),(20,'20'),(30,'30'),(40,'40')],xi=0,xf=1,yi=0,yf=45,fs=30)
    line(835,581,835,255,gray,3)
    tag(529,686,'组分 2 的摩尔分数 x₂',ice,828,z=39)
    z=during(1,-2) if mode==0 else 1
    curve(xy,lambda u:m.intercept(u)[0],0,z,blue,6)
    for i,L in enumerate('AB'):
        X,Y=xy(i,18+20*i)
        if i<=z:
            point(X,Y,blue,9)
            tag(X+(-21 if i else 28),Y+26,L,blue,51,z=34)
            if mode==4:
                dot(X,Y,17,blue,4,.83)
    tag(186,653,'O',gray,64,z=28)
    tag(840,653,'O′',gray,66,z=28)
    if mode:
        X,Y=xy(x,v)
        dash(196,Y,835,Y,gray,2,.76)
        dash(X,Y,X,580,gray,3)
        tag(77,Y-2,'C',mint,51,z=33)
        tag(865,Y-5,'D',mint,51,z=28)
        p=cue(-2,1.55) if mode==1 else 1
        if p>.001:
            line(*xy(x-x*p,v-x*s*p),*xy(x+(1-x)*p,v+(1-x)*s*p),gold,5)
        point(X,Y,mint,12)
        tag(X-7,Y-46,'P',mint,49,z=33)
        if p>.98:
            for i,L in enumerate('QR'):
                X,Y=xy(i,[a,b][i])
                point(X,Y,gold,8)
                tag(77 if not i else X+42,Y-10,L,gold,65,z=33)
    if not mode:
        tag(1210,316,'蓝线　·　平均摩尔体积',blue,640,z=39)
        tag(1210,473,'左端　纯组分 1',ice,632,cue(2),40)
        tag(1210,594,'右端　纯组分 2',ice,633,cue(-2),40)
    elif mode==1:
        tag(1213,299,'切点 P　·　x₂ = 0.4',mint,628,z=42)
        tag(1213,414,'平均值　28.4',ice,614,cue(2,.57,.58),47)
        tag(1213,573,'两端延长　·　切线 QR',gold,653,cue(-1),39)
    elif mode in (2,4,5):
        tag(1210,277,f'切点　x₂ = {x:.2f}',mint,617,z=43)
        tag(1209,390,f'左截距 OQ　{a:.1f}',gold,667,z=41)
        tag(1209,493,f'右截距 O′R　{b:.1f}',gold,662,z=41)
        if mode==4:
            tag(1213,610,'蓝点　纯态 18、38',blue,650,z=41)
        elif mode==5:
            tag(1212,610,'每一微小步　·　加权变化抵消',ice,640,cue(-3),39)
        else:
            tag(1215,612,'依次对应组分 1 和 2',ice,635,cue(-2),38)
        tag(1215,707,'截距单位　mL/mol',gray,641,z=35)
    else:
        tag(1212,266,'按份额加权',ice,603,z=46)
        tag(1212,373,'0.6 × 19.6',gold,631,cue(2,.5,.57),48)
        tag(1212,465,'＋ 0.4 × 41.6',gold,635,cue(3,.5,.57),48)
        tag(1212,600,'＝ 28.4 mL/mol',mint,638,cue(-2),46)


def s14():
    intercept53(0)


def s15():
    intercept53(1)


def s16():
    intercept53(2)


def s17():
    intercept53(3)


def s18():
    intercept53(4)


def s19():
    intercept53(5)


def s20():
    tag(795,161,'另举一例　·　总体积随加料减小',ice,1466,z=45)
    tag(421,239,'整杯体积　·　局部示意',mint,644,z=38)
    arr(185,592,792,592,ice,4)
    arr(185,592,185,286,ice,4)
    u=during(1,3)
    line(239,308,706,519,gold,5)
    point(239+467*u,308+211*u,mint,14)
    tag(491,684,'加入组分的量',ice,693,z=41)
    tag(1190,321,'同温同压　·　其余量固定',ice,654,z=39)
    tag(1192,469,'斜率可为负',gold,656,cue(3),52)
    tag(1190,610,'衡量整杯的响应',mint,657,cue(-1),42)


def s21():
    halves53(True)


def s22():
    tag(804,149,'下一集　·　糖进入水里',ice,1455,z=46)
    for j,x in enumerate((441,1151)):
        glass53(x,512,blue,.7,215,153)
        for i in range(3+12*j):
            dx=(i%5-2)*55 if j else [-92,30,101][i]
            yy=482-(i//5)*44 if j else [417,476,395][i]
            dot(x+dx+5*sin(g.T+i),yy+4*cos(i+g.T),10,gold)
        u=cue(6,1.13,.56)
        with layer(x,196+222*u,1-.58*u,.15*sin(g.T),cue(3)):
            box(-24,-24,48,48,gold,5)
        tag(x,181,'？',gold,108,cue(-1),57)
        tag(x,589,['很稀','接近饱和'][j],mint,655,z=42)
    closing_note()


def poster():
    for i,x in enumerate([951,1172,1402]):
        glass53(x,597,[blue,GRAPE,mint][i],.5 if i<2 else .94,291,87)
        tag(x,672,['水','乙醇','混合'][i],ice,178,z=40)
    dash(1295,306,1515,306,gold,4)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
