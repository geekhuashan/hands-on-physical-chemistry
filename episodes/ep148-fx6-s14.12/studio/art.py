"""第 148 集（§14.12 流变学简介）原创动画。请从本集目录运行，每镜只用镜内时间。"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from lesson import *
import model as m

PAPER_SHOTS = {3}
HONEY, LOTION = 'd9962a', 'd9ece8'
HQ, LQ = gold, mint
D1,D2 = m.shear_rate(2.),m.shear_rate(8.)
T1 = m.power_law_stress(D1,m.HONEY_ETA,1.)
TH,TL = m.power_law_stress(D2,m.HONEY_ETA,1.),m.power_law_stress(D2,m.LOTION_K,m.LOTION_N)


def plates(x,y,q,slide,s=1,arrow=10,length=86):
    """Parallel plates. The lower one is fixed."""
    with layer(x,y,s):
        poly([(-210,0),(210,0),(210+slide,-116),(-210+slide,-116)],q,a=.88)
        for k in range(1,6):
            line(-210+slide*k/6,-116*k/6,210+slide*k/6,-116*k/6,navy,2,.28)
        box(-250,0,500,28,ALLOY,4)
        box(-250+slide,-144,500,28,ALLOY,4)
        for k in range(9):line(-236+58*k,28,-252+58*k,48,g.sub,4)
        if arrow:arr(262+slide,-130,262+slide+length,-130,gold,arrow)


def meter(x,y,val,q=ice,a=1,z=66,w=280):
    box(x-w/2,y-52,w,104,'082036',18);box(x-w/2,y-52,w,104,q,18,4,.3+.7*a)
    tag(x,y,val,q,w-20,a,z)


def duo(answer):
    fast=1 if answer else cue(6,.6)
    u=(during(4,5)*60) if fast<.01 else (60+60*during(6,-1))
    if answer:u=40+80*during(3,-1)
    for x,name,q in ((430,'蜂蜜',HONEY),(1170,'防晒乳',LOTION)):
        plates(x-55,420,q,u*.8,.96,9,46+40*fast)
        tag(x,186,name,ice,500,1,54)
    return fast


def s01():
    f=duo(False)
    for x in (430,1170):
        tag(x-170,538,'慢慢推',g.sub,260,1,44);meter(x+110,538,'0.20 N',ice,cue(5))
        tag(x-170,656,'推快到 4 倍',gold,320,f,44)
    if f>.01:
        meter(540,656,'0.80 N',HQ,cue(-2));meter(1280,656,'？',LQ,cue(-1))
    tag(800,180,'厚 0.50 mm',g.sub,300,1,38);tag(800,228,'25 ℃',g.sub,300,1,38)


def s02():
    plates(400,440,LOTION,20+70*during(1,3),1.15,10,120)
    tag(430,220,'防晒乳　·　推快到 4 倍',gold,720,1,48)
    a=cue(4)
    for j,(t,q) in enumerate([('也要 0.80 N',HQ),('用不了这么多',LQ)]):
        y=306+170*j
        box(950,y-66,540,132,'082036',20);box(950,y-66,540,132,q,20,4,.3+.7*a)
        tag(1220,y,t,q,500,.35+.65*a,56)
    base('慢慢推时，都是 0.20 N',g.sub,42,706)


def spring(x,y,w,n,q,lw=7,amp=34):
    pts=[(x,y)]+[(x+w*(k+.5)/n,y+(amp if k%2 else -amp)) for k in range(n)]+[(x+w,y)]
    path(pts,q,lw)


def s03():
    def right():
        e=.5+.5*sin(g.T*2.2)
        tag(960,262,'弹簧',g.ink,220,1,46);spring(856,380,mix(150,230,e),8,COBALT)
        tag(1330,262,'水',g.ink,220,1,46)
        for k in range(3):path([(1220+6*j,350+34*k+9*sin(j*.5+g.T*3+k)) for j in range(37)],TEAL,7)
        a=cue(-2)
        arr(1000,500,1080,560,g.sub,6);arr(1290,500,1210,560,g.sub,6)
        tag(1145,612,'油漆、乳液、血液',g.ink,660,a,52)
    signpost('§14.12','流变学简介','第六版下册　第 491–496 页','受了力，怎么流？',right)


def layers(x0,y0,w,slide,n=7,h=330):
    for k in range(n):
        f=(k+.5)/n
        y=y0-h*f
        box(x0+slide*f,y-h/n/2+2,w,h/n-5,'2f9fc0',8,a=.35+.08*k)
        L=250*f
        if L>18:arr(x0+slide*f+w*.30,y,x0+slide*f+w*.30+L,y,gold,7)


def s04():
    t=during(3,5)
    layers(260,606,700,250*t)
    box(200,606,900,32,ALLOY,4);box(200+250*t,244,900,32,ALLOY,4)
    for k in range(14):line(214+66*k,638,194+66*k,664,g.sub,5)
    tag(1330,622,'不动',g.sub,240,cue(2),52)
    tag(1400,316,'最快',gold,240,cue(-1),52);tag(1290,520,'慢',blue,200,cue(-1),52)
    head('图 14.30　·　一层拖着一层',ice,44,158)


def s05():
    t=during(1,3);b=cue(-1,.8)
    plates(450,440,'2f9fc0',40+50*during(1,-1),.96,9,mix(36,84,b))
    bracket(178,330,178,440,ice,5,14);tag(180,520,'0.50 mm',ice,260,1,44)
    tag(450,236,f'{mix(2,8,b):.0f} mm/s',gold,400,1,60)
    tag(1130,226,'切速率 ＝ 速度差 ÷ 厚度',ice,720,cue(3),48)
    for j,(l,v,q,a) in enumerate([('2 ÷ 0.50',D1,blue,cue(4,.4,.15)),('8 ÷ 0.50',D2,gold,cue(-1,.4,.15))]):
        y=385+140*j
        tag(900,y,l,g.sub,260,.3+.7*a,44);bar(790,y+34,480,36,a*v/16,q)
        tag(1370,y+10,f'{v:.0f} s⁻¹',q,260,a,64)
    base('推快到 4 倍，切速率也是 4 倍',mint,46,700,cue(-1))


def s06():
    a=cue(2)
    box(180,330,520,210,ALLOY,10)
    for k in range(5):
        for j in range(3):
            arr(205+105*k,366+66*j,205+105*k+62*max(a,.35),366+66*j,gold,6)
    tag(440,266,'推力 0.20 N',gold,520,cue(1),50);tag(440,602,'面积 0.010 m²',ice,520,a,48)
    tag(1120,256,'切应力　τ ＝ F ÷ A',ice,760,cue(3),54)
    tag(1120,350,'0.20 ÷ 0.010 ＝ 20 Pa',gold,760,cue(3),54)
    line(800,428,1440,428,g.sub,2,.4)
    tag(1120,506,'黏度　η ＝ τ ÷ D',ice,760,cue(4),54)
    tag(1120,600,'越难推，黏度越大',mint,760,cue(-1),54)
    base('课本把切应力叫“切力”　·　式 14.35',g.sub,38,708)


def ratio(tau,q,last,k2,kv):
    """Two readings on common scales, then their quotient."""
    tag(330,206,'切速率 / s⁻¹',blue,520,1,42);tag(870,206,'切应力 / Pa',gold,520,1,42);tag(1330,206,'黏度 / (Pa·s)',q,420,1,42)
    for j,(D,T,a,v) in enumerate([(D1,T1,1,1),(D2,tau,k2,kv)]):
        y=330+190*j
        tag(95,y,'慢' if not j else '快',ice,100,1,52)
        bar(160,y-38,340,76,a*D/16,blue);tag(560,y,f'{D:.0f}',blue,110,a,60)
        bar(650,y-38,340,76,a*T/80,gold);tag(1060,y,f'{T:.0f}',gold,120,a,60)
        tag(1150,y,'→',g.sub,90,v,54)
        tag(1330,y,f'{T/D:g}' if T/D!=5 else '5',q,300,v,92)


def s07():
    ratio(TH,HQ,'',cue(3,.7),cue(-3))
    base('除出来不变　·　牛顿流体',HQ,52,690,cue(-1))


def s08():
    ratio(TL,LQ,'',cue(1,.7),cue(-3,.5,-.1))
    tag(870,612,'0.40 N，只多一倍',gold,560,cue(2),44)
    base('推得越快，它越稀',LQ,54,702,cue(-1))


def s09():
    t=during(4,6)
    y0,y1=266,620
    box(150,y0-30,1300,24,ALLOY,4);box(150,y1+6,1300,24,ALLOY,4)
    with layer(opacity=.20):box(150,y0-6,1300,y1-y0+12,LOTION)
    for k in range(18):
        cx,cy=scatter(k,250,y0+50,1100,y1-y0-100)
        gx,gy=(480 if k%2 else 1050)+70*sin(k*2.1),440+84*cos(k*1.7)
        u=t
        x,yy=mix(gx,cx,u),mix(gy,cy,u)
        drift=((g.T*(yy-y0)/(y1-y0)*-20)) if u>.9 else 0
        strand(x,yy,150,'f6d9a0',7,mix(k*1.1,0,u),mix(20,6,u),1,1.5,k)
    for k in range(16):
        cx,cy=scatter(k+5,220,y0+40,1160,y1-y0-80)
        gx,gy=(480 if k%2 else 1050)+92*cos(k*2.4),440+92*sin(k*2.4)
        dot(mix(gx,cx,t),mix(gy,cy,t),17,'bfe9ff',a=.85)
    if t>.05:arr(1180,180,1180+220*t,180,gold,9)
    tag(430,178,'放着不动　·　缠在一起',ice,720,clamp(1-2.4*t),50)
    tag(560,178,'推快了　·　顺着流向排好',LQ,860,clamp(2.4*t-1.4),50)
    base('一层一层好滑开',mint,50,706,cue(-1))


def flow_axes():
    return axes(230,614,900,400,[(0,'0'),(40,'40'),(80,'80'),(120,'120')],[(0,'0'),(8,'8'),(16,'16')],'切应力 τ / Pa','切速率 D / s⁻¹',0,130,0,20)


def s10():
    xy=flow_axes()
    a=cue(1);tg=cue(4,.9)
    for (T,q,n_,k) in ((TH,HQ,'蜂蜜',1),(TL,LQ,'防晒乳',2)):
        line(*xy(0,0),*xy(T*tg*1.13,16*tg*1.13),q,6,.9)
        dot(*xy(T,16),16,q)
        tag(xy(T,0)[0]+(108 if T>50 else -106),xy(0,16)[1]-(0 if T>50 else 12),n_,q,230,1,48)
    if .01<cue(2)<1 or g.T<g.playing[3][0]:
        dot(*xy(130,0),16,gold,5,cue(2)*(1-cue(3)));dot(*xy(0,20),16,gold,5,cue(3)*(1-cue(4)))
    tag(1340,300,'线越陡',LQ,400,cue(5),58);tag(1340,380,'越稀',LQ,400,cue(-1),58)
    tag(1340,520,'黏度 ＝ 横 ÷ 竖',ice,420,cue(-1),44)


def s11():
    xy=axes(190,614,1240,420,[(0,'0'),(40,'40'),(80,'80'),(120,'120')],[(0,'0'),(8,'8'),(16,'16')],'切应力 τ / Pa','切速率 D / s⁻¹',0,130,0,20)
    def trail(f,q,k,sec,lo=0,hi=20):
        a=cue(k,sec,.1)
        if a>.005:path([xy(f(d),d) for d in (mix(lo,hi,a*j/80) for j in range(81))],q,8)
    trail(lambda d:m.HONEY_ETA*d,HQ,1,1.2)
    trail(lambda d:m.LOTION_K*d**.5,LQ,2,1.2)
    trail(lambda d:m.SLURRY_K*4.6*d**m.SLURRY_N/2.6,red,5,1.2,0,14.6)
    a=cue(-2,.9)
    if a>.01:
        line(*xy(0,0),*xy(30,0),GRAPE,9,a);path([xy(30+2.5*d,d) for d in (20*a*j/40 for j in range(41))],GRAPE,8)
        dot(*xy(30,0),13,GRAPE)
    tag(xy(112,0)[0],xy(0,19.2)[1],'牛顿　蜂蜜',HQ,320,cue(1,.5,-.5),44)
    tag(xy(17,0)[0],xy(0,14.4)[1],'假塑性',LQ,260,cue(4),44)
    tag(xy(112,0)[0],xy(0,9.2)[1],'胀性',red,220,cue(7),44)
    tag(xy(64,0)[0],xy(0,19.4)[1],'塑性',GRAPE,200,cue(-1),44)
    head('图 14.31　·　四条流变曲线',g.sub,38,144)


def s12():
    p=cue(4,1.,.1);go=cue(5,1.6)
    # brush
    box(160,560,760,44,'5f8fb0',18)
    for k in range(20):box(200+22*k,484,11,78,'dff0f4',3)
    path([(214+4.2*k,456-20*sin(k*.18)*1) for k in range(96)],'f4fbff',52)
    for k in range(5):path([(232+84*k+5*j,430+6*sin(j*.4)) for j in range(12)],'7ccbd6',7)
    if p<.6:
        arr(420,300,420,378,blue,9);tag(420,250,'自己的重量',blue,420,cue(3)*(1-p),48)
    with layer(735,300,opacity=p):
        box(-190,-58,300,116,'e6eef2',30);box(110,-26,46,52,'c94f45',6)
        line(-40,-150,-40,-72,gold,11);poly([(-40,-60),(-58,-92),(-22,-92)],gold)
        line(-40,150,-40,72,gold,11);poly([(-40,60),(-58,92),(-22,92)],gold)
        if go>.01:path([(160,0),(160+120*go,4*sin(g.T*3))],'f4fbff',34)
    x=1260;y0=620;h=360
    box(x-60,y0-h,120,h,g.sub,10,a=.14)
    lev=mix(.26*cue(3),.82,cue(4,1.2,-.1))
    box(x-60,y0-h*lev,120,h*lev,gold if lev>.55 else blue,10)
    Y=y0-h*.55
    line(x-110,Y,x+110,Y,GRAPE,7)
    tag(1440,Y,'门槛',GRAPE,180,1,50)
    tag(x,664,'切应力',ice,300,1,44)
    tag(1230,214,'没过门槛，不动',blue,620,cue(3)*(1-cue(5)),50);tag(1230,214,'过了门槛，才流',gold,620,cue(-1),50)
    base('塑性流体　·　门槛叫塑变值',g.sub,40,712)


def s13():
    for j,x in enumerate((430,1170)):
        fast=j
        with layer(opacity=1 if not j else .3+.7*cue(4)):
            box(x-290,230,580,380,'e9dcc0',22,a=.20);box(x-290,230,580,380,ALLOY,22,6)
            jam=cue(5,.8) if j else 0
            sx=x+(150*sin(g.T*1.1) if not j else mix(-150,20,cue(4,.5)))
            for k in range(28):
                X,Y=scatter(k,x-250,270,500,300)
                if not j:
                    dx=X-sx;dy=Y-430
                    if abs(dx)<64:X+=(64-abs(dx))*(1 if dx>0 else -1)*.8
                else:
                    tx,ty=sx+46+47*(k%5),306+50*(k//5)
                    X,Y=mix(X,tx,jam),mix(Y,ty,jam)
                dot(X,Y,24,'f3e6c4');dot(X,Y,24,'b89a5e',4)
            box(sx-14,186,28,360,'c9d3d8',12)
    tag(430,164,'慢慢搅',blue,560,1,52);tag(1170,164,'猛地一搅',red,560,cue(4),52)
    tag(430,654,'让得开',blue,560,cue(3),50);tag(1170,654,'挤死了，变硬',red,560,cue(-1),50)
    base('浓淀粉糊　·　固体常超过四成',g.sub,40,722)


def s14():
    brush=cue(3,1.6)
    level=cue(-3,1.6,-.2)
    box(160,210,1280,300,'e9e1d0',8)
    w=mix(0,1120,brush)
    if w>4:
        for k in range(12):
            y=246+21*k
            box(190,y,w,mix(13,21.5,level),'3b9a8c',4)
    if brush<.995:
        X=190+w
        with layer(X+20,360):
            box(-26,-130,64,260,'d8c7a0',6);box(38,-60,54,120,'8a5c2e',8);box(92,-22,180,44,'b9783e',16)
    xy=graph(330,712,1000,112,[],[],'','',0,10,0,1)
    f=lambda z:.92-.72*ease((z-2.0)/.8) if z<5.5 else .20+.72*(1-exp(-(z-5.5)/1.4))
    e=10*during(3,-1)
    curve(xy,f,0,max(.05,e),gold,8)
    tag(200,630,'稠',gold,120,1,46);tag(1420,650,'时间 →',g.sub,180,1,38)
    tag(620,556,'刷的时候稀',ice,420,cue(4),46);tag(1060,556,'停手，慢慢稠回来',mint,520,cue(5),46)
    head('触变　·　同一温度',ice,46,158,cue(-1))


def s15():
    xy=axes(260,616,1000,430,[],[],'切应力 τ','切速率 D',0,115,0,21)
    up,down=m.thixotropy_loop(20.,60)
    # Schematic loop, drawn wider than the model so the gap reads on a phone.
    top=up[-1][0]
    up2=[(top*(d/20)**.52,d) for _,d in up];dn2=[(top*(d/20)**1.0,d) for _,d in down]
    a=cue(1,2.2,.1);b=cue(2,1.8,.1)
    if cue(-2)>.01:poly([xy(*p) for p in up2+dn2],gold,0,.22*cue(-2))
    path([xy(*p) for p in up2[:max(2,round(61*a))]],blue,8)
    if b>.02:path([xy(*p) for p in dn2[:max(2,round(61*b))]],mint,8)
    if a>.5:
        p,q=xy(*up2[26]),xy(*up2[30]);arr(p[0],p[1],q[0],q[1],blue,8)
    if b>.5:
        p,q=xy(*dn2[28]),xy(*dn2[34]);arr(p[0],p[1],q[0],q[1],mint,8)
    tag(xy(86,0)[0],xy(0,7.6)[1],'越推越快',blue,360,1,48)
    tag(xy(26,0)[0],xy(0,13.4)[1],'慢回来',mint,300,cue(2),48)
    tag(1400,330,'围出的圈',gold,320,cue(4),48)
    tag(1400,400,'没来得及',ice,320,cue(-1),44);tag(1400,456,'重新搭好',ice,320,cue(-1),44)
    head('图 14.32　·　示意',g.sub,38,144)


def cupof(x,q,climb,spin):
    n=60
    top=[]
    for k in range(n+1):
        u=(k/n-.5)*2
        if climb:y=390+26*spin*(1-exp(-((abs(u)-.1)/.5)**2))-150*spin*exp(-(u/.20)**2)
        else:y=390+86*spin*exp(-(u/.50)**2)-44*spin*abs(u)**2
        top.append((x+236*u,y))
    with layer(opacity=.8):poly([(x-236,640)]+top+[(x+236,640)],q)
    path(top,GLASS,6)
    path([(x-242,260),(x-242,646),(x+242,646),(x+242,260)],ALLOY,9)
    box(x-15,196,30,400,'d5dde0',10)
    # rotation mark
    for k in range(2):
        t=g.T*3+k*pi
        dot(x+15*cos(t),236,6,navy)


def s16():
    a=cue(1,1.6);b=cue(5,2.4)
    cupof(430,'2f88b4',False,a);cupof(1170,'c9a24a',True,b)
    tag(270,212,'水',blue,300,1,54)
    tag(1380,212,'长链胶液',gold,330,cue(4),48)
    if a>.1:
        for d in (-1,1):arr(430+d*70,540,430+d*190,540,ice,9)
    if b>.1:
        for k in range(3):ellipse(1170,470+52*k,150-22*k*0,22,'f6e3a8',5,.8)
        for d in (-1,1):arr(1170+d*205,574,1170+d*80,574,red,9)
    tag(430,694,'往外甩，中间凹',blue,620,cue(3),48);tag(1170,694,'往里收，往上爬',gold,620,cue(-1),48)
    tag(800,420,'图 14.33',g.sub,220,1,36)


def s17():
    duo(True)
    for x,f_,e,q,k in ((430,'0.80 N','5 → 5',HQ,-5),(1170,'0.40 N','5 → 2.5',LQ,-1)):
        meter(x-170,548,f_,q,cue(k) if x>800 else cue(5),62,290)
        tag(x+170,520,'黏度',g.sub,220,1,38);tag(x+170,576,e,q,280,cue(-2) if x>800 else cue(4),56)
    tag(430,660,'4 倍的力',HQ,500,cue(5),50);tag(1170,660,'2 倍的力',LQ,500,cue(-1),50)
    base('25 ℃　·　层流，不打滑　·　黏度 / (Pa·s)',g.sub,38,724)


def s18():
    with layer(opacity=.28):box(140,250,700,300,LOTION,40)
    box(140,550,700,60,'c98f6a',10)
    for k in range(24):
        X,Y=scatter(k,190,290,600,220);dot(X,Y,15 if k%3 else 9,gold)
    for k in range(5):arr(220+130*k,160,220+130*k,246,GRAPE,7)
    tag(490,654,'抹开的一层',ice,600,1,46)
    a=cue(3,.9)
    with layer(opacity=a):
        dash(700,390,960,330,g.sub,3)
        for x,r,t in ((1070,118,'30 nm'),(1360,59,'15 nm')):
            dot(x,390,r,'3a6f95');dot(x,390,r,gold,9);tag(x,548,t,ice,240,1,50)
    tag(1215,214,'半径减半',ice,500,a,52)
    tag(1215,654,'最外层占比，会翻倍吗？',gold,700,cue(-1),48)


def poster():
    for y,n_,q in ((470,'蜂蜜',HONEY),(720,'防晒乳',LOTION)):
        plates(1120,y,q,90,.92,10,80);tag(1180,y-176,n_,ice,300,z=46)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
