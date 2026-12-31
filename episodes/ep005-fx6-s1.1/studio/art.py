"""Episode 005 · original vector animation. Run from the episode folder."""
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


def basketball(x,y,r,cut):
    """Projected sections of a basketball and a toy gas with specular wall collisions."""
    local(x,y,r/200)
    c=g.c
    glow(-8,-4,340,"f68938",.1)
    dot(0,0,204,"1e100c")
    ball=cairo.RadialGradient(-74,-109,12,0,0,213)
    for i,q in ((0,"ffbd67"),(.52,"dc682b"),(.88,"a94422"),(1,"602817")):
        ball.add_color_stop_rgb(i,*g.color(q))
    dot(0,0,200,ball)
    c.save()
    c.arc(0,0,200,0,2*pi)
    c.clip()
    c.rotate(-.29)
    for i in range(-18,19):
        for j in range(-18,19):
            if i*i+j*j<294:
                dot(11.5*i+3*(j%2),11.5*j,1.84,"47291d",0,.34)
    for q,w in [("f29a51",13),("271d1e",9)]:
        for i in [-1,1]:
            path([(u,i*(119-.0033*u**2)) for u in range(-210,211,4)],q,w)
        path([(u,23*cos(u*pi/400)) for u in range(-200,201,3)],q,w)
        path([(-34*cos(u*pi/400),u) for u in range(-200,201,3)],q,w)
    c.restore()
    if cut>.003:
        c.save()
        c.push_group()
        dot(0,0,184,navy)
        dot(0,0,184,"ec9f67",4)
        glow(0,0,200,"08778d",.45)
        # Chords have constant speed. At each endpoint only the normal velocity flips.
        for j in range(28):
            delta=pi*(.48+((47*j)%29)/28*.52)*(-1 if j%2 else 1)
            dist=2*176*sin(abs(delta)/2)
            v=141+(j*67)%134
            frac=(j*.707+v*g.T/dist)
            u=frac-int(frac)
            a=j*2.29+int(frac)*delta
            b=a+delta
            def at(t):
                return (176*mix(cos(a),cos(b),t),176*mix(sin(a),sin(b),t))
            xx,yy=at(u)
            if u<.08:
                z=1-u/.08
                glow(184*cos(a),184*sin(a),35,gold,z*.65)
                dot(184*cos(a),184*sin(a),10,gold,3,z)
            line(*at(max(0,u-.112)),xx,yy,mint,2,.52)
            g.ball(xx,yy,6.8,GLASS)
        c.pop_group_to_source()
        c.paint_with_alpha(cut)
        c.restore()
    c.restore()


def desk(x,y,w):
    ellipse(x,y,w*.57,37,'020e19',a=.25)
    ellipse(x,y,w*.39,22,'020d1a',a=.43)
    line(x-w*.72,y+1,x+w*.72,y+1,g.sub,2,.48)

def hose(x,y,X,Y):
    for color,w in [('050f18',24),('395362',13),('718b96',3)]:
        g.c.new_path()
        g.c.move_to(x,y)
        g.c.curve_to(x+116,y+88,X,Y+185,X,Y)
        finish(color,w)
    box(X-20,Y-23,40,52,grad(X-20,0,X+20,0,'53768a',ice,'415960'),5)

