"""Episode 020 · original animation. Render from the episode folder."""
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


def tanks(left,right,L,R,work=False):
    for j,(v,p) in enumerate([(left,L),(right,R)]):
        x=249+411*j
        temp=('100 J' if not j else '116.7 J') if work else f'{v:.2f} L'
        load_piston(x,607,.92,v,p,temp='')
        tag(x,687,temp,(mint,gold)[j],341,z=44)
        tag(x,170,'一次卸完' if not j else '分两次卸',mint if not j else gold,333,z=38)


def s01():
    a=during(3,4)
    k=during(4,4)/3+2*during(5,5)/3
    tanks(1+a,1+k,100 if a>0 else 200,150 if 0<k<=1/3 else (100 if k>1/3 else 200))
    tag(1214,236,'等量理想气体　·　共同水浴',mint,628,z=37)
    tag(1214,374,'1 L → 2 L',gold,607,cue(2,.32,.40),66)
    tag(1214,534,'气体做功一样多吗？',ice,639,cue(3),46)
    tag(1214,654,'每次卸重后停稳回温',gray,597,cue(4),34)


def s02():
    tanks(1,1,200,200)
    tag(1213,224,'你选哪一边？',gold,621,z=49)
    tag(1213,358,'等量气体　·　无摩擦',ice,620,cue(3),39)
    tag(1213,479,'300 K 恒温水浴',mint,611,cue(6,.31,.45),44)
    tag(1213,592,'初态　1 L　·　200 kPa',ice,623,cue(7,.37,.44),39)


def s03():
    a=cue(1,1.52)
    d=during(3,3)
    k=cue(5,1.58)
    tanks(1+a,1+d/3+2*k/3,100,200 if d==0 else 150 if k==0 else 100)
    tag(1213,214,'左　100 kPa → 100 J',mint,607,1,45)
    tag(1213,323,'右　150 再 100 kPa',gold,615,cue(3,.34,.4),39)
    tag(1213,424,'右边共 116.7 J',gold,604,cue(6,.4,.44),51)
    with layer(opacity=cue(2)):
        box(914,532,602,177,PAPER,12)
        tag(1217,585,'§2.5　上册第 81–85 页',navy,571,z=31)
        tag(1217,648,'准静态过程与可逆过程',navy,558,z=34)


def s04():
    b,c,r,p=colors()
    load_piston(436,609,1.0,1,200,bath=False)
    for j,label in enumerate(['大气压力','自重','砝码']):
        x=225+212*j
        tag(x,167,label,g.ink,195,cue(min(3,j+1)))
        flow(x,212,352+84*j,329,[b,c,r][j],cue(min(3,j+1)))
    tag(448,678,'总外力 / 活塞面积',g.sub,536,cue(5))
    side('既要算空气，也要算载荷',4,5)


def s05():
    b,c,r,p=colors()
    a=during(1,3)
    y=load_piston(389,639,1.04,1+.65*a,100,bath=False,particles=16)
    old=639-160*1.04
    box(261,y,256,old-y,c,a=.41)
    dash(245,old,655,old,c)
    dash(245,y,655,y,c)
    bracket(582,y,582,old,r)
    tag(708,(y+old)/2,'位移',r,154,cue(1))
    tag(389,572,'面积 A',g.ink,210,cue(2))
    side('图 2.2　·　力乘位移',3,6)


def s06():
    b,c,r,p=colors()
    entries([('气体输出','+100 J',c,3),('外界对气体做功','−100 J',r,4),('单位','kPa · L = J',b,5)])
    note(434,675,'以输出 100 J 为例')
    side('只有体积功',3,4)


def s07():
    b,c,r,p=colors()
    entries([('初态','200 kPa × 1 L',b,2),('同温同气量','pV = 200 J',r,4),('终态','100 kPa × 2 L',c,5)])
    side('只比较平衡端点',4,5)


def plane(split=None):
    b,c,r,p=colors()
    xy=graph(177,584,612,322,[(1,'1'),((4/3,'4/3') if split is None else (split,f'{split:.3f}')),(2,'2')],[(0,'0'),(100,'100'),(150,'150'),(200,'200')],'体积 / L','压强 / kPa',1,2,0,216)
    curve(xy,lambda x:200/x,1,2,b,4,.85)
    return xy


