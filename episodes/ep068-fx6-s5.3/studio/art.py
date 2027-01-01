"""Episode 068 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def ball68(x,y,c,label,r=52):
    dot(x,y+7,r,navy)
    dot(x,y,r,c)
    dot(x-r*.37,y-r*.44,r*.14,ice,a=.37)
    tag(x,y,label,navy if c!=gray else ice,1.7*r,z=int(.78*r))


def furnace68(answer=False):
    tag(800,140,'教学模型　·　800 ℃　·　CO 分压 100 kPa　·　石墨',ice,1473,z=46)
    for i,x in enumerate([432,1166]):
        q=blue if not i else mint
        u=cue(-2,1.55,1.82) if answer and not i else 0
        tag(x,229,['甲的氧化物 ＋ 碳','乙的氧化物 ＋ 碳'][i],q,638,1 if answer else cue(i+2,.69,.78),50)
        if not answer:
            u0=cue(i+2,1.22,1.25)
            line(x-207,282,x-207+414*u0,282,q,6,u0)
        for j in range(10):
            a=x-210+46*j
            h=21+14*sin(4*g.T+j*1.3)
            line(a,559,a+9,538-h,gold,7,.68)
        poly([(x-260,320),(x+260,320),(x+212,518),(x-212,518)],'154055')
        for a,b,c,d in [(-260,320,-212,518),(-212,518,212,518),(212,518,260,320)]:
            line(x+a,b,x+c,d,ice,9)
        line(x-280,320,x+280,320,gray,5)
        ball68(x-146,429,q,'乙' if i else '甲')
        ball68(x+145,429,gray,'碳')
        ball68(x-56+112*u,424-61*sin(pi*u),gold,'氧',40)
        if not answer:tag(x,628,'？',gold,420,cue(-1,.46,.63),80)
        else:
            tag(x,617,['−12 kJ/mol','＋34 kJ/mol'][i],q,577,z=54)
            tag(x,703,['甲交氧有利','乙交氧不利'][i],ice,604,cue(-1 if i else -2,.48,.57),49)
    if not answer:tag(800,725,'只换氧化物　·　氧会交给碳吗？',ice,1470,z=49)


def s01():
    furnace68()


def s02():
    tag(793,147,'假想的金属 M　·　只比较一条反应',ice,1410,z=50)
    ball68(253,386,blue,'M',77)
    ball68(374,386,gold,'O',56)
    ball68(678,386,gray,'C',67)
    tag(501,386,'＋',ice,82,z=62)
    tag(468,564,'纯固体　·　石墨',ice,723,z=51)
    tag(469,682,'理想气体 CO　·　100 kPa',mint,731,cue(-1,.52,.69),46)
    box(931,247,577,383,PAPER,14)
    for i,s in enumerate(['上册 §5.3','化学反应的标准摩尔','吉布斯自由能变化值','316–322 页']):
        tag(1218,315+i*83,s,TEAL if i in (1,2) else navy,522,z=48)


def s03():
    tag(798,150,'方向示意　·　MO ＋ C  ⇌  M ＋ CO',ice,1473,z=52)
    u=during(1,2)
    ball68(407,444,blue,'M',93)
    ball68(1194,444,gray,'C',93)
    ball68(mix(559,1042,u),439-128*sin(pi*u),gold,'O',63)
    tag(398,609,'金属与氧分开',blue,449,z=45)
    tag(1193,609,'碳与氧结合',mint,441,z=45)
    tag(797,714,'先看方向　·　速率和转化量另算',ice,1457,cue(2,.52,.64),50)


def s04():
    u=cue(2,1.1);a=cue(4,.9)
    line(140,330,620,330,ice,4);line(900,500,1120,500,gold,6,max(.25,u))
    ball68(220,264,blue,'N',46)
    for j in range(3):ball68(360+98*j,276,mint,'H',34)
    tag(220,384,'½ N₂',blue,240,z=48);tag(460,384,'³⁄₂ H₂',mint,300,z=48)
    if u>.02:
        arr(660,340,660+190*u,340+110*u,ice,7)
        X,Y=1010,420
        ball68(mix(360,X-58,u),mix(276,Y+30,u),mint,'H',30)
        ball68(mix(458,X+58,u),mix(276,Y+30,u),mint,'H',30)
        ball68(mix(556,X,u),mix(276,Y-62,u),mint,'H',30)
        ball68(mix(220,X,u),mix(264,Y,u),blue,'N',46)
        tag(1010,552,'1 mol NH₃',gold,360,u,48)
    dash(620,330,1240,330,gray,3,a)
    if a>.02:
        arr(1190,334,1190,mix(334,500,a),gold,8)
        tag(1370,420,'−16.4 kJ',gold,320,a,58)
    tag(800,170,'298.15 K，标准压力 100 kPa',ice,1000,cue(3),44)
    tag(800,674,'氨气的标准生成吉布斯自由能',mint,1200,cue(4),50)


def s05():
    a=cue(2,.8);b=cue(3,.8)
    line(150,370,1130,370,blue,7,.5+.5*a)
    tag(1330,370,'0　起点',blue,340,a,58)
    for x in (270,350):ball68(x,322,blue,'N',42)
    for x in (620,686):ball68(x,328,mint,'H',34)
    tag(310,430,'N₂',blue,200,z=50);tag(652,430,'H₂',mint,200,z=50)
    for x in (310,652):
        if b>.02:
            box(x-60,472,120,80,PAPER,8,a=b);tag(x,512,'0',navy,110,b,56)
    line(900,560,1120,560,gold,6)
    for dx,dy in ((-50,26),(50,26),(0,-54)):ball68(1010+dx,494+dy,mint,'H',26)
    ball68(1010,494,blue,'N',40)
    arr(1170,374,1170,554,gold,7)
    tag(1330,470,'−16.4',gold,300,z=58)
    tag(1010,610,'NH₃',gold,240,z=48)
    tag(800,180,'像量海拔先定海平面',ice,1100,cue(2),48)
    tag(800,696,'零是约定，不是说它没有能量',mint,1200,cue(4),48)


def s06():
    tag(800,144,'标准态　·　两条路径起点和终点相同',ice,1459,z=48)
    tag(347,305,'MO ＋ C',blue,474,z=58)
    tag(1244,305,'M ＋ CO',mint,476,z=58)
    arr(537,304,1039,304,ice,5)
    tag(793,259,'净反应',ice,310,z=41)
    tag(796,600,'M ＋ ½ O₂ ＋ C',gold,781,z=56)
    w=cue(1,2.28,.22)
    z=cue(2,2.03,.18)
    if w>.04:arr(362,374,362+189*w,374+174*w,blue,6)
    if z>.04:arr(1042,548,1042+184*z,548-178*z,mint,6)
    tag(267,515,'倒写',blue,244,z=48)
    tag(1318,516,'生成',mint,246,z=48)
    tag(800,710,'同一份元素　·　参考项相消',ice,1402,cue(-1,.48,.65),47)


def s07():
    a=cue(1,.8);p=cue(3,.9);r=cue(4,.9);z=cue(5,.9)
    tag(800,170,'MO ＋ C  →  M ＋ CO',ice,1200,cue(2),54)
    line(130,270,980,270,blue,5);tag(560,232,'M、C、O₂ 是起点，记零',blue,700,a,40)
    for x,q,h,t,v in ((300,mint,300,'CO',p),(680,gold,210,'MO',r)):
        if v>.02:
            box(x-85,274,170,h*v,q,4,a=.85)
            tag(x,274+h*v*.5,t,navy,160,v,56)
        tag(x,616,('产物','反应物')[x>400],q,300,v,46)
        tag(x,676,'相加' if x<400 else '减掉',q,300,v,42)
    if z>.02:
        dash(600,484,900,484,ice,3,z);dash(390,574,900,574,ice,3,z)
        arr(860,484,860,570,HOT,9)
    tag(1270,290,'CO 的生成值',mint,540,p,50)
    tag(1270,380,'− MO 的生成值',gold,540,r,50)
    tag(1270,510,'＝ 标准反应值',HOT,540,z,58)
    tag(1270,640,'每项都先乘份数',ice,540,cue(2),44)


def s08():
    u=cue(3,.9);v=cue(5,.9);w=cue(6)
    for y,s,q,k in ((300,'M',blue,u),(530,'C',gray,v)):
        a=1 if y==300 else max(.25,cue(4))
        with layer(opacity=a):
            ball68(230,y,q,s,66)
            tag(400,y,'＋',ice,90,z=60)
            arr(780,y,900,y,ice,7)
            ball68(1130,y,q,s,66)
        X=560
        ball68(mix(X,X,k),y,gold,'O',48)
        tag(X,y+84,'½ O₂',gold,240,z=46)
        if k>.02:ball68(mix(X,1226,k),y,gold,'O',48)
        tag(1390,y,'MO' if s=='M' else 'CO',mint,220,k,64)
    if w>.02:box(470,216,180,440,gold,18,l=5,a=w)
    tag(800,160,'两行都从元素参考态出发',ice,1100,cue(1),44)
    tag(800,706,'氧都是 0.5 mol，两行才好相减',mint,1200,w,48)


def s09():
    tag(802,145,'倒写反应　·　标准反应值也变号',ice,1466,z=47)
    tag(797,264,'MO   →   M ＋ ½ O₂',blue,1214,z=53)
    tag(797,418,'C ＋ ½ O₂   →   CO',mint,1214,cue(2,.43,.66),53)
    u=cue(3,.63,.74)
    line(902,290,1056,238,gold,7,u)
    line(619,445,766,390,gold,7,u)
    line(340,498,1262,498,gray,3)
    tag(795,582,'MO ＋ C   →   M ＋ CO',ice,1335,u,54)
    tag(803,706,'碳接氧的值　−　金属接氧的值',gold,1469,cue(-1,.48,.58),49)


def s10():
    tag(800,146,'每份含 1 mol 氧原子　·　相当于 0.5 mol O₂',ice,1444,z=46)
    for j,(label,n,part) in enumerate([('MO',1,'1 份'),('Al₂O₃',3,'取 ⅓'),('CO₂',2,'取 ½')]):
        x=[326,789,1257][j]
        q=[blue,mint,gold][j]
        tag(x,283,label,q,371,z=63)
        for i in range(n):
            xx=x+93*(i-(n-1)/2)
            ball68(xx,421,gold,'O',38)
            if i:dot(xx,421,41,navy,a=.72*cue(3 if j==1 else -1,.48,.66))
        tag(x,577,part,q,388,z=54)
    tag(794,705,'生成值也乘同一个系数',ice,1425,cue(-1,.47,.68),52)


# Schematic outlines follow the topology and axis orientation of textbook fig. 5.3.
# They are never used for a numerical example.
def book68(i):
    tag(795,139,'图 5.3　埃林厄姆图　·　趋势示意　·　每 ½ mol O₂',ice,1464,z=43)
    xy=graph(233,621,797,378,[(a,str(a)) for a in (500,1000,1500,2000,2500)],[(a,str(a).replace('-','−')) for a in (-500,-300,-100,100)],xi=100,xf=3000,yi=184,yf=-575,fs=32)
    tag(347,202,'ΔᵣG°ₘ　kJ/mol',ice,550,z=41)
    tag(642,709,'温度　℃ →',ice,685,z=43)
    items=[('⅓ Al₂O₃',[(100,-540),(2740,-300),(3000,-250)]),('½ TiO₂',[(100,-458),(3000,-182)]),('½ SiO₂',[(100,-410),(3000,-163)]),('FeO',[(100,-246),(3000,-103)]),('PbO',[(100,-178),(1520,-100),(1770,-118),(3000,-90)]),('CuO',[(100,-145),(2700,70),(2960,135)]),('Ag₂O',[(100,-45),(2240,133),(2350,182)])]
    colors=[blue,'cdabff','8bb6c0','ffb77c','fb958a','96e1a9','a8aefc']
    for j,(name,points) in enumerate(items):
        alpha=(.96 if i==11 else .25)*clamp(11*during(1,2)-j+.42) if i==11 else .28
        for a,b in zip(points,points[1:]):
            line(*xy(*a),*xy(*b),colors[j],5.8,alpha)
        if i==11:
            x,y=1198+(j%2)*213,256+79*(j//2)
            line(x-84,y,x-55,y,colors[j],7,alpha)
            tag(x+31,y,name,colors[j],158,alpha,36)
    for j,(val,q,title) in enumerate([((-185,-182),gold,'②'),((-110,-315),mint,'③'),((-272,-42),ice,'④')]):
        a=1 if i==11 or i==j+12 else .42
        if i==11:a*=cue(2,.85,.58)
        line(*xy(100,val[0]),*xy(3000,val[1]),q,6 if a>.49 else 4,a)
        if a>.62:
            x,y=xy(3000,val[1])
            tag(x+26,y,str(j+2),q,44,z=34)
            if i==j+12:
                u=during(1,-1)
                point(*xy(100+2900*u,mix(*val,u)),q,12)
    if i==11:
        tag(1293,589,'2、3、4　碳系',ice,436,z=41)
        tag(1301,698,'↑ 数值更负',gold,436,z=47)
    else:
        j=i-12
        q=[gold,mint,ice][j]
        tag(1315,260,['2　碳 → CO₂','3　碳 → CO','4　CO → CO₂'][j],q,422,z=45)
        tag(1310,351,['½ C ＋ ½ O₂','C ＋ ½ O₂','CO ＋ ½ O₂'][j],ice,403,z=42)
        tag(1306,427,['→ ½ CO₂','→ CO','→ CO₂'][j],ice,407,z=44)
        tag(1306,539,['ΔᵣS°ₘ ≈ 0','ΔᵣS°ₘ ＞ 0','ΔᵣS°ₘ ＜ 0'][j],q,417,cue(3 if i!=14 else 2,.46,.71),47)
        tag(1306,632,'数值斜率 ＝ −ΔᵣS°ₘ',q,416,cue(3 if i==14 else -2,.58,.73),43)
        if i==14:
            y=cue(-2,.48,.61)
            tag(1301,712,'看 PbO 的折点',gold,417,y,41)
            if y>.33:
                for a,b in zip(items[4][1],items[4][1][1:]):line(*xy(*a),*xy(*b),gold,6,y)
                point(*xy(1520,-100),gold,16,True)
        else:tag(1312,716,'纵轴向上为负',ice,417,z=40)


def s11():
    book68(11)


def s12():
    book68(12)


def s13():
    book68(13)


def s14():
    book68(14)


def model68(i):
    tag(791,143,'直线模型　·　纯固体　·　理想 CO 分压 100 kPa',ice,1474,z=45)
    xy=graph(228,614,775,376,[(x,str(x)) for x in (600,800,1000,1200,1400)],[(x,str(x).replace('-','−')) for x in (-240,-220,-200,-180,-160)],xi=600,xf=1400,yi=-140,yf=-262,fs=34)
    tag(410,199,'生成值　kJ/mol　↑ 更负',ice,708,z=40)
    tag(638,714,'温度　℃ →',ice,805,z=44)
    a,b=cue(2,1.77,1.99),cue(-3,.63,-.02)
    t=800 if i<17 else 800+round(200*a+200*b) if i==17 else 1200-round(200*cue(2,1.74,1.94))
    A,B,C=m.readings(t)
    da,db=m.delta(t)[:2]
    dash(*xy(t,-140),*xy(t,-262),ice,3)
    for j,(v,q) in enumerate(zip([A,B,C],[blue,mint,gold])):
        alpha=1 if not(i>16 and j==0) else .33
        curve(xy,lambda h:m.readings(h)[j],600,1400,q,6,alpha)
        if alpha>.6:point(*xy(t,v),q,11)
    if i>16:
        point(*xy(1000,-218),ice,13,True)
    tag(1286,233,f'{t:.0f} ℃',ice,455,z=52)
    if i==15:
        for j,(label,v,q) in enumerate([('乙',B,mint),('碳',C,gold),('甲',A,blue)]):
            tag(1289,340+104*j,f'{label}　{v:.0f}',q,462,cue(-1 if not j else -2,.42,.76),53)
        tag(1283,686,'统一耗 ½ mol O₂',ice,474,z=42)
    elif i==16:
        for j,(label,v,q,r) in enumerate([('甲',A,blue,da),('乙',B,mint,db)]):
            k=1 if j==0 else cue(3,.45,.78)
            tag(1283,321+j*191,f'碳 − {label}　{C:.0f} − ({v:.0f})',q,467,k,42)
            tag(1281,400+j*191,f'{r:+.0f} kJ/mol',q,468,k,55)
        tag(1289,711,'反应商 Q ＝ 1',ice,462,z=42)
    else:
        tag(1290,317,f'碳　{C:.2f}',gold,452,z=46)
        tag(1290,388,f'乙　{B:.2f}',mint,452,z=46)
        tag(1291,482,f'差　{db:+.2f} kJ/mol' if abs(db)>.009 else '差　0 kJ/mol',ice,480,z=43)
        tag(1294,588,'交点 1000 ℃',gold,467,z=45)
        if i==18:tag(1286,707,'交点 K° ＝ 1',gold,466,cue(3,.43,.65),47)
        else:tag(1284,705,'差 ＝ 碳 − 乙',ice,464,z=45)


def s15():
    model68(15)


def s16():
    model68(16)


def s17():
    model68(17)


def s18():
    model68(18)


def s19():
    u=cue(2,1.33,1.5)
    p=round(100**(1-u),2);d=m.delta(800,p)[-1]
    box(110,230,330,390,GLASS,14,l=5)
    n=20
    for j in range(n):
        a=1-clamp((1.25*u-.05*j)*6) if j>0 else 1
        if a>.01:
            x=150+(j%4)*82+10*sin(j*3+g.T);y=270+(j//4)*76+8*cos(j*2+g.T)
            dot(x,y,13,gold,a=a)
    tag(275,664,f'CO　{p:.0f} kPa',gold,420,z=50)
    tag(275,186,'乙 ＋ 碳，800 ℃',ice,440,z=42)
    Y=lambda e:400-5.2*e
    line(520,400,1060,400,ice,4);tag(1090,400,'0',ice,60,z=44)
    box(560,Y(34),130,34*5.2,mint,4,a=.9);tag(625,Y(34)-32,'＋34.00',mint,240,z=46)
    h=(34-d)*5.2
    if h>3:box(740,Y(34),130,h,blue,4,a=.9);tag(805,Y(34)+h/2,f'−{34-d:.2f}',navy,128,min(1,h/90),34)
    q=HOT if d>0 else gold
    y0,y1=sorted((400,Y(d)))
    if y1-y0>2:box(920,y0,130,y1-y0,q,3)
    tag(985,Y(d)+(40 if d<0 else -32),f'{d:+.2f}'.replace('-','−').replace('+','＋'),q,240,z=46)
    tag(625,660,'标准值',mint,200,z=40);tag(805,660,'分压修正',blue,200,z=40);tag(985,660,'合起来',q,200,z=40)
    tag(1340,270,'反应商变小',blue,460,cue(3),50)
    tag(1340,360,'Q 从 1 到 0.01',blue,460,cue(3),46)
    tag(1340,500,'合起来变成负的',gold,460,cue(5),50)
    tag(1340,600,'乙也肯交出氧',gold,460,cue(5),50)


def s20():
    furnace68(True)


def s21():
    tag(793,143,'下一集　·　加入同样多的惰性气体',ice,1470,z=50)
    for j,x in enumerate([456,1146]):
        u=cue(1,3.29,.06)
        box(x-177,198,354,338,GLASS,14,5)
        h=337-94*j*u
        box(x-179,h-22,358,22,sheen(x-177,355),3)
        for b in range(30):
            xx=x-138+54*(b%6)+7*sin(b+g.T)
            yy=h+25+(483-h)*(b//6)/4+4*sin(g.T+b)
            dot(xx,yy,11,blue if b%3 else gold,a=1 if b%3 else u)
        tag(x,614,['体积固定','外压固定'][j],mint,492,z=48)
    closing_note()


def poster():
    for j,x in enumerate([972,1343]):
        ball68(x-115,409,[blue,mint][j],'甲' if not j else '乙',68)
        ball68(x-7,409,gold,'氧',46)
        ball68(x+126,409,gray,'碳',62)
        tag(x,590,'？',ice,263,z=72)
    tag(1156,713,'同温　·　同一氧化碳分压',mint,781,z=42)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
