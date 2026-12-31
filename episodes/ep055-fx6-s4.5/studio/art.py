"""Episode 055 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def tank55(x,f,p=200,read=False,gaspoint=True):
    z=456
    box(x-245,z-40,490,147,blue,46,a=.15)
    box(x-245,z-40,490,147,ice,46,5)
    line(x,z-42,x,z-86,ice,11)
    gauge(x,z-176,95,p,0,400,'kPa',4,integer=True)
    for i in range(20):
        c=gold if (i*7)%20<round(20*f) else blue
        X=x-188+94*(i%5)+11*sin(i+g.T*2)
        Y=z-13+31*(i//5)+5*cos(2*i-g.T*2)
        dot(X-8,Y,9,c)
        dot(X+8,Y,9,c)
    tag(x+200,265,'表压',ice,167,z=36)
    tag(x+200,325,'200 kPa',ice,187,z=35)
    tag(x,605,'氧气占 '+str(round(f*100))+'%'+('　·　'+str(round(m.partial(300,f)))+' kPa' if read else ''),gold,691,z=45)


def pair55(after):
    tag(801,134,'同温两瓶气　·　'+('总绝压 300 kPa' if after else '算氧气的化学势，看哪个压强？'),ice,1462,z=44)
    for j,x in enumerate((431,1154)):
        tank55(x,[.2,.4][j],read=after)
    tag(794,705,'理想气体看氧分压　·　实际气体看氧的组分逸度' if after else '金色代表氧气　·　两只表都读 200 kPa',mint,1498,z=41)


def s01():
    pair55(False)


def s02():
    tag(793,144,'压力表通向大气',ice,1477,z=46)
    u=cue(1,1.53)
    gauge(427,388,176,200*(1-u),0,400,'kPa',4,integer=True)
    line(428,567,428,658,ice,9)
    for j in range(10):
        dot(224+41*j,684+17*sin(g.T*3+j),8,blue)
    tag(1113,319,'表压  ＝  内压 − 外压',ice,798,z=53)
    tag(1114,484,'通大气　·　内外压相等',mint,800,cue(2),42)
    tag(1114,629,'表压为零',gold,740,cue(2),48)


def s03():
    tag(801,149,'两瓶气相同　·　单位 kPa',ice,1461,z=45)
    a=cue(1,.43,.5)
    b=cue(2,.52,.6)
    box(204,338,404*a,105,mint,7,a=.82)
    box(608,338,808*b,105,blue,7,a=.82)
    tag(406,254,'大气压 100',mint,451,z=47)
    tag(1011,254,'表压 200',blue,674,b,48)
    for v in (0,100,200,300):
        x=204+4.04*v
        line(x,461,x,486,ice,4)
        tag(x,532,str(v),ice,221,z=38)
    tag(799,667,'总绝压  ＝  100 ＋ 200  ＝  300 kPa',gold,1426,cue(-2,.56,.41),52)


def gas55(fade=0):
    box(102,238,689,366,blue,12,a=.08)
    box(102,238,689,366,ice,12,5)
    def bounce(v):
        return 1-abs(v%2-1)
    for i in range(30):
        c=gold if i%5==0 else blue
        a=1 if c==gold else 1-fade
        U,V=bounce(i*.327+g.T*(.24+.07*(i%4))),bounce(.68*i+g.T*(.32+(i%7)*.061))
        X,Y=122+648*U,259+325*V
        dot(X-6,Y,10,c,a=a)
        dot(X+6,Y,10,c,a=a)
        if min(U,1-U)<.028:
            x=102 if U<.5 else 791
            line(x,Y-16,x,Y+16,c,8,a)
        if min(V,1-V)<.04:
            y=238 if V<.5 else 604
            line(X-16,y,X+16,y,c,8,a)
    tag(445,683,'金色　氧气　·　移走氮气' if fade>.9 else '金色　氧气　　　蓝色　氮气',ice,734,z=38)


def s04():
    tag(800,154,'理想混合气　·　压力来自两种分子的碰撞',ice,1462,z=44)
    gas55()
    box(912,250,587,348,PAPER,14)
    tag(1209,312,'上册　§4.5',navy,515,z=43)
    tag(1209,394,'气体混合物中',TEAL,520,z=45)
    tag(1209,462,'各组分的化学势',TEAL,522,z=45)
    tag(1209,542,'237–244 页',navy,477,z=41)


def s05():
    tag(792,154,'理想混合气　·　只移走氮气',ice,1480,z=45)
    gas55(during(1,2))
    for i,v in enumerate(('温度、容积不变','氧气的数量不变','剩余压力　·　氧分压')):
        tag(1181,281+152*i,v,[ice,gold,mint][i],695,cue([1,2,-1][i]),48)


def s06():
    tag(804,150,'同温、同容积　·　理想气体',ice,1476,z=46)
    for i,y in enumerate((294,456)):
        col=mint if not i else gold
        tag(262,y,['总绝压','氧分压'][i],col,357,z=49)
        tag(496,y,'＝',ice,146,z=42)
        tag(840,y,['总物质的量','氧的物质的量'][i],col,519,z=47)
        tag(1295,y,'×  RT / V',ice,444,z=50)
        line(1135,y+41,1456,y+41,gold,4,cue(2))
    tag(801,637,'氧分压  ＝  氧气摩尔分数 × 总绝压',gold,1461,cue(3),54)
    tag(797,719,'道尔顿分压定律',mint,1334,cue(3),39)


def s07():
    tag(799,151,'最初两瓶　·　理想混合气　·　总绝压 300 kPa',ice,1463,z=46)
    for i,y in enumerate((288,514)):
        v=60*(i+1)
        u=cue(1,1.12)
        tag(251,y,['左　20%','右　40%'][i],ice,334,z=47)
        box(466,y-36,980,72,blue,6,a=.51)
        box(466,y-36,980*v/300*u,72,gold,6)
        tag(966,y+92,f'300 × {v/300:.2f} ＝ {v} kPa',gold,987,cue(3+i,.5,.57),47)
    tag(799,721,'右瓶氧分压为左瓶的两倍',mint,1468,cue(-1),39)


def film55(mode):
    tag(800,151,'图 4.2　·　理想气体　·　同温　·　固定膜只通氧气',ice,1485,z=41)
    tag(477,231,'混合气　·　左瓶',blue,699,z=43)
    show=cue(-1,.53,.65) if mode==0 else 1
    tag(1154,231,'纯氧',gold,634,show,43)
    box(206,293,1188,240,blue,5,a=.08)
    box(206,293,1188,240,ice,6,4)
    dash(800,270,800,552,mint,6,1 if mode else cue(3,.53,.6))
    for j in range(30):
        ox=j%5==0
        x=254+89*(j%6)+13*sin(g.T+j)
        y=327+42*(j//6)+9*cos(2*g.T+3*j)
        if j==5:
            u=-1+show*(1+sin(1.48*g.T))
            dot(800+84*u,388+6*cos(g.T),12,gold)
            dot(800-84*u,432+6*sin(g.T),12,gold,a=show)
            continue
        dot(x,y,10,gold if ox else blue)
        if ox:
            dot(932+174*(j//5%3)+19*cos(g.T+j),344+123*(j//15)+23*sin(g.T+2*j),10,gold,a=show)
    if mode or show>.6:
        arr(751,335,849,335,gold,4)
        arr(849,487,751,487,gold,4)
    if mode:
        tag(480,601,'氧分压 60 kPa',gold,605,1 if mode==2 else cue(1),41)
        tag(1147,601,'纯氧压力 60 kPa',gold,658,z=41)
        tag(793,708,'氧气的化学势相等　·　无净转移' if mode==1 else '膜能承压　·　两边总压 300 和 60 kPa',mint,1448,z=42)
    else:
        tag(805,652,'金色氧气穿膜　·　蓝色氮气留在左侧',mint,1428,cue(4),43)


def s08():
    film55(0)


def s09():
    film55(1)


def s10():
    film55(2)


def volume55(mode):
    tag(794,150,'纯氧参照　·　理想气体　·　298 K',ice,1468,z=44)
    tag(470,222,'摩尔体积 / (L/mol)',mint,765,z=38)
    xy=graph(205,585,615,303,[(21,'21'),(42,'42'),(63,'63')],[(0,'0'),(40,'40'),(80,'80'),(120,'120')],xi=18,xf=68,yi=0,yf=125,fs=34)
    tag(518,680,'纯氧压力 / kPa',ice,735,z=41)
    curve(xy,m.vm,20,67,blue,6)
    if mode==2:
        steps=int(5+55*during(1,2))
        for i in range(steps):
            w=42/steps
            v=21+i*w
            X,Y=xy(v,m.vm(v))
            box(X,Y,w*615/50,585-Y,gold,0,a=.44)
        tag(1171,286,'21 → 63 kPa',ice,631,z=49)
        tag(1171,400,'∫ (RT/p) dp',mint,630,z=53)
        tag(1171,536,'＝ RT ln (63 / 21)',gold,691,cue(3),46)
        tag(1171,664,'≈ ＋2.72 kJ/mol',ice,695,cue(-1),45)
        return
    p=round(21+41*during(1,3),1)
    v=m.vm(p)
    if mode:
        X,Y=xy(p,v)
        box(X,Y,12.3,585-Y,gold,0,a=.86)
        point(X,Y,gold,10)
        tag(1171,290,'窄片宽 1 kPa',ice,661,z=48)
        tag(1171,435,f'片左端 {p:.1f} kPa',mint,681,z=44)
        tag(1171,569,f'高 {v:.1f} L/mol',gold,667,z=46)
        tag(1171,677,'1 kPa × 1 L ＝ 1 J',ice,648,z=39)
    else:
        dash(*xy(18,v),*xy(p,v),gold,3)
        dash(*xy(p,0),*xy(p,v),gold,3)
        point(*xy(p,v),gold,11)
        h=2*v
        box(1045,522-h,285,h,blue,1,a=.24)
        path([(1043,246),(1043,526),(1332,526),(1332,246)],GLASS,5)
        line(1046,522-h,1330,522-h,ice,15)
        tag(1189,521-h*.50,'1 mol',ice,260,z=39)
        tag(1189,604,'Vm = RT / p',mint,580,z=46)
        tag(1189,694,'dμ = Vm dp',gold,618,cue(-1),43)


def s11():
    volume55(0)


def s12():
    tag(793,141,'换配比　·　理想混合气　·　298 K',ice,1470,z=43)
    p=round(100+200*during(-1,-1))
    for j,x in enumerate((425,1174)):
        f=[.21,.1][j]
        h=258*100/p
        box(x-158,516-h,316,h,blue,1,a=.23)
        path([(x-161,238),(x-161,518),(x+161,518),(x+161,238)],GLASS,5)
        line(x-158,516-h,x+158,516-h,ice,13)
        for i in range(100):
            X=x-135+30*(i%10)+2*sin(g.T+i)
            Y=518-h+(.5+i//10)*(h-4)/10
            dot(X,Y,3.7,gold if (i*7)%100<round(100*f) else blue)
        tag(x,207,['氧占 21%','氧占 10%'][j],gold,595,z=42)
        tag(x,593,f'氧分压 {p*f:.2f} kPa',gold,659,z=47)
    tag(800,699,f'总绝压 100 → 300 kPa　·　当前 {p} kPa',mint,1448,z=44)


def s13():
    volume55(1)


def s14():
    volume55(2)


def s15():
    tag(803,149,'理想气体 298 K　·　横轴扩至标准压 100 kPa　·　当前减标准',ice,1471,z=43)
    for j,x in enumerate([207,943]):
        p=[63,30][j]
        tag(x+184,218,'摩尔体积 / (L/mol)',mint,610,z=36)
        xy=graph(x,536,497,265,[(30,'30'),(63,'63'),(100,'100')],[(0,'0'),(40,'40'),(80,'80')],xi=25,xf=108,yi=0,yf=93,fs=32)
        curve(xy,m.vm,27,105,blue,6)
        t=during(-2,-2)
        end=100+(p-100)*t
        under(xy,m.vm,end,100,HOT)
        if t>.01:
            arr(*xy(100,87),*xy(end,87),HOT,5)
        dash(*xy(25,m.vm(p)),*xy(p,m.vm(p)),gold,3)
        dash(*xy(p,0),*xy(p,m.vm(p)),gold,3)
        point(*xy(p,m.vm(p)),gold)
        tag(x+246,626,'氧分压 / kPa',ice,630,z=37)
        tag(x+248,708,('左　−1.145' if not j else '右　−2.983')+' kJ/mol',gold,636,cue(-1),43)


def s16():
    tag(790,151,'两筒氧气的化学势差　·　右减左',ice,1456,z=45)
    for j,x in enumerate([443,1152]):
        tag(x,260,['左　21% 氧','右　10% 氧'][j],ice,604,z=44)
        tag(x,364,['63 kPa','30 kPa'][j],gold,603,z=54)
        tag(x,476,['−1.145 kJ/mol','−2.983 kJ/mol'][j],mint,578,z=44)
    tag(804,619,'RT ln (30 / 63) ≈ −1.84 kJ/mol',gold,1410,cue(-2),51)
    tag(797,714,'理想气体　·　298 K　·　总绝压都是 300 kPa',gray,1430,z=36)


def s17():
    tag(801,147,'换成实际气体　·　仍用同一理想气体标准态',ice,1466,z=43)
    for j,y in enumerate([322,538]):
        q=mint if not j else gold
        tag(237,y,['相互吸引','靠太近会排斥'][j],ice,344,z=40)
        d=60+(1-during(1,3))*91 if not j else 67+63*during(1,3)
        for s in [-1,1]:
            X=638+d*s
            dot(X,y,41,q)
            arr(X,y+65,X+s*68*(1 if j else -1),y+65,q,5)
    tag(1193,287,'理想　·　用分压',ice,647,z=45)
    tag(1193,414,'↓',gold,191,cue(2),54)
    tag(1193,557,'实际　·　用逸度',gold,647,cue(-1,.47,.5),46)
    tag(798,713,'μ ＝ μ° ＋ RT ln (f / p°)',mint,1368,cue(-1),48)


def s18():
    tag(798,153,'先换纯气体　·　逸度因子 γ ＝ f / p',ice,1467,z=47)
    tag(439,234,'逸度因子　·　示意',mint,661,z=40)
    xy=graph(222,585,594,294,[(0,'0')],[(1,'1')],xi=0,xf=1,yi=.6,yf=1.4,fs=37)
    dash(*xy(0,1),*xy(1,1),ice,3)
    u=.38*during(-3,-3)+.62*cue(-1,.68,.013)
    curve(xy,lambda q:1-.96*q+1.31*q*q,0,1,gray,3,.43)
    if u>.001:
        curve(xy,lambda q:1-.96*q+1.31*q*q,0,u,gold,6)
    point(*xy(u,1-.96*u+1.31*u*u),gold,12)
    tag(529,675,'压力 p',ice,546,z=44)
    tag(1171,295,'p → 0　时　γ → 1',ice,675,cue(4,.54,.61),46)
    tag(1172,440,'γ < 1　　f < p',blue,628,cue(-2,.44,.53)*(1-.59*cue(-1,.57,.08)),47)
    tag(1172,579,'γ > 1　　f > p',gold,640,cue(-1,.34,-.28),47)


# Schematic curve families. Read the worked example from the table, never these traces.
def family55(x,second,u):
    top=80 if second else 20
    lo,hi=(1,2.2) if second else (0,1.6)
    y=587
    ticks=[(j*top/4,str(int(j*top/4))) for j in range(5)]
    xy=graph(x,y,545,297,ticks,[(v,str(v)) for v in ([1,1.6,2.2] if second else [0,.5,1,1.5])],
             xi=0,xf=top,yi=lo,yf=hi,fs=31)
    tag(x+250,235,'较高对比温度' if second else '较低对比温度',mint,663,z=41)
    if not second:
        # (label, guide values beginning at zero, right endpoint of trace)
        rows=[('1.0',[1,.65,.42,.29,.23,.21,.20,.20],7),
              ('1.2',[1,.65,.49,.43,.42,.43,.47,.51,.56,.61,.65],20),
              ('1.5',[1,.88,.79,.73,.71,.72,.76,.81,.88,.96,1.04],20),
              ('2.0',[1,.96,.938,.942,.963,1.,1.046,1.097,1.157,1.22,1.28],20),
              ('3.0',[1,1.01,1.03,1.065,1.11,1.16,1.217,1.277,1.34,1.407,1.48],20)]
        for j,(t,vals,final) in enumerate(rows):
            coords=[xy(k*final/(len(vals)-1),v) for k,v in enumerate(vals)]
            path(coords,blue if j!=3 else gold,4)
            X,Y=coords[-1]
            tag(X+36,Y,t,ice,69,z=27)
        if u>.001:
            A,B=xy(6,.942)
            dash(A,y,A,B,gold,3,u)
            dash(x,B,A,B,gold,3,u)
            dot(A,B,9,gold,a=u)
    else:
        for t,p in [(3.5,24),(5,38),(8,57),(10,80),(15,80),(20,80),(30,80)]:
            end={10:2.,15:1.69,20:1.47,30:1.26}.get(t,2.08)
            curve(xy,lambda q:1+(end-1)*(.61*q/p+.39*(q/p)**2),0,p,blue,4)
            X,Y=xy(p,end)
            tag(X+(33 if p==80 else -14),Y-(0 if p==80 else 22),str(t),ice,65,z=28)
    tag(x+244,665,'对比压力  p / pc',ice,650,z=38)


def s19():
    tag(804,147,'图 4.3　·　牛顿图示意　·　纵轴 γ　·　曲线数字 T / Tc',ice,1492,z=41)
    family55(157,False,cue(-1))
    family55(909,True,0)
    tag(794,729,'曲线为读图示意　·　实际算例使用教材表值',gray,1486,z=33)


def s20():
    tag(798,145,'例 4.4　·　纯氮气　·　273 K　·　对比温度约 2.16',ice,1493,z=41)
    for j,t in enumerate(['压力 / MPa','对比压力','逸度因子','逸度 / MPa']):
        tag(253+j*363,238,t,mint,337,z=39)
    for i,(p,h) in enumerate(m.N2):
        z,T,f=m.pure_nitrogen(p)
        y=335+87*i
        if i in (0,3):
            box(90,y-36,1422,70,gold,8,a=.21*(1-cue(-2,.4,.47) if not i else cue(-2,.4,.47)))
        for j,t in enumerate([str(p),f'{z:.2f}',f'{h:.2f}',f'{f:g}']):
            tag(255+j*363,y,t,gold if i in (0,3) and j>1 else ice,319,z=45)
    tag(799,702,'读图近似值　·　逸度 ＝ 压力 × 逸度因子',ice,1465,z=40)


def s21():
    pair55(True)


def s22():
    tag(802,148,'换成汽水　·　同温同总压　·　紫色代表二氧化碳',ice,1482,z=46)
    for j,x in enumerate([445,1146]):
        box(x-213,222,426,302,GLASS,26,5)
        box(x-211,388,422,134,blue,14,a=.47)
        for k in range(20):
            q=GRAPE if (k*7)%20<(10-5*j) else blue
            dot(x-167+84*(k%5)+8*sin(k+g.T),245+38*(k//5)+8*cos(g.T-k),10,q)
        tag(x,457,'？',ice,212,z=61)
        tag(x,598,['二氧化碳比右瓶多','氮气较多'][j],blue if j else GRAPE,666,z=42)
    closing_note()


def poster():
    for j,x in enumerate([1005,1370]):
        with layer(x,183,.67):
            tank55(0,[.2,.4][j])


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
