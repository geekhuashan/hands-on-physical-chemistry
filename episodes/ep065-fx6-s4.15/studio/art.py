"""Episode 065 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def humid65(x,y,w,h,p0,u):
    p,n,d=m.transfer(p0,10,u)
    box(x-w/2,y,w,h,GLASS,18,5)
    box(x-w/2-7,y-5,w+14,22,sheen(x-w/2-5,w+10),7)
    for j in range(28):
        X=x+(j%7-3)*w*.13+5*cos(1.2*g.T+j)
        Y=y+h*(.17+.19*(j//7))+6*sin(g.T+j*.8)
        f=clamp(28*p/m.PS-(j*5)%28)
        if f>0 and (Y<y+.3*h or abs(X-x)>w*.135):
            dot(X,Y,8*sqrt(f),blue)
    tube=w*.108
    top=y+.5*h
    y1=top+h*.26*d/m.transfer()[2]
    box(x-tube,y+h*.31,2*tube,h*.64,GLASS,13,4)
    box(x-tube+7,y1,2*tube-14,y+h*.93-y1,blue,7,a=.61)
    line(x-tube+6,y1,x+tube-6,y1,mint,6)
    dash(x-2.22*tube,top,x+tube,top,ice,3)
    for j in range(6):
        Y=top+j*h*.065
        line(x+tube,Y,x+tube-17,Y,ice,3)
    if u>.01:
        bracket(x-1.65*tube,top,x-1.65*tube,y1,gold,5)
    return p,d


def twin65(k):
    msg=['模型　·　25 ℃　·　水汽分压　·　平衡时都有纯水','模型　·　同温　·　相同的管和水　·　气相各 10 L','刚扣盖　·　25 ℃　·　水汽起始分压','模型　·　25 ℃　·　气相各 10 L　·　液态纯水足量','25 ℃ 模型　·　气相各 10 L　·　同样的管　·　还剩纯水'][k]
    tag(802,147,msg,ice,1487,z=45)
    for i,x in enumerate([435,1168]):
        u=[cue(2,1.73,1.87),0,0,cue(2 if not i else -1,1.82,2.82),1][k]
        p,d=humid65(x,271,459,296,.5*i,u)
        tag(x,218,['起初近干','起初半饱和'][i] if k else ['左盒','右盒'][i],ice,637,z=42)
        if k==1:
            tag(x,638,'气相 10 L',mint,641,z=46)
        else:
            s='≈ 0' if p<.0001 else f'{p:.3f}' if p<m.PS-1e-9 else '3.17'
            tag(x,624,s+' kPa',blue,659,z=47)
        if k in (0,3,4):
            tag(x,704,f'失水 {d:.3f} g',gold,651,z=48)
    if k in (0,3,4):
        tag(800,407,'降幅比',ice,230,z=42)
        tag(800,482,'2∶1',gold,234,cue(3 if not k else -1,.45,.55) if k!=4 else 1,60)
    elif k==1:
        tag(799,724,'水线变化放大示意　·　同截面积',ice,1455,z=39)
    else:
        tag(801,711,'饱和水汽分压　3.17 kPa　·　初始相对湿度约 0% 与 50%',ice,1459,z=44)


def s01():
    twin65(0)


def s02():
    tag(801,146,'25 ℃　·　等温　·　相同的管和水',ice,1487,z=46)
    for x in [334,836]:
        humid65(x,276,403,286,0,0)
        tag(x,634,'气相 10 L',blue,467,z=46)
    box(1105,246,393,349,PAPER,12)
    for j,t in enumerate(['上册 §4.15','绝对活度','285 页']):
        tag(1302,326+94*j,t,TEAL if j==1 else navy,365,z=43)
    tag(804,725,'开口管　·　两盒密封　·　水线变化放大示意',ice,1461,z=41)


def s03():
    twin65(2)


def exchange65(eq):
    tag(801,147,'右盒模型　·　25 ℃　·　同一液面上的双向交换',ice,1471,z=46)
    u=1 if eq else .93*during(3,-1)
    p,_,_=m.transfer(.5,10,u)
    box(126,227,759,400,GLASS,15,4)
    box(133,440,745,181,blue,8,a=.33)
    line(131,440,880,440,mint,5)
    for j in range(24):
        f=clamp(p/m.PS*24-(j*5)%24)
        if f>0:
            dot(183+(j%8)*90+12*cos(j+g.T),263+57*(j//8)+10*sin(g.T+j*.82),8*sqrt(f),blue)
    for i in range(2):
        x=348+305*i
        d=1 if i else -1
        h=127*(p/m.PS if i else 1)
        arr(x,440-h*d,x,440+h*d,ice,7)
        for j in range(3):
            f=(.5*g.T+j/3)%1
            dot(x+44,440+d*h*(2*f-1),10,mint)
    tag(1209,280,'水汽分压',ice,569,z=48)
    tag(1212,392,'3.17 kPa' if eq else f'{p:.3f} kPa',blue,606,z=56)
    tag(1212,534,'净蒸发为零' if eq else '仍在净蒸发',mint,630,z=52)
    tag(799,711,'交换通量相等　·　水线停住' if eq else '箭头长度示意通量　·　水汽逐渐增多',ice,1460,z=45)


def s04():
    exchange65(False)


def s05():
    exchange65(True)


def s06():
    tag(801,148,'模型　·　恒温　·　气相体积近似不变　·　只让水转移',ice,1477,z=45)
    for i,x in enumerate([413,1187]):
        y=326+i*183
        q=[mint,blue][i]
        line(x-277,y,x+277,y,q,8)
        tag(x,y-79,['液态水','未饱和水汽'][i],q,658,z=50)
    if cue(3)>.16:
        arr(657,343,939,487,gold,7)
    tag(454,547,'高度代表水的化学势',ice,778,z=41)
    tag(801,686,'移入气相　·　亥姆霍兹自由能下降',gold,1473,cue(-1,.49,.7),47)


def pressure65(x,y,w,h,linear,progress=1,scale=1):
    hi=3.17
    xy=graph(x,y,w,h,[(0,'0'),(1.585,'1.585'),(hi,'3.17')],[(0,'0'),(.0317,'0.0317'),(.0634,'0.0634')] if linear else [(-2,'−2'),(-1,'−1'),(0,'0')],xf=3.65,yi=0 if linear else -2.35,yf=.073 if linear else .62,fs=32)
    def gval(p):
        return scale*p/100 if linear else m.R*m.T*log(p/hi)/1000
    def lval(p):
        return .0317*scale if linear else 0
    curve(xy,gval,0 if linear else 1.26,3.53,blue,6)
    curve(xy,lval,0,3.55,mint,6)
    p=hi*(1+progress)/2
    dash(*xy(hi,0 if linear else -2.35),*xy(hi,lval(hi)),gray,3)
    point(*xy(p,gval(p)),gold,12)
    return xy


def s07():
    tag(806,147,'右盒模型　·　各相水的 μ 减液态水的 μ　kJ/mol',ice,1469,z=46)
    pressure65(241,603,814,357,False,cue(3,3.83,4.03))
    tag(646,720,'水汽分压　kPa →',ice,866,z=43)
    tag(1303,322,'气相',blue,421,z=47)
    tag(1303,428,'液相',mint,421,z=47)
    tag(1303,548,'同温平衡',ice,464,cue(-1,.49,.66),46)
    tag(1303,647,'3.17 kPa',gold,474,cue(-1,.49,.66),50)


def s08():
    tag(799,149,'同一种水　·　绝对温度　·　先把单位消掉',ice,1465,z=47)
    tag(798,289,'μ / RT',gold,1131,z=69)
    tag(801,418,'(J/mol) ÷ [J/(mol·K) × K]',ice,1422,cue(2),52)
    tag(802,555,'无量纲',mint,1151,cue(-2,.48,.63),49)
    tag(801,693,'exp(μ / RT)',gold,1354,cue(-1,.48,.63),60)


def s09():
    tag(798,149,'式（4.129）和（4.130）　·　绝对活度',ice,1474,z=48)
    tag(801,305,'λ ＝ exp(μ / RT)',gold,1337,z=64)
    tag(802,421,'λ ＞ 0',mint,1234,cue(2,.49,.59),57)
    tag(802,571,'μ ＝ RT ln λ',ice,1193,cue(-2,.47,.61),61)
    tag(799,709,'取指数　与　取自然对数',ice,1478,z=43)


def s10():
    tag(801,146,'同温　·　同一成分　·　能量零点相同',ice,1468,z=48)
    xy=graph(215,598,815,354,[(i,str(i)) for i in [0,1]],[(i,str(i)) for i in [1,2,3]],xi=-1.45,xf=1.33,yf=3.61,fs=36)
    curve(xy,exp,-1.3,1.27,mint,6)
    d=.99*(1-cue(-2,2.09,2.66))
    for i,c in enumerate([blue,gold]):
        a=[-d,d][i]
        point(*xy(a,exp(a)),c,13 if i else 20,i==0)
    tag(124,216,'λ',mint,170,z=55)
    tag(604,718,'μ / RT',ice,858,z=48)
    tag(1291,331,'严格递增',mint,477,z=46)
    tag(1291,487,'化学势相等',ice,515,cue(-2),44)
    tag(1291,599,'指数值相等',gold,502,cue(-1),45)


def s11():
    tag(805,140,'右盒模型　·　先加回 μ液，再对 μ / RT 取指数',ice,1470,z=45)
    pressure65(246,563,481,290,False)
    pressure65(968,563,495,290,True)
    tag(477,211,'μ − μ液　kJ/mol',ice,690,z=41)
    tag(1207,210,'λ　（μ°气 取 0）',ice,597,z=41)
    tag(802,703,'同一水汽分压轴　kPa　·　理想气相　·　λ液 约 0.0317',ice,1488,z=46)


def s12():
    tag(805,146,'同一相　·　选定标准态　·　标准态因子记为 λ°',ice,1467,z=47)
    tag(799,276,'标准态　λ° ＝ exp(μ° / RT)',mint,1409,cue(2,.5,.62),52)
    tag(822,423,'λ',gold,306,z=68)
    tag(822,566,'λ°',mint,306,z=63)
    line(667,502,977,502,ice,5)
    tag(516,501,'a ＝',ice,249,z=66)
    tag(1212,498,'相对活度',ice,462,z=48)
    tag(801,714,'式（4.134）　·　等价于 λ ＝ λ° × a',gold,1469,cue(-1),48)


def s13():
    tag(802,145,'25 ℃　·　气相标准态　·　理想气体',ice,1459,z=46)
    tag(799,287,'标准压力　100 kPa',blue,1454,z=55)
    tag(802,424,'指定　μ°气 ＝ 0',ice,1433,cue(-2,.47,.68),59)
    tag(798,570,'λ°气 ＝ exp(0) ＝ 1',mint,1424,cue(-1,.49,.65),58)
    tag(795,707,'同一种水在两相共用这个零点',ice,1452,z=43)


def s14():
    tag(801,147,'25 ℃　·　理想水汽　·　忽略液态水的压力修正',ice,1468,z=45)
    tag(797,276,'纯水饱和蒸气压　约 3.17 kPa',blue,1457,z=54)
    tag(805,419,'气相相对活度　＝　水汽分压 / 标准压力',ice,1471,z=48)
    tag(807,565,'3.17 kPa / 100 kPa ＝ 0.0317',gold,1468,cue(-2,.43,.61),56)
    tag(805,712,'水的饱和性质　·　IAPWS 公式取近似值',ice,1454,z=37)


def s15():
    tag(799,143,'25 ℃　·　气液平衡　·　理想水汽的标准化学势取零',ice,1470,z=46)
    for i,(a,b,c) in enumerate([('标准态因子 λ°','相对活度 a','绝对活度 λ'),('1','0.0317','0.0317'),('0.0317','1','0.0317')]):
        y=282+142*i
        q=[ice,blue,mint][i]
        for j,t in enumerate([a,b,c]):
            tag([444,902,1334][j],y,t,q,386,cue(-1,.42,.62) if i and j==2 else 1,44 if not i else 52)
        if i:
            tag(157,y,['','气相','液相'][i],q,206,z=44)
            tag(679,y,'×',ice,105,z=50)
            tag(1126,y,'＝',ice,113,z=49)
    tag(802,704,'纯液参照　·　气相按分压比',ice,1471,z=44)


def s16():
    tag(801,145,'模型　·　25 ℃　·　水汽分压　kPa',ice,1455,z=49)
    for i,y in enumerate([325,542]):
        q=blue if not i else mint
        a=415+i*437
        b=1289
        tag(233,y,'左盒' if not i else '右盒',q,311,z=48)
        line(415,y,b,y,gray,3)
        arr(a,y,b,y,q,9)
        tag(a,y+65,'≈ 0' if not i else '1.585',q,289,z=41)
        tag(b,y+65,'3.17',q,292,z=44)
        tag((a+b)/2,y-61,'补 3.17' if not i else '补 1.585',q,598,z=47)
    tag(805,712,'同一终压　·　左盒分压增加量是右盒的两倍',gold,1450,cue(-1),47)


def s17():
    tag(801,146,'理想水汽　·　左盒初压取零　·　气相约 10.0 L　·　25 ℃',ice,1480,z=46)
    tag(799,286,'Δn ＝ Δp V / RT',mint,1372,z=58)
    tag(798,418,'3.17 kPa × 10.0 L ＝ 31.7 J',blue,1422,cue(2),53)
    tag(799,538,'RT ≈ 8.314 × 298.15 J/mol',ice,1442,cue(3),50)
    tag(802,690,'约 0.0128 mol',gold,1437,cue(-1,.48,.64),61)


def s18():
    twin65(3)


def s19():
    tag(801,147,'25 ℃　·　两相的 μ 和 μ° 同时平移',ice,1486,z=47)
    tag(803,292,'给每个化学势加 RT ln 2',ice,1478,z=53)
    tag(805,418,'μ / RT  增加 ln 2',mint,1407,cue(2),57)
    tag(801,553,'λ 乘以 exp(ln 2) ＝ 2',gold,1439,cue(-2),56)
    tag(797,698,'标准态因子 λ° 也翻倍　·　比值 a 不变',ice,1478,cue(-1,.45,.56),47)


def s20():
    tag(803,146,'25 ℃ 模型　·　蓝线是水汽　·　青线是液态水',ice,1471,z=46)
    f=1+cue(2,1.44,1.68)
    xy=pressure65(269,596,769,348,True,1,f)
    if f>1:
        dash(*xy(0,.0317),*xy(3.17,.0317),gray,3)
        dash(*xy(0,0),*xy(3.17,.0317),gray,3)
    tag(295,216,'绝对活度 λ',ice,461,z=40)
    tag(645,706,'水汽分压　kPa',ice,800,z=43)
    tag(1295,287,'交点高度',ice,491,z=43)
    tag(1293,393,f'{f*.0317:.4f}',gold,408,z=57)
    tag(1297,515,'平衡分压',ice,501,z=43)
    tag(1293,622,'3.17 kPa',mint,451,z=50)


def s21():
    twin65(4)


def s22():
    tag(799,147,'下一章　·　同一反应中各组分的量一起变',ice,1481,z=47)
    for i,x in enumerate([392,1207]):
        c=blue if not i else mint
        tag(x,310,['乙酸 ＋ 乙醇','乙酸乙酯 ＋ 水'][i],c,712,z=51)
        for j in range(5):
            dot(x-166+j*82,459+19*sin(g.T+j),24,c)
            dot(x-137+j*82,496+19*sin(g.T+j),15,gold if i else ice)
    arr(645,397,945,397,gold,7)
    arr(945,461,645,461,gold,7)
    tag(801,597,'从哪边开始　·　会走到哪儿？',ice,1470,z=47)
    closing_note()


def poster():
    for i,x in enumerate([987,1383]):
        humid65(x,208,332,302,.5*i,1)
        tag(x,619,['0.230 g','0.115 g'][i],gold,361,z=51)
    tag(1185,719,'干盒　　　半饱和盒',ice,732,z=43)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