def box_motion(n):
    a,b,o,_=colors()
    x,y,w,h=115,245,666,354
    line(x,y,x+w,y,g.sub,3)
    line(x,y+h,x+w,y+h,g.sub,3)
    line(x,y,x,y+h,b,7)
    line(x+w,y,x+w,y+h,o,9)
    tag(x+w-14,y-44,'右壁',o,z=28)



    if n==6:
        r=min(1,during(1,1))+during(2,-1)
        X,Y=x+w-12-482*abs(r-1),y+59+r*122
        for sign in [-1,1]:
            dash(x+w-12,y+181,x+w-494,y+181+sign*122,g.sub,2,.52)
        g.ball(X,Y,14,gold)
        arr(X,Y,X+(131 if r<1 else -131),Y+33,o,4.5)
        dash(X,Y+33,X+(131 if r<1 else -131),Y+33,b)
        arr(X,Y,X+(131 if r<1 else -131),Y,b,3.8)
        tag(435,666,'法向反向　·　切向不变',b,690,cue(3),29)
    elif n==7:
        for j,(q,sgn,label) in enumerate(((a,1,'碰前'),(b,-1,'碰后'))):
            yy=340+j*143
            tag(205,yy,label,g.ink,150,cue(j+1))
            arr(516-157*sgn,yy,516+157*sgn,yy,q,6)
            point(516-157*sgn,yy,q,14)
            number(520,yy-45,('+' if sgn>0 else '−')+'m∣vₓ∣',q=q,size=28,appear=cue(j+1))
        if cue(3)>.02:
            arr(x+w+9,413,x+w+13+102*cue(3),413,o,6)
    else:
        u=during()*2
        X=x+17+(w-34)*abs(u-1)
        Y=y+154+54*u
        dash(x+17,y+208,x+w-17,y+154,b)
        dash(x+17,y+208,x+w-17,y+262,b)
        g.ball(X,Y,13,gold)
        bracket(x+2,y+h+50,x+w-2,y+h+50,a)
        tag(x+w/2,692,'盒宽  L',a,650,1,41)

def track(x,y,t,fast,q,alpha=1):
    W=492
    box(x,y,W,84,q,9,3,.65)
    count=t*(2 if fast else 1)
    pos=x+15+(W-30)*fold(count*2+1)
    point(pos,y+42,q,13)
    if count%1<.07:
        dot(x+W,y+42,28,q,4,1-count%1/.07)
    X=735
    for j in range(1,int(count)+1):
        xx=X+717*j/(4 if fast else 2)
        line(xx,y+76,xx,y+76-34*(2 if fast else 1),q,7)
    line(X,y+76,X+720,y+76,g.sub,2)
    line(X+718*t/2,y-12,X+718*t/2,y+88,g.ink,2,.6)

def comparisons(n):
    a,b,o,_=colors()
    if n==9:
        for j in range(1,6):
            x=132+227*j
            v=cue(2,.92)
            if 1+4*during(1,1)>=j:
                box(x-12-93*v,546-282/(1+7.75*v),24+186*v,282/(1+7.75*v),o,3)
        line(166,546,1500,546,g.sub,3)
        arr(166,546,166,199,g.sub,3)
        tag(145,166,'力',g.ink)
        note(1450,575,'时间',180)
        if cue(3)>.1:
            dash(168,546-5*282*24/(1495-168),1495,546-5*282*24/(1495-168),b,3)
            tag(795,312,'每一块的面积，都等于一次冲量',b,880,cue(3),35)



    elif n in (11,12,13,14):
        x,y,w,h=194,256,499,310
        for a0,b0 in [(1,1),(0,1),(0,0),(1,0)]:
            line(x+a0*w,y+b0*h,x+a0*w+101,y+b0*h-70,g.sub,2,.75)
        box(x+101,y-70,w,h,g.sub,2,2,.4)
        gas(x+6,y+6,w-12,h-12,29)
        box(x,y,w,h,b,3,4)
        poly([(x+w,y),(x+w+101,y-70),(x+w+101,y+h-70),(x+w,y+h)],o,a=.28)
        if n==11:
            d=51+35*cue(2)
            for j in range(3):
                yy=y+49+j*105
                arr(x-5,yy,x-5-d,yy,b,5)
                arr(x+w+57,yy-31,x+w+57+d,yy-31,o,5)
            tag(481,665,'一面向左，一面向右',g.sub,670,cue(2))
        elif n==12:
            for i in range(1,4):
                line(x+w+25.25*i,y-17.5*i,x+w+25.25*i,y+h-17.5*i,o,2)
                line(x+w,y+i*h/4,x+w+101,y+i*h/4-70,o,2)
            bracket(x,y+h+48,x+w,y+h+48,b)
            tag(454,667,'边长 L　·　每面面积 L²',b)
        elif n==13:
            ox,oy=411,428
            for j,(x1,y1,k) in enumerate(((691,428,'x'),(411,233,'y'),(238,548,'z'))):
                t=cue(j+1)
                if t>.04:
                    arr(ox,oy,mix(ox,x1,t),mix(oy,y1,t),o,4)
                    tag(x1+22,y1-18,k,o)
            note(470,656,'取平方，再取平均',625,g.sub,31,cue(-1))
        else:
            tag(460,648,'示意轨迹，统计所有分子的贡献',b,703,cue(2))
        return
    foot(2,-1)


