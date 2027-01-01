"""第 147 集（§14.11 唐南平衡）原创动画。请从本集目录运行，每镜只用镜内时间。"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from lesson import *
import model as m

PAPER_SHOTS = {3}
NEG, NA, CL = red, gold, blue
ST=m.equal_volume_state(15.)


def ion(x,y,q,text,r=21,a=1):
    dot(x,y,r,q,a=a)
    txt(x,y,text,r*1.5,navy,b=1,a=a)


def big(x,y,charged=True,r=46,a=1,n=8):
    """One macro-ion, or a neutral protein."""
    with layer(x,y,opacity=a):
        pts=[((r+5*sin(3*t+g.T*.7))*cos(t),(r+5*cos(4*t-g.T*.5))*sin(t)) for t in (2*pi*k/50 for k in range(51))]
        poly(pts,'7a4f8f' if charged else '6b93a8')
        path(pts,GRAPE if charged else 'b6cfda',4)
        if charged:
            for k in range(n):
                t=2*pi*k/n
                txt(r*.66*cos(t),r*.66*sin(t),'−',r*.55,ice,b=1)


def pool(x,y,w,h,holes=9):
    """Two rooms of equal volume with a membrane. Origin is the centre."""
    with layer(x,y):
        with layer(opacity=.34):box(-w/2,-h/2,w,h,'2f88b4',16)
        gap=h/holes
        for k in range(holes):box(-6,-h/2+gap*k+gap*.2,12,gap*.6,ice,4)
        box(-w/2,-h/2,w,h,ALLOY,16,6)


def pools(x,y,charged,add,cl=None,w=640,h=300,even=0.):
    pool(x,y,w,h)
    for k in range(4):
        X,Y=scatter(k,x-w/2+60,y-h/2+60,w/2-130,h-120)
        big(X,Y,charged,38)
    for k in range(14):
        b=clamp(add*14-k)
        X,Y=scatter(k,x+36,y-h/2+28,w/2-72,h-56)
        if k%2:
            X2,Y2=scatter(k,x-w/2+36,y-h/2+28,w/2-72,h-56)
            X,Y=mix(X,X2,even),mix(Y,Y2,even)
        if b>0:ion(X,Y,CL,'−',13,b)
    if cl:
        for j,(v,show) in enumerate(cl):
            X=x+(-1 if not j else 1)*w/4
            tag(X,y+h/2+48,v,CL if v!='？' else gold,w/2-20,show,60)


def s01():
    tag(430,160,'不带电的蛋白质',ice,680,1,48);tag(1170,160,'带负电的蛋白质',GRAPE,680,cue(-2),48)
    a=cue(4,1.1)
    pools(430,370,False,a,[('7.5',cue(-3,.5,-.7)),('7.5',cue(-3,.5,-.7))],even=cue(-3,1.1,.1))
    pools(1170,370,True,a,[('？',cue(-1)),('？',cue(-1))])
    tag(800,664,'氯离子',CL,300,cue(-3),46)
    base('单位 mmol/L　·　等体积　·　25 ℃',g.sub,40,720)


def s02():
    pools(440,400,True,1,[('？',1),('？',1)],700,350)
    a=cue(3,.5,.4)
    for j,(hs,name) in enumerate([((120,120),'一样多'),((76,164),'一少一多')]):
        x=1030+310*j
        with layer(opacity=.3+.7*a):
            for k,h in enumerate(hs):box(x-82+94*k,520-h*1.35,70,h*1.35,CL,8)
            line(x-110,520,x+110,520,g.sub,4)
            tag(x,584,name,ice,300,1,48)
    tag(1185,250,'氯离子停在哪里？',gold,640,a,52)
    tag(440,188,'刚倒进去时',g.sub,500,1,42)
    base('不再变化以后，会是哪一种？',gold,48,706,cue(-1))


def s03():
    def right():
        big(1130,410,True,104)
        for k in range(15):
            t=2*pi*k/15+.12*sin(g.T+k)
            a=clamp(cue(3,1.6)*15-k)
            if a>0:ion(1130+(178+20*(k%2))*cos(t),410+(178+20*(k%2))*.86*sin(t),BRASS,'+',20,a)
        tag(1130,640,'过不了膜　·　带负电',g.ink,700,cue(3),44)
    signpost('§14.11','唐南平衡','第六版下册　第 488–490 页','它怎样管住小离子？',right)


def ucell(x,y,rise,charged,n=5):
    """Osmotic cell. The left level rises while water enters."""
    w,h=600,270
    with layer(x,y):
        top=-h/2+74
        with layer(opacity=.5):
            box(-w/2,top-rise*78,w/2-7,h/2-top+rise*78,'7a5aa0' if charged else '2f88b4',6)
            box(7,top+rise*26,w/2-7,h/2-top-rise*26,'2f88b4',6)
        line(-w/2+4,top-rise*78,-10,top-rise*78,GLASS,5);line(10,top+rise*26,w/2-4,top+rise*26,GLASS,5)
        for k in range(8):box(-6,top+4+26*k*(h/2-top)/200,12,15,ice,4)
        line(0,-h/2-40,0,top,ALLOY,9)
        path([(-w/2,-h/2-44),(-w/2,h/2),(w/2,h/2),(w/2,-h/2-44)],ALLOY,8)


def s04():
    t=during(3,5)
    ucell(450,420,t,False)
    for k in range(4):big(*scatter(k,210,400,180,110),False,34)
    for k in range(4):
        if .02<t<.98:
            u=(g.T*.5+k/4)%1
            arr(560-120*u,392+38*k,512-120*u,392+38*k,blue,6)
    tag(300,612,'蛋白质',ice,260,1,46);tag(600,612,'纯水',blue,260,1,46)
    tag(1170,270,'1 mmol/L　·　25 ℃',g.sub,620,1,44)
    tag(1170,396,'2.48 kPa',gold,620,cue(-1),84)
    tag(1170,496,'顶住水要的压力',ice,620,cue(-1),48)
    base('渗透压只数粒子的个数',mint,48,706,cue(-1))


def s05():
    pool(800,400,1240,420,11)
    big(440,400,True,80,n=10)
    pull=cue(4,.9)*(1-cue(-2,.9))
    for k in range(15):
        t=2*pi*k/15+.1*sin(g.T*1.3+k)
        x,y=440+(138+22*(k%2))*cos(t),400+(134+18*(k%2))*sin(t)
        if k in (0,1,14):x=mix(x,826+26*(k%3),pull);y=mix(y,400+70*(k if k<2 else -1),pull)
        ion(x,y,NA,'+',19,clamp(cue(3,1.2)*15-k+.2))
    tag(1120,300,'纯水',ice,340,1,50)
    a=cue(-2)
    if a>.01:
        arr(900,400,660,400,NEG,10);tag(1140,410,'被负电拉回来',NEG,430,a,50)
    tag(440,652,'1 个大离子　＋　15 个钠离子',gold,800,cue(3),46)
    base('一走，两边就带上电了',ice,46,716,cue(-1))


def s06():
    a=cue(1)
    for k in range(16):
        x,y=150+82*(k%8),270+92*(k//8)
        if k==0:big(x,y,True,34)
        else:ion(x,y,NA,'+',26,clamp(a*16-k))
    tag(440,458,'1 ＋ 15 ＝ 16',gold,640,a,60)
    b=cue(2,1.)
    for j,(name,v,q,z) in enumerate([('不带电',2.48,g.sub,1),('带电',mix(2.48,39.66,b),gold,1)]):
        y=560+78*j
        tag(190,y,name,q,200,1,44);bar(310,y-26,820,52,v/40,q)
        tag(1300,y,f'{[2.48,39.66][j]:.2f} kPa',q,320,1 if not j else cue(3),54)
    tag(1180,270,'直接拿去算摩尔质量',ice,620,cue(4),44)
    tag(1180,372,'20　→　1.25',red,620,cue(-1),74)
    tag(1180,448,'kg/mol',g.sub,620,cue(-1),40)
    line(880,210,880,480,g.sub,2,.35)


def room(x,name,rows):
    """Concentration rows written under one room."""
    for j,(ion_,v,q,a) in enumerate(rows):
        tag(x-70,590+58*j,ion_,q,150,a,46);tag(x+80,590+58*j,v,q,190,a,52)


def ions_state(move,y=350,h=330,w=1180,add=1.):
    """Dots are mmol/L. Left: P 1, Na 15 + x. Right: Na, Cl 15 - x. `move` is x."""
    pool(800,y,w,h,9)
    big(800-w/4,y,True,54,n=9)
    def L(k):
        X,Y=scatter(k,800-w/2+36,y-h/2+30,w/2-84,h-60)
        if hypot(X-800+w/4,Y-y)<84:Y+=92 if Y>y else -92
        return X,min(y+h/2-26,max(y-h/2+26,Y))
    def R(k):return scatter(k,844,y-h/2+30,w/2-84,h-60)
    for k in range(15):ion(*L(k),NA,'+',15)
    for k in range(15):
        for s,q,j in (('+',NA,k),('−',CL,k+15)):
            a=clamp(add*16-k)
            if a<=0:continue
            p=R(j);u=ease(clamp(move-(14-k)))
            if 14-k<move:
                d=L(j+6)
                p=(mix(p[0],d[0],u),mix(p[1],d[1],u))
            ion(*p,q,s,15,a)


def s07():
    a=cue(2,1.4)
    ions_state(0,add=a)
    tag(505,550,'左',g.sub,100,1,40);tag(1095,550,'右',g.sub,100,1,40)
    tag(505,620,'氯离子　0',CL,460,cue(-1),60)
    tag(1095,620,'氯离子　15',CL,460,cue(3),60)
    base('图 14.29　·　单位 mmol/L',g.sub,40,710)


def s08():
    pool(800,420,1240,420,7)
    for k in range(3):
        u=(g.T*.20+k/3)%1
        x=mix(1310,470,u);y=300+120*k
        line(x-34,y,x+34,y,ice,6,.7*min(1,8*u,8*(1-u)))
        a=min(1,8*u,8*(1-u))
        ion(x-40,y,CL,'−',34,a);ion(x+40,y,NA,'+',34,a)
    for k in range(2):big(290,330+190*k,True,46)
    arr(1180,420,1010,420,CL,9)
    head('一个氯，带上一个钠',ice,52,160,cue(2))
    base('两边都不带电',mint,50,700,cue(-1))


def s09():
    for j,(nna,ncl,x) in enumerate([(8,2,420),(4,4,1180)]):
        with layer(opacity=.34):box(x-310,216,620,300,'2f88b4',18)
        for k in range(nna):ion(*scatter(k,x-270,250,540,230),NA,'+',24)
        for k in range(ncl):ion(*scatter(k+9,x-270,250,540,230),CL,'−',24)
        tag(x,586,'钠 × 氯',ice,500,cue(4),60)
    for k in range(8):box(794,222+38*k,12,24,ice,4)
    a=cue(-2)
    tag(800,586,'＝',gold,120,a,84)
    pulse=.5+.5*sin(g.T*4)
    if a>.5:
        arr(700,300,900,300,gold,7+pulse*2);arr(900,430,700,430,gold,7+pulse*2)
    head('碰在一起，才能成对过去',ice,48,156,cue(3))
    base('稀溶液近似　·　来回一样多',mint,46,696,cue(-1))


def s10():
    x=5*cue(1,1.9,-.15)
    full=cue(2)
    for j,(a,b,X,k) in enumerate([(15+x,x,410,3),(15-x,15-x,1190,6)]):
        tag(X,196,'左' if not j else '右',g.sub,100,1,46)
        # area = product, same scale on both sides
        u=13.6
        w,h=a*u,max(b,.02)*u
        with layer(opacity=.45):box(X-w/2,500-h,w,h,mint,2)
        box(X-w/2,500-h,w,h,mint,2,5)
        tag(X,540,f'钠 {a:.0f}',NA,300,1,54)
        tag(X+w/2+86,500-h/2,f'氯 {b:.0f}',CL,160,1,54)
        tag(X,628,f'{a*b:.0f}',gold,300,1,84)
    tag(800,628,'＝',gold,120,cue(-1),84)
    line(800,180,800,560,g.sub,2,.35)
    base('过去 x ＝ c₁² ÷ (zc₂ ＋ 2c₁) ＝ 5 mmol/L',ice,44,716,cue(3))


def s11():
    vals=[('钠',ST['na_left'],NA),('氯',ST['cl_left'],CL),('钠',ST['na_right'],NA),('氯',ST['cl_right'],CL)]
    for k,(n_,v,q) in enumerate(vals):
        x=340+230*k+(230 if k>1 else 0)
        h=17*v
        hi=1 if n_=='氯' else .45
        with layer(opacity=hi):
            box(x-72,600-h,144,h,q,10);tag(x,640,n_,q,140,1,46)
        tag(x,600-h-46,f'{v:.0f}',q,160,hi,68)
    line(200,600,1430,600,g.sub,4)
    for k in range(13):box(794,200+33*k,12,20,ice,4)
    tag(225,182,'左',g.sub,120,1,44);tag(1150,182,'右',g.sub,120,1,44)
    base('平衡了，氯离子还是 5 比 10',mint,50,710,cue(-1))


def s12():
    pool(800,400,1240,360,9)
    for k in range(4):big(300+120*(k%2)+20*(k//2),310+170*(k//2),True,48)
    for k in range(3):ion(540+70*k,[286,520,300][k],CL,'−',22,.6)
    for k in range(7):ion(*scatter(k,1110,250,260,300),CL,'−',22,.6)
    w=14*(sin(g.T*3.1))*(1-.6*cue(-1))
    X=800+w
    ion(X,400,CL,'−',44)
    a,b=cue(4),cue(-2)
    if a>.01:arr(1090,400,mix(1080,866,a),400,CL,9);tag(1000,344,'想跑',CL,170,a,50)
    if b>.01:arr(510,400,mix(520,734,b),400,NEG,9)
    tag(470,636,'负电往回推',NEG,560,b,50);tag(1130,636,'右边更浓',CL,560,cue(1),50)
    tag(800,166,'膜电势约 18 mV，左边低',g.sub,760,b,42)
    base('两股力气正好顶住',mint,52,708,cue(-1))


def s13():
    def col(x,parts,k):
        y=590
        for (v,q,t) in parts:
            h=v*13.5
            box(x-90,y-h,180,h-4,q,6)
            txt(x,y-h/2-2,t,min(44,h*1.1) if h>20 else 30,navy if h>20 else ice,b=1)
            y-=h
        return y
    with layer(opacity=.3+.7*cue(2)):
        y=col(360,[(20,NA,'钠 20'),(5,CL,'氯 5'),(1,GRAPE,'')],1)
        tag(360,y-44,'26',ice,200,1,64)
        tag(170,y+8,'蛋白质 1',GRAPE,180,1,38)
    with layer(opacity=.3+.7*cue(5)):
        y2=col(680,[(10,NA,'钠 10'),(10,CL,'氯 10')],2);tag(680,y2-44,'20',ice,200,1,64)
    a=cue(-3)
    if a>.01:
        bracket(800,590-26*13.5,800,590-20*13.5,gold,5,14);tag(890,590-23*13.5,'差 6',gold,170,a,54)
    tag(360,640,'左',g.sub,100,1,44);tag(680,640,'右',g.sub,100,1,44)
    for j,(r_,v,q) in enumerate([(16,'39.66',g.sub),(6,'14.87',gold),(1,'2.48',g.sub)]):
        Y=300+124*j;aa=cue(-2) if j==1 else .8
        tag(1080,Y,f'{r_} 倍',q,170,aa,50);tag(1330,Y,v+' kPa',q,330,aa,54)
    tag(1200,206,'渗透压',ice,400,1,46)
    base('式 14.31　·　浓度单位 mmol/L',g.sub,38,712)


def s14():
    xy=axes(230,600,1160,370,[(0,'0'),(100,'100'),(200,'200'),(300,'300'),(400,'400'),(500,'500')],[(1,'1'),(6,'6'),(11,'11'),(16,'16')],'右边开始加的盐 / (mmol/L)','渗透压是中性时的几倍',0,520,0,17)
    f=lambda c:m.equal_volume_state(max(c,0))['ratio_to_pi1']
    c=mix(15,500,during(1,3)**1.6)
    path([xy(v,f(v)) for v in (500*(k/240)**2 for k in range(241)) if v<=c+.01],gold,7)
    dash(*xy(0,1),*xy(520,1),mint,4)
    dot(*xy(15,6),13,gold);tag(xy(15,6)[0]+130,xy(15,6)[1]-18,'6 倍',gold,200,1,50)
    dot(*xy(c,f(c)),15,red)
    a=cue(3)
    tag(xy(450,0)[0],xy(0,4.4)[1],'1.22 倍',red,300,a,60)
    tag(xy(250,0)[0],xy(0,3.6)[1],'虚线　中性蛋白质，1 倍',mint,560,1,42)


def s15():
    top=20.
    rows=[('不加盐',m.equal_volume_state(0)['m_app_kg_mol'],'1.25'),('加 15 mmol/L',ST['m_app_kg_mol'],'3.33'),('加 500 mmol/L',m.equal_volume_state(500)['m_app_kg_mol'],'16.4')]
    for j,(n_,v,t) in enumerate(rows):
        y=300+124*j;a=cue([1,2,4][j],.9) if j else 1
        tag(300,y,n_,ice,360,1,48)
        bar(520,y-36,760,72,a*v/top,gold if j==2 else g.sub)
        if j<2:tag(520+760*v/top+100,y,t,ice,170,a,58)
        else:tag(980,y,t,navy,200,a,58)
    X=520+760
    dash(X,232,X,620,mint,5,.95);tag(X,196,'真值 20',mint,300,1,50)
    tag(900,656,'算出来的摩尔质量 / (kg/mol)',g.sub,900,1,40)
    base('浓盐水里，差不多只数大分子',mint,48,718,cue(-2))


def s16():
    t=cue(-3,1.,.1);s=cue(-1,1.6,.7)
    with layer(opacity=.3):box(150,190,1300,470,'2f88b4',20)
    R=mix(mix(150,200,cue(4,1.6)),122,s)
    dot(620,425,R,'9fe0e8',a=.35);dot(620,425,R,GLASS,6)
    for k in range(12):
        r=R*sqrt((k+.5)/12)*.86;th=2.39996*k
        X,Y=620+r*cos(th),425+r*sin(th)
        tag(X,Y,'−',red,60,1,50)
        ion(X+19,Y-17,NA,'+',13)
    for k in range(26):
        a=clamp(t*26-k)
        if a<=0:continue
        X,Y=scatter(k,180,215,1240,420)
        if hypot(X-620,Y-425)<224 or (X>960 and 280<Y<500):continue
        ion(X,Y,NA if k//2%2 else CL,'+' if k//2%2 else '−',15,a)
    for k in range(6):
        th=k*pi/3+.3;q=ice
        d=-1 if s<.05 else 1
        on=cue(4)*(1-t) if s<.05 else s*(1-.55*s)
        if on>.03:
            r0,r1=(R+96,R+24) if d<0 else (R+20,R+92)
            arr(620+r0*cos(th),425+r0*sin(th),620+r1*cos(th),425+r1*sin(th),blue,9)
    tag(1170,330,'水往里钻' if s<.05 else '水跑出来',ice,460,cue(4) if s<.05 else s,58)
    tag(1170,446,'撒盐',gold,460,t,58)
    base('里外差得少了，珠子就缩',mint,48,712,cue(-1))


def s17():
    less=cue(4,1.,.1)
    with layer(opacity=.42):box(130,300,1340,230,'b5433f',30)
    for y in (300,530):
        for k in range(17):box(134+79*k,y-9,62,18,'e79a86',8)
    n=9
    for k in range(n):
        X,Y=scatter(k,190,350,1180,130)
        a=1 if k<3 else 1-less
        if a>.02:big(X+14*sin(g.T*.8+k),Y,True,34,a)
    for k in range(6):
        x=270+212*k
        inn=clamp(1-2*less)
        if inn>.02 and cue(3)>.01:
            arr(x,222,x,222+66*cue(3)*inn,blue,8);arr(x,612,x,612-66*cue(3)*inn,blue,8)
        out=clamp(2*less-1)
        if out>.3:
            arr(x+80,290,x+80,290-76*out,gold,9);arr(x+80,540,x+80,540+76*out,gold,9)
    tag(400,164,'把水留在里面',blue,560,cue(3)*clamp(1-2*less),50)
    tag(1150,164,'水渗到外面',gold,560,clamp(2*less-1),50)
    base('蛋白质太少，人会浮肿',gold,48,710,cue(-1))


def s18():
    tag(430,160,'不带电的蛋白质',ice,680,1,48);tag(1170,160,'带负电的蛋白质',GRAPE,680,1,48)
    pools(430,370,False,1,[('7.5',1),('7.5',1)],even=1)
    pool(1170,370,640,300)
    for k in range(4):
        X,Y=scatter(k,1170-320+60,280,190,180);big(X,Y,True,38)
    for k in range(5):ion(*scatter(k+3,886,250,250,240),CL,'−',13)
    for k in range(10):ion(*scatter(k,1206,248,248,244),CL,'−',13)
    tag(1010,568,'5',CL,200,cue(-1),64);tag(1330,568,'10',CL,200,cue(-1),64)
    tag(800,652,'氯离子 / (mmol/L)',CL,500,1,42)
    base('等体积　·　25 ℃　·　稀溶液　·　膜不漏蛋白质',g.sub,40,716)


def plates(x,y,s,q,slide,force,hidden=False):
    with layer(x,y,s):
        poly([(-210,0),(210,0),(210+slide,-110),(-210+slide,-110)],q,a=.85)
        box(-250,0,500,26,ALLOY,4);box(-250+slide,-136,500,26,ALLOY,4)
        arr(262+slide,-123,350+slide,-123,gold,10)


def s19():
    t=during(2,3)
    for x,name,q in ((430,'蜂蜜','d9962a'),(1170,'防晒乳','d9ece8')):
        plates(x-40,440,1,q,90*t,1)
        tag(x,230,name,ice,500,1,54)
        tag(x,540,'慢慢推　0.20 N',g.sub,560,1,46)
    a=cue(-2)
    tag(800,632,'推快到 4 倍',gold,700,a,54)
    base('力也都是 4 倍吗？',gold,54,706,cue(-1))


def poster():
    pools(1160,430,True,1,[('？',1),('？',1)],660,330)
    tag(1160,210,'氯离子',CL,400,z=52)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