def step(xy,a,end,level,q,opacity=.35):
    if end<=a:return
    under(xy,lambda x:level,a,end,q,opacity=opacity)
    line(*xy(a,level),*xy(end,level),q,5)
    line(*xy(end,level),*xy(end,0),q,2,.71)
    point(*xy(end,level),q)


def s08():
    b,c,r,p=colors()
    xy=plane()
    lev=200-100*during(1,2)
    line(*xy(1,200),*xy(1,lev),r,6)
    point(*xy(1,lev),r)
    tag(432,690,'蓝线为平衡等温线',b,479,z=33)
    side('V 还没动',3,5)


def s09():
    b,c,r,p=colors()
    xy=plane()
    t=during(1,2)
    step(xy,1,1+t,100,c)
    tag(489,507,f'{100*t:.0f} J',g.ink,391,cue(3,.33,.41),40)
    side('一次卸完',3,5)


def s10():
    b,c,r,p=colors()
    a=during(1,1)
    v=1+1.21*a-.21*during(3,3)
    x=track(127,420,674,[(1,'1 L'),(2,'2 L'),(2.5,'2.5 L')],1,2.5,v,c)
    tag(450,235,'位置示意　·　外压 100 kPa',g.ink,690)
    dash(576,313,576,572,b)
    tag(445,624,'外压恒定，往返贡献抵消',r,663,cue(4))
    side('不把外压当内压',2,4)


def s11():
    b,c,r,p=colors()
    t=during(2,4)
    load_piston(416,609,1.01,1+t/3,150,temp='中间平衡态' if t>=.999 else '移向平衡')
    bracket(628,393,628,447,r)
    tag(731,421,'1/3 L',r,146,cue(5))
    side('先不卸第二片',5,6)


def s12():
    b,c,r,p=colors()
    xy=plane()
    t=during(1,2)
    step(xy,1,1+t/3,150,c)
    tag(281,486,'50 J',g.ink,159,cue(4),36)
    side('头一段',3,3)


def s13():
    b,c,r,p=colors()
    xy=plane()
    step(xy,1,4/3,150,c)
    step(xy,4/3,4/3+2*during(1,2)/3,100,r)
    tag(280,502,'50 J',g.ink,164)
    tag(578,502,'66.7 J',g.ink,299,cue(4,.32,.4))
    side('第二段和总和',3,5)


def s14():
    b,c,r,p=colors()
    xy=plane()
    step(xy,1,2,100,c)
    a=during(2,4)
    X,Y=xy(1,150)
    box(X,Y,204,xy(1,100)[1]-Y,r,a=.59*a)
    tag(X+102,Y+37,'+16.7 J',g.ink,182,a)
    side('找多出来的面积',4,5)


def s15():
    b,c,r,p=colors()
    entries([('气体内能变化','0 J',c,3),('两步对外输出','116.7 J',b,4),('两步吸热','116.7 J',r,5)])
    side('理想气体，同温端点',3,5)


def s16():
    b,c,r,p=colors()
    xy=plane()
    n=1+int(19*during(1,4))
    for k in range(n):
        v=1+(k+1)/n
        step(xy,1+k/n,v,200/v,c)
    tag(385,701,f'等分体积，分 {n} 步卸重',c,491,z=33)
    side('极限过程',5,6)


def s17():
    b,c,r,p=colors()
    load_piston(421,610,1.06,1+.5*sin(during(1,5)*pi),100,bath=False)
    amt=cue(3,.31,.39)*(1-cue(6,.18,.01))
    with layer(opacity=amt):
        flow(565,399,757,326,r)
        flow(278,399,109,326,r)
        tag(420,678,'摩擦会耗散',r,557)
    tag(1213,262,'只靠慢还不够',mint,615,z=43)
    tag(1213,415,'摩擦留下热效应',gold,636,cue(2)*(1-cue(6,.2,0)),52)
    tag(1213,415,'可逆要求系统与环境都复原',gold,650,cue(6,.23,-.16),46)
    tag(1213,551,'微小改变就能反向',ice,626,cue(7),40)