def table(n):
    hot=n==23
    v=cue(-2,2.02) if hot else 0
    temperature=round(330-30*v) if hot else 300
    p=m.fill(200,1.1,temperature)[1] if hot else 100
    desk(308,654,381)
    hose(456,535,711,451)
    basketball(308,451,204,.92 if hot else 0)
    gauge(711,363,180,p,0,150,'kPa',5,False,True)
    tag(686 if hot else 711,604 if hot else 627,f'{p:.0f} kPa',gold,417,cue(2,.25,.26) if n==1 else 1,56)
    if hot:
        tag(1191,185,'回到第一组　·　补气后',mint,687,z=44)
        tag(1191,275,'300 K 时绝压 220 kPa',ice,716,z=45)
        tag(1191,400,f'{temperature:.0f} K',gold,540,z=68)
        tag(1191,521,'7 L　·　气量不变',gray,688,z=42)
        tag(1191,666,f'220 × {temperature:.0f}/300 − 100 ≈ {p:.0f}',ice,622,cue(5),42)
        return
    tag(1172,201,'空气多 10%',mint,644,z=53)
    if n==2:
        tag(1172,312,'你的猜想',ice,633,z=44)
        tag(1172,441,'100 × 1.10',blue,624,cue(2),65)
        tag(1172,560,'= 110 kPa？',blue,635,cue(4),58)
        tag(1172,684,'先留着，待会儿核对',gray,712,cue(-1),40)
        return
    tag(1172,289,'同温　·　同体积',ice,638,z=41)
    for j,q in enumerate((blue,gold)):
        k=110+j*10
        a=pi*(.78+1.44*k/150)
        dot(711+145*cos(a),363+145*sin(a),8,q)
        y=421+j*129
        highlight=cue(-2+j,.55,.48)*(1-cue(-1,.5,.48)) if not j else cue(-1,.44,.42)
        box(951,y-50,451,104,q,12,a=.03+.2*highlight)
        box(951,y-50,451,104,q,12,4,.78)
        tag(1176,y,f'{k} kPa',q,434,z=63)
    tag(1172,696,'表针会停在哪一格？',ice,678,cue(-3),45)



def in_book():
    show=cue(-2,.96,.3)
    desk(411,662,500)
    basketball(411,443,223,show)
    if show<.98:
        box(816,189,650,492,'f6ebce',10)
        tag(1132,270,'§1.1',navy,579,z=55)
        tag(1132,367,'气体分子动理论',navy,568,z=53)
        tag(1132,454,'第 11–22 页',navy,518,z=45)
        for j,w in enumerate((492,522,460,296)):
            line(873,529+33*j,873+w,529+33*j,'a6a08e',5,.76)
    else:
        tag(1131,327,'篮球没动',ice,715,z=63)
        tag(1131,488,'谁在敲球皮？',gold,736,cue(-1),60)


