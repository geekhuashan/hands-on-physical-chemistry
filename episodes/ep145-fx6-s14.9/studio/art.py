"""第 145 集（§14.9 凝胶）原创动画。请从本集目录运行，每镜只用镜内时间。"""
from math import hypot,radians,tan
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from lesson import *
import model as m

PAPER_SHOTS = {3}
JELLY, SOUP = 'f0b75a', 'd99a3c'
CHAIN, KNOT = 'f6d9a0', 'ff8061'


def jelly_cup(x,y,s,tilt,level,jelly=True,hide=0,ghosts=0):
    """A tilted cup. `level` is the surface angle in the cup frame, 0 when it holds."""
    with layer(x,y,s,radians(tilt)):
        # Cup frame: mouth up, half-width 130, depth 250. The cut keeps the same area.
        half,depth,fill=118,262,142
        slope=tan(radians(-level))
        L,R=fill+half*slope,fill-half*slope
        pts=[(-half,depth-8),(half,depth-8),(half,depth-8-R),(-half,depth-8-L)]
        g.c.save()
        poly(pts,JELLY if jelly else SOUP,a=.93)
        line(-half,depth-8-L,half,depth-8-R,'fff0c4',6)
        for j in range(4):
            dot(-76+50*j,depth-60-22*(j%2),7,'fff0c4',a=.35)
        g.c.restore()
        path([(-half-9,-6),(-half-9,depth),(half+9,depth),(half+9,-6)],ALLOY,9)
        line(-half-20,-9,half+20,-9,HIGHLIGHT,13)
        if hide>0:
            box(-half-2,44,2*half+4,depth-50,'17425a',8,a=hide)


def stand(x,y):
    line(x-190,y,x+190,y,g.sub,3,.5)


def pair(answer):
    for j in (0,1):
        x=425+750*j
        stand(x,622)
        tag(x,232,'没化过' if not j else '化开，再冷藏',blue if not j else gold,620,z=50)
    t=cue(3,1.1) if not answer else 1
    jelly_cup(425+80*t,386,.92,45*t,0)
    with layer():
        if answer:
            up=cue(-1,1.0,.5)
            jelly_cup(1175+80*up,386,.92,45*up,0)
        else:
            warm=cue(5,.6)*(1-cue(7,.8))
            up=cue(-1,.9,.2)
            jelly_cup(1175+80*up,386,.92,45*up,0,hide=up)
            if warm>.02:
                box(1025,566,300,56,'c75a33',12,a=.75*warm)
                tag(1175,595,'40 ℃ 温水',PAPER,280,warm,34)
            if cue(-1,.9,.2)>.6:qmark(1150,520,120)


def s01():
    head('同一批果冻　·　含水 96%')
    pair(False)
    base('都放在 8 ℃　·　都斜到 45°',ice,44)


def s02():
    head('8 ℃　·　盖好，水没少')
    a=cue(3,.5,.7)
    for j,(name,lv,q) in enumerate([('站住，斜着不动',0,mint),('流平，和桌面一样平',45,blue)]):
        x=425+750*j
        stand(x,622)
        with layer(opacity=.35+.65*a):
            jelly_cup(505+750*j,386,.92,45,-lv)
        tag(x,232,name,q,660,1,48)
    qmark(840,440,150,a)
    base('化过一次的这杯，会是哪一种？',gold,48)


def s03():
    def right():
        box(880,268,500,300,JELLY,26,a=.92)
        box(900,286,460,34,'fff0c4',17,a=.55)
        tag(1130,400,'水  96%',navy,430,cue(3),66)
        tag(1130,490,'明胶  4%',BRICK,430,cue(3),46)
    signpost('§14.9','凝胶','第六版下册　第 476–480 页','水这么多，为什么不流？',right)


NODES=[(300,300),(520,250),(760,310),(1010,255),(1270,315),(400,470),(640,450),(890,480),(1140,455),(300,620),(540,630),(780,620),(1020,635),(1290,600)]
LINKS=[(0,1),(1,2),(2,3),(3,4),(0,5),(1,6),(2,6),(2,7),(3,8),(4,8),(5,6),(6,7),(7,8),(5,9),(5,10),(6,10),(7,11),(7,12),(8,12),(8,13),(9,10),(10,11),(11,12),(12,13)]


