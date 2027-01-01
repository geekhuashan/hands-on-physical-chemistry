"""Episode 017 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import gasboard
import thermal
import model as m




def graph(*a,fs=30,**k):
    """Shared axes, with tick labels large enough to read on a phone."""
    return gasboard.graph(*a,fs=max(30,fs),**k)


def therm(x,y,h,level,lo=0,hi=100,q=None,ticks=5,labels=True):
    """Shared thermometer, with larger tick labels."""
    thermal.therm(x,y,h,level,lo,hi,q,ticks,False)
    for k in range(ticks+1) if labels else ():
        txt(x+48,y-h*k/ticks,f'{mix(lo,hi,k/ticks):g}',30,g.sub,-1)


def sample(x,y,s,text,lower=1,thin=False):
    with layer(x,y,s):
        dish(0,0,.94,.72,soup=True,steam=.21)
        probe(26,-48-159*(1-lower),.88,text,.18 if thin else -.18)
        if not thin:
            with layer(26,-48-159*(1-lower),1,-.18):
                box(-11,-101,22,86,sheen(-11,22),7)


def pair(a,end=False,values=('20 ℃','20 ℃')):
    desk(454,610,780)
    for i,text in enumerate(values):
        x=264+391*i
        sample(x,608,.78,text if end else '—',a,i)
        tag(x,674,('2 J/K' if i==0 else '0.5 J/K') if end else '10 g  ·  60 ℃',[gold,mint][i],282)


def twin(approach=1,progress=1):
    desk(452,633,786)
    for j,(x,c) in enumerate(((262,2),(649,.5))):
        value=mix(20,m.equilibrium(10,c)[0],progress)
        sample(x,626,.80,f'{value:.1f} ℃',approach,j)
        tag(x,699,'左针' if not j else '右针',(gold,mint)[j],300,z=38)
    tag(450,188,'两勺汤各 10 g　·　初温 60 ℃',ice,790,z=39)


def s01():
    # Two equally warm samples. Pause with both readings still visible.
    lower=cue(4,.60,.3)
    settled=cue(4,.86,.04)
    twin(lower,settled)
    tag(1213,251,'两支针的初温都是 20 ℃',mint,616,z=39)
    tag(1213,388,'58.2 ℃　　59.5 ℃',gold,627,cue(5,.33,.38),54)
    line(963,450,1463,450,gray,2,.45)
    tag(1213,532,'同样热的汤，读数不同',ice,638,cue(6),40)
    if cue(5)>.02:
        tag(1215,708,'为什么读数不同？',gold,602,cue(5),42)


def s02():
    twin()
    side('各取一份新样品',1,2,extra='先记住自己的选择')


def s03():
    for i,x in enumerate((246,641)):
        probe(x,543,.96,'+1 ℃')
        n=4 if not i else 1
        blocks(x-(n*51+(n-1)*6)/2,600,n,(gold,mint)[i],cue(2+2*i),51,53)
    tag(451,446,'每格 0.5 J',ice,257,z=34)
    tag(245,706,'2 J',gold,234,cue(3),38)
    tag(640,706,'0.5 J',mint,234,cue(5),38)
    side('都从 20 ℃ 出发',5,6)


def s04():
    dish(425,628,1.36,.82,True,wave=.75)
    probe(431,554,.93,f'{20+26*clamp((g.T-g.playing[1][0])/(g.playing[-1][1]-g.playing[1][0])):.1f} ℃')
    box(416,404,30,138,sheen(416,30),8)
    flow(223,491,406,491,gold,cue(3))
    flow(645,491,455,491,gold,cue(3))
    note(415,683,'看针尖刚入汤的这一小段')
    side('读数跟着针尖走',2,3)


def s05():
    b,c,r,p=colors()
    t=during(1,2)
    a=60-(60-m.equilibrium(10,2)[0])*t
    v=20+(m.equilibrium(10,2)[0]-20)*t
    for j,(temp,label) in enumerate([(a,'汤'),(v,'针')]):
        X=212+j*429
        therm(X,565,295,temp,20,60,[r,b][j],4)
        tag(X,664,label,[r,b][j],180,z=37)
    dash(298,565-295*(a-20)/40,618,565-295*(a-20)/40,c,3,cue(2))
    flow(320,395,590,395,r,1-t)
    tag(452,195,'有温差' if t<1 else '共同温度',c)
    side('只交换热量',3,4)
    if cue(4)>.05:
        box(906,605,605,128,PAPER,15)
        tag(1208,643,'§2.2　上册第 72–74 页',navy,570,z=31)
        tag(1208,695,'热平衡和热力学第零定律',navy,568,z=34)


def s06():
    # Fig. 2.1, two successive choices of conducting and insulating partitions.
    tag(800,185,'图 2.1　·　改变热接触的方式',ice,1126,z=44)
    for j,X in enumerate((239,940)):
        op=1 if j==0 else .3+.7*cue(4,.44)
        with layer(X,301,opacity=op):
            tag(217,-49,'先让甲、乙分别接触丙' if not j else '甲乙之间换成导热壁',mint,558,z=34)
            box(0,0,435,288,'17405a',8)
            box(0,0,435,288,gray,8,6)
            hq,vq=(mint,gold) if not j else (gold,mint)
            line(6,108,429,108,hq,13)
            line(217,109,217,280,vq,13)
            for label,x,y in [('丙',217,51),('甲',106,192),('乙',327,192)]:
                txt(x,y,label,51,ice,b=1)
            if not j:
                tag(217,338,'丙的状态相同',gold,489,cue(3),34)
            else:
                tag(217,338,'温度不变，甲乙已热平衡',gold,582,cue(7),34)
    for x,q,label in ((461,mint,'导热壁'),(884,gold,'绝热壁')):
        line(x,716,x+79,716,q,12)
        tag(x+167,716,label,ice,158,z=33)
    tag(800,440,'→',ice,91,cue(4),53)


def s07():
    t=during(3,4)
    sample(424,648,.95,f'{20+38.18*t:.1f} ℃',cue(2,1.3))
    tag(437,710,f'汤温　{60-1.81818*t:.1f} ℃',gold,533,z=38)
    dash(153,437,698,437,ice,2,.58)
    flow(254,559,412,559,gold,cue(3)*(1-t))
    desk(424,649)
    side('测量也能改变样品',3,5)


def s08():
    sample(428,627,1.04,'—')
    dashed_box(204,493,449,86,mint,4,cue(3))
    dashed_box(387,443,96,149,mint,3,cue(3))
    tag(438,695,'只看汤和参与升温的针',mint,650,cue(3))
    side('先定下模型',3,4,extra='两边热容近似恒定')


def s09():
    b,c,r,p=colors()
    t=cue(3,.70,.78)
    grams=1+round(t*9)
    for j in range(10):
        box(172+116*(j%5),270+114*(j//5),100,99,r,8,a=1 if j<grams else .12)
    number(453,564,f'{grams} g',q=r)
    tag(451,650,'每格 1 g　·　4.2 J/K',g.sub,z=35)
    side('整勺汤的热容',3,4)


def s10():
    b,c,r,p=colors()
    entries([('汤放出','1 × 42 = 42 J',r,1),('针升温','42 ÷ 2 = 21 ℃',b,4),('还差','59 − 41 = 18 ℃',c,6)])
    side('同一笔热',1,5)


def plot_probe(cp,heat):
    b,c,r,p=colors()
    end,q=m.equilibrium(10,cp)
    xy=graph(153,598,652,342,[(x,str(x))for x in (0,20,42,60,80)],[(x,str(x))for x in (20,30,40,50,60)],'转移给针的热量 / J','温度 / ℃',0,81,18,64)
    for colr,func in [(r,lambda q:60-q/42),(b,lambda q:20+q/cp)]:
        curve(xy,func,0,q,colr,3,.28)
        curve(xy,func,0,heat,colr,5)
        point(*xy(heat,func(heat)),colr)
    if heat>=q-.01:point(*xy(q,end),c,11,True)
    else:dash(*xy(heat,20+heat/cp),*xy(heat,60-heat/42),c)
    tag(562,211,'汤',r,103)
    tag(675,211,'探针',b,114)
    tag(367,687,f'已传 {heat:.1f} J',c,326)


def s11():
    q=m.equilibrium(10,2)[1]
    plot_probe(2,mix(42,q,during(2,5)))
    side('沿着两条线往右走',4,5)


def s12():
    b,c,r,p=colors()
    tag(451,220,'初温差 40 ℃',g.ink,630,z=39)
    t=1
    blocks(124,336,21,b,t,24,127,6)
    blocks(754,336,1,r,1,24,127,6)
    bracket(123,501,744,501,b)
    tag(434,553,'探针升温　21 份',b,560)
    tag(694,631,'汤降 1 份',r,286,1)
    side('左边的探针',1,5)


def s13():
    plot_probe(2,m.equilibrium(10,2)[1])
    tag(1213,272,'两条线碰头',mint,590,z=38)
    tag(1213,396,'左边 58.18 ℃',gold,597,cue(2,.38,.44),57)
    tag(1213,528,'转移约 76.4 J',ice,610,cue(-1,.38,.44),40)


def s14():
    pair(1,True,('58.18 ℃','20 ℃'))
    tag(252,161,'已测',gold,184)
    tag(637,168,'新汤 10 g · 60 ℃',mint,394,cue(3),37)
    side('同样的起点',3,4)


def s15():
    plot_probe(.5,m.equilibrium(10,.5)[1]*during(1,4))
    tag(1213,242,'右针升一度只要 0.5 J',mint,584,z=38)
    tag(1213,328,'42 ÷ 0.5 = 84',ice,567,cue(2,.35,.37),48)
    tag(1213,411,'84 + 1 = 85 份',ice,567,cue(4,.36,.40),45)
    line(962,469,1467,469,gray,2,.4)
    tag(1213,529,'40 ÷ 85 ≈ 0.47 ℃',gold,621,cue(5,.36,.4),48)
    tag(1213,633,'右边 59.53 ℃',mint,570,cue(-1,.35,.38),48)


def s16():
    for j,v in enumerate([2,.5]):
        Y=328+j*250
        ink=(gold,blue)[j]
        t,q=m.equilibrium(10,v)
        txt(206,Y-81,'左针' if not j else '右针',38,ink,b=1)
        txt(469,Y-81,f'{t:.2f} ℃',44,ice,b=1)
        txt(751,Y-81,f'吸热 {q:.1f} J',34,ink,b=1)
        X=track(160,Y,637,[(58,'58 ℃'),(59,'59 ℃'),(60,'60 ℃')],58,60,t,ink)
        line(X,Y-29,X,Y+10,ink,4)
    note(454,706,'同一把尺　·　只看 58 至 60 ℃',z=34)
    tag(1213,268,'两勺的初温都是 60 ℃',mint,580,z=38)
    tag(1213,401,'右边约高 1.35 ℃',gold,620,cue(2,.38,.44),53)
    tag(1213,534,'两支针吸热不同',ice,582,cue(4),41)


def s17():
    probe(201,624,1.04,'—')
    a=during(1,3)
    with layer(338+212*a,566):
        box(-43,-224,86,264,sheen(-43,86),26)
        box(-22,-226,44,228,navy,16)
        line(0,-215,0,-35,gold,7)
        dot(0,-22,16,red)
        for j,label in enumerate(['针杆','元件','外壳']):
            Y=[-172,-22,-94][j]
            line(7,Y,95,Y,ice,2,a)
            tag(163,Y,label,g.ink,102,a)
    dashed_box(470,317,134,315,mint,3,cue(4))
    side('有效热容',2,5)


def s18():
    b,c,r,p=colors()
    xy=graph(155,579,622,321,[],[(0,'冷'),(1,'平衡')],'时间（示意）','探针温度',0,1,0,1.05)
    for j,exponent in enumerate((12,4)):
        curve(xy,lambda t:1-(1-t)**exponent,0,during(1,3),[b,c][j],5)
    tag(450,702,'同一探针　·　只改接触条件',g.sub,z=34)
    tag(411,195,'接触好',blue,238,1,36)
    tag(593,426,'接触差',mint,221,1,36)
    side('相同终点，不同快慢',2,-1)


def s19():
    sample(449,627,1.03,'58.2 ℃')
    flow(283,528,119,329,blue,cue(1))
    flow(454,436,715,355,gold,cue(2))
    tag(171,261,'外界',blue,211)
    tag(726,297,'针杆',gold,201,cue(2))
    side('实际读数还得多看一眼',4,5)


def s20():
    b,c,r,p=colors()
    t=cue(3,1.26,1.3)
    grams=round(10+90*t)
    compare([('样品质量',f'{grams} g',grams/100,b,0),('汤降温',f'{60-m.equilibrium(grams,2)[0]:.2f} ℃',(60-m.equilibrium(grams,2)[0])/2,r,0)],'上限分别为 100 g 和 2 ℃',gap=195)
    side('原来的 2 J/K 探针',2,4)


def s21():
    if cue(5,.25)<.5:
        twin()
        tag(1224,266,'汤和针只与彼此换热',mint,598,z=39)
        tag(1224,401,'冷针吸热，汤降温',gold,621,1,57)
        tag(1224,537,'读数是共同终温',ice,531,cue(3),42)
    else:
        tag(454,289,'针尖带走的一滴汤',mint,698,z=45)
        tag(454,421,'还在研究范围内吗？',ice,726,cue(5),50)
        tag(454,550,'下一集　·　喝掉的水算哪边？',gold,779,late(),38)
        t=cue(5,1.63)
        sample(1185,614,.68,'59.53 ℃',1-t,True)
        droplet(1204,590-108*t,15*max(.01,t))
        closing_note()


def poster():
    for j,x in enumerate([1028,1372]):
        sample(x,673,.743,'58.18 ℃' if not j else '59.53 ℃',1,j)
        tag(x,740,'左针  2 J/K' if not j else '右针  0.5 J/K',[gold,mint][j],300,z=27)
    tag(1199,257,'同样的 10 g 热汤',ice,542,z=38)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
        if i!=6: tag(1253,150,'定热容模型　·　示例',gray,517,z=31)
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
