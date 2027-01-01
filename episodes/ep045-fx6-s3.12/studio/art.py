"""Episode 045 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def tumbler(x,y,c=0,scale=1,orig=True):
    with layer(x,y,scale):
        q=gold if c>0 else blue
        box(-244,-86,488,248,q,27,a=.13)
        line(-238,-83,238,-83,q,6,.5)
        box(-170,-27,340,169,blue,19,a=.37)
        path([(-170,-134),(-170,117),(-149,141),(149,141),(170,117),(170,-134)],ice,7)
        for h in range(5):
            line(139 if h%2==0 else 151,-89+h*44,170,-89+h*44,ALLOY,4)
        side=149-31*c
        top=-27-.089*side
        box(-side*.5,top,side,side,ice,17,a=.86)
        box(-side*.5+12,top+13,side-24,side-26,blue,13,3,.71)
        line(-side*.5+18,top+19,-side*.5+45,top+19,ice,6)
        if orig:
            dashed_box(-74.5,-40.3,149,149,gray,3,.92,10)
        line(-166,-27,168,-27,mint,4)
        if abs(c)>.16:
            for i in [-1,1]:
                d=.5*side+14
                a,b=(d+37,d) if c>0 else (d,d+37)
                arr(i*a,55,i*b,55,gold,5)


def icepair(done=False):
    tag(794,151,'纯冰和纯水　·　约 1 atm　·　初始冰块相同',ice,1357,z=39)
    for i,x in enumerate([432,1159]):
        sign=1-2*i
        c=sign if done else sign*cue(3+i*2,1.33)
        tag(x,236,['水浴 +1 ℃','水浴 −1 ℃'][i],gold if not i else blue,603,z=45)
        tumbler(x,404,c)
        tag(x,641,(['熔化　−22 J/mol','结冰　−22 J/mol'][i] if done else ['冰边后退','冰边向外长'][i]),gold if not i else mint,650,1 if done else cue(4+i*2),43)
    tag(804,708,'近熔点近似　·　两边各沿有利的方向算' if done else '虚线标初始轮廓　·　位移示意',ice,1150,z=34)


def parts45(x,hs,q,a,title,sub):
    """Four gas partial pressures as columns; products are in gold."""
    for j,h in enumerate(hs):
        X=x-210+140*j
        box(X-46,560-240*h*a,92,240*h*a,(blue,blue,gold,gold)[j],4,a=.9)
        tag(X,600,'DEFG'[j],(blue,blue,gold,gold)[j],100,z=44)
    line(x-290,560,x+290,560,gray,4)
    tag(x,214,title,q,620,z=48)
    tag(x,660,sub,q,640,a,46)


def s01():
    icepair()


def s02():
    tumbler(452,411,.66*during(2,-2),1.22)
    tag(456,191,'纯水　·　常压附近',ice,676,z=41)
    tag(451,683,'两杯都有冰水，初始冰块相同',mint,660,z=40)
    side('先看冰面有没有后退',1,-2)


def s03():
    tag(457,181,'同一温度　·　同一压强',mint,687,z=41)
    tumbler(452,386,0)
    with layer(opacity=cue(2)):
        box(144,596,636,119,PAPER,12)
        tag(463,636,'§3.12　上册 177–182 页',navy,602,z=33)
        tag(463,682,'吉布斯自由能变化的计算',navy,611,z=32)
    side('恒温恒压　·　无其他功',1,-1)


def ice_icon(x,y,l=126):
    box(x-l/2,y-l/2,l,l,ice,17,a=.85)
    box(x-l/2+12,y-l/2+12,l-24,l-24,blue,11,3)
    line(x-l*.32,y-l*.28,x-l*.02,y-l*.28,ice,5)


def water_icon(x,y,l=126):
    box(x-l*.66,y-l*.3,l*1.32,l*.69,blue,10,a=.72)
    path([(x-l*.66,y-l*.51),(x-l*.66,y+l*.39),(x+l*.66,y+l*.39),(x+l*.66,y-l*.51)],ice,6)
    line(x-l*.62,y-l*.3,x+l*.62,y-l*.3,mint,4)


def s04():
    tag(449,189,'从冰到液态水',ice,721,z=49)
    ice_icon(231,396)
    water_icon(688,396)
    arr(334,396,554,396,mint,7)
    for j,x in enumerate([231,684]):
        tag(x,581,'1 mol',gold,253,cue(2,.42,.46),42)
        tag(x,661,'约 18 g',ice,253,cue(2,.42,.46),38)
    side('熔化方向',2,-2)


def s05():
    # The vertical positions are relative levels at the same temperature.
    z=1-2*cue(4,.71,0)+cue(-1,.64,0)
    tag(448,144,'摩尔吉布斯自由能　·　高低示意',mint,704,z=35)
    for j,x in enumerate([267,641]):
        y=436+(2*j-1)*z*119
        (water_icon if j else ice_icon)(x,y-63,93)
        line(x-113,y,x+113,y,gold if y>436 else blue,7)
        tag(x,663,['冰','液水'][j],ice,234,z=41)
    if abs(z)>.23:
        a=(398,436-z*98)
        b=(504,436+z*98)
        arr(*(a+b if z>0 else b+a),gold,6)
    j=0 if g.T<g.playing[3][0] else 1 if g.T<g.playing[-1][0] else 2
    tag(1208,268,'取液态减固态',mint,579,z=37)
    tag(1208,404,['差为负','差为正','差为零'][j],gold,575,cue([1,4,-1][j],.5,0),59)
    tag(1208,552,['熔化有利','凝固有利','冰水可以共存'][j],ice,584,cue([2,5,-1][j],.65,0),43)


def s06():
    tag(449,169,'分子的排列和运动　·　示意',mint,677,z=40)
    for i in range(20):
        x=160+61*(i%5)
        y=308+70*(i//5)
        k=1+10*cue(-3)
        dot(x+3*sin(3*g.T+i),y+3*cos(3*g.T+4*i),13,ice)
        dot(x+371+k*sin(2.1*g.T+4*i),y+k*cos(3.5*g.T+i),13,blue)
    tag(285,665,'冰　·　有序',ice,302,z=38)
    tag(645,665,'液态水',blue,323,z=38)
    side('同温下的熔化',2,-2)


def cancel(f):
    tag(453,186,'熔化　·　每摩尔',mint,686,z=43)
    for j,(k,u,q) in enumerate([('焓差',1,blue),('温度乘熵差',f,gold)]):
        y=311+j*172
        tag(453,y-40,k,q,591,z=38)
        box(165,y,568*u,76,q,8)
    dash(733,243,733,581,ice,3)
    tag(455,654,'两项等长时，差为零',ice,723,z=41)


def s07():
    cancel(.85+.15*during(2,-2))
    side('从焓中扣去一笔',1,-1)


def s08():
    u=during(2,2);v=cue(3,.9)
    tag(300,176,'1 mol，一直 273.15 K',ice,560,cue(1),42)
    dashed_box(125,255,150,150,gray,3)
    if u<.98:ice_icon(200,330,150*(1-.35*u))
    with layer(opacity=clamp(.25+u)):water_icon(530,330,150)
    flow(300,330,410,330,ice,clamp(.2+u),8)
    tag(200,452,'冰',ice,160,z=42);tag(530,452,'水',blue,160,z=42)
    for j in range(3):
        a=clamp(3*u-j)
        if a>.02:flow(270+80*j,566,270+80*j,486,HOT,a,9)
    tag(350,610,'吸热 6010 J',HOT,420,cue(2),48)
    tag(1180,196,'把这笔热平分给每 1 K',ice,760,v,44)
    for j in range(40):
        box(800+j*19,250,15,96,gold if j/40<v else gray,2,a=.9 if j/40<v else .3)
    if v>.9:dot(808,298,40,mint,4)
    tag(1180,386,'一共 273.15 份',gray,700,v,38)
    tag(1180,500,'6010 J ÷ 273.15 K',gold,740,v,58)
    tag(1180,620,'每 1 K 的那份，就是熔化熵',mint,760,cue(4),46)
    tag(1180,700,'只在熔点这里能这样除',gray,700,cue(4),36)


def s09():
    tag(454,183,'近熔点　·　斜率大小',mint,662,z=40)
    tag(448,319,'6010 ÷ 273.15',ice,665,z=51)
    tag(450,456,'≈ 22.0 J/(mol · K)',gold,693,z=51)
    line(134,593,775,593,gray,3)
    for j in range(3):
        x=232+217*j
        h=44*(j-1)*cue(2)
        if j!=1:
            box(x-69,593-max(h,0),138,abs(h),blue if not j else gold,6)
        dot(x,593-h,7,ice)
        tag(x,682,['−1 K','熔点','+1 K'][j],ice,178,z=36)
    tag(454,525,'扣除项相对熔点的增减',gray,684,z=30)
    side('一阶近似',1,-2)


def line45(phase=3):
    tag(462,157,'液减冰　·　每摩尔熔化自由能差',mint,718,z=35)
    arr(119,425,810,425,gray,4)
    arr(449,637,449,198,gray,4)
    if phase>1:
        path([(185,264),(713,586)],ice,5,.86)
    for i,(x,y,s,t,q) in enumerate([(713,586,'−22','+1',gold),(185,264,'+22','−1',blue)]):
        if i<=phase:
            dash(x,y,x,425,q,3)
            dash(449,y,x,y,q,3)
            dot(x,y,13,q)
            tag(x,425+(40 if i else -44),t,ice,127,z=35)
            tag(x+24,y+41 if not i else y-41,s,q,153,z=39)
    if phase>=2:
        dot(449,425,12,mint)
        tag(491,467,'0',mint,84,z=35)
    tag(181,661,'J/mol',ice,222,z=37)
    tag(575,694,'温度相对熔点的差 / K',gray,552,z=34)


def s10():
    line45(0 if g.T<g.playing[3][0] else 1 if g.T<g.playing[-2][0] else 2)
    side('近熔点　·　同一压强',2,5)

def gascurve(draw=False):
    def xy(p):
        return (116+p*.66,621-14.5*300*m.R/p)
    arr(116,621,116,167,ice)
    arr(116,621,832,621,ice)
    tag(230,159,'体积 / L',ice,263,z=34)
    tag(450,696,'压强 / kPa',ice,367,z=35)
    pts=[xy(p) for p in range(100,1001,3)]
    if draw:
        p=1000*10**(-during(2,-2))
        x,y=xy(p)
        poly([(x,621),(x,y)]+[a for a in pts if a[0]>x]+[(776,621)],blue,0,.42)
        line(x,y,x,621,gold,5)
        dot(x,y,12,gold)
        arr(762,353,758-494*during(2,-2),353,gold,5)
        tag(544,299,'压强减小　·　dp < 0',gold,469,z=37)
    else:
        tag(544,326,'V = nRT / p',mint,461,z=49)
    path(pts,mint,5)
    for p in (100,1000):
        x,y=xy(p)
        dot(x,y,9,ice)
        dash(x,y,x,621,ice,2)
        tag(x,661,str(p),ice,136,z=32)
        tag(x+(75 if p==100 else -16),y-47,f'{300*m.R/p:.2f}',ice,155,z=33)


def s11():
    if g.T<g.playing[1][0]:
        line45()
        tag(1212,397,'熔点处，差为零',mint,562,z=47)
        return
    if g.T<g.playing[3][0]:
        tag(451,414,'固定温度，改变压强',ice,700,z=51)
    else:
        gascurve()
    tag(1204,283,'理想气体　·　1 mol',mint,559,z=42)
    tag(1204,408,'300 K',gold,542,z=61)
    tag(1204,556,'组成固定，只有体积功',ice,597,z=37)


def s12():
    gascurve(True)
    side('300 K　·　1 mol',2,-1)


def s13():
    tag(796,151,'同温的理想气体　·　1000 → 100 kPa',mint,1253,z=39)
    for j,x in enumerate([445,1153]):
        tag(x,232,['可逆等温膨胀','向真空自由膨胀'][j],ice,574,z=43)
        a=x-255
        u=during(1,2)
        box(a,307,510,159,ALLOY,8,5)
        h=51+459*u
        box(a+2,310,h-4,152,blue,6,a=.21)
        for k in range(16):
            dot(a+h*(.49+.33*sin(k*14+g.T)),387+57*cos(.75*g.T+5*k),7,ice)
        if j==0:
            box(a+h-4,306,12,162,gold,3)
        else:
            line(a+51,460-u*150,a+51,308,gold,7,1-u)
        tag(x,526,['全程对外功　+5.74 kJ','全程对外功　0'][j],gold,644,cue(3),41)
        tag(x,640,'ΔG = −5.74 kJ',mint,590,cue(-2),48)
    tag(796,713,'压强、体积只比较平衡端点',gray,1140,z=32)


def chamber(step):
    tag(775,155,'图 3.10　·　范特霍夫平衡箱　·　恒温',ice,1374,z=41)
    u=0 if step<2 else 1 if step>2 else during(2,3)
    w=0 if step<1 else 1 if step>1 else during(3,-2)
    z=during(1,2) if step==3 else 0
    box(163,457,1266,194,blue,10,a=.14)
    box(163,457,1266,194,ice,10,5)
    tag(792,536,'dD + eE  ⇌  fF + gG',ice,753,cue(-2) if step==0 else 1,46)
    tag(783,615,'箱内平衡　·　ΔᵣGₘ = 0' if step==2 and u>.998 else '箱内平衡分压　　 p′(D)　　 p′(E)　　 p′(F)　　 p′(G)',mint,1015,z=34)
    for j,x in enumerate([309,626,949,1267]):
        left=j<2
        q=blue if left else gold
        with layer(opacity=cue(2) if step==0 else 1):
            y=[302+57*w,376-66*w,440,440][j]
            if left:
                y=y+(441-y)*u
            else:
                y=y-99*u+(-40 if j==2 else 42)*z
            tag(x,229,['Ⅰ　D','Ⅱ　E','Ⅲ　F','Ⅳ　G'][j],q,236,z=39)
            path([(x-79,275),(x-79,459),(x+79,459),(x+79,275)],ice,5)
            box(x-73,y,146,451-y,q,3,a=.29)
            box(x-76,y-8,152,15,q,2)
            line(x,y-5,x,y-45,ice,7)
            line(x-28,y-45,x+28,y-45,ice,7)
            if step==2:
                line(x-71,457,x+71,457,navy,9)
                dash(x-73,457,x+73,457,q,5)
                if not .001<u<.998:
                    continue
                sign=1 if left else -1
                arr(x+107,455-51*sign,x+107,455+51*sign,q,5)
                for k in range(3):
                    dot(x-47+k*47,457+sign*(((g.T*.42+k*.356)%1)-.5)*68,6,q)
            else:
                line(x-79,457,x+79,457,q,8)
    tag(792,712,['四个筒暂时封住　·　大箱内已经平衡','D、E 各调到自己的平衡分压　·　活塞行程示意','两边同时进出　·　每张膜只放行本筒物质　·　按化学计量数','封住四个筒　·　F、G 各自调到给定分压'][step],gold,1381,z=37)


def s14():
    chamber(0)


def s15():
    chamber(1)


def s16():
    chamber(2)


def s17():
    if g.T<g.playing[2][0]:
        chamber(3)
        return
    u=cue(4,.8);v=cue(6,.8)
    parts45(420,(.92,.78,.22,.34),mint,u,'现在各气体的分压','算出反应商 Q')
    parts45(1180,(.44,.36,.66,.82),gold,v,'平衡时各气体的分压','算出平衡常数 K')
    dash(800,230,800,650,gray,3)
    tag(800,728,'都按反应式的次数相乘，产物除以反应物',ice,1200,cue(7),36)


def s18():
    tag(792,155,'ΔᵣGₘ = RT ln(Q/K)　·　300 K',ice,1341,z=51)
    tag(797,231,'恒温恒压　·　无其他功　·　单一反应',gray,1228,z=35)
    for i,x in enumerate([333,792,1254]):
        with layer(opacity=cue([2,-2,5][i],.54,.16)):
            q=[mint,ice,gold][i]
            tag(x,335,['Q/K = ½','Q/K = 1','Q/K = 2'][i],q,373,z=47)
            tag(x,452,['−1.73','0','+1.73'][i],q,349,z=59)
            if i==1:
                line(x-101,553,x+101,553,q,5)
                dot(x,553,9,q)
            else:
                s=1 if not i else -1
                arr(x-111*s,553,x+111*s,553,q,7)
            tag(x,635,['正向','平衡','逆向'][i],q,341,z=43)
    tag(794,716,'反应吉布斯自由能的单位为 kJ/mol',gray,1064,z=33)


def s19():
    for j,y in enumerate([331,578]):
        tag(261,y,['熔化','正反应'][j],ice,317,z=49)
        tag(628,y,['冰','反应物'][j],blue,334,z=52)
        arr(831,y,1063,y,mint,7)
        tag(1287,y,['液水','产物'][j],gold,320,z=52)
    tag(790,162,'熔化取液减冰　·　反应按当前组成和计量数取产物减反应物',mint,1415,z=38)
    tag(785,704,'同温同压、无其他功　·　若算出来为负，正向有利',gray,1287,z=35)


def s20():
    if g.T<g.playing[-3][0]:
        icepair(True)
        return
    tag(430,227,'下一集　·　加压',mint,696,z=47)
    tag(447,424,'想知道熵怎么变',ice,693,z=54)
    tag(448,544,'只量体积行不行？',gold,700,z=53)
    path([(1034,229),(1034,625),(1362,625),(1362,229)],ice,6)
    box(1038,382,320,239,blue,6,a=.48)
    for j in range(8):
        line(1308+19*(j%2),261+46*j,1361,261+46*j,ice,4)
    line(1038,382,1358,382,mint,7)
    closing_note()


def poster():
    with layer(1201,445,1.18):
        tumbler(0,0,.8)
        tag(0,242,'熔化　−22 J/mol',gold,595,z=47)
        tag(0,-221,'比熔点高 1 K',ice,590,z=49)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
