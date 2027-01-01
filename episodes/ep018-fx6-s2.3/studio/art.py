"""Episode 018 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import gasboard
import model as m



def graph(*a,fs=30,**k):
    """Shared axes, with tick labels large enough to read on a phone."""
    return gasboard.graph(*a,fs=max(30,fs),**k)


def outlet(x,y,s=1,amount=0,frame=True,water=False):
    """Draw a control surface just inside the wall, or follow only the marked liquid."""
    with layer(x,y,s):
        level=.78-.19*amount
        top=-14-269*level
        bottle(0,0,1,level,False)
        # The neck and side channel are open at the two orange cuts.
        box(-31,-359,62,93,DARK,4)
        box(90,-119,116,59,ALLOY,7)
        box(81,-108,127,36,COOL,3)
        if frame:
            outline=[(205,-107),(97,-107),(97,-264),(93,-280),(81,-292),(63,-298),
                     (30,-298),(30,-357),(-30,-357),(-30,-298),(-62,-298),(-81,-293),
                     (-93,-281),(-97,-265),(-97,-46),(-91,-29),(-79,-19),(-62,-15),
                     (63,-15),(81,-20),(93,-33),(97,-47),(97,-73),(205,-73)]
            path(outline,mint,4,1,True)
            line(-32,-356,32,-356,gold,8)
            line(205,-111,205,-70,gold,8)
            tag(0,65,'水位变化放大',gray,332,z=31)
        if water:
            path([(-94,top),(94,top),(94,-107),(205,-107),(205,-73),(94,-73),
                  (94,-47),(87,-28),(65,-16),(-65,-16),(-87,-28),(-94,-47),(-94,top)],
                 gold,4,1,True)
            for ix in (-53,0,53):
                for j in (1,2,3):
                    dot(ix,mix(top,-12,j/4),5,gold)
        if amount>0:
            for j in range(6):
                if water:
                    u=clamp((amount-.08*j)/.57)
                    if u<=0:continue
                    X=215+u*(73+39*(j%3))
                    Y=-89+u*u*(33+51*(j//3))
                    droplet(X,Y,13*u)
                    dot(X,Y,7*u,gold)
                else:
                    u=(g.T*.73+j/6)%1
                    droplet(220+137*u,-93+76*u*u,(7+7*(j%2))*min(amount*8,1))


def timely(kicker,a,b):
    _,title,caption=SHOTS[g.i-1]
    tag(1213,251,kicker,mint,619,z=36)
    tag(1213,391,title,gold,616,cue(a,.34,.40),52)
    line(975,459,1451,459,gray,2,.5)
    tag(1213,543,caption,ice,619,cue(b,.34,.4),39)


def pipe(x,y,s,l,show=True):
    b,c,r,p=colors()
    with layer(x,y,s):
        ellipse(0,0,40,97,COOL)
        if l>0:
            box(0,-97,l,194,grad(0,-97,0,97,'3875a2','86d7db','155888'))
            ellipse(l,0,40,97,'49b4c7')
            ellipse(l,0,40,97,GLASS,3)
        ellipse(0,0,40,97,r,6)
        if show:
            bracket(0,147,l,147,c)
            for j in range(16):
                line(j*36,163,j*36,163+(17 if j%5==0 else 9),g.sub,2)
                if not j%5:tag(j*36,211,str(j),g.sub,90,z=32)
            tag(622,211,'cm',g.sub,90,z=32)


def repeat_pair(appear=1,parcel=0):
    for j,x in enumerate((262,665)):
        with layer(opacity=1 if not j else appear):
            scale(x,637,.83,'297 g' if j else '300 g')
            bottle(x,518,.77,.78*(.99 if j else 1),False,'20 ℃')
            tag(x,696,'放水后' if j else '放水前',(gold,mint)[j],310,z=38)
    tag(461,173,'液态水净质量　·　两次静称',ice,730,z=39)
    if parcel:
        with layer(465,370,opacity=parcel):
            droplet(0,0,41)
            tag(0,83,'3 g',blue,170,z=38)


def s01():
    repeat_pair(cue(4,.53,.62))
    tag(1213,242,'饮口放出一小口水',mint,610,z=39)
    tag(1213,363,'300 g → 297 g',gold,612,cue(4,.42,.45),58)
    tag(1213,492,'20 ℃ → 20 ℃',ice,604,cue(6,.4,.46),55)
    tag(1213,637,'为什么温度没动？',mint,598,cue(7),41)


def s02():
    repeat_pair(1,cue(2))
    side('你想圈住哪份水？',3,4,extra='记下你的选择')


def s03():
    scale(423,654,1.07,'300 g')
    bottle(423,503,.78,.78,False,'20 ℃')
    flow(423,171,423,264,blue,cue(2))
    tag(626,197,'空气另算',blue,230,cue(2),37)
    with layer(423,503,.78,opacity=cue(7)):
        path([(-35,-358),(-35,-297),(-74,-297),(-96,-274),(-96,-34),(-72,-14),(72,-14),
              (96,-34),(96,-274),(74,-297),(35,-297),(35,-358),(-35,-358)],mint,5,1,True)
    tag(1215,237,'先明确秤上的数',mint,620,z=37)
    tag(1215,344,'静称　·　只算液态水',gold,635,cue(3),47)
    tag(1215,456,'初温均匀，短时近似不变',ice,635,cue(4),40)
    if cue(4)>.01:
        with layer(opacity=cue(4)):
            box(909,547,606,165,PAPER,13)
            tag(1212,599,'§2.3　上册第 74–79 页',navy,557,z=32)
            tag(1212,658,'系统、状态和过程',navy,566,z=38)


def s04():
    x=282+143*during(3,5)
    outlet(x,626,1.07,0,True)
    tag(x,177,'补气孔',gold,201,cue(2))
    tag(x+285,452,'饮口',gold,176,cue(2))
    arr(599,696,797,696,mint,4)
    side('随壶移动的边界',1,5)


def s05():
    outlet(322,642,1.08,during(1,3))
    flow(321,168,321,336,blue,cue(4))
    tag(500,180,'空气进来',blue,232,cue(4),38)
    flow(538,441,757,441,gold,cue(2))
    tag(646,390,'水出去',gold,218,cue(2))
    side('控制空间',2,5)


def s06():
    a=during(4,6)
    outlet(298,612,1.02,a,False,True)
    tag(456,186,'原水合计 300 g　·　水位变化放大',ice,787,cue(2),35)
    tag(291,690,'金点跟住原水',gold,316,z=35)
    tag(636,691,'流到壶外',gold,228,cue(4))
    side('跟着整批水',1,5)


def s07():
    b,c,r,p=colors()
    t=during(3,4)
    for j,x in enumerate([236,660]):
        tag(x,237,['壶内的水','原来那批水'][j],g.ink,328)
        box(x-134,331,266,197,[b,c][j],14,a=.12)
        number(x,421,f'{300-3*t:.1f} g' if not j else '300 g',q=[b,c][j],size=47,w=231)
        tag(x,603,['随壶的空间','随水的边界'][j],g.sub,303,cue(3))
    side('同一幕，两种选择',2,4)


def s08():
    b,c,r,p=colors()
    dashed_box(287,295,326,229,c)
    tag(449,407,'壶内的水',g.ink,254,z=38)
    dash(116,407,267,407,b,3)
    flow(629,407,802,407,r,cue(3))
    tag(190,334,'流入',b,152)
    tag(713,334,'快档流出',r,152)
    tag(197,473,'0 g',b,164,cue(2),40)
    tag(714,473,'3 g',r,155,cue(4,.3,.36),44)
    tag(448,620,'快档剩 297 g　·　慢档剩多少？',ice,750,cue(5),36)
    timely('选随壶走的空间',2,3)


def s09():
    b,c,r,p=colors()
    u=during(2,5)
    x=417
    ellipse(x,427,168-109*u,168,b,a=.19)
    ellipse(x,427,168-109*u,168,r,7)
    for i in range(-4,5):
        h=168*sqrt(1-(i/5)**2)
        line(x+(168-109*u)*i/5,427-h,x+(168-109*u)*i/5,427+h,b,1.6,.73)
        line(x-h*(168-109*u)/168,427+168*i/5,x+h*(168-109*u)/168,427+168*i/5,b,1.6,.73)
    if u>.68:flow(493,427,786,427,c,(u-.68)/.32)
    tag(438,683,'水柱横截面　·　视角转到侧面',g.sub,679,z=32)
    timely('穿过这扇门',4,2)


def s10():
    b,c,r,p=colors()
    t=during(1,3)
    offset=t*140
    pipe(201+offset,399,.77,116+293*during(5,6),False)
    bracket(200,620,200+offset,620,r)
    tag(435,680,'门跟着壶移动',r,552,cue(1))
    if cue(5,.4,0):flow(397,399,716,399,c,cue(5,.4,0))
    tag(488,230,'相对速度',c,390,cue(5))
    tag(1213,436,'整体平移，没有水过门',ice,611,1-cue(5),44)
    tag(1213,265,'先选参考对象',mint,603,z=38)
    tag(1213,390,'看相对饮口的速度',gold,623,cue(5),51)
    tag(1213,550,'只取垂直穿过截面的分量',ice,620,cue(6),37)


def s11():
    l=15*during(1,4)
    pipe(194,410,.92,l*36)
    number(445,218,f'{l/25:.2f} s',size=44)
    timely('匀速满流',2,5)


def s12():
    b,c,r,p=colors()
    for j in range(3):
        u=clamp(during(1,2)*3-j)
        x=145+213*j
        with layer(x,423,1,opacity=u):
            poly([(0,0),(151,0),(200,-46),(49,-46)],c,a=.51)
            poly([(151,0),(200,-46),(200,97),(151,143)],b,a=.91)
            box(0,0,151,143,b,a=.69)
            tag(76,75,'1 cm³',PAPER,138)
    tag(456,268,'ρ ≈ 1.00 g/cm³',g.sub,582,cue(3),35)
    timely('体积乘密度',2,4)


def s13():
    b,c,r,p=colors()
    entries([('流出的水','3 g',b,2),('壶内水量变化','−3 g',r,3),('余水','300 − 3 = 297 g',c,5)])
    side('同样三克，符号不同',2,4)


def s14():
    b,c,r,p=colors()
    for j,rate in enumerate([25,12.5]):
        Y=300+j*293
        t=during(1,3)
        pipe(180,Y,.97,t*36*rate*.6,False)
        tag(295 if j else 477,Y-134,f'{rate:g} cm/s',b,378)
    dash(445,387,445,705,c,3,cue(3))
    timely('两档均放 0.60 s',3,5)


def mass_lines(stop):
    b,c,r,p=colors()
    xy=graph(178,577,586,317,[(0,'0'),(.3,'0.30'),(.6,'0.60')],[(297,'297'),(298.5,'298.5'),(300,'300')],'经过时间 / s' if stop else '放水时间 / s','余水 / g',0,.6,296.75,300.25)
    end=.6*during(1,3)
    for rate,q in [(25,r),(12.5,b)]:
        fn=lambda t:m.remainder(rate,min(t,.3) if stop and rate==25 else t)
        curve(xy,fn,0,end,q,5)
        point(*xy(end,fn(end)),q)
    if not stop and cue(5)>.1:
        bracket(*xy(.6,297),*xy(.6,298.5),c,4)
        tag(839,487,'1.5 g',c,110,cue(6),32)
    tag(301,706,'快档',r,231,z=33)
    tag(465,706,'慢档',b,231,z=33)


def s15():
    mass_lines(False)
    timely('斜率不同',3,4)


def s16():
    b,c,r,p=colors()
    tag(436,207,'实际流率示意',g.sub)
    xy=graph(160,578,633,255,[],[(0,'0')],'时间','流出速率',0,1,0,1)
    end=during(1,4)
    for a,e,h in [(0,.2,.7),(.26,.43,.48),(.52,.59,.64),(.63,.87,.84),(.94,1,.53)]:
        if end>a:
            X,Y=xy(a,h)
            box(X,Y,xy(min(e,end),0)[0]-X,578-Y,b,a=.69)
    tag(390,678,'空隙里没有水流',r,524,cue(3))
    side('不能只看举壶时间',3,4)


def s17():
    bottle(422,615,1.04,.7,True,'297 g')
    dashed_box(276,181,292,453,mint,3,cue(1))
    closed=cue(6,.25,.3)
    flow(84,417,252,417,gold,cue(4)*(1-closed))
    flow(763,417,592,417,gold,cue(4)*(1-closed))
    box(251,160,342,497,blue,34,11,closed)
    tag(420,690,'暖屋向凉水传热' if closed<.5 else '理想隔离　·　没有能量交换',gold,680,cue(4),34)
    tag(1213,274,'封闭和隔离',mint,587,z=40)
    tag(1213,411,'封闭仍能传热' if closed<.5 else '隔离也阻断能量交换',gold,615,cue(3),52)
    tag(1213,560,'物质都不越界',ice,611,cue(3),40)


def s18():
    for j,x in enumerate([276,634]):
        with layer(opacity=(cue(2,.54,.60) if j else 1)):
            bottle(x,598,.9,.78,True,'20 ℃')
            tag(x,665,'300 g',g.ink,263)
    tag(460,189,'两份质量合计 600 g',colors()[1],620,cue(3,.35,.41))
    tag(449,731,'等温合并仍是 20 ℃',ice,689,cue(4),38)
    side('什么能直接相加？',5,7)


def s19():
    mass_lines(True)
    timely('快档中途关闭',0,2)
    tag(1213,653,'两条线都到 298.5 g',mint,616,cue(3),38)


def s20():
    b,c,r,p=colors()
    passport(242,397,'初态的一项读数','300 g',b,'另记初温等',306)
    passport(683,397,'终态的一项读数','298.5 g',c,'另记终温等',310,cue(2))
    flow(396,405,520,405,r,cue(2))
    tag(462,639,'沿途记录流速、时间和能量传递',r,692,cue(4))
    side('状态和过程各记一行',3,4)


def s21():
    if g.T<g.playing[8][0]:
        repeat_pair(1,cue(3))
        dashed_box(558,217,213,300,mint,4,cue(2)*(1-cue(4)))
        dashed_box(412,217,358,300,gold,4,cue(4))
        tag(1213,232,'只圈壶内　·　少 3 g',mint,633,cue(2),46)
        tag(1213,371,'跟着原水　·　共 300 g',gold,639,cue(4),46)
        tag(1213,519,'起初均温，短时近似 20 ℃',ice,636,cue(6),39)
    else:
        tag(453,280,'下一集　·　画线圈住电饭煲',mint,770,z=41)
        tag(453,407,'同样用掉 36 kJ',ice,753,cue(10),53)
        tag(453,529,'饭为什么能差一度？',gold,735,cue(10),56)
        cable(1099,549,1460,525)
        cooker(1138,603,.94,'600 W',heat=cue(8))
        dashed_box(897,200,473,424,mint,3,cue(8))
        display(1461,479,'36 kJ',154,83,.78)
        closing_note()


def poster():
    outlet(1090,713,1.19,.72,True)
    display(1382,374,'297 g',224,90,.92)
    tag(1387,714,'出去 3 g',gold,239)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