def s18():
    b,c,r,p=colors()
    xy=plane()
    v=1+during(1,3)
    under(xy,lambda x:200/x,1,v,c)
    tag(488,490,f'{m.limit(v):.1f} J',g.ink,514,cue(3),40)
    tag(1212,244,'等温可逆膨胀',mint,608,z=41)
    tag(1212,401,'200 J × ln 2',gold,612,cue(4,.35,.4),56)
    tag(1212,548,'约 138.6 J',ice,610,cue(5,.34,.48),48)


def s19():
    b,c,r,p=colors()
    v=mix(1.5,sqrt(2),during(2,4))
    xy=plane(v)
    under(xy,lambda x:200/x,1,v,c)
    under(xy,lambda x:200/x,v,2,r)
    dash(*xy(v,0),*xy(v,200/v),r,4)
    for j,k in enumerate([m.limit(v),m.limit(2)-m.limit(v)]):
        tag(311+284*j,492,f'{k:.1f} J',g.ink,226,z=31)
    side('等倍率，等面积',5,7)


def panel(x,y,j,back,reveal):
    width,height=302,147
    ink=gold if back else mint
    def xy(v,p): return x+width*(v-1),y-height*p/210
    with layer(opacity=.28+.72*reveal):
        line(x,y,x+width+10,y,gray,2.5)
        line(x,y,x,y-height-10,gray,2.5)
        for a in (100,200):
            X,Y=xy(1,a)
            dash(X,Y,X+width,Y,gray,1.5,.45)
            if j==0:tag(x-49,Y,str(a),gray,83,z=26)
        if j==2:
            under(xy,lambda v:200/v,1,2,ink,opacity=.42)
        else:
            levels=(1,2) if j==0 else (1,4/3,2)
            for a,b in zip(levels,levels[1:]):
                p=200/(a if back else b)
                step(xy,a,b,p,ink,.35)
        curve(xy,lambda v:200/v,1,2,blue,4)
        v=([100,350/3,200*log(2)],[200,500/3,200*log(2)])[back][j]
        tag(x+151,y-37,f'{v:g} J' if j==0 else f'{v:.1f} J',ice,263,1,35)
        for vv in (1,2):
            tag(x+width*(vv-1),y+25,str(vv),gray,66,z=25)


def s20():
    tag(811,157,'图 2.3　·　面积给出功的大小',ice,966,z=39)
    tag(205,228,'压强 / kPa',gray,224,z=29)
    for j,x in enumerate((321,747,1173)):
        tag(x+151,231,('一次','两次','可逆极限')[j],ice,356,z=36)
        panel(x,431,j,0,cue(2,.4,.45))
        panel(x,657,j,1,cue(5,.4,.45))
    tag(134,355,'膨胀 →',mint,210,z=36)
    tag(134,579,'← 压缩',gold,210,cue(5),36)
    tag(1360,725,'体积 / L',gray,301,z=28)
    tag(776,726,'蓝线为等温线　·　最右列上下面积相等',ice,892,cue(8),33)


def s21():
    if g.T<g.playing[6][0]:
        tanks(2,2,100,100,True)
        tag(1211,252,'同样从 1 L 到 2 L',mint,610,z=40)
        tag(1211,392,'先多托一片砝码',ice,606,cue(2),48)
        tag(1211,516,'多做约 16.7 J',gold,618,cue(4,.37,.43),57)
        tag(1211,668,'先停稳回温　·　忽略摩擦',gray,623,cue(3),33)
    else:
        dish(1177,572,1.02,.78,True,steam=cue(6))
        flow(1177,361,1177,199,gold,cue(6))
        tag(449,280,'下一集　·　让 1 g 水汽化',mint,761,z=40)
        tag(449,397,'上面没有砝码',ice,726,cue(8),50)
        tag(449,537,'还要做功吗？',gold,708,cue(-1),61)
        closing_note()


def poster():
    load_piston(1210,718,1.39,4/3,150,temp='150 kPa')
    flow(1485,524,1485,277,gold)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