def net(open_=0.,knots=1.,fade=1.,grow=1.,sway=5):
    """Chains between knots. `open_` lets go of the knots and never cuts a chain."""
    for k,(a,b) in enumerate(LINKS):
        f=clamp(grow*len(LINKS)-k)
        if f<=0:continue
        (x,y),(X,Y)=NODES[a],NODES[b]
        mx,my=(x+X)/2,(y+Y)/2
        L=hypot(X-x,Y-y)*mix(1,.72,open_)
        th=atan2(Y-y,X-x)+open_*(.9*sin(k*2.3)+.12*sin(g.T+k))
        mx+=open_*38*sin(k*1.9+g.T*.5);my+=open_*26*cos(k*2.7+g.T*.6)
        strand(mx,my,L*f,CHAIN,7,th,sway+13*open_,fade,1.6,k)
    for k,(x,y) in enumerate(NODES):
        a=clamp(knots*len(NODES)-k)
        if a>0:
            dot(x,y,25*a,KNOT,a=.22*a)
            dot(x,y,14*a,KNOT)


def s04():
    w=cue(-1,1.)
    box(190,196,1210,486,'2f88b4',24,a=.10+.28*w)
    net(grow=.25+.75*during(1,3),knots=cue(4,1.4))
    tag(640,388,'结',KNOT,90,cue(4,.5,-.5),50)
    head('放大看　·　示意',g.sub,38,154)
    base('一张大网，把水兜在里面',mint,48,724,w)


def s05():
    box(190,196,1210,486,'2f88b4',24,a=.36)
    net(fade=.55,knots=1)
    for k in range(15):
        u=((.06+.062*k+g.T*(.050+.006*(k%4)))%1)
        x=mix(212,1376,u);y=242+(k*137)%400+24*sin(5*u*pi+k)
        g.ball(x,y,13,blue if k%2 else mint)
    head('网不动，小离子照样跑',ice,46,154)
    base('琼脂盐桥　·　离子过得去，液体不乱流',gold,46,724,cue(-1))


def thermo(x,y,val,q):
    box(x-120,y-46,240,92,'0a2438',18)
    box(x-120,y-46,240,92,q,18,4)
    tag(x,y,val,q,220,z=52)


def s06():
    t=cue(2,2.4)
    box(190,196,1210,486,mix_color(t),24,a=.38)
    g.c.save();g.c.rectangle(196,200,1198,478);g.c.clip()
    net(open_=t,knots=1-t,sway=6)
    g.c.restore()
    thermo(1390,250,f'{mix(8,40,cue(1,1.4)):.0f} ℃',red)
    head('加热　·　结散了，链子没断',ice,46,154,cue(2))
    base('果冻成了汤',gold,50,724,cue(-1))


def mix_color(t):
    a,b=(0x2f,0x88,0xb4),(0x8a,0x5a,0x3a)
    return ''.join(f'{round(mix(p,q,t)):02x}' for p,q in zip(a,b))


def s07():
    t=cue(2,1.8)
    with layer(50,120,.62):
        box(190,196,1210,486,'2f88b4',24,a=.38)
        g.c.save();g.c.rectangle(196,200,1198,478);g.c.clip()
        net(open_=1-t,knots=t)
        g.c.restore()
    thermo(540,172,f'{mix(40,8,cue(1,1.1)):.0f} ℃',blue)
    stand(1275,622)
    up=cue(-1,1.,.9)
    jelly_cup(1275+80*up,386,.92,45*up,0)
    tag(1260,232,'45°　站住了',mint,500,cue(-1,.4,-.3),54)
    base('结重新打上，网又连起来',mint,48,712,cue(3))


def junction(x,y,s=1,inq=blue,outs=3,a=1):
    with layer(x,y,s,opacity=a):
        for k,th in enumerate([pi,-.72,0,.72]):
            q=inq if k==0 else (gold if k<=outs else g.sub)
            line(52*cos(th),52*sin(th),150*cos(th),150*sin(th),q,11)
            dot(150*cos(th),150*sin(th),17,q)
        dot(0,0,54,KNOT)


def s08():
    junction(560,420,1.55)
    arr(120,420,292,420,blue,9)
    tag(205,352,'来的路',blue,260,cue(4),46)
    a=cue(5)
    with layer(opacity=a):
        for dy in (-176,0,176):
            arr(850,420+dy,990,420+dy*1.22,gold,8)
        tag(1235,420,'还能往外接 3 条',gold,440,z=52)
    head('假设每个结有四个接头',ice,46,154)
    base('平均接上　> 1 条　·　网就连得起来',mint,50,712,cue(-2))


