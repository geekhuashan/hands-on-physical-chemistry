"""Episode 046 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def tube(x,y,warm,u=0,mark=True):
    with layer(x,y):
        q=gold if warm else blue
        h=68*u if warm else -37*u
        box(-160,-47,320,197,q,23,a=.14)
        line(-154,-44,154,-44,q,5,.51)
        box(-105,6,210,112,blue,23,a=.63)
        box(-24,-108-h,48,129+h,blue,4,a=.65)
        line(-24,-108-h,24,-108-h,mint,6)
        path([(-27,-215),(-27,0),(-89,0),(-108,16),(-108,101),(-90,120),(88,120),(108,100),(108,17),(90,0),(27,0),(27,-215)],ice,6)
        for k in range(8):
            yy=-183+22*k
            line(27,yy,42+12*(k%2),yy,gray,4)
        if mark:
            dash(-118,-108,118,-108,ice,3)
        if abs(h)>14:
            arr(-73,-108,-73,-108-h,q,6)


def cups46(phase=0):
    tag(790,154,'纯水　·　常压附近　·　从各自的起点升高 1 K',ice,1372,z=39)
    for j,x in enumerate([429,1161]):
        q=gold if j==0 else blue
        u=1 if phase else cue(2,2.2)
        tag(x,237,['20 → 21 ℃','1 → 2 ℃'][j],q,548,z=45)
        tube(x,491,not j,u)
        if phase:
            hint=['等温微加压　熵减小','等温微加压　熵增加' if phase==2 else '换成等温微加压呢？'][j]
            tag(x,702,hint,mint if not j else gold,704,cue((4 if j==0 else 6) if phase==1 else (0 if not j else 4)),39)
        else:
            tag(x,693,['体积增加','体积减小'][j],q,637,cue(3+j),44)
    if not phase:
        tag(800,505,'位移放大',gray,287,z=32)
        tag(800,562,'仅比方向',gray,287,z=32)
        tag(798,748,'换成等温微加压，哪边的熵会增加？',ice,1218,cue(-2),35)


def s01():
    cups46()


def coldcurve(mode=0):
    def xy(t):
        z=t-4
        return 254+29*t,594-(z*z*5.5 if t<4 else z*z*1.06)
    arr(114,636,114,178,gray)
    arr(114,636,938,636,gray)
    tag(217,151,'体积',ice,213,z=38)
    tag(859,709,'温度 / ℃',ice,250,z=36)
    path([xy(j/10) for j in range(0,231)],ice,5)
    x,y=xy(4)
    dash(x,y,x,636,mint,3)
    dot(x,y,10,mint)
    tag(x,678,'约 4',mint,129,z=37)
    if mode==0:
        for a,b,q,z in [(1,2,blue,1),(20,21,gold,3)]:
            x,y=xy(a+(b-a)*cue(z,1.7))
            dot(x,y,13,q)
            tag(x-49,y-67,'冷' if a==1 else '暖',q,114,z=35)
    else:
        line(x-118,y,x+118,y,gold,5)
        tag(x+88,y-115,'切线水平',gold,339,z=41)
    tag(457,237,'常压附近　·　趋势示意',gray,490,z=34)


def s02():
    coldcurve()
    side('同样质量的纯水',2,3,x=1267,w=498,size=47)


def s03():
    tube(397,474,True,during(1,3))
    for j in [-1,1]:
        dash(397+j*44,251,397+j*44,470,ALLOY,3)
    tag(400,157,'先扣掉容器的膨胀',mint,638,z=43)
    tag(399,706,'虚线只示意玻璃的改变',gray,663,z=34)
    tag(1160,243,'定压　·　同一份水',mint,648,z=40)
    tag(1163,400,'体积增量',ice,589,z=52)
    line(944,462,1368,462,gold,5)
    tag(1163,532,'温度增量',ice,589,z=52)
    tag(1160,679,'温差取小，接近局部斜率',gray,661,cue(-2),33)


def syringe(x,y,u=0):
    with layer(x,y):
        box(-234,-87,468,276,blue,24,a=.21)
        line(-227,-84,227,-84,blue,5,.65)
        yy=-145+39*u
        box(-148,yy,296,131-yy,blue,7,a=.43)
        path([(-149,-202),(-149,134),(149,134),(149,-202)],ice,6)
        box(-148,yy-17,296,20,ALLOY,5)
        box(-18,yy-85,36,72,ice,6)
        box(-98,yy-83,196,15,gold,4)
        arr(0,yy-153,0,yy-93,gold,6)


def s04():
    syringe(449,496,during(2,-1))
    tag(450,144,'等温水浴',mint,589,z=40)
    tag(449,728,'活塞下移量放大',gray,574,z=32)
    side('另取相同样品',2,-1)


def s05():
    box(292,114,995,80,PAPER,12)
    tag(791,155,'上册 §3.13　几个热力学函数间的关系　182–192 页',navy,959,z=34)
    for i,x in enumerate([423,1159]):
        q=[blue,gold][i]
        tag(x,271,['固定压强','固定温度'][i],q,619,z=52)
        with layer(opacity=cue(1+3*i)):
            tag(x,398,['升温','加压'][i],ice,611,z=51)
            arr(x,454,x,530,q,6)
            tag(x,621,['读体积','熵 ？'][i],ice,615,z=56)
    line(792,232,792,694,gray,2,.38)
    tag(799,721,'同一个初态　·　分两次实验',mint,1290,z=31)


def slopes(x,y,warm,z=1):
    with layer(x,y,z):
        arr(-203,149,-203,-166,gray,5)
        arr(-203,149,217,149,gray,5)
        tag(-201,-200,'G',ice,101,z=39)
        tag(225,194,'T' if warm else 'p',ice,73,z=39)
        a=1 if warm else -1
        ps=[(-160+345*i/60,-26+a*96*(i/30-1)+26*(i/30-1)**2) for i in range(61)]
        path(ps,blue,5)
        line(-153,-26-a*92,178,-26+a*92,gold,4)
        dot(12.5,-26,10,gold)
        tag(7,218,'斜率　−S' if warm else '斜率　V',mint,397,z=47)


def s06():
    for j,x in enumerate([432,1150]):
        with layer(opacity=cue(1 if not j else -2)):
            tag(x,152,['压强不变','温度不变'][j],ice,595,z=41)
            slopes(x,428,not j,.91)
    tag(797,696,'吉布斯自由能　·　沿两个方向分别取斜率',gray,1311,z=34)


def segments(y,a,k):
    x=122
    for s,l,q in a:
        box(x,y,l-4,82,q,6,a=.25)
        line(x+3,y+80,x+l-7,y+80,q,4)
        tag(x+l/2,y+38,s,q,l-22,z=40)
        x+=l
    tag(1259,y+42,k,ice,511,z=41)


def bars46(mode):
    tag(795,158,'图 3.11　·　五个热力学函数间的关系',ice,1343,z=42)
    p=('pV',188,blue)
    a=('A',388,mint)
    ts=('TS',236,gold)
    segments(356,[('U',624,ice),p],'H = U + pV')
    with layer(opacity=1 if mode else cue(-1)):
        segments(222,[('H',812,ice)],'焓')
    if mode:
        with layer(opacity=cue(1)):
            segments(608,[ts,a,p],'A = U − TS')
        with layer(opacity=cue(-2)):
            segments(481,[ts,('G',576,mint)],'G = H − TS = A + pV')
    else:
        with layer(500,603,.5):
            syringe(0,0,.42)
        tag(1212,590,'压强乘体积也是能量',blue,629,z=39)
    tag(797,734,'同一状态　·　分段表示代数关系，长度用于示意',gray,1371,z=29)


def s07():
    bars46(False)


def s08():
    bars46(True)


def s09():
    tag(790,156,'G = U + pV − TS',mint,1312,z=52)
    for j,(name,one,two) in enumerate([('dU','T dS','−p dV'),('d(pV)','V dp','+p dV'),('−d(TS)','−T dS','−S dT')]):
        y=274+j*105
        tag(359,y,name+'  =',ice,426,z=44)
        for i,(x,s) in enumerate([(802,one),(1185,two)]):
            rem=(j,i) in ((1,0),(2,1))
            q=mint if rem else blue if i==0 else gold
            tag(x,y,s,q,309,z=44)
            if not rem:
                with layer(opacity=cue(3 if i==0 else 2)):
                    line(x-94,y+21,x+94,y-27,ice,4)
    line(225,569,1370,569,gray,3)
    tag(786,661,'dG = −S dT + V dp',mint,1290,cue(-2),56)


def grid46(Mode=0,z=1):
    with layer(448,420,z):
        w,h=236,158
        q=[mint,gold,gold,mint]
        arr(-309,h+56,-309,-253,ALLOY,4)
        arr(-309,h+56,346,h+56,ALLOY,4)
        tag(-312,-278,'p',ice,76,z=41)
        tag(340,h+87,'T',ice,81,z=41)
        box(-w,-h,2*w,2*h,blue,6,a=.08)
        if Mode==0:
            for j,path0 in enumerate([[(-w,h),(w,h),(w,-h)],[(-w,h),(-w,-h),(w,-h)]]):
                c=[gold,blue][j]
                for k in range(2):
                    a,b=path0[k];d,e=path0[k+1]
                    u=cue([[2,4],[6,7]][j][k],.91,.03)
                    if u>.03:
                        arr(a,b,a+u*(d-a),b+u*(e-b),c,6)
        else:
            path([(-w,h),(w,h),(w,-h),(-w,-h),(-w,h)],gray,4)
            for s in [-1,1]:
                if Mode==1:
                    arr(s*w,h-19,s*w,-h+21,mint if s>0 else gold,7)
                else:
                    arr(-w+21,s*h,w-19,s*h,gold if s>0 else mint,7)
        for j,(x,y,t) in enumerate([(-w,h,'甲'),(w,h,'乙'),(-w,-h,'丙'),(w,-h,'丁')]):
            dot(x,y,10,q[j])
            tag(x,y+(31 if y>0 else -39),t,q[j],102,z=34)
        tag(-14,h+93,'温度',gray,221,z=31)


def s10():
    grid46()
    side('同一个终点　·　丁',2,4)

def groupings(vertical):
    grid46(1 if vertical else 2)
    a,b=(('丁 − 乙','丙 − 甲') if vertical else ('丁 − 丙','乙 − 甲'))
    tag(1192,199,'四角记下 G 的值',ice,548,z=39)
    tag(1200,314,'（'+a+'）',mint,558,cue(2),54)
    tag(1200,395,'−',ice,444,cue(3),53)
    tag(1200,475,'（'+b+'）',gold,558,cue(3),54)
    tag(1199,610,'丁 + 甲 − 乙 − 丙',ice,580,cue(-2),46)
    tag(1181,717,'右边减左边' if vertical else '上边减下边',gray,532,z=35)


def s11():
    groupings(True)


def s12():
    groupings(False)


def partial(x,y,q,size=57,negative=False,equals=False):
    word=('−' if negative else '')+'(∂S/∂p)'
    off=168 if negative else 146
    tag(x,y,word,q,543,z=size)
    tag(x+off*size/60,y+22,'T',q,72,z=35)
    if equals:
        tag(x+240,y,'= 0',q,164,z=48)


def divide46(v=True):
    u=1-.60*during(2,3)
    x0,y0=223,526
    x1,y1=x0+472*u,y0-283*u
    arr(151,598,151,177,gray,4)
    arr(151,598,797,598,gray,4)
    tag(121,159,'p',ice,77,z=42)
    tag(808,638,'T',ice,85,z=41)
    dashed_box(x0,243,472,283,gray,3,.44,3)
    box(x0,y1,x1-x0,y0-y1,blue,4,a=.13)
    path([(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)],ice,4)
    for x,y,q,label,k in [(x0,y0,mint,'甲',1),(x1,y0,gold,'乙',1),(x0,y1,gold,'丙',-1),(x1,y1,mint,'丁',-1)]:
        dot(x,y,11,q)
        tag(x,y+34*k,label,q,95,z=32)
    if v:
        for x,q in [(x0,gold),(x1,mint)]:
            arr(x,y0-17,x,y1+14,q,6)
    else:
        for y,q in [(y0,gold),(y1,mint)]:
            arr(x0+16,y,x1-14,y,q,6)
    tag((x0+x1)/2,644,'ΔT',ice,116,z=36)
    tag(91,(y0+y1)/2,'Δp',ice,103,z=34)
    tag(1168,204,'丁 + 甲 − 乙 − 丙',ice,594,z=44)
    line(891,256,1441,256,mint,4)
    tag(1164,307,'ΔT × Δp',ice,490,z=43)
    tag(1179,423,'竖边除以 Δp，读出 V' if v else '横边除以 ΔT，读出 −S',mint,674,cue(1),42)
    with layer(opacity=cue(3)):
        if v:
            tag(1164,549,'(∂V/∂T)ₚ',gold,575,z=61)
        else:
            partial(1157,549,gold,59,True)
    tag(798,722,'再除温差，取极限　·　定压看体积随温度变' if v else '再除压差，取极限　·　定温看负熵随压强变',ice,1232,z=36)


def s13():
    divide46()


def s14():
    relation46()
    tag(360,660,'横边：熵怎么变',gold,620,cue(2),42)
    tag(1240,660,'竖边：体积怎么变',blue,620,cue(4),42)
    a=cue(5)
    dot(950,560,54,gold,4,a) if a>.02 else None


def relation46():
    """The two experiments stand above the two slopes that they give."""
    u=.5-.5*cos(2*g.T)
    with layer(360,368,.62):syringe(0,0,u)
    with layer(1240,388,.82):tube(0,0,True,u)
    tag(360,160,'等温加压',gold,560,z=46)
    tag(1240,160,'定压升温',blue,560,z=46)
    tag(350,560,'(∂S/∂p)',gold,520,z=66)
    tag(496,582,'T',gold,60,z=38)
    tag(800,560,'＝',ice,118,z=64)
    tag(950,560,'−',gold,120,z=80)
    tag(1240,560,'(∂V/∂T)ₚ',blue,520,z=66)


def s15():
    relation46()
    a=cue(2);b=cue(4)
    tag(360,660,'熵没有表可以读',gold,620,a,42)
    tag(1240,660,'体积看得见，先测它',blue,620,cue(3),42)
    if b>.02:
        arr(690,300,540,300,mint,7);arr(910,300,1060,300,mint,7)
        tag(800,236,'同一个起点',mint,320,b,46)
        dot(800,300,18,mint,a=b)


def s16():
    tube(423,460,True,during(2,2))
    tag(435,157,'换成假想液体　·　1 L',ice,700,z=40)
    tag(425,682,'定压增加 1 K',mint,587,z=38)
    tag(425,731,'ΔV = +0.20 mL',gold,661,cue(3,.33,.36),39)
    tag(1187,282,'另做一次',mint,625,cue(-3),44)
    tag(1187,397,'等温加压 1 MPa',ice,649,cue(-2,.44,.5),51)
    tag(1187,552,'ΔS  ？',gold,570,cue(-1),62)


def s17():
    x,y,w,h=170,560,520,330
    a=cue(2,.9);b=cue(4,.9)
    box(x,y-h,w,h,blue,4,a=.14+.3*a)
    box(x,y-h,w,h,blue,4,l=4)
    bracket(x,y+26,x+w,y+26,ice,3);tag(x+w/2,y+64,'1 mL',ice,300,z=44)
    bracket(x-32,y-h,x-32,y,ice,3);tag(x-10,y-h-34,'1 MPa',ice,260,z=44)
    tag(x+w*.62,y-h/2,'整块 1 J',ice,280,a,54)
    if b>.02:
        box(x,y-h*b,w*.2,h*b,gold,3)
        tag(x+w*.1,y-h/2,'0.2',navy,100,b,48)
        tag(x+w*.1,y+124,'0.20 mL',gold,220,b,42)
    tag(1150,210,'1 mL × 1 MPa ＝ 1 J',ice,780,cue(2),54)
    tag(1150,330,'ΔS ≈ −(ΔV/ΔT)ₚ × Δp',blue,780,cue(3),52)
    tag(1150,450,'升 1 K 多 0.20 mL，只占两成',gold,780,b,44)
    tag(1150,580,'ΔS ≈ −0.20 J/K',mint,780,b,68)
    tag(1150,694,'假定这一段斜率不变',gray,780,cue(5),40)


def s18():
    cups46(1)


def s19():
    if g.T<g.playing[-1][0]:
        cups46(2)
        return
    coldcurve(1)
    tag(1222,408,'最低点呢？',gold,570,z=57)


def s20():
    if g.T<g.playing[3][0]:
        coldcurve(1)
        tag(1212,287,'最低点　·　等温',mint,534,z=39)
        partial(1107,430,gold,53,equals=True)
        tag(1218,567,'只说一阶变化',ice,521,z=38)
        return
    tag(429,227,'下一集　·　熵的起点',mint,682,z=42)
    tag(435,419,'一块晶体冷到极限',ice,708,z=52)
    tag(434,559,'熵一定是零吗？',gold,687,z=56)
    for i in range(6):
        for j in range(5):
            z=8*(1-during(3,-1))+1
            k=3*i+7*j+4*g.T
            dot(952+84*i+z*cos(k),239+j*88+z*sin(k),22,blue if (i+j)%2 else ice)
    closing_note()


def poster():
    with layer(1180,412,.93):
        for j,x in enumerate([-200,224]):
            tube(x,40,j==0,1)
            tag(x,266,'20 → 21 ℃' if not j else '1 → 2 ℃',gold if not j else blue,394,z=39)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
