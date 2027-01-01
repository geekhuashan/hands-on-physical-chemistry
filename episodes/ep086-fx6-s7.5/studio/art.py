"""Episode 086 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


DARK86='17394e'
NEUT86='a3bdcf'
SHADE86='214b62'
COPPER86='de916b'


def top86(text):
    tag(802,145,text,ice,1497,z=47)


def msg86(x,y,s,q=ice,n=0,w=709,z=47):
    tag(x,y,s,q,w,cue(n,.43,.57),z)


def bead86(x,y,r,q=gold):
    dot(x,y,r,q)
    dot(x-.16*r,y-.26*r,.71*r,ice,0,.1)
    dot(x-.31*r,y-.32*r,.32*r,ice,0,.38)
    dot(x-.32*r,y-.39*r,.171*r,ice,0,.68)


def notch86(x,y,lift=0,added=1,r=1):
    with layer(x,y,r):
        ellipse(0,24,258,64,SHADE86)
        ellipse(0,0,258,65,PAPER)
        ellipse(0,1,231,53,BRASS,4,.53)
        line(-170,1,-30,1,DARK86,10)
        dot(-105,1,25,DARK86)
        bead86(-105,-19,33,mint)
        with layer(opacity=added):
            if lift>0:
                box(24,-lift*109,162,lift*109+7,GRAPE,6)
                ellipse(105,0,81,17,GRAPE,0,.7)
                ellipse(105,-lift*109,81,17,ice)
                line(187,-lift*109,187,0,blue,4)
            line(40,-109*lift,172,-109*lift,DARK86,10)
            dot(105,-109*lift,25,DARK86)
            bead86(105,-19-109*lift,33,gold)


def compare86(end):
    top86('300 K 升到 301 K　·　只比较自旋项　·　各 1 mol')
    h=1 if end else cue(-3,1.32,.35)
    for j in range(2):
        x=436+725*j
        a=1 if end else cue(2+2*j,.83,.32)
        notch86(x,414,j*h,a)
        msg86(x,566,['两个一样高','一个垫高'][j],gold if j else mint,0 if end else (-3 if j else 3),644,50)
        if end:
            msg86(x,682,['吸热　0 μJ','吸热　2.072 μJ'][j],gold if j else mint,1,658,53)
        else:msg86(x,686,'吸热　？',ice,-1,511,53)
    tag(780,228,'右边　Δ / k ＝ 0.3 K' if end else '卡口代表状态　·　高度代表能量',ice,1132,z=41)


def s01():
    compare86(False)


def s02():
    top86('上一集　·　300 K　·　给每一层都加一个同能态')
    a=cue(2,.81,.44)
    for j in range(2):
        y=466-173*j
        q=gold if j else mint
        for k in range(2):
            x=229+237*k
            with layer(opacity=1 if not k else a):
                box(x-92,y-41,184,82,DARK86,15)
                tag(x,y,['1','0.25'][j],q,149,z=49)
                line(x-85,y+43,x+85,y+43,q,5)
        tag(746,y,['下层','上层'][j],q,216,z=47)
        msg86(1036,y,['1 → 2','0.25 → 0.5'][j],ice,3,432,48)
    msg86(798,601,'总权重　1.25 → 2.50',ice,3,1368,48)
    msg86(801,714,'上层　0.25 / 1.25 ＝ 0.5 / 2.5 ＝ 1/5',gold,-2,1414,51)


def s03():
    top86('独立近似　·　分子配分函数可分成五项')
    box(899,219,621,476,PAPER,24)
    for j,s in enumerate(('上册　§7.5','各配分函数的贡献','460–472 页')):
        tag(1208,315+143*j,s,TEAL if j==1 else navy,580,z=51)
    for j,s in enumerate(['平动','转动','振动','电子','原子核']):
        k=j%3
        x=(249 if j<3 else 351)+210*k
        if j>2:x=342+226*(j-3)
        y=310+(j//3)*172
        with layer(opacity=cue([2,3,4,-2,-2][j],.54,.42)):
            box(x-90,y-57,180,114,DARK86,19)
            tag(x,y,s,[mint,blue,gold,ice,GRAPE][j],161,z=46)
    msg86(453,659,'哪一项会随温度变？',mint,-1,772,49)


def s04():
    top86('质子　·　沿选定轴测核自旋投影')
    with layer(opacity=cue(4,.69,.55)):
        arr(382,598,382,245,ice,6)
        tag(267,257,'轴',ice,132,z=42)
    bead86(382,423,70,blue)
    msg86(382,423,'＋',navy,2,126,57)
    msg86(398,664,'自旋量子数　I ＝ 1/2',blue,3,654,46)
    for j in range(2):
        x=909+353*j
        q=mint if not j else gold
        with layer(opacity=cue(-2,.52+.42*j,.56)):
            box(x-143,251,286,296,DARK86,15)
            d=1-2*j
            arr(x,363+d*63,x,363-d*63,q,8)
            tag(x,483,['＋1/2','−1/2'][j],q,250,z=54)
    msg86(1093,613,'投影量子数　m',ice,-2,828,47)
    msg86(1097,708,'箭头只标投影的正负',ice,-1,772,40)


def s05():
    top86('无外磁场　·　先把微小分裂放大　·　再忽略它')
    line(187,426,1413,426,ice,4,cue(3,.72,.41))
    msg86(161,359,'能量 0',ice,4,267,42)
    for j in range(2):
        x=542+508*j
        s=1-2*j
        q=mint if not j else gold
        y=425+(1-cue(3,.85,.56))*s*22
        arr(x,y-108+s*63,x,y-108-s*63,q,8)
        dot(x,y,15,q)
        line(x-132,y,x+132,y,q,5,1-cue(3,.85,.56))
        msg86(x,513,'权重　1',q,-2,392,50)
    msg86(794,660,'核配分函数　1 ＋ 1 ＝ 2',ice,-1,1425,54)


def s06():
    top86('核自旋与其他运动能自由搭配')
    for j in range(2):
        y=483-161*j
        for k in range(2):
            x=288+k*224
            q=mint if k==0 else gold
            box(x-87,y-60,174,116,DARK86,9)
            arr(x,y+36*(1-2*k),x,y-36*(1-2*k),q,6)
        line(180,y+62,620,y+62,ice,4)
    T=300+300*during(3,4)
    tag(399,659,f'{T:.0f} K',ice,612,z=53)
    tag(1062,303,'核自旋项　2',gold,724,z=57)
    msg86(1057,464,'q 总 ＝ 2 × q 其他',ice,-3,841,50)
    msg86(1057,621,'ln q 总 ＝ ln q 其他 ＋ ln 2',mint,-2,892,47)


def s07():
    top86('多一套等能副本　·　与一个状态相比　·　按每摩尔计')
    for j,(s,num,q) in enumerate([('熵','R ln 2  ≈  5.76 J/(mol·K)',gold),('内能','0 J/mol',ice),('定容热容','0 J/(mol·K)',mint)]):
        y=282+152*j
        with layer(opacity=cue([2,-3,-2][j],.45,.59)):
            box(168,y-57,1264,112,DARK86,15)
            tag(430,y,s,q,451,z=49)
            tag(999,y,num,q,849,z=49)
    msg86(806,717,'常数对温度求导　得 0',ice,-1,1428,48)


def s08():
    top86('独立两态模型　·　示意放大　·　固定能隙')
    h=cue(1,1.12,.08)
    notch86(382,491,h,r=1.12)
    tag(390,641,'只给一个卡口垫高',ice,667,z=46)
    msg86(1101,293,'能隙　Δ',gold,2,785,51)
    msg86(1101,397,'Δ / k ＝ 0.3 K',gold,3,748,59)
    msg86(1101,512,'T ＝ 300 K',ice,-2,773,48)
    msg86(1101,643,'Δ / (k T) ＝ 0.001',mint,-1,786,53)
    tag(800,738,'k 是玻尔兹曼常数　·　能隙用假设值',NEUT86,1451,z=39)


def s09():
    top86('定容　·　只做体积功　·　始终平衡　·　各 1 mol')
    T=300+round(cue(1,7.55,-.15),2)
    tag(798,238,f'{T:.2f} K',ice,622,z=53)
    for j in range(2):
        d=.3*j
        x=431+j*740
        q=gold if j else mint
        heat=m.heat(300,d,T-300)
        tag(x,353,['同高　·　第二态占比','垫高　·　高态占比'][j],q,670,z=45)
        tag(x,458,f'{100*m.two(T,d)[1]:.6f}%',ice,614,z=54)
        line(x-247,561,x+245,561,gray,5)
        if heat>0:line(x-247,561,x-247+492*heat/m.heat(300,d),561,q,17)
        for y in [x-247,x+245]:line(y,544,y,578,NEUT86,3)
        tag(x,663,f'{heat:.3f} μJ',q,615,z=51)
    tag(804,744,'只算自旋项　·　横条表示升温时吸收的热',ice,1397,z=39)


def s10():
    top86('固定在 300 K　·　独立等简并两态　·　只改能隙')
    tag(483,231,'摩尔定容热容 / R',ice,707,z=43)
    X=lambda a:199+79*a
    Y=lambda a:606-705*m.two(300,a*300)[3]/m.R
    line(199,607,999,607,ice,4)
    line(199,607,199,274,ice,4)
    for j in [0,2,4,6,8,10]:
        x=X(j)
        tag(x,654,str(j),ice,92,z=40)
        line(x,607,x,620,ice,3)
    for v in [.2,.4]:
        tag(123,606-705*v,str(v),ice,126,z=41)
        line(200,606-705*v,982,606-705*v,gray,3)
    for j in range(160):
        x=j/16
        line(X(x),Y(x),X(x+1/16),Y(x+1/16),blue,5)
    z=9*cue(2,3.5,.25)-6.6*cue(-1,.84,.78)
    dot(X(z),Y(z),14,gold)
    tag(599,728,'能隙 / (k T)',ice,618,z=41)
    msg86(1262,325,'能隙太小',mint,1,483,48)
    msg86(1262,461,'能隙太大',blue,3,483,48)
    tag(1285,617,'峰在 2.4 附近',gold,546,cue(-1,.25,-.06),46)


def s11():
    top86('中性氟原子　·　电子能级　·　表 7.1')
    for j,(s,y,num,q) in enumerate([('基态',566,4,mint),('第一激发态',425,2,gold),('第二激发态',251,6,blue)]):
        tag(213,y,s,q,329,cue(3,.52,.49) if j==1 else 1,44)
        for i in range(num):line(404+72*i,y,461+72*i,y,q,6,cue(3,.52,.49) if j==1 else 1)
        tag(656,y-50,['0','404','102406.5'][j],ice,471,cue(3,.52,.49) if j==1 else 1,41)
    for j in range(2):line(491,308+18*j,761,288+18*j,NEUT86,4)
    tag(505,697,'波数 / cm⁻¹　·　断轴示意',ice,854,z=44)
    box(67,340,828,113,gold,12,4,cue(3,.65,.35))
    msg86(1213,264,'1000 K',ice,-2,442,53)
    msg86(1212,391,'电子配分　5.118',ice,-2,592,48)
    msg86(1212,527,'第一激发态',gold,-1,510,47)
    msg86(1212,642,'21.85%',gold,-1,497,64)

def s12():
    top86('质点在长方盒中　·　三个方向分别计数')
    w=332+163*cue(3,2.28,.29)
    def proj(a,b,c):return 268+w*a-102*b,525+85*b-254*c
    for j in [0,1]:
        for k in [0,1]:
            for i in range(3):
                p=[0,j,k] if i==0 else [k,0,j] if i==1 else [j,k,0]
                u,v=proj(*p)
                p[i]=1
                line(u,v,*proj(*p),NEUT86,4,.72)
    t=during(1,-1)
    bounce=lambda v:1-abs(v%2-1)
    a,b,c=[bounce(h) for h in (.15+2.4*t,.17+1.78*t,.93+1.32*t)]
    u,v=proj(a,b,c)
    for s,q in [((a,b,0),gold),((a,0,c),mint),((0,b,c),ice)]:
        dash(u,v,*proj(*s),q,3,.81)
    bead86(u,v,32,blue)
    tag(479,710,'三个方向　·　投影示意',ice,812,z=41)
    tag(1172,246,'沿一个方向　·　能级',ice,568,z=46)
    for i in range(1,10):
        y=592-12*(i**2-1)*(332/w)**2
        if y>294:line(966,y,1371,y,gold,5)
    msg86(1164,705,'盒子变长　·　间隔缩小',gold,3,682,43)


def s13():
    top86('单原子理想气体　·　经典平动　·　按 1 mol 计')
    for i,q in enumerate((blue,mint,gold)):
        x=354+442*i
        box(x-189,248,378,239,DARK86,15)
        tag(x,308,['沿 x','沿 y','沿 z'][i],q,324,z=47)
        with layer(opacity=cue(2,.41+.59*i,.45)):
            tag(x,415,'R / 2',q,262,z=61)
    msg86(798,589,'摩尔定容热容　3 R / 2',mint,-1,1418,58)
    msg86(801,710,'R 是摩尔气体常数　·　单位 J/(mol·K)',ice,-2,1399,43)


def polar86(theta,phi):
    def p(x,y,z):
        return 435+250*x-158*y,464+78*x+85*y-225*z
    O=p(0,0,0)
    for e,s,q in [((1.35,0,0),'x',ice),((0,1.55,0),'y',ice),((0,0,1.02),'z',ice)]:
        x,y=p(*e)
        arr(*O,x,y,q,4)
        tag(x+(31 if s=='x' else -31),y+22 if s!='z' else y-10,s,q,82,z=39)
    def rod(a,b,r=1):
        return p(r*sin(a)*cos(b),r*sin(a)*sin(b),r*cos(a))
    B=rod(theta,phi,1.32)
    P=p(1.32*sin(theta)*cos(phi),1.32*sin(theta)*sin(phi),0)
    A=rod(theta,phi,-.47)
    dash(*P,*B,NEUT86,4)
    dash(*P,*O,NEUT86,4)
    line(*A,*B,GLASS,10)
    bead86(*A,34,mint)
    bead86(*B,42,gold)
    dot(*O,9,ice)
    for j in range(30):
        line(*rod(theta*j/30,phi,.59),*rod(theta*(j+1)/30,phi,.59),gold,5)
        line(*rod(pi/2,phi*j/30,.68),*rod(pi/2,phi*(j+1)/30,.68),mint,6)
    x,y=rod(.52*theta,phi,.59)
    line(319,310,x,y,gold,3)
    tag(274,309,'θ',gold,79,z=51)
    x,y=rod(pi/2,.47*phi,.68)
    line(575,608,x,y,mint,3)
    tag(580,642,'φ',mint,90,z=49)


def s14():
    top86('双原子分子的取向　·　图 7.1　·　空间投影')
    a=.65+cue(-2,2.04,.18)*.31
    b=.21+.48*cue(-1,2.14,.27)
    polar86(a,b)
    msg86(1188,278,'沿分子轴看方向',ice,1,647,50)
    msg86(1168,407,'θ　与 z 轴的夹角',gold,-2,722,46)
    msg86(1188,542,'φ　投影与 x 轴的夹角',mint,-1,737,44)
    msg86(1170,683,'两个角就够了',ice,-1,651,50)


def s15():
    top86('线性刚性分子　·　转动高温近似')
    a=cue(1,1.61,.51)
    b=cue(2,1.8,.36)
    polar86(.96-.08*a,.69-.45*b)
    msg86(1193,279,'θ、φ 两个转动自由度',ice,1,701,48)
    msg86(1171,405,'转动　R / 2 ＋ R / 2',gold,-3,741,46)
    msg86(1194,530,'平动　3 R / 2',blue,-2,638,49)
    msg86(1183,657,'两项合计　5 R / 2',mint,-1,721,46)
    tag(495,714,'按每摩尔的定容热容计',ice,786,z=41)


def rotate86(x,y,r,t,col):
    dx,dy=cos(t)*r,sin(t)*r
    line(x-dx,y-dy,x+dx,y+dy,GLASS,11)
    bead86(x-dx,y-dy,44,gold)
    bead86(x+dx,y+dy,44,col)


def s16():
    top86('绕质心转半圈　·　高温刚性转子')
    t=cue(2,1.36,.41)
    for j in range(2):
        x=432+745*j
        rotate86(x,372,124,pi*t,gold if j else mint)
        msg86(x,589,['异核　·　对称数 1','同核　·　对称数 2'][j],ice,3,674,46)
    msg86(798,710,'同核　·　配分函数除以 2　·　热容不减半',gold,-1,1473,46)


def s17():
    top86('一氧化碳　·　一个伸缩振动　·　表 7.2')
    a=cos(2*pi*g.T*.48)
    c=405-(119+33*a)*16/14
    o=405+(119+33*a)*12/14
    line(c,408,o,408,GLASS,9)
    for x,s,q in [(c,'C',mint),(o,'O',gold)]:
        bead86(x,408,63,q)
        tag(x,413,s,navy,109,z=49)
    dash(405,295,405,531,ice,4)
    tag(407,593,'质心不动',ice,637,z=47)
    for j in range(4):
        y=573-98*j
        line(907,y,1262,y,blue if j else mint,6)
        tag(833,y,str(j),ice,114,z=42)
    for h in (475,573):line(1290,h,1357,h,ice,4)
    line(1322,475,1322,573,ice,4)
    tag(1436,520,'h ν',gold,173,z=46)
    msg86(1124,693,'h ν / k  ≈  3070 K',gold,-1,790,53)


def vibGraph86(long):
    cap=15000 if long else 1200
    xs=[0,300,600,1000] if not long else [0,5000,10000,15000]
    X=lambda t:209+744*t/cap
    Y=lambda t:626-338*m.vib(t)[2] if t>0 else 626
    tag(544,225,'摩尔振动热容 / R',ice,784,z=44)
    for j in range(3):
        y=626-169*j
        line(198,y,974,y,gray if j!=2 else gold,3)
        tag(138,y,('0','0.5','1')[j],ice,112,z=41)
    for v in xs:
        line(X(v),626,X(v),645,ice,4)
        tag(X(v),678,str(v),ice,155,z=38)
    tag(592,739,'温度 / K',ice,566,z=39)
    line(208,626,208,270,ice,4)
    for j in range(225):
        u,v=j*cap/225,(j+1)*cap/225
        line(X(u),Y(u),X(v),Y(v),mint,6)
    t=(1000+14000*during(1,3)) if long else 300+700*cue(4,1.94,0)
    dash(X(t),625,X(t),Y(t),ice,4)
    dot(X(t),Y(t),14,gold)
    if long:
        msg86(1260,297,'上限　1',gold,3,596,55)
        msg86(1260,431,'单模式谐振子',ice,1,586,47)
        msg86(1260,601,'实际可能先解离',gold,-1,591,47)
    else:
        for j,v in enumerate((300,1000)):
            y=303+j*207
            a=cue(4,1.94,0)
            if j==1 and .001<a<.999:
                tag(1253,y,f'{t:.0f} K',ice,505,z=48)
                tag(1253,y+95,f'{m.vib(t)[2]:.4f} R',mint,570,z=55)
            if j==0 or a>=.999:
                tag(1253,y,f'{v} K',ice,505,z=48)
                tag(1253,y+95,f'{m.vib(v)[2]:.4f} R',gold,570,1 if j else cue(2,.52,.56),55)
                box(1054,y-42,404,190,NEUT86,15,3,a if j else 1-a)


def s18():
    top86('一氧化碳　·　振动特征温度约 3070 K')
    vibGraph86(False)


def s19():
    top86('把温度轴拉长　·　只看一个谐振模式')
    vibGraph86(True)


def s20():
    top86('理想线性双原子　·　转动高温近似　·　摩尔定容热容 / R')
    for i,s in enumerate(('平动','转动','振动','电子','等能自旋')):
        x=426+239*i
        tag(x,263,s,ice,224,z=43)
        for j,T in enumerate((300,1000)):
            y=390+136*j
            q=[blue,mint,gold,ice,ice][i]
            box(x-112,y-48,224,96,DARK86,13)
            v=('1.5','1',f'{m.vib(T)[2]:.4f}','0','0')[i]
            msg86(x,y,v,q,1+j if i<3 else -2,217,45)
            if not i:tag(180,y,str(T)+' K',ice,234,z=43)
    msg86(798,639,'振动取一氧化碳的参数　·　忽略电子激发',ice,1,1411,43)
    msg86(802,731,'给每态添一份同能副本　·　热容不变',gold,-1,1457,45)
    with layer(opacity=cue(3,.31,.48)*(1-cue(-2,.37,.2))):
        tag(801,735,'两行合计　2.5038 R　和　2.9811 R',mint,1418,z=47)


def s21():
    compare86(True)


def s22():
    top86('下一集　·　比较铜和铝的热容')
    tag(794,237,'示意　·　铜和铝的密度不同',ice,1307,z=42)
    for j in range(2):
        x=434+730*j
        for k,q in enumerate([COPPER86,NEUT86]):
            a=x-128+256*k
            w=155 if not j and not k else 254 if not j else 198 if not k else 222
            box(a-w/2,309,w,147,q,9)
            line(a-w/2+8,321,a+w/2-8,321,ice,3,.4)
            tag(a,382,['铜','铝'][k],navy,161,z=51)
        with layer(opacity=cue(3,.47,.66)):
            if j==0:
                line(x-234,475,x+248,475,ice,4)
                poly([(x,476),(x-24,511),(x+24,511)],ice)
            else:
                for k in range(2):
                    for i in range(5):dot(x-186+256*k+i*29,490,9,mint)
            tag(x,566,'一样重' if not j else '原子一样多',ice,634,z=48)
    closing_note()


def poster():
    notch86(1200,369,0,r=.88)
    notch86(1200,663,1,r=.88)
    tag(1200,198,'多吸热的是谁？',gold,664,z=48)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
