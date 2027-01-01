"""第 146 集（§14.10 大分子溶液）原创动画。请从本集目录运行，每镜只用镜内时间。"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from lesson import *
import model as m

PAPER_SHOTS = {3}
LONG, SHORT = mint, red
PURE = m.binary_blend_state(0.,1.)
MIX = m.binary_blend_state(1.,1.)
HUGE = m.binary_blend_state(1.,10000.)


def flask(x,y,s=1,short=0.,count=7):
    """Clear polymer solution in front of a grid. The lines stay sharp."""
    with layer(x,y,s):
        for k in range(8):line(-150+43*k,-292,-150+43*k,0,'5fa6c8',2,.34)
        for k in range(7):line(-160,-286+45*k,160,-286+45*k,'5fa6c8',2,.34)
        water(-158,-246,316,240,'2f88b4',a=.34)
        for k in range(count):
            coil(-104+70*(k%4)+30*(k//4),-184+98*(k//4)+14*sin(k*2),31,LONG,4.5,k*1.7)
        for k in range(count):
            a=clamp(short*count-k)
            if a>0:strand(*scatter(k,-132,-220,264,200),24,SHORT,7,k*1.1,3,a)
        path([(-166,-300),(-166,-16),(-148,0),(148,0),(166,-16),(166,-300)],ALLOY,8)


def read(x,y,label,val,q,a=1,z=62,hidden=False):
    box(x-170,y-58,340,116,'082036',18,a=.9)
    box(x-170,y-58,340,116,q,18,3,a=.25+.75*a)
    tag(x,y-30,label,g.sub,320,1,32)
    if hidden and a<1:txt(x,y+20,'？',62,gold,b=1,a=1-a)
    tag(x,y+20,val,q,320,a,z)


def s01():
    tag(430,160,'100 g 长链',LONG,620,1,50)
    tag(1170,160,'再加 1 g 短链',SHORT,620,cue(4),50)
    flask(430,542,1.05)
    flask(1170,542,1.05,cue(4,1.6))
    read(430,646,'平均摩尔质量 / (kg/mol)','100',LONG,cue(3))
    read(1170,646,'平均摩尔质量 / (kg/mol)','？',gold,cue(-1))


def s02():
    flask(430,560,1.15,1)
    tag(430,666,'掺了 1 g 短链',SHORT,600,1,46)
    for j,(name,val,q,a) in enumerate([('用光去测',f'{MIX["mm"]:.2f}',LONG,cue(1,.5,.4)),('用渗透压去测','？',gold,cue(3))]):
        y=292+230*j
        tag(900,y,name,ice,420,a,50)
        box(1120,y-74,340,148,'082036',20,a=.9);box(1120,y-74,340,148,q,20,4,.3+.7*a)
        tag(1290,y,val,q,300,a,78)
    tag(1180,656,'kg/mol',g.sub,500,1,40)


def s03():
    def right():
        n=12
        t=.25+.75*during(2,4)
        pts=[(880+44*k,390+70*sin(k*.9)) for k in range(n)]
        for k in range(1,round(n*t)):line(*pts[k-1],*pts[k],g.ink,9)
        for k in range(round(n*t)):dot(*pts[k],20,BRICK if k%2 else TEAL)
        tag(1130,246,'一节接一节',g.ink,600,cue(2),50)
        tag(1130,566,'相对分子质量　> 10⁴',g.ink,700,cue(3),54)
    signpost('§14.10','大分子溶液','第六版下册　第 480–488 页','这就叫大分子',right)


def s04():
    line(800,196,800,650,g.sub,2,.4)
    tag(420,206,'胶体粒子',gold,640,1,50);tag(1180,206,'大分子',LONG,640,1,50)
    dot(420,430,142,gold,7);dot(420,430,136,gold,a=.13)
    for k in range(37):
        r=21*sqrt(k);th=2.39996*k
        g.ball(420+r*cos(th),430+r*sin(th),15,'e5b567')
    coil(1180,430,150,LONG,8,.8,7)
    tag(420,632,'许多分子聚成一颗，有界面',gold,690,cue(2),44)
    tag(1180,632,'一团就是一条链，没有界面',LONG,690,cue(2),44)
    base('放多久也不会自己沉下去',ice,46,712,cue(-1))


LEN=[90,170,250,330,420,540,690]


def s05():
    for k,L in enumerate(LEN):
        a=clamp(1.3+during(1,3)*8-k)
        strand(250+L/2,216+62*k,L*a,(SHORT if k<2 else LONG),9,0,11,1,L/70,k)
    tag(1240,330,'有长有短',ice,500,cue(3),60)
    tag(1240,470,'按什么平均？',gold,560,cue(-1),60)
    base('同一瓶里取出来的链',g.sub,40,700)


def vote(x,y,w,h,text,q,a=1):
    with layer(x,y,opacity=a):
        box(-w/2,-h/2,w,h,PAPER,12);box(-w/2,-h/2,w,h,q,12,5)
        txt(0,0,text,min(58,h*.6),navy,b=1,maxw=w-16)


def s06():
    strand(430,290,560,LONG,11,0,16,1,8)
    strand(430,470,90,SHORT,11,0,11,1,1.4)
    for y,k in ((290,2),(470,3)):
        flow(760,y,900,y,g.sub,cue(k))
        vote(1030,y,170,104,'1 票',LONG if y<400 else SHORT,cue(k))
    tag(1310,380,'一样大',ice,340,cue(3),52)
    head('数均　·　一条链投一票',ice,48,160,cue(-1))
    tag(800,640,'数均 ＝ 总质量 ÷ 总条数',gold,1300,cue(-1),54)
    tag(800,710,'条数用物质的量表示　·　式 14.23',g.sub,1300,cue(-1),36)


def s07():
    strand(430,290,560,LONG,11,0,16,1,8)
    strand(430,470,90,SHORT,11,0,11,1,1.4)
    t=cue(2,1.)
    for y,k,w0,h0 in ((290,2,320,172),(470,2,62,38)):
        flow(760,y,mix(900,1030-w0/2-18,t),y,g.sub,1)
        vote(1040,y,mix(170,w0,t),mix(104,h0,t),'重' if y<400 else '轻',LONG if y<400 else SHORT)
    head('质均　·　谁重，票就大',ice,48,160,cue(-1))
    tag(800,640,'质均 ＝ 每份质量占比 × 它的摩尔质量，加起来',gold,1400,cue(-1),50)
    tag(800,710,'式 14.24',g.sub,1300,cue(-1),36)


def s08():
    line(800,196,800,650,g.sub,2,.4)
    tag(420,206,'渗透压',gold,640,1,54);tag(1180,206,'光散射',LONG,640,cue(3),54)
    box(170,270,500,310,'2f88b4',16,a=.28)
    for k in range(11):dash(500,276+28*k,500,292+28*k,ice,6,.9)
    for k in range(7):
        x,y=230+(k*83)%220,312+(k*71)%230
        (coil(x,y,24,LONG,4,k) if k%2 else strand(x,y,26,SHORT,7,k,3))
        a=cue(1,.3,-.15*k)
        if a>.01:dot(x,y,37,gold,4,a)
    tag(588,420,'溶剂',ice,150,1,40)
    with layer(opacity=.25+.75*cue(3)):
        poly([(860,404),(860,436),(1500,436),(1500,404)],'dff6a8',a=.5)
        for k,(x,big) in enumerate([(980,1),(1150,0),(1290,1),(1420,0)]):
            if big:
                for j in range(8):
                    th=j*pi/4+.2;L=78+12*sin(g.T*3+j)
                    line(x+44*cos(th),420+44*sin(th),x+L*1.3*cos(th),420+L*1.3*sin(th),'f4ffb8',5,.85*cue(4))
                coil(x,420,42,LONG,5,k)
            else:
                strand(x,420,26,SHORT,8,.3,3)
    tag(420,640,'一条算一个　→　数均',gold,690,cue(2),48)
    tag(1180,640,'越长越亮　→　质均',LONG,690,cue(-1),48)
    base('课本表 14.11',g.sub,34,714)


def twin(y,name,a,b,la,lb,ta,tb):
    tag(190,y,name,ice,230,1,50)
    bar(310,y-70,960,58,ta*a,LONG);bar(310,y+12,960,58,tb*b,SHORT)
    tag(1408,y-41,la,LONG,230,ta,48);tag(1408,y+41,lb,SHORT,230,tb,48)


def s09():
    n1,n2=[1000*x for x in MIX['moles']]
    twin(300,'质量',1.,.01,'100 g','1 g',cue(2,.8,.3),cue(4,.5,.3))
    line(150,408,1480,408,g.sub,2,.3)
    twin(520,'条数',1.,n2/n1,f'{n1:.0f} mmol',f'{n2:.0f} mmol',cue(3,.9,.2),cue(-1,.9,.2))
    base('短链每条只有 1% 重　·　1 g 也有同样多条',gold,48,690,cue(5))
    head('例 14.2　·　长链和短链',g.sub,38,156)


def column(x,val,top,q,h=360,y=610,w=150,a=1):
    box(x-w/2,y-h,w,h,g.sub,10,a=.12)
    box(x-w/2,y-h*clamp(val/top),w,h*clamp(val/top),q,10)


def s10():
    t=cue(2,1.,.2);r=cue(-1,.7,.3)
    tag(430,262,'101 g',ice,500,cue(1),70)
    line(250,324,610,324,ice,5,cue(1))
    tag(430,386,'2 mmol',ice,500,cue(2),70)
    tag(430,500,'＝ 50.5 kg/mol',gold,620,cue(3),66)
    column(990,mix(100,MIX['mn'],cue(3,1.1)),100,gold)
    column(1290,mix(100,MIX['mm'],r),100,LONG)
    dash(880,250,1400,250,ice,3,.7)
    tag(1140,212,'原来 100',g.sub,500,1,38)
    tag(990,654,'数均',gold,260,1,48);tag(1290,654,'质均',LONG,260,1,48)
    tag(990,716,'50.5',gold,260,cue(3),54);tag(1290,716,'99.02',LONG,260,r,54)
    head('例 14.2　·　掺 1 g 短链',g.sub,38,156)


def s11():
    head('换一瓶　·　掺 1 g 特长链，10 000 kg/mol',GRAPE,46,158)
    strand(430,330,620,GRAPE,10,0,30,1,13)
    strand(430,470,62,LONG,8,0,7,1,1.5)
    tag(430,560,'一条顶原来的 100 条',GRAPE,660,cue(3),48)
    a,b=cue(5,.7),cue(-1,1.1)
    column(990,mix(100,HUGE['mn'],a),210,gold)
    column(1290,mix(100,HUGE['mm'],b),210,LONG)
    Y=610-360*100/210
    dash(880,Y,1400,Y,ice,3,.7)
    tag(1140,Y-36,'原来 100',g.sub,190,1,36)
    tag(990,654,'数均',gold,260,1,48);tag(1290,654,'质均',LONG,260,1,48)
    tag(990,716,'100.99',gold,260,a,54);tag(1290,716,'198.02',LONG,260,b,54)


def hump(x,c,w,h=1.):return h*exp(-((x-c)/w)**2)


def dist(x):return hump(x,4.6,1.55)+.34*hump(x,7.2,1.7)


def s12():
    xy=axes(190,600,1220,360,[],[],'摩尔质量 →','有多少',0,10,0,1.2)
    t=during(1,1)
    under(xy,dist,0,10*t,mint,0,.25);curve(xy,dist,0,10*t,mint,7)
    for c,name,q,a,y in ((4.1,'数均',gold,cue(2),228),(5.0,'黏均',g.sub,cue(4),228),(6.0,'质均',LONG,cue(3),228)):
        if a>.01:
            X,Y=xy(c,0)
            dash(X,Y,X,y+34,q,4,a);tag(X,y,name,q,220,a,50)
    a=cue(-2)
    if a>.01:bracket(*xy(4.1,-.06),*xy(6.0,-.06),gold,4,12)
    base('离得越远，越不整齐',gold,48,712,cue(-1))


def s13():
    head('质均 ÷ 数均',ice,50,164,cue(3))
    for j,(pk,q,name) in enumerate([(1.7,SHORT,'掺短链'),(8.4,GRAPE,'掺长链')]):
        x=150+760*j
        xy=graph(x,560,560,270,[],[],'','',0,10,0,1.15)
        f=lambda z,pk=pk:hump(z,5,.95)+.26*hump(z,pk,.5)
        under(xy,f,0,10,mint,0,.2);curve(xy,f,0,10,mint,7)
        curve(xy,f,pk-1.2,pk+1.2,q,10)
        tag(xy(pk,0)[0],372,name,q,220,1,44)
        tag(x+280,636,'1.96',gold,300,cue(4),76)
    tag(800,636,'＝',ice,90,cue(4),64)
    base('只看这个数，认不出掺了哪一种',gold,46,720,cue(5))


def zimm():
    return axes(250,610,1120,390,[(0,'0'),(5,'5'),(10,'10')],[(0,'0'),(20,'20'),(40,'40'),(60,'60')],
                 '质量浓度 ρ / (g/L)','Π/ρ  /  (J/kg)',0,12,0,68)


def fit(mn):return lambda r:m.reduced_osmotic_pi_over_rho(r,mn)


def s14():
    xy=zimm();f=fit(MIX['mn'])
    rs=[10,8,6,4,2]
    for k,r in enumerate(rs):
        a=clamp(during(2,6)*5.6-k+.35)
        if a>0:
            dot(*xy(r,f(r)),13,gold,a=a)
    a=cue(-1,1.)
    if a>.01:
        curve(xy,f,2,10,gold,5)
        curve(xy,f,2*(1-a),2,gold,6,dotted=True)
        dot(*xy(2*(1-a),f(2*(1-a))),14,red,5)
    tag(1130,392,'浓一点，就偏高',ice,480,cue(3),46)
    arr(620,704,370,704,mint,8)
    tag(770,704,'越来越稀',mint,260,cue(5),44)


def s15():
    xy=zimm()
    for st,q,k,name in ((PURE,LONG,2,'纯长链'),(MIX,gold,3,'掺短链')):
        f=fit(st['mn']);a=.35+.65*cue(k)
        curve(xy,f,2,12,q,6,a);curve(xy,f,0,2,q,5,a,dotted=True)
        b=cue(k)
        if b>.01:
            dot(*xy(0,f(0)),15,q)
            tag(xy(0,0)[0]+168,xy(0,f(0))[1]-72+(0 if k==3 else 128),f'{f(0):.2f}',q,230,b,56)
        tag(1180,xy(8,f(8))[1]-62 if k==3 else xy(8,f(8))[1]+66,name,q,300,1,46)
    a=cue(-1)
    if a>.01:arr(xy(3.6,0)[0],xy(0,26)[1],xy(3.6,0)[0],xy(0,48)[1],ice,7);tag(xy(5.4,0)[0],xy(0,40)[1],'差不多高一倍',ice,340,a,44)
    tag(560,706,'零浓度处，只看条数',mint,640,cue(1),44)


def viscometer(x,level,q,kind):
    box(x-54,214,108,112,'0a2c42',26);
    h=100*level
    if h>1:box(x-46,320-h,92,h,q,20,a=.75)
    path([(x-54,232),(x-54,300),(x-10,336),(x-10,560),(x-44,596),(x-44,640),(x+44,640),(x+44,596),(x+10,560),(x+10,336),(x+54,300),(x+54,232)],ALLOY,7)
    box(x-5,336,10,224,q,a=.8)
    box(x-38,636-34*(1-level),76,34*(1-level)+2,q,8,a=.75)


def s16():
    t=during(2,4)
    viscometer(330,1-.95*t,'8ad6ef',0);viscometer(620,1-.42*t,mint,1)
    tag(330,172,'纯溶剂',ice,280,1,42);tag(620,172,'长链溶液',mint,300,1,42)
    tag(330,694,'快',ice,200,1,52);tag(620,694,'慢',mint,200,1,52)
    tag(1120,300,'越长，越黏',mint,620,cue(4),60)
    tag(1120,440,'[η] ＝ K M ᵅ',gold,620,cue(-2),72)
    tag(1120,536,'得到黏均',gold,620,cue(-1),54)
    tag(1120,640,'K 和 α 随溶剂、温度变',g.sub,660,cue(-2),40)


BEADS=[(300+150*(k%7)+(75 if k//7%2 else 0),300+128*(k//7)) for k in range(21)]


def s17():
    box(212,232,1190,388,'12384d',26,a=.8);box(212,232,1190,388,ALLOY,26,7)
    for x,y in BEADS:
        if x<1370:
            dot(x,y,48,'c8b38a',a=.55);dot(x,y,48,'e9d8b2',3)
            for k in range(5):dot(x+27*cos(k*1.256+.4),y+27*sin(k*1.256+.4),10,'173b4e')
    t=during(4,8)
    big=clamp(t*1.55)
    X=mix(190,1470,big);coil(X,364+6*sin(big*18),33,LONG,6,1)
    u=clamp(t*1.02)
    X2=mix(190,1470,u**1.1)
    Y2=492+54*sin(u*34)
    strand(X2,Y2,32,SHORT,9,u*20,4)
    arr(110,300,190,300,ice,6)
    tag(420,180,'大的走直路，先出来',LONG,720,cue(5),48)
    tag(1160,180,'小的到处钻，后出来',SHORT,720,cue(7),48)
    base('凝胶色谱　·　珠子上满是小孔',ice,46,694,cue(3))


def s18():
    xy=axes(190,596,1220,360,[],[],'淋出体积 →','出来多少',0,10,0,1.2)
    f=lambda x:hump(x,3.6,.95)+.20*hump(x,7.5,.6)
    e=10*(.12+.88*during(1,-1))
    under(xy,f,0,e,mint,0,.25);curve(xy,f,0,e,mint,7)
    if e<9.9:dot(*xy(e,f(e)),13,ice)
    tag(xy(5.9,0)[0],290,'长链先出来',LONG,420,cue(2),50)
    a=cue(-2)
    if a>.01:
        curve(xy,f,min(e,6.3),min(e,8.9),SHORT,10)
        tag(xy(7.7,0)[0],440,'一点短链',SHORT,360,a,50)
    base('先出来的长，后出来的短',ice,46,712)


def s19():
    tag(430,160,'100 g 长链',LONG,620,1,48);tag(1170,160,'再加 1 g 短链',SHORT,620,1,48)
    flask(430,470,.86);flask(1170,470,.86,1)
    for x,vals in ((430,('100','100')),(1170,('50.5','99.02'))):
        on=1 if x<800 else 0
        read(x-180,566,'数均',vals[0],gold,1 if on else cue(4,.4,-.1))
        read(x+180,566,'质均',vals[1],LONG,1 if on else cue(-2))
    base('25 ℃　·　外推到零浓度　·　膜不漏短链',g.sub,42,704)


def s20():
    box(230,236,1140,380,'2f88b4',20,a=.3)
    for k in range(13):box(794,242+29*k,12,18,ice,4)
    box(230,236,1140,380,ALLOY,20,6)
    for k in range(3):
        x,y=360+150*k,350+120*(k%2)
        coil(x,y,48,LONG,6,k*1.9)
        for j in range(4):tag(x+56*cos(j*1.57+.6),y+54*sin(j*1.57+.6),'−',red,50,cue(2),56)
    a=cue(4)
    for k in range(9):
        b=clamp(a*9-k)
        if b>0:tag(*scatter(k,860,290,460,280),'Cl⁻',blue,90,b,38)
    tag(510,188,'带负电的链',red,500,cue(2),48);tag(1090,188,'倒进盐水',blue,500,a,48)
    base('盐会在两边平分吗？',gold,52,698,cue(-1))


def poster():
    flask(1190,720,1.5,1)
    tag(1190,232,'50.5　还是　99.02',gold,620,z=54)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