def column():
    # Section of the oblique prism. Every velocity here is identical.
    x,y=830,381
    u=during(-3,-2)
    h=187
    area=[(x,y),(x+86,y-63),(x+86,y+h-63),(x,y+h)]
    line(x,171,x,673,gray,3)
    line(x+86,135,x+86,610,gray,3)
    p=cue(2,1.04)
    for j in range(4):
        a,b=area[j];c,d=area[(j+1)%4]
        poly([(a,b),(c,d),(c-582*p,d-144*p),(a-582*p,b-144*p)],blue,a=.11*p)
        line(a,b,a-582*p,b-144*p,mint,3,p)
    poly(area,gold,a=.60)
    poly(area,gold,4)
    tag(851,713,'面积 ΔA',gold,287,z=40)
    tag(476,157,'同一速度　·　侧视示意',mint,716,z=44)
    for j in range(4):
        v=(.12+.23*j)-u*.75
        px=x-582*v;py=y+83-144*v+[-42,31,-31,38][j]
        colr=gold if j==3 else ice
        if v>=0:
            point(px,py,colr,12)
            if v>.15:arr(px,py,px+77,py+19,colr,4)
        elif v>-.1:
            dot(x,py,20,colr,4)
    line(248,619,830,619,gray,3,p)
    for xx in (248,830):line(xx,602,xx,634,gray,4,p)
    tag(482,685,'|vₓ| Δt',ice,407,p,49)
    tag(1244,250,'斜柱里的分子',mint,544,z=47)
    tag(1244,387,'能在 Δt 内',ice,549,cue(3),54)
    tag(1244,489,'撞上这小块',gold,549,cue(3),55)
    tag(1244,643,'图 1.1　·　入射',gray,493,cue(2),38)


def press():
    # A local indentation follows the pad. The far hemisphere stays round.
    u=cue(2,.96,.12)*(1-cue(-1,.81,.3))
    depth=62*u
    x,y,r=371,442,221
    desk(x,y+r,494)
    c=g.c
    c.save()
    rim=[]
    for j in range(256):
        a=(j-128)*pi/128
        rim.append((x+r*cos(a)-depth*exp(-a*a/.054),y+r*sin(a)))
    c.new_path()
    for X,Y in rim:c.line_to(X,Y)
    c.close_path()
    c.clip()
    basketball(x,y,r,0)
    c.restore()
    poly(rim,'311f18',5)
    X=x+r-depth+6*(1-u)
    box(X,y-57,272,114,grad(0,y-59,0,y+59,'d58e68','ffca8c','c8784b'),55)
    box(X+37,y-47,106,68,'ffe0b7',31,a=.8)
    if u>.02:
        for i in range(-9,9):
            a=i*.05
            line(x+r*cos(a),y+r*sin(a),x+r*cos(a+.022),y+r*sin(a+.022),gold,4,u)
        line(X,y-8,X,y+8,ice,5,u)
        tag(377,166,'虚线是原来的球面',gold,641,u,39)
    line(X+183,y-35,X+183,y+15,'aa653e',4,.62)
    tag(1150,283,'按下去，再松开',gold,693,z=53)
    tag(1150,424,'气压差、球皮张力都影响手感',ice,708,cue(3),42)
    tag(1150,585,'数字只用于纸上练习',mint,649,cue(-1),42)


def counting():
    # The two counters stop at the last bar before the fourfold result is spoken.
    span=g.playing[2][0]-.52
    u=clamp((g.T-.12)/max(.5,span))
    tag(356,178,'只改横向速率',ice,596,z=44)
    tag(1096,178,'同一段时间　·　只数右壁',ice,846,z=44)
    for j,q in enumerate((blue,gold)):
        y=233+210*j
        track(112,y,u*2,j,q)
        k=int((2+2*j)*u)
        tag(363,y+130,'原来' if not j else '横向速率 × 2',q,580,z=41)
        tag(1092,y+130,f'{k} 次　·　每次 {j+1} 份',q,747,z=42)
    tag(408,692,'冲量 × 2　次数 × 2',ice,712,cue(3,.24,.12),42)
    tag(1142,692,'平均力 × 4',gold,711,cue(-1,.32,.27),55)