def generations(x,y,b,q,prog):
    """Ten live branches, followed for six steps of the average b per step."""
    for k in range(7):
        a=clamp(prog*6.4-k+.9)
        if a<=0:break
        nn=10*b**k
        for j in range(round(nn)):
            dot(x+88*k+25*(j//10),y-25*(j%10),10,q,a=a)
        if k in (0,6):tag(x+88*k+13*(nn//10.01),y+48,f'{round(nn)} 条',q,150,a,42)


def s09():
    head('树状网络模型　·　每个结还能往外接 3 条',ice,42,154)
    for j,(p,q,first,last) in enumerate([(.40,mint,1,4),(.30,red,5,7)]):
        x=90+770*j
        a=cue(first,.5,.6)
        b=m.branching_factor(4,p)
        with layer(opacity=.25+.75*a):
            tag(x+330,248,f'3 × {p:.2f} = {b:.1f}',q,600,1,62)
            generations(x+44,572,b,q,during(first,last))
    line(800,216,800,664,g.sub,2,.4)
    tag(425,702,'越长越大',mint,600,cue(4),50)
    tag(1185,702,'长着长着就断了',red,660,cue(-1),50)


def s10():
    head('课本的一队阴离子　·　感胶离子序',ice,44,154)
    names=m.HOFMEISTER_ANIONS
    n=len(names)
    widths=[156,232,216,104,150,172,108,84,150]
    x=(1600-sum(widths)-10*(n-1))/2
    for k,(s,w) in enumerate(zip(names,widths)):
        q=mint if k<3 else (ice if k==3 else gold)
        lit=cue(2) if k==0 else (cue(3) if k==n-1 else (cue(5) if k==3 else cue(4,.6)))
        box(x,322,w,118,q,16,a=.08+.14*lit)
        tag(x+w/2,381,s,q,w-8,.35+.65*lit,46)
        x+=w+10
    a=cue(2);b=cue(3)
    if a>.5:arr(700,520,110,520,mint,8)
    if b>.5:arr(840,520,1490,520,gold,8)
    tag(405,584,'帮着凝',mint,420,a,54)
    tag(1165,584,'拦着凝',gold,420,b,54)
    line(770,462,770,620,g.sub,3,.5*cue(5))


def s11():
    line(800,210,800,660,g.sub,2,.4)
    tag(425,232,'明胶　·　软链',blue,640,cue(2),50)
    tag(1175,232,'硅胶　·　硬骨架',gold,640,cue(5),50)
    dry=cue(3,1.2)*(1-cue(4,1.2))
    s=mix(1,.52,dry)
    with layer(425,610,s):
        box(-210,-300,420,300,JELLY,30,a=.9)
        for k in range(6):strand(-120+120*(k%3),-210+110*(k//3),104,'fff0c4',7,.4*(-1)**k,12)
    with layer(1175,610,opacity=.3+.7*cue(5)):
        box(-210,-300,420,300,'b9cbd4',12,a=.92)
        for k in range(20):
            X=-166+83*(k%5)+10*(k//5%2);Y=-258+72*(k//5)
            dot(X,Y,20,'23485c')
            dot(X,Y,14,'4fb2d8',a=(1-cue(6,1.))*.9)
    tag(425,702,'泡水加热，还能再凝',mint,660,cue(4),48)
    tag(1175,702,'孔还在，变不回去',red,660,cue(-1),48)


def s12():
    wet=cue(5,1.8)
    box(140,262,1320,420,'6f7f86',18)
    for k in range(40):
        dot(170+(k*197)%1260,290+(k*83)%370,5+k%4,'55656c')
    w=mix(44,86,wet)
    deep=mix(430,676,wet)
    poly([(800-w*.62,262),(800+w*.62,262),(806,deep),(794,deep)],'0c2230')
    path([(800,deep-10),(788,deep+20 if deep<650 else 680)],'0c2230',6)
    poly([(800-w,176),(800+w,176),(800+w*.34,430),(800-w*.34,430)],'b98348')
    for k in (-1,0,1):line(800+k*w*.45,186,800+k*w*.18,420,'8a5c2e',4)
    if cue(4)>.01:
        for k in range(9):
            u=(g.T*1.1+k*.23)%1
            dot(800-130+32*k,120+u*70,8,blue,a=cue(4)*(1-u*.5))
    for d in (-1,1):
        if wet>.05:arr(800+d*(w+20),330,800+d*(w+20+170*wet),330,gold,11)
    tag(372,214,'浇水　→　胀大',gold,480,cue(5),50)
    tag(1200,610,'石头裂了',PAPER,500,cue(-1),56)


def s13():
    t=.18+.82*during(2,3)
    x,y,w,h=520,236,420,420
    shrink=92*t
    box(x,y,w,h,'2f88b4',20,a=.22)
    box(x+12,y+30,w-24,max(6,shrink),'68c4ee',8,a=.75)
    box(x+12+14*t,y+32+shrink,w-24-28*t,h-46-shrink,'f6f3e6',16)
    for k in range(12):
        fx=.14+.24*(k%4);fy=.16+.32*(k//4)
        X=x+12+14*t+(w-24-28*t)*fx;Y=y+32+shrink+(h-46-shrink)*fy
        dot(X,Y,12,KNOT,a=.75)
        if k%4<3:line(X,Y,X+(w-24-28*t)*.24,Y,'c89a5a',5,.7)
        if k<8:line(X,Y,X,Y+(h-46-shrink)*.32,'c89a5a',5,.7)
    path([(x-6,y-10),(x-6,y+h),(x+w+6,y+h),(x+w+6,y-10)],ALLOY,9)
    for k in range(5):
        u=(g.T*.5+k/5)%1
        dot(x+70+k*70,mix(y+h-90,y+44+shrink*.5,u),8,blue,a=sin(pi*u)*(1-.5*t))
    tag(1220,304,'挤出来的水',blue,440,cue(3),52)
    dash(1010,300,950,y+32+shrink/2,blue,4,cue(3))
    tag(1220,508,'收紧的网',gold,440,cue(2),52)
    dash(1060,508,920,530,gold,4,cue(2))
    base('离浆　·　总量不变，网自己收紧',mint,48,712,cue(-1))


def s14():
    stir=cue(2,.7)*(1-cue(4,1.))
    x,y,w,h=440,270,720,400
    box(x,y,w,h,'7f9f68',22,a=.55)
    for k in range(18):
        X=x+70+116*(k%6);Y=y+84+116*(k//6)
        for across in (1,0):
            if (k%6==5 if across else k//6==2):continue
            th=(0 if across else pi/2)+stir*(1.5*sin(k*1.7+across)+g.T*1.2)
            strand(X+58*across+stir*26*sin(g.T*3+k),Y+58*(1-across)+stir*20*cos(g.T*3+k),
                   mix(116,64,stir),'e3f2c0',7,th,5)
    for k in range(18):
        dot(x+70+116*(k%6),y+84+116*(k//6),13*(1-stir),KNOT)
    path([(x-8,y-30),(x-8,y+h+6),(x+w+8,y+h+6),(x+w+8,y-30)],ALLOY,9)
    with layer(x+w/2+150*stir*sin(g.T*4.2),y+170,1,.15*stir*cos(g.T*4.2)):
        box(-13,-205,26,370,'d8c7a0',12)
    tag(228,372,'一搅',gold,250,cue(2),54);tag(228,450,'变稀',gold,250,cue(2),54)
    tag(1370,372,'一停',mint,250,cue(4),54);tag(1370,450,'变稠',mint,250,cue(4),54)
    head('触变　·　温度没有变',ice,46,164,cue(-2))


RING=m.liesegang_rings(6.0,.28,5)


def dish(x,y,R,prog,lab=False):
    dot(x,y,R+16,ALLOY,10)
    dot(x,y,R,'e8b04a',a=.85)
    k0=R/(RING[-1]['r_mm']*1.13)
    front=prog*RING[-1]['r_mm']*1.05
    for r in RING:
        a=clamp((front-r['r_mm'])*1.6+.3)
        if a>0:dot(x,y,r['r_mm']*k0,'8c2f1c',r['width_mm']*k0*1.15,a*.95)
    dot(x,y,min(front,2.6)*k0+14,'dbe7ee',a=.95)
    return k0


def s15():
    t=during(3,4)
    dish(560,452,232,.14+.9*t)
    drop=1-cue(3,.7)
    if drop>.02:droplet(560,452-225*drop,20,'dbe7ee')
    tag(1180,262,'硝酸银　AgNO₃',ice,640,cue(3,.5,.8),48)
    dash(940,276,600,436,g.sub,3,.7*cue(3))
    tag(1180,404,'胶里有重铬酸钾',gold,640,cue(2,.5,.6),48)
    tag(1180,546,'一圈圈的沉淀',red,640,cue(-1),54)
    tag(1180,616,'重铬酸银',red,640,cue(-1),42)
    head('图 14.27　·　李泽冈环',ice,44,152)


def s16():
    x0,y0,W,H=190,620,1220,330
    xy=graph(x0,y0,W,H,[],[],'','',0,10,0,1.15)
    t=during(1,8)
    front=.9+8.7*t
    rings=[3.0,7.0]
    def silver(r):return max(0,1.05*(1-r/max(front,.1))**.75) if r<front else 0
    def dichro(r):
        v=.62
        for k,R in enumerate(rings):
            on=clamp((front-R)*1.1)
            if R>front:continue
            v-=.58*on*exp(-((r-R)/1.15)**2)
        return max(.02,v)
    for R in rings:
        on=clamp((front-R)*1.1)
        if on>0:box(xy(R,0)[0]-34,y0-300*on,68,300*on,'a33a22',8)
    curve(xy,silver,0,10,ice,7)
    curve(xy,dichro,0,10,gold,7)
    tag(330,256,'银离子',ice,260,1,46)
    tag(1290,404,'重铬酸根',gold,300,1,46)
    a=cue(5)
    if a>.01:
        bracket(xy(3.35,0)[0],y0+38,xy(5.3,0)[0],y0+38,mint,4,12)
        tag(xy(4.4,0)[0],y0+82,'抽空了，不沉淀',mint,420,a,46)
    tag(1310,y0+44,'离中心越远 →',g.sub,300,1,36)
    head('攒够了，才沉淀一圈',ice,46,156,cue(3))


def s17():
    x0,x1,y=170,1040,420
    R=[r['r_mm'] for r in RING];k=(x1-x0)/(R[-1]-R[0])
    X=[x0+(r-R[0])*k for r in R]
    for j,(x,r) in enumerate(zip(X,RING)):
        box(x-9-3*j,y-170,18+6*j,240,'a33a22',8)
    for j in range(4):
        a=cue(1+j//2,.5,-.1-.35*(j%2)) if j<3 else cue(3)
        if a>.01:bracket(X[j]+14+3*j,y+112,mix(X[j]+14,X[j+1]-14-3*j,a),y+112,gold,5,13)
    tag((x0+x1)/2,y+182,'间距越来越宽',gold,700,cue(3),54)
    a=cue(4)
    with layer(1315,410,opacity=.25+.75*a):
        for k2,(r,q) in enumerate([(190,'7d4a3a'),(162,'e7c9a6'),(128,'a4553a'),(96,'f1dcc0'),(66,'b9694a'),(38,'f6ead8')]):
            path([((r+9*sin(3*t+k2))*cos(t),(r*.86+8*cos(2*t+k2))*sin(t)) for t in (2*pi*i/80 for i in range(81))],q,0)
    tag(1315,640,'玛瑙切面',g.sub,420,a,42)
    head('从中心往外量',ice,46,160)


def cutchains(x,cut):
    for k in range(9):
        X=x-210+210*(k%3);Y=330+120*(k//3)
        th=.5*sin(k*2.1)
        if not cut:
            strand(X,Y,216,CHAIN,8,th*.35,10)
        else:
            t=cue(4,1.3)
            for d in (-1,0,1):
                strand(X+d*(70+22*t)*cos(th),Y+d*16*t+26*t*sin(k+d),mix(74,50,t),CHAIN,8,th+d*.9*t,6)
    if not cut:
        for k in range(6):dot(x-105+210*(k%2),330+120*(k//2),16,KNOT)


def s18():
    line(800,210,800,660,g.sub,2,.4)
    tag(425,232,'链子完整',mint,620,1,50)
    tag(1175,232,'链子被剪短',red,620,cue(2),50)
    with layer(65,0,.9):cutchains(400,False)
    with layer(118,0,.9):cutchains(1175,True)
    tag(425,692,'冷下来，还能打结',mint,660,cue(2),48)
    tag(1175,656,'煮太久　·　生菠萝的酶',gold,690,cue(4),44)
    if cue(-1)>.01:tag(1175,716,'再冷也是汤',red,500,cue(-1),50)


def s19():
    head('8 ℃　·　水没少　·　链子没断',ice,46)
    pair(True)
    for j in (0,1):tag(655+750*j,560,'45°',mint if j else ice,160,cue(-1) if j else 1,60)
    base('拆掉的是结，结又打上了',mint,50,706,cue(-2))


def s20():
    box(190,206,1210,420,'2f88b4',24,a=.26)
    t=cue(2,1.6)
    for k in range(8):
        x=300+150*k;y=330+170*(k%2)
        coil(x,y,mix(40,62,t),CHAIN,6,k*1.3)
    for k in range(7):
        a=cue(4,.9,-.1*k)
        if a>.01:strand(360+150*k,mix(210,300+250*((k*3)%4)/3,a),40,red,8,k,3,a)
    tag(800,672,'掺 1% 的短链　·　平均摩尔质量会变多少？',gold,1400,cue(4),46)
    head('下一集　·　大分子溶液',ice,44,156,cue(3))


def poster():
    stand(1180,690)
    jelly_cup(1075,392,1.12,45,0)
    tag(1195,248,'45°　？',gold,420,z=66)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
