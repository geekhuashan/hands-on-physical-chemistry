"""Episode 044 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def splitbox(x,y,flex=False,count=4,scale=1,scope=False):
    z=count/16
    l=440*(1+z if flex else 1)
    with layer(x,y,scale):
        left=-l*.5
        if flex:
            dashed_box(-220,-123,440,246,gray,3,.66,68)
        box(left,-123,l,246,mint if flex else blue,69 if flex else 9,a=.11)
        box(left,-123,l,246,mint if flex else ALLOY,69 if flex else 9,6)
        if flex:
            line(left-12,-28,left-12,28,mint,9)
            line(-left+12,-28,-left+12,28,mint,9)
            if scope:
                for i in [-1,1]:arr(i*346,0,i*(-left+25),0,gold,5)
        for i in range(16):
            u=left+l*((i%4+.5)/4)+9*sin(g.T*1.6+2*i)
            v=-82+55*(i//4)+7*cos(g.T*2.1+5*i)
            active=i in [1,6,8,14][:count]
            angle=.6*sin(i+g.T)
            r=27 if active else 11
            if not active:line(u-11*cos(angle),v-11*sin(angle),u+11*cos(angle),v+11*sin(angle),gray,8)
            for a in [-1,1]:
                px=u+a*r*cos(angle)
                py=v+a*r*sin(angle)
                dot(px,py,10,gold if active else mint)
                dot(px-3,py-3,2.7,ice,.88)


def compare_cells(labels=False,work=False):
    tag(792,154,'理想气体　·　300 K　·　初始 1 L、100 kPa　·　拆开 1/4',ice,1400,z=37)
    p,v,w=m.dissociate(100,1,.25)
    for i,x in enumerate([432,1166]):
        tag(x,235,['硬盒　·　体积固定','软袋　·　压强固定'][i],blue if not i else mint,602,z=43)
        splitbox(x,428,bool(i),4)
        vals=['125 kPa','100 kPa'] if not work else ['体积功 0 J','体积功 25 J']
        tag(x,618,vals[i],gold,590,z=55)
        tag(x,692,(['看 ΔA','看 ΔG'][i] if labels else ['仍为 1 L','鼓到 1.25 L'][i]),ice,570,z=39)


def s01():
    compare_cells()
    for j,x in enumerate([432,1166]):
        q=cue(2+j)*(1-cue(-1))
        line(x-146,651,x-146+292*q,651,gold,4,q)


def s02():
    k=sin(pi*during(3,-1))**2
    for i,x in enumerate([432,1166]):
        tag(x,208,['固定容积','外压恒定'][i],mint,618,z=43)
        splitbox(x,416,bool(i),0,1+.11*k*i,True)
        tag(x,626,['1 L','100 kPa'][i],gold,608,z=51)
    tag(799,712,'软袋仅示意可动范围　·　膜张力忽略',gray,1232,z=33)


def pairmix(x,y,u,sl=1):
    with layer(x,y,sl):
        box(-301,-131,602,262,navy,15)
        box(-301,-131,602,262,ALLOY,15,6)
        if u<.85:line(0,-131,0,131,ice,7,1-u/.85)
        dash(0,-126,0,127,gray,3)
        for j in range(2):
            for i in range(24):
                q=(i%6+.5)/6
                a=2*pi*(.013*i+g.T*.16)
                start=-290+290*j+290*q
                end=-290+580*((i*7%24+.5)/24)
                px=mix(start,end,u)+7*sin(a+3*i)
                py=-87+58*(i//6)+15*sin(a*2+i+3*j)
                dot(px,py,8,blue if not j else mint)
        tag(-147,-184,'氮气',blue,277,z=42)
        tag(147,-184,'氧气',mint,277,z=42)


def s03():
    pairmix(454,410,0)
    for j,x in enumerate([306,601]):
        tag(x,612,'0.500 L',[blue,mint][j],265,z=38)
    tag(446,697,'盒、袋各一份　·　同置 300 K 水浴',ice,722,z=36)
    side('理想气体　·　初压均 100 kPa',1,-2)
    with layer(opacity=cue(1)*(1-cue(-1))):
        box(909,597,595,115,PAPER,17)
        tag(1207,637,'§3.11　上册 175–177 页',navy,565,z=33)
        tag(1207,682,'变化的方向与平衡条件',navy,565,z=32)


def s04():
    u=cue(1,1.52)
    pairmix(451,372,u)
    for j,y in enumerate([587,671]):
        q=[blue,mint][j]
        z=u
        x=151+(1-j)*0+j*300*(1-z)
        line(x,y,x+300*(1+z),y,q,5+5*(1-cue(4) if not j else cue(4)))
        tag(448,y-28,['氮气','氧气'][j]+'可达范围',q,552,z=30)
    side('两种分子都能跑遍全盒',1,-2)


def s05():
    tag(455,170,'各算一遍　·　两条等温参考路径',ice,727,z=36)
    for j,x in enumerate([162,454]):
        k=[blue,mint][j]
        y=324+j*149
        tag(287,y-53,['氮气约 0.116 J/K','氧气约 0.116 J/K'][j],k,387,z=34)
        box(162,y,290,52,k,5)
    u=during(2,2)
    box(162,641,290,54,blue,6)
    box(452,641,290,54,mint,6,a=.57+.43*u)
    tag(449,583,'合计约 0.231 J/K',ice,645,cue(4),40)
    side('用未舍入值相加',1,-2)


def s06():
    tag(803,153,'等温理想气体混合　·　起点和终点总容积相同',mint,1360,z=39)
    for i,x in enumerate([431,1165]):
        tag(x,265,['ΔU = 0','ΔH = 0'][i],ice,593,z=54)
        tag(x,399,['ΔA = ΔU − T ΔS','ΔG = ΔH − T ΔS'][i],ice,640,cue(2),49)
        tag(x,550,'−69.3 J',gold,602,cue(-2,.43,.49),58)
    tag(797,683,'T ΔS ≈ 69.3 J　·　300 K',mint,1102,cue(-2),41)


def s07():
    dashed_box(116,184,687,506,ice,3)
    tag(463,233,'合起来对外隔离',ice,611,z=39)
    tank(455,352,372,98,blue,'热浴')
    tank(455,558,372,98,mint,'系统')
    flow(455,404,455,509,gold,during(2,2),6)
    tag(465,644,'除热浴外，外部负载只储存机械能',gray,631,z=31)
    side('系统和外界一起算',2,-1)


def s08():
    tag(453,185,'另举一个传热例子　·　Q > 0',ice,723,z=38)
    line(191,492,719,492,ice,4)
    for j,(x,l,q,t) in enumerate([(280,-144,blue,'−Q/T'),(464,227,mint,'ΔS'),(654,83,gold,'合计')]):
        u=cue(1+j,.89)
        box(x-55,492-max(l,0)*u,110,abs(l)*u,q,9)
        tag(x,492-l-46*(1 if l>0 else -1),t,q,173,u,35)
    side('正负方向分别记',1,-2)


def s09():
    pairmix(446,397,cue(2,1.45))
    tag(449,610,'外壁位移为零',mint,652,z=40)
    tag(451,693,'W体积 = 0　　W其他 = 0',ice,719,cue(2),38)
    side('回到恒温硬盒',2,-2)
    tag(1206,655,'本例混合　Q = ΔU = 0',gold,624,cue(-3),38)


def s10():
    k=cue(1,2.63)
    tag(451,170,'允许软袋改变体积',ice,680,z=43)
    box(175,302,420,238,blue,72,a=.21)
    dashed_box(175,302,420,238,gray,3,r=72)
    box(175,302,420+109*k,238,mint,72,6)
    for i in range(3):
        y=365+54*i
        arr(718+109*k,y,623+109*k,y,gold,6)
    tag(457,626,'对外做功 p ΔV',gold,639,z=43)
    tag(455,700,'两端内压都等于外压',ice,661,z=34)
    side('恒定外压 p',2,-2)

def s11():
    tag(797,165,'换回反应　·　各按 16 对双球示意',mint,1291,z=42)
    for j,x in enumerate([433,1168]):
        splitbox(x,411,bool(j),0)
        tag(x,644,['硬盒　16 对','软袋　16 对'][j],ice,643,z=45)
    tag(794,712,'理想气体　·　1 L、300 K、100 kPa',gold,1133,z=37)


def s12():
    c=int(4*during(1,1)+.001)
    splitbox(450,412,False,c,1.35)
    tag(451,170,'金色为拆开的球　·　原子数不变',ice,705,z=38)
    tag(447,658,f'{16-c} 对和 {2*c} 个单球',mint,666,z=46)
    tag(1199,281,'按 16 对示意　·　解离 1/4',mint,652,z=38)
    tag(1209,451,'一共有多少个',ice,600,cue(2),51)
    tag(1209,554,'独立粒子？',gold,605,cue(4),53)


def s13():
    compare_cells()
    box(91,131,1422,47,navy,4)
    tag(796,154,'理想气体　·　300 K　·　按 16 对示意　·　16 → 20 个独立粒子',ice,1391,z=37)
    for j,x in enumerate([432,1166]):
        with layer(opacity=cue(2+j)):
            box(x-267,574,534,152,blue if not j else mint,19,4)


def s14():
    compare_cells(True,True)
    with layer(opacity=cue(1)*(1-cue(-2))):
        box(882,659,572,65,navy,8)
        tag(1166,692,'100 kPa × 0.25 L',ice,558,z=39)


def well(x,y,u,opt,q,title):
    tag(x+265,y-365,title,q,594,z=39)
    arr(x,y,x+574,y,ALLOY,4)
    arr(x,y,x,y-287,ALLOY,4)
    fn=lambda z:(x+536*z,y-76-391*(z-opt)**2)
    path([fn(i/100) for i in range(101)],ice,5)
    tx,ty=fn(u)
    dash(tx,ty,tx,y,q,3)
    dot(tx,ty,13,q)
    tag(x+277,y+57,'允许的反应进度　→',gray,604,z=32)


def s15():
    well(169,589,.25+.09*sin(2.3*g.T)*cue(-2),.62,gold,'假设已经解离四分之一')
    tag(452,712,'自由能曲线示意　·　纵轴向上',mint,710,z=34)
    side('先别把进度当成平衡',2,-2)


def s16():
    for j,(x,opt,q,title) in enumerate([(159,.46,blue,'硬盒　·　A'),(885,.58,mint,'软袋　·　G')]):
        z=mix(.16,opt,during(1,-3))
        well(x,583,z,opt,q,title)
        tag(x+288,710,'两侧都不再降低',q,619,cue(-2),34)
    tag(797,148,'示意　·　恒温，无其他功　·　分别找最低处',ice,1359,z=36)


def s17():
    tank(458,222,336,87,gold,'电源')
    for j,x in enumerate([250,665]):
        path([(451+171*(2*j-1),215),(x,215),(x,428)],ice,6)
        box(x-17,421,34,188,ALLOY,4)
        for k in range(3*(j+1)):
            u=(.54*g.T+k/(3*(j+1)))%1
            dot(x-52*(2*j-1)+5*sin(6*u),577-123*u,8,ice,cue(3))
        tag(x,700,['氧气','氢气'][j],mint,252,z=37)
    box(162,441,590,198,blue,9,a=.26)
    path([(162,363),(162,639),(752,639),(752,363)],ice,6)
    flow(454,278,454,425,gold,cue(2),7)
    tag(461,521,'电解示意',ice,234,z=36)
    side('外界输入电功',1,-2)


def s18():
    tag(448,175,'化学反应　·　能垒示意',mint,676,z=41)
    arr(162,645,813,645,ice,4)
    arr(162,645,162,205,ice,4)
    tag(179,170,'G',ice,50,z=37)
    fn=lambda t:(210+540*t,450-209*exp(-((t-.42)/.17)**2)+115*ease((t-.42)/.49))
    path([fn(i/100) for i in range(101)],blue,6)
    dot(*fn(.04+.02*sin(g.T*3)),12,gold)
    tag(288,518,'氢和氧',gold,207,z=39)
    tag(694,507,'水',mint,140,z=39)
    tag(491,705,'反应坐标',gray,539,z=35)
    with layer(opacity=cue(-2)):
        arr(455,449,455,259,gold,5)
        tag(576,347,'能垒',gold,191,z=38)
    side('只比较起点和终点',1,-2)


def s19():
    tag(801,165,'换回氮气和氧气　·　只改开口',ice,1255,z=41)
    for j,x in enumerate([436,1164]):
        tag(x,647,['大口，混合快','小口，混合慢'][j],mint,588,z=40)
        with layer(x,454,.92):
            box(-301,-131,602,262,navy,15)
            box(-301,-131,602,262,ALLOY,15,6)
            gate=cue(1,.67)
            gap=(131 if not j else 33)*gate
            if gap<130:
                line(0,-130,0,-gap,ice,6)
                line(0,gap,0,130,ice,6)
            for k,c in enumerate([blue,mint]):
                sign=2*k-1
                tag(sign*147,-181,['氮气','氧气'][k],c,277,z=42)
                for i in range(24):
                    row=i//6
                    col=i%6
                    a=2.7*i+1.4*g.T
                    px=sign*(25+49*col)
                    py=-87+58*row
                    wiggle=8*cos(a+i+k)
                    if i%2==0:
                        u=clamp((g.T-1.05-(.14+.42*j)*(i//2)-.13*k)/2.36)
                        v=ease(u)
                        center=(1-abs(2*v-1))
                        h=ease(min(1,2.5*center))
                        dest=sign*(45+48*col)
                        px=mix(px,-dest,v)
                        py=mix(py+(k*2-1)*10*v,(k*2-1)*14 if j else py*.8,h)
                        wiggle*=1-h
                    dot(px+wiggle,py+wiggle,8,c)
    tag(804,715,'混合快慢示意　·　初态和终态相同',gray,1255,z=32)


def s20():
    if g.T<g.playing[-2][0]:
        compare_cells(True)
        box(108,126,1381,71,navy,9)
        tag(794,157,'恒温、无其他功　·　同样有四分之一的双球拆开',ice,1331,z=37)
        return
    tag(452,258,'下一集　·　相变',mint,620,z=43)
    tag(447,431,'冰和水放在一起',ice,681,z=58)
    tag(447,586,'谁会变成谁？',gold,662,z=53)
    box(970,430,424,192,blue,9,a=.35)
    path([(970,264),(970,622),(1394,622),(1394,264)],ice,6)
    with layer(1171,471+5*sin(g.T*2),1,.13):
        box(-80,-59,160,118,ice,15,a=.86)
        box(-66,-44,132,89,blue,13,3)
    closing_note()


def poster():
    with layer(858,54,.92):
        splitbox(394,445,True,4)
        tag(385,203,'同样拆开四分之一',ice,687,z=49)
        tag(398,659,'100 kPa　·　1.25 L',gold,702,z=48)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