def same_air(n):
    if n==15 and g.T<g.playing[1][0]+.24:
        desk(386,677,470)
        basketball(386,449,228,.92)
        tag(1122,306,'回到篮球里',mint,693,z=58)
        tag(1122,471,'补进同样的空气',ice,731,z=47)
        return
    for j,q in enumerate((blue,mint)):
        x=131+735*j
        box(x,236,606,319,q,9,4)
        gas(x+8,244,590,301,count=(22 if j else 20),t=g.T,scale=1,arrows=n==15)
        tag(x+303,611,['20 个示意点','22 个示意点'][j],q,526,z=44)
        tag(x+303,169,['补气前　300 K','恢复同温　300 K'][j],q,679,z=42)
        if n==16 and cue(3)>.01:
            line(x+606,278,x+606,501,gold,9,cue(3))
    if n==15:
        tag(800,710,'快慢都有　·　同种气体同温，速率分布相同',gold,1427,cue(-1),47)
    else:
        tag(800,710,'平均每下不变，单位时间碰壁次数多 10%',gold,1436,cue(-1,.33,.32),46)


def readings(n):
    # Both rulers have exactly 4.35 px per kPa; the lower zero is shifted by p_out.
    factor=4.35
    X=266
    p=180 if n==22 else 200
    if n==17:
        f=cue(3,.86,.86)
        pressure=mix(200,100,f)
    elif n==18:
        pressure=mix(100,200,cue(3,1.07))
    elif n in (19,22):
        pressure=mix(p,m.fill(p,1.1)[0],cue(-1 if n==19 else 3,1.07,1.13))
    else:pressure=220
    if n in (17,18,19,20):
        txt(167,202,['拿到球外，表指零' if n==17 and f>.98 else '把表移到球外','把球外压强加回来','同温同容　·　理想气体','减去外压，才是表压'][n-17],46,mint,-1,1,maxw=815)
        if n==19:
            tag(1180,203,'气量 × 1.10',gold,553,cue(3),46)
        else:
            show=pressure-100
            gauge(1336,241,102,show,0,150,'kPa',5,n==20 and cue(3,.2,.25)<.02,True)
    else:
        tag(790,211,'换起点　·　外压仍是 100 kPa' if n==22 else '同样多 20 kPa　·　除以谁？',mint,1313,z=55)
    for j,q in enumerate((blue,gold)):
        k=100*j
        y=378+181*j
        tag(131,y,'绝压' if not j else '表压',q,213,z=46)
        x=X+factor*k
        line(x,y,X+factor*240,y,gray,4)
        for a in range(k,241,10):
            xx=X+factor*a
            line(xx,y,xx,y-(22 if a%20==0 else 12),gray,3)
            if a%40==0 or a==k:tag(xx,y+40,str(a-k),gray,117,z=32)
        value=pressure
        if j and (n==19 or n==20 and cue(3,.2,.25)<.02):
            tag(1409,y,'？',gold,210,z=57)
            continue
        if n in (21,22):
            line(X+factor*p,y-58,X+factor*p,y+3,ice,3)
            if value>p:line(X+factor*p,y-45,X+factor*value,y-45,q,9)
        point(X+factor*value,y,q,13)
        tag(1417,y+24,f'{value-k:.0f}',q,178,z=50)
    tag(1493,497,'kPa',ice,174,z=36)
    dash(X+435,323,X+435,560,mint,3)
    if n in (17,18,20):
        bracket(X,489,X+435,489,mint)
        tag(472,550,'外压 100 kPa',mint,414,z=39)
    if n==20 and cue(3,.2,.25)<.02:
        tag(800,697,'220 − 100 = ？',ice,1357,cue(2),49)
    if n==17:tag(800,697,'表压 = 绝对压强 − 外压',gold,1330,cue(3),49)
    if n==18:tag(800,697,'100 + 100 = 200 kPa',gold,1321,cue(-1,.36,.36),55)
    if n==19:tag(800,697,'200 × 1.10 = 220 kPa',blue,1321,cue(-1,.34,.33),53)
    if n==20:tag(800,697,'220 − 100 = 120 kPa' if cue(-1)<.1 else '220 − 100 = 120 kPa　·　多两成',gold,1431,cue(3,.22,.23),51)
    if n==21:
        tag(443,694,'20 ÷ 200 = 10%',blue,688,cue(2,.28,.28),48)
        tag(1148,694,'20 ÷ 100 = 20%',gold,685,cue(3,.28,.28),48)
    if n==22:
        tag(406,691,'80 → 98 kPa',gold,644,cue(4,.31,.31),47)
        tag(1132,691,'18 ÷ 80 = 22.5%',mint,687,cue(-1),48)


