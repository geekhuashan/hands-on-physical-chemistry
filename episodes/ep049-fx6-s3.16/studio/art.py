"""Episode 049 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def heat49(x,y,X,count=3,speed=.37,q=gold,size=11):
    arr(x,y,X,y,q,5)
    for j in range(count):
        d=(g.T*speed+j/count)%1
        dot(x+(X-x)*d,y,size,q)


def windows49(probes=False,answer=False):
    tag(798,157,'探头贴在玻璃上　·　温度稳定后',ice,1418,z=44)
    for j,x in enumerate([430,1170]):
        hot,cold=300+2*j,300-2*j
        y=259
        for i in range(12):
            box(x-235+i*39,300,40,270,(gold if i<6 else blue) if j else ice,1,a=(.07+.3*abs((i-5.5)/5.5) if j else .14))
        box(x-237,299,472,273,ice,4,4)
        line(x-205,539,x-100,335,ice,4,.15)
        line(x-161,539,x-64,346,ice,3,.15)
        for i,val in enumerate([hot,300,cold]):
            if i!=1 and not probes and not answer:
                continue
            with layer(opacity=cue(1) if probes and i!=1 else 1):
                z=x-235+i*235
                q=[gold,ice,blue][i] if j else ice
                tag(z,y-16,str(val)+' K',q,221,z=44 if i==1 else 38)
                line(z,275,z,365,q,6)
                dot(z,366,12,q)
        tag(x,417,'中点',ice,223,z=32)
        if j:
            heat49(x-296,490,x+296)
        else:
            dash(x-296,490,x+296,490,ALLOY,3)
        label=['无温差','相差 4 K'][j] if probes else ['热流为零','热还在传'][j]
        if answer:
            label=['导热不产生熵','导热持续产生熵'][j]
        tag(x,644,label,gold if j else mint,637,z=48)
    tag(800,731,'只比较导热造成的熵产生' if answer else ('测的是玻璃表面' if probes else '右边还在产生熵吗？'),gray,1447,z=36)


def s01():
    windows49()


def s02():
    windows49(True)


def sheet49(layers=0):
    for j in range(8):
        x=447+(j-3.5)*(50+19*layers)
        q=blue if j>=4 else gold
        box(x-25,262,50,352,q,2,a=.12+.06*abs(3.5-j))
        line(x-25,262,x-25,614,ice,3,.44+.52*layers)
    for i,s in enumerate(['302 K','298 K']):
        x=447+(i-.5)*(400+133*layers)
        line(x,262,x,614,gold if i==0 else blue,6)
        tag(x,216,s,gold if i==0 else blue,209,z=41)
    tag(449,688,'厚度放大　·　4 mm',ice,654,z=35)


def s03():
    sheet49()
    for y in (372,507):
        heat49(104,y,787,4)
    tag(1201,244,'稳态　·　没有内热源',mint,624,z=40)
    tag(1208,400,'热流入率 = 热流出率',ice,644,cue(2),45)
    tag(1207,568,'不积累能量',gold,606,cue(-2),49)


def s04():
    u=during(1,-2)
    sheet49(u)
    if u<.87:
        box(894,243,626,319,PAPER,19)
        tag(1209,322,'上册 §3.16　198–211 页',navy,576,z=34)
        tag(1207,409,'不可逆过程热力学简介',navy,586,z=42)
        line(956,487,1450,487,ALLOY,4)
    else:
        tag(1206,330,'分成一叠薄片',mint,611,z=48)
        tag(1209,501,'每片标一个温度',ice,612,z=40)


def s05():
    tag(413,183,'温度只随位置缓慢变化',ice,742,z=39)
    for j in range(2):
        x=134+293*j
        q=blue if j else gold
        box(x,257,286,324,q,8,a=.22)
        for i in range(48):
            k=i//8
            X=x+21+34*(i%8)+6*cos(9*g.T+6*i+j)
            Y=286+k*51+7*sin(8*g.T+4*i-j)
            dot(X,Y,8,q)
    tag(424,673,'相邻两个小区域　·　示意',gray,724,z=34)
    tag(1193,239,'局域平衡',mint,629,z=52)
    tag(1187,378,'局部弛豫时间',gold,617,cue(1),42)
    tag(1186,482,'≪　观察时间',ice,617,cue(2),40)
    tag(1185,587,'≪　整体变化时间',ice,619,cue(-2),40)


def pair49(stage=0):
    tag(448,168,'图 3.14　·　暖面在左，原图镜像',ice,805,z=37)
    box(177,284,272,292,gold,1,a=.18)
    box(449,284,272,292,blue,1,a=.24)
    box(177,284,544,292,ice,3,4)
    line(449,264,449,595,ice,4)
    tag(449,231,'A',gray,78,z=32)
    tag(449,633,'B',gray,78,z=32)
    for j,x in enumerate([304,583]):
        q=[gold,blue][j]
        tag(x,334,'暖块 b' if not j else '冷块 a',q,234,z=41)
        tag(x,509,['302 K','298 K'][j],ice,222,z=40)
        if not stage:
            arr(x,683,x,550,q,5)
            tag(x,724,'外界热量',q,232,z=34)
            tag([106,791][j],400,'Tᵇ' if not j else 'Tᵃ',q,118,z=36)
            tag([105,795][j],468,'环境',gray,117,z=30)
    if stage:
        arr(295,430,591,430,mint,6)
        dot(297+288*(during(2,2) if stage==1 else 1),430,13,mint)
        tag(451,701,'只看内部　·　传给 a 的 1 J',mint,744,z=35)
    else:
        heat49(296,421,593,1,.36,mint)



def s06():
    pair49()
    tag(1201,232,'箭头取流入为正',mint,642,z=43)
    tag(1203,372,'内部交换一正一负',ice,646,cue(2),43)
    tag(1205,487,'δQᵢᵃ = −δQᵢᵇ',gold,590,cue(2),53)
    tag(1209,627,'外界传入可正可负',gray,636,cue(4),36)


def s07():
    pair49(1)
    tag(1200,224,'短时交换　·　近似恒温',mint,653,z=39)
    tag(1201,349,'暖块 b　·　失去 1 J',gold,654,cue(2,.5,.5),42)
    tag(1203,489,'−1 J / 302 K',ice,631,cue(-2,.48,.44),55)
    tag(1203,615,'≈ −3.3113 mJ/K',gold,653,cue(-1,.58,.4),42)


def s08():
    pair49(2)
    tag(1208,199,'同一焦耳　·　mJ/K',mint,606,z=39)
    for i,(q,label,val) in enumerate([(blue,'冷块 a','+3.3557'),(gold,'暖块 b','−3.3113')]):
        y=316+i*107
        tag(1041,y,label,q,265,z=42)
        tag(1337,y,val,q,330,z=46)
    line(934,501,1491,501,ALLOY,5)
    tag(1206,591,'≈ +0.0444 mJ/K',ice,624,cue(-2),51)
    tag(1203,699,'内部传热的熵产生',mint,619,cue(-1),37)


def s09():
    sheet49()
    heat49(98,427,789,4)
    tag(1205,215,'穿过玻璃的 1 J 热量',mint,648,z=42)
    tag(1207,353,'进　1 J / 302 K',gold,642,cue(2),49)
    tag(1207,504,'出　1 J / 298 K',blue,642,cue(-2),49)
    tag(1201,666,'冷面多带走一份差额',ice,642,cue(-1),38)


def s10():
    tag(802,161,'稳态玻璃　·　每通过 1 J 热量',ice,1468,z=46)
    for i,(q,title,sign) in enumerate([(blue,'净流入','−'),(gold,'内部产生','+')]):
        y=305+141*i
        tag(272,y,title,q,334,z=44)
        tag(1228,y,sign+'0.0444 mJ/K',q,510,z=43)
        x=929 if not i else 453
        with layer(opacity=1 if i else .68+.32*cue(2)):
            arr(x,y,x+(1 if i else -1)*476,y,q,10)
    line(145,548,1453,548,ALLOY,4)
    tag(796,650,'玻璃的熵变　ΔS = 0',mint,1301,cue(4,.46,.53),56)


def s11():
    tag(795,155,'只改两面温度　·　假想玻璃厚 4 mm',ice,1438,z=43)
    for i,x in enumerate([430,1155]):
        with layer(opacity=1 if not i else cue(2,.44,.45)):
            q=[blue,mint][i]
            box(x-257,284,514,274,q,13,a=.2)
            for j,dx in enumerate([-248,0,248]):
                v=300+(1-j)*(2-i)
                tag(x+dx,241,f'{v} K',[gold,ice,blue][j],216,z=40)
                line(x+dx,286,x+dx,422,[gold,ice,blue][j],4)
                dot(x+dx,422,14,[gold,ice,blue][j])
            tag(x,501,'温差 '+str(4-2*i)+' K',q,504,z=43)
    tag(790,674,'中点每秒每立方米产生的熵，还剩一半吗？',gold,1450,cue(-2),44)

def graph49(inv=False):
    tag(455,159,'倒温度 1/T　·　K⁻¹' if inv else '局部温度　·　K',ice,716,z=41)
    arr(213,631,213,227,gray,4)
    arr(213,631,795,631,gray,4)
    for i in range(3):
        x=213+245*i
        tag(x,672,str(2*i),ice,90,z=35)
        line(x,625,x,638,ice,3)
    tag(460,733,'距暖面距离　/ mm',ice,676,z=34)
    for j,q in enumerate([gold,blue]):
        d=4-j*2
        def coord(z):
            T=300+d*(.5-z)
            return (213+490*z,434-(6.57e6*(1/T-1/300) if inv else 73*(T-300)))
        with layer(opacity=cue(2) if j else 1):
            path([coord(i/90) for i in range(91)],q,6)
            x,y=coord(0)
            tag(x-80,y,('1/' if inv else '')+str(302-j),q,145,z=32 if inv else 37)
            x,y=coord(1)
            tag(x+84,y,('1/' if inv else '')+str(298+j),q,147,z=32 if inv else 37)
            if inv:
                r=.45-.36*during(1,-2)
                path([coord(.5-r),coord(.5+r)],q,8)
                for h in (.5-r,.5+r):
                    dot(*coord(h),10,q)
            else:
                u=during(1,-2)
                dot(*coord(u),11,q)
    dot(*coord(.5),12,mint)
    dash(458,439,458,633,mint,3)
    tag(466,253,'中点 300 K',mint,357,z=33)


def s12():
    graph49()
    tag(1217,182,'假设 λ = 1 W/(m·K)',mint,640,z=41)
    tag(1217,274,'厚 4 mm　·　稳态一维',ice,608,z=35)
    for j,q in enumerate([gold,blue]):
        y=403+166*j
        with layer(opacity=1 if not j else cue(2)):
            tag(1195,y-28,['1000 W/m²','500 W/m²'][j],q,607,z=46)
            arr(974,y+39,974+442/(j+1),y+39,q,8)
    tag(1206,699,'热流密度　·　从暖到冷',mint,633,z=36)


def s13():
    graph49(True)
    tag(1207,198,'中点　300 K',mint,600,z=45)
    tag(1206,338,'倒温度的斜率',ice,644,cue(2),43)
    tag(1208,479,'每米温降 ÷ (300 K)²',gold,655,cue(-2),43)
    tag(1208,630,'温降减半，斜率也减半',blue,656,cue(-1),39)


def s14():
    tag(445,164,'同一中点　·　按原值作图',mint,710,z=39)
    x,y=256,585
    box(x,y-315,415,315,blue,5,a=.32)
    box(x,y-315,415,315,blue,6,4,.85)
    line(x+207.5,y,x+207.5,y-315,ice,3,.56)
    line(x,y-157.5,x+415,y-157.5,ice,3,.56)
    tag(466,658,'热流密度',ice,619,z=41)
    tag(140,427,'斜率',ice,175,z=39)
    u=cue(-3,.76)
    v=cue(-2,.76)
    box(x,y-315*(1-.5*v),415*(1-.5*u),315*(1-.5*v),gold,4,a=.67)
    tag(361,503,'1/4',navy,190,cue(-1,.42,.48),52)
    tag(1203,239,'中点单位体积熵产生率',mint,655,z=39)
    tag(1202,398,'热流密度 × 斜率',ice,657,cue(1),49)
    tag(1203,554,'½ × ½ = ¼',gold,624,cue(-1,.48,.55),59)


def s15():
    tag(796,155,'中点　·　单位体积熵产生率　W/(m³·K)',ice,1450,z=43)
    tag(795,233,'稳态一维　·　厚 4 mm　·　λ = 1 W/(m·K)　·　中点 300 K',gray,1432,z=33)
    for j,q in enumerate([gold,blue]):
        y=359+173*j
        val=m.window(4-2*j)[2]
        tag(260,y,'温差 '+str(4-2*j)+' K',q,343,z=43)
        box(465,y-30,62*val,60,q,5,a=.86)
        tag(758+62*val-136,y,['≈ 11.1','≈ 2.78'][j],q,265,z=52)
    tag(797,699,'只代表中点　·　整块要对体积积分',mint,1352,cue(-2),39)


def isolated49(x,y,u,single):
    tag(x+249,y-70,'孤立系统　·　总熵',mint,669,z=41)
    arr(x,y+354,x+529,y+354,gray)
    arr(x,y+354,x,y-6,gray)
    xy=lambda r:(x+r*476,y+306-255*(1-(1-r)**3))
    dash(x,y+51,x+474,y+51,gray,3)
    path([xy(i/108) for i in range(109)],mint,5)
    dot(*xy(u),12,gold)
    tag(x+315,y+14,'最大值',ice,217,z=31)
    tag(x+447,y+406,'时间',ice,162,z=34)
    tag(x+231,y+290,'平衡　·　热流为零',mint,435,1 if not single else cue(-1),34)


def s16():
    u=during(1,-3)
    isolated49(182,248,u,True)
    tag(1200,200,'隔离　·　无外界交换',ice,645,z=42)
    for j,q in enumerate([gold,blue]):
        box(935+263*j,306,263,240,ice,6,a=.13)
        box(935+263*j,306,263,240,q,6,a=.43*(1-u))
    box(935,306,526,240,ALLOY,7,10)
    if u<.998:
        with layer(opacity=min(1,4*(1-u))):
            heat49(1001,427,1395,3,.34)
    tag(1196,654,'温差消失' if u>=.998 else '热从暖块流向冷块',gold,647,z=41)


def s17():
    tag(796,147,'图 3.15　·　换约束，纵轴也换了',ice,1424,z=43)
    with layer(27,53,.91):
        isolated49(181,284,1,False)
        x,y=1049,284
        tag(x+252,y-70,'线性区　·　熵产生率',gold,707,z=42)
        arr(x,y+354,x+529,y+354,gray)
        arr(x,y+354,x,y-6,gray)
        xy=lambda r:(x+r*476,y+257-235*(1-r)**3)
        dash(x,y+257,x+474,y+257,gold,3)
        path([xy(i/108) for i in range(109)],gold,5)
        dot(*xy(during(1,-2)),12,ice)
        tag(x+302,y+79,'约束固定',ice,371,z=39)
        tag(x+312,y+151,'稳态最小值可为正',gold,460,z=35)
        tag(x+451,y+406,'时间',ice,162,z=34)
        tag(x-36,y+354,'0',ice,57,z=31)
    tag(794,750,'示意曲线　·　仅限相应线性约束',gray,1406,z=34)


def s18():
    tag(443,167,'换成混合液　·　热扩散示例',ice,765,z=39)
    box(128,266,626,353,ALLOY,15,7)
    for j,q in enumerate([gold,blue]):
        box(129+599*j,269,24,346,q,9)
        tag(151+j*567,691,['暖','冷'][j],q,141,z=42)
    u=during(2,-1)
    for i in range(12):
        for j in range(6):
            k=(i+j)%2
            x=185+46*i
            x+=u*((198+42*(i//2)+240*k)-x)
            dot(x+5*cos(4*g.T+i+2*j),312+j*51+6*sin(3*g.T+4*i+j),10,ice if k else mint)
    tag(1201,227,'同一温差',mint,615,z=46)
    heat49(974,368,1417,3)
    tag(1197,441,'热流',gold,615,z=43)
    tag(1206,576,'组分也会迁移',ice,645,cue(4),43)
    tag(1206,680,'方向随混合物而定',gray,635,z=34)


def s19():
    tag(438,158,'图 3.16　·　贝纳德花样',mint,742,z=39)
    s=66
    for i in range(-2,3):
        for j in range(-2,3):
            x=437+1.5*i*s
            y=438+1.73205*s*(j+(i%2)/2)
            if abs(y-441)>219:continue
            q=[(x+s*cos(k*pi/3),y+s*sin(k*pi/3)) for k in range(7)]
            v=cue(2,.82)
            path(q,blue,4,.19+.78*v)
            if v>.01:
                with layer(opacity=v):
                    dot(x,y,9,gold)
                    for a in range(6):
                        r=12+43*((g.T*.54)%1)
                        dot(x+r*cos(a*pi/3),y+r*sin(a*pi/3),4,ice)
    tag(441,725,'俯视　·　中心上升的示例',gray,747,z=34)
    tag(1190,226,'上方散热',blue,600,z=43)
    box(940,299,511,263,ice,8,5)
    for i,q in enumerate([blue,gold]):
        box(940,289+263*i,511,20,q,5)
    arr(1197,498,1197,349,gold,6)
    for i in [-1,1]:
        arr(1197+42*i,350,1197+182*i,350,ice,5)
        arr(1197+184*i,374,1197+184*i,505,blue,6)
        arr(1197+145*i,506,1197+38*i,506,ice,5)
    tag(1194,650,'下方持续加热',gold,631,z=43)


def s20():
    tag(444,161,'图 3.18　·　分支示意',mint,732,z=41)
    arr(174,616,758,616,gray,4)
    arr(174,616,174,246,gray,4)
    tag(218,217,'状态量',ice,238,z=35)
    tag(639,677,'控制量',ice,257,z=38)
    line(174,420,417,420,mint,5)
    dash(417,420,714,420,gray,4)
    dash(417,420,417,616,gray,3)
    tag(418,679,'阈值',gold,193,z=34)
    a=cue(2,1.3)
    for j in (1,-1):
        xy=lambda r:(417+297*r*r,420+j*143*r)
        path([xy(i/90) for i in range(91)],blue,5)
        dot(*xy(a),11,gold)
    tag(1199,251,'原来的状态失稳',gold,628,z=47)
    tag(1198,408,'微扰会影响选哪条路',ice,650,cue(2),41)
    tag(1203,565,'虚线　·　不稳定分支',gray,633,z=36)
    tag(1203,691,'分支不等于混沌',mint,616,cue(-1),40)


def s21():
    windows49(True,True)


def s22():
    tag(801,152,'下一集　·　猜下一格',mint,1379,z=44)
    for j,x in enumerate([220,947]):
        for i in range(60):
            r=i//10
            s=i%10
            col=blue if not j else (ice if (((i+614)*32541)^((i**3+32)*389))%47>22 else ALLOY)
            box(x+45*s,214+r*48,43,46,col,2)
            if i==59:
                box(x+45*s,214+r*48,43,46,navy,2)
                tag(x+45*s+22,237+r*48,'？',gold,44,z=34)
        tag(x+223,575,['蓝天','随机雪花'][j],ice,559,z=40)
    closing_note()


def poster():
    with layer(1190,412,1):
        box(-236,-146,235,333,gold,3,a=.2)
        box(0,-146,236,333,blue,3,a=.28)
        box(-236,-146,472,333,ice,5,5)
        tag(-210,-226,'302 K',gold,248,z=45)
        tag(212,-226,'298 K',blue,248,z=45)
        tag(0,-44,'300 K',ice,333,z=65)
        heat49(-308,87,308)
        tag(0,293,'一直在传热',mint,615,z=49)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