def scene(n):
    if n in (1,2,23):table(n)
    elif n==3:in_book()
    elif n==4:
        desk(412,662,499)
        basketball(412,443,221,.89)
        tag(412,446,'7 L',gold,376,z=61)
        tag(1179,209,'练习设定　·　理想气体',mint,753,z=44)
        tag(1179,355,'定容 7 L',ice,638,z=59)
        tag(1179,480,'等温 300 K',ice,655,cue(2,.36,.38),53)
        tag(1179,610,'外压 100 kPa',gold,652,cue(-2,.4,.43),53)
    elif n==5:column()
    elif n in (6,7,8):
        box_motion(n)
        side(['垂直墙面的分量','墙收到的冲量','只看同一面墙'][n-6],2,-1)
        if n==8:
            tag(1200,643,'往返  L + L = 2L',gold,663,cue(-1,.27,.29),44)
    elif n in (11,12,13,14):
        comparisons(n)
        side(['总的，还是局部的？','把力摊开','三个方向','统计许多微小撞击'][n-11],2,-1)
    elif n==9:comparisons(n)
    elif n==10:counting()
    elif n in (15,16):same_air(n)
    elif n==24:press()
    else:readings(n)


def closing():
    at=lambda word: next(j+1 for j,r in enumerate(g.playing) if word in r[2])
    # Segmentation can join adjacent phrases after narration is recorded.
    step=at("表从")
    gain=at("两成")
    shift=at("下一回")
    p=mix(100,120,cue(step,1.04,1.10))
    if cue(shift)<.16:
        hose(1240,501,1396,368)
        basketball(1115,431,170,.52)
        gauge(1396,304,124,p,0,150,'kPa',5,False,True)
        tag(1393,550,f'{p:.0f} kPa',gold,329,z=46)
        tag(442,249,'同温同容　·　外压 100 kPa',ice,813,z=42)
        tag(442,377,'空气多 10%',mint,804,cue(3),61)
        tag(442,498,'表压 100 → 120 kPa',gold,861,cue(step,.41,.3),53)
        tag(442,594,'表压多了 20%',gold,734,cue(gain,.36,.32),43)
    else:
        tag(449,241,'下一集　§1.2',mint,830,z=48)
        tag(449,395,'还能把压强',ice,710,z=62)
        tag(449,500,'降到零吗？',gold,702,z=66)
        tag(1241,190,'只测到两个正压读数',mint,626,z=41)
        line(1004,493,1470,493,gray,3)
        line(1004,493,1004,244,gray,3)
        tag(1004,538,'0',gray,68,z=39)
        tag(1374,606,'压强 / kPa',gray,381,z=38)
        for i in (1,2):
            x=1004+194*i
            y=290+63*i
            tag(x,538,str(20*i),ice,93,z=34)
            line(x,493,x,479,ice,3)
            point(x,y,mint,11)
        line(1198,353,1392,416,mint,4)
        u=cue(shift,1.5)
        if u>.001:dash(1198,353,1198-194*u,353-63*u,gold,4)
        tag(1004,290,'？',gold,75,u,51)
    endline()


def poster():
    hose(1233,621,1391,419)
    desk(1147,760,442)
    basketball(1131,507,246,.79)
    gauge(1399,357,144,100,0,150,'kPa',6,False,True)


def frame(row,t,burn=True):
    return g.compose(row,t,TITLES[row['id']-1],lambda: closing() if row['id']==25 else scene(row['id']),paper=False,burn=burn)

if __name__=='__main__':
    g.main(TITLES,frame)
