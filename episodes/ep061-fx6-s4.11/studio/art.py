"""Episode 061 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def flask61(x,y,w,b,pressure=True):
    h=.68*w
    q=[mint,GRAPE][b]
    box(x-w*.5,y,w,h,GLASS,21,5)
    box(x-w*.5+6,y+h*.44,w-12,h*.56-8,q,12,a=.26)
    line(x-w*.5,y+h*.44,x+w*.5,y+h*.44,q,4)
    box(x-w*.5-3,y-9,w+6,27,sheen(x-w*.5-3,w+6),9)
    for j in range(40):
        u=sin(g.T+j)
        X=x+w*.044*((j%20)-9.5)
        dot(X+3*u,y+h*(.589+.252*(j//20))+.018*w*cos(g.T+j),w*.016,q)
    for j in range(4+4*b):
        dot(x+w*.108*((j+.5)-(4+4*b)/2)+4*sin(g.T+j),y+.241*h+12*cos(g.T+j),10,gold)
    for j in [0,1]:
        dot(x+w*(j-.5)*.44,y+h*(.448+.148*sin(g.T*2+j*3.14159265)),9,gold)
    if pressure:
        tag(x,y-64,f'{1+b:.1f} Pa',gold,411,z=53)
    tag(x,y+h+53,['基底甲','基底乙'][b]+'　·　香料 1%',q,624,z=45)


def duo61(state):
    tag(809,150,['298 K　·　同种香料　·　平衡分压　·　局部模型','298 K　·　局部模型　·　气液平衡与双向交换','298 K　·　纯香料 100 Pa　·　局部教学模型'][state],ice,1432,z=43)
    for i,x in enumerate([416,1188]):
        flask61(x,294,403,i)
        if state==2:tag(x,700,'活度因子　'+str(i+1),gold,564,z=47)
    if state<2:
        tag(808,709,'液相摩尔分数相同　·　分压为什么差一倍？' if not state else '双向穿过液面　·　无净传递　·　气相点数示意',ice,1475,z=43)


def cells61(x,y,n,q,a=1,w=560,h=90,cols=25):
    """One hundred cells stand for the pure-liquid vapour pressure; n of them are lit."""
    rows=100//cols
    dx,dy=w/cols,h/rows
    for k in range(100):
        X,Y=x+dx*(k%cols),y+dy*(k//cols)
        box(X+2,Y+2,dx-4,dy-4,g.sub,2,a=.3)
        if k<n and a>.01:
            glow(X+dx/2,Y+dy/2,dx*1.6,q,.5*a)
            box(X+1,Y+1,dx-2,dy-2,q,2,a=a)


def ladder61(x,marks,top=232,bot=640,lo=-5.,hi=.95,name='化学势'):
    """Energy ladder in units of RT above the pure liquid."""
    Y=lambda v:bot-(v-lo)*(bot-top)/(hi-lo)
    line(x,top-14,x,bot+10,g.sub,6)
    for k in range(-5,1):
        line(x-12,Y(k),x+12,Y(k),g.sub,3)
    for v,t,q,s,a in marks:
        if a>.02:
            line(x-58,Y(v),x+58,Y(v),q,9,a)
            txt(x+76*s,Y(v),t,44,q,-s,b=1,a=a,maxw=430)
    tag(x,bot+52,name,ice,420,z=42)
    return Y


def mini61(x,y,w,b,name):
    """The same jar without its long caption."""
    h=.68*w
    q=[mint,GRAPE][b]
    box(x-w/2,y,w,h,GLASS,16,5)
    box(x-w/2+6,y+h*.44,w-12,h*.56-7,q,9,a=.3)
    box(x-w/2-4,y-7,w+8,20,sheen(x-w/2-4,w+8),7)
    for j in range(10):
        dot(x+w*.085*(j-4.5),y+h*(.62+.2*(j%2))+3*sin(g.T+j),6,q)
    for j in range(4+4*b):
        dot(x+w*.1*(j-(3+4*b)/2)+3*sin(g.T+j),y+.25*h+6*cos(g.T+j),8,gold)
    tag(x,y+h+36,name,q,300,z=42)


def s01():
    duo61(0)


def grid61(x,y,w,q):
    for j in range(20):
        for i in range(50):
            X=x+w*(i-24.5)/50
            Y=y+j*w/50
            dot(X,Y,3,q)
    for i in range(10):
        j=(2*i+1)
        X=x+w*((11*i+16)%50-24.5)/50
        Y=y+j*w/50
        dot(X,Y,6,gold)
        if i<10*during(2,2):
            dot(X,Y,10 if w<600 else 13,ice,2)


def s02():
    tag(800,143,'只数平衡后的液体　·　金色代表香料',ice,1448,z=46)
    for i,x in enumerate([358,997]):
        grid61(x,297,566,[mint,GRAPE][i])
        tag(x,584,'10 ÷ 1000 ＝ 1%',gold,572,cue(3,.51,.59),43)
    box(1306,232,274,347,PAPER,13)
    for i,t in enumerate(['上册 §4.11','活度与','活度因子','267–273 页']):
        tag(1442,298+71*i,t,navy if i in (0,3) else TEAL,252,z=37)
    tag(813,706,'左边基底甲　·　右边基底乙　·　同种香料',ice,1447,cue(-1),40)


def s03():
    tag(802,146,'同温同组成　·　先按理想预测，再看两瓶',ice,1469,z=45)
    for j,q in enumerate([mint,GRAPE]):
        Y=317+165*j
        v=1+j*during(3,3)
        tag(244,Y,['甲','乙'][j],q,264,z=51)
        box(378,Y-36,436*v,72,q,9)
        tag(1403,Y,f'{v:.2f} Pa',q,338,z=45)
    dash(814,235,814,579,ice,3)
    tag(815,631,'理想值　1 Pa',ice,629,z=43)
    tag(796,713,'两组教学模型　·　同一种香料，换底液',gray,1430,z=39)


def s04():
    duo61(1)


def s05():
    tag(802,143,'分子近邻示意　·　同种香料，周围液体不同',ice,1461,z=45)
    for j,x in enumerate([420,1179]):
        q=[mint,GRAPE][j]
        for i in range(6):
            a=i*3.14159265/3+.19*sin(g.T*.72)
            h=147+13*sin(g.T*1.6+i)
            X,Y=x+h*cos(a),405+h*sin(a)
            dash(x,405,X,Y,q,4)
            dot(X,Y,37,q)
        dot(x,405,44,gold)
        tag(x,665,['基底甲','基底乙'][j],q,488,z=47)
    tag(810,738,'相互作用和可用排布都能影响化学势',ice,1476,z=35)


def level61(ask):
    tag(804,151,'298 K　·　两瓶模型　·　各自平衡　·　理想蒸气',ice,1467,z=44)
    for j,x in enumerate([410,1182]):
        q=[mint,GRAPE][j]
        tag(x,237,['甲　1 Pa','乙　2 Pa'][j],q,602,z=46)
        Y=319-46.25*m.log((1+j)/100)
        if ask and cue(-1)>.04:dash(x-283,319,x+283,319,ice,3)
        emphasis=cue(2) if ask else cue(3)
        high=cue(1) if ask else cue(-2)
        line(x-285,Y,x-19,Y,q,4+5*emphasis)
        line(x+19,Y,x+285,Y,q,4+5*high)
        if ask and cue(-1)>.9:
            dash(x-135,Y-4,x-135,323,q,2)
        if not ask and j:
            if cue(-2)>.35:arr(x+180,Y+41,x+180,Y+8,gold,3)
        tag(x-155,598,'液相',q,274,z=40)
        tag(x+155,598,'气相',q,274,z=40)
    if ask:tag(795,327,'纯液',ice,152,cue(-1),36)
    tag(804,706,'以同温纯液为参照　·　化学势高度按对数比画' if ask else '高度示意化学势　·　同瓶两边一样高',ice,1450,z=45)


def s06():
    level61(False)


def s07():
    level61(True)


def s08():
    tag(800,150,'先按理想情形估一估',ice,1400,z=48)
    flask61(300,250,380,0,False)
    a,b=cue(2),cue(4,.9)
    tag(1050,262,'纯香料的蒸气压　100 Pa',ice,860,max(.3,a),46)
    cells61(630,300,1,gold,b,840,210,20)
    tag(1050,560,'液体里，100 份只有 1 份是香料',gold,860,b,44)
    c=cue(-1,.6)
    tag(1050,660,'0.010 × 100 Pa ＝ 1 Pa',gold,860,c,60)


def matrix61(kind):
    tag(801,145,['活度 a　·　同温纯香料作参照','活度因子 γ　·　活度除以摩尔分数','两瓶模型　·　化学势相对纯液的差值'][kind],ice,1440,z=46)
    for j,x in enumerate([433,1165]):
        q=[mint,GRAPE][j]
        p,a,v,d=m.bottle(.010,1+j)
        tag(x,262,['基底甲','基底乙'][j],q,622,z=47)
        tag(x,384,[f'{p:.0f} Pa ÷ 100 Pa',f'{a:.3f} ÷ 0.010',f'RT ln {a:.3f}'][kind],ice,649,z=47)
        reveal=cue([4+j,3+j,1][kind],.47,.59)
        tag(x,502,[f'≈ {a:.3f}',f'＝ {j+1}',f'{v:.2f} kJ/mol'.replace('-','−')][kind],q,675,reveal,57)
    tag(806,644,['局部模型　·　理想蒸气　·　忽略液体压力修正','局部模型　·　理想分压乘以 γ','乙减甲　·　RT ln 2 ≈ +1.72 kJ/mol'][kind],gold,1451,cue(-1,.5,.59) if kind==2 else cue(-2,.44,.57),44)
    tag(801,729,'298 K　·　同种香料　·　纯液蒸气压 100 Pa',gray,1419,z=35)


def s09():
    tag(800,140,'拿瓶顶的分压，去比纯香料的 100 Pa',ice,1400,z=46)
    for j,x in enumerate([410,1190]):
        q=[mint,GRAPE][j]
        with layer(x,268,.74):
            flask61(0,0,403,j)
        z=cue(3,.8)
        cells61(x-240,548,1+j,gold,z,480,80)
        tag(x,690,f'活度　0.0{1+j}',gold,600,cue(4+j),58)
    tag(800,594,'÷ 100 Pa',ice,200,cue(3),40)


def s10():
    tag(800,140,'活度是摩尔分数的几倍？',ice,1400,z=46)
    U=170
    for j,x in enumerate([170,960]):
        q=[mint,GRAPE][j]
        tag(x+235,226,['甲瓶','乙瓶'][j],q,500,z=48)
        box(x,290,U,84,ice,5)
        txt(x+U+24,333,'摩尔分数 0.01',44,ice,-1,b=1,maxw=420)
        w=U*(1+j*ease(cue(1,1.3)))
        box(x,440,w,84,gold,5)
        txt(x+w+24,483,f'活度 0.0{1+j}',44,gold,-1,b=1,maxw=360)
        for k in range(2):
            if k<=j:
                dash(x+U*(k+1),384,x+U*(k+1),540,ice,3)
        tag(x+235,628,f'活度因子　{1+j}',gold,560,cue(3+j),60)
    tag(800,712,'甲瓶照着理想走，乙瓶高出一倍',ice,1300,cue(-1),42)


def s11():
    tag(802,142,'乙瓶　·　局部模型　·　只数液相',ice,1446,z=44)
    grid61(620,268,862,GRAPE)
    tag(1305,343,'10 个香料分子',gold,538,cue(3,.45,.54),42)
    tag(1305,469,'1000 个分子',ice,503,z=42)
    line(1105,400,1507,400,ice,3)
    tag(1308,575,'仍占 1%',mint,468,z=50)
    tag(801,709,'组成 x ＝ 0.010　·　活度 a ＝ 0.020',ice,1439,z=45)


def s12():
    tag(800,150,'公式不换，只把 x 换成 a',ice,1400,z=48)
    u=cue(2,1.1)
    v=mix(m.log(.01),m.log(.02),u)
    Y=ladder61(600,[(0,'纯液',ice,-1,1),(m.log(.01),'按 x 算',blue,-1,1),(v,'按 a 算',gold,1,u)])
    d=cue(3,.9)
    if d>.03:
        arr(600,Y(0)+8,600,mix(Y(0)+8,Y(v)-8,d),gold,9)
        tag(735,(Y(0)+Y(v))/2,'RT ln a',gold,260,cue(4),48)
    mini61(230,300,230,1,'乙瓶　2 Pa')
    tag(1250,300,'μ ＝ μ纯 ＋',ice,520,max(.3,cue(5)),54)
    if u<.5:
        tag(1250,410,'RT ln x',blue,460,1-2*u,64)
    else:
        tag(1250,410,'RT ln a',gold,460,2*u-1,64)
    tag(1250,560,'a ＝ γ x',mint,460,u,54)


def s13():
    tag(800,150,'从同一条纯液线往下量',ice,1400,z=48)
    a,b=m.log(.01),m.log(.02)
    Y=ladder61(620,[(0,'纯液',ice,-1,1),(a,'甲　−11.41',mint,-1,1),(b,'乙　−9.69',GRAPE,1,1)],name='化学势　kJ/mol')
    f=cue(2)
    for X,v,q in((585,a,mint),(655,b,GRAPE)):
        arr(X,Y(0)+8,X,Y(v)-8,q,6)
    if f>.02:
        dash(690,Y(0),960,Y(0),ice,4,f)
    d=cue(4,.9)
    if d>.03:
        dash(678,Y(a),980,Y(a),mint,4)
        bracket(980,Y(a),980,mix(Y(a),Y(b),d),gold,7)
        glow(980,(Y(a)+Y(b))/2,80,gold,.3*d)
    mini61(170,262,190,0,'甲瓶')
    mini61(170,498,190,1,'乙瓶')
    tag(1260,290,'活度差一倍',ice,520,cue(3),50)
    tag(1260,404,'RT ln 2',gold,520,cue(4),62)
    tag(1260,530,'乙高 1.72 kJ/mol',gold,560,cue(5),54)


def s14():
    tag(801,143,'298 K　·　理想气体　·　1 Pa 为图上零点',ice,1420,z=44)
    xy=graph(164,593,751,329,[],[],grid=False)
    tag(387,217,'化学势增量 / (kJ/mol)',ice,648,z=37)
    tag(704,710,'分压 / Pa',ice,542,z=41)
    f=lambda p:m.RT*m.log(p)/4
    curve(xy,lambda u:f(u*4.2),1/4.2,4/4.2,mint,6)
    for v in [0,1,2,3]:
        tag(102,xy(0,v/4)[1],str(v),ice,85,z=35)
    for i in [1,2,3,4]:
        X,Y=xy(i/4.2,f(i))
        dash(X,Y,X,593,ice,2)
        tag(X,639,str(i),ice,115,z=37)
        point(X,Y,gold)
    for j,(u,v) in enumerate([(1,2),(2,4),(2,3)]):
        val=m.RT*m.log(v/u)
        tag(1222,316+119*j,f'{u} → {v}　 +{val:.2f} kJ/mol',gold if j<2 else blue,628,cue([2,3,-1][j],.5,.3),42)
    if g.T>=g.playing[-2][0]:
        p=2+during(-2,-1)
        tag(1226,673,'从 2 Pa 重来　·　只加 1 Pa',blue,638,z=36)
    else:
        p=1+during(2,2)+2*during(3,3)
    point(*xy(p/4.2,f(p)),ice,12)


def reference61(which):
    tag(801,147,['另设完整组成模型　·　纯液参照','同一示例模型　·　从无限稀端外推'][which],ice,1464,z=45)
    xy=graph(124,599,795,348,[],[],grid=False)
    tag(225,210,'分压 / Pa',ice,416,z=39)
    for j,p in enumerate([0,100,200]):
        tag(76,xy(0,p/222)[1],str(p),ice,99,z=34)
    for x in [0,.5,1]:
        tag(xy(x,0)[0],642,str(x),ice,143,z=36)
    tag(572,711,'液相摩尔分数',ice,761,z=38)
    f=lambda x:100*x*m.exp(m.log(2)*(1-x)**2)/222
    curve(xy,f,0,1,mint,6)
    dash(*xy(0,0),*xy(1,100/222),blue,4)
    if which:
        ext=.087+.913*during(2,2)
        dash(*xy(0,0),*xy(ext,200*ext/222),gold,5)
        point(*xy(ext,200*ext/222),gold)
    pos=.5+.5*during(1,-2) if not which else .215-.2149*during(3,-1)
    guides(xy,pos,f(pos),mint)
    point(*xy(pos,f(pos)),mint)
    tag(1226,280,['纯液 100 Pa','亨利斜率 200 Pa'][which],blue if not which else gold,623,z=44)
    tag(1226,366,'拉乌尔直线',blue,601,z=39)
    tag(1226,450,'绿色　·　示例分压',mint,601,z=39)
    tag(1226,536,['接近纯液','趋向无限稀'][which],ice,632,z=43)
    tag(1226,652,'活度因子趋近 1',mint,634,cue(-2),47)


def s15():
    reference61(0)


def s16():
    reference61(1)


def s17():
    tag(800,149,'先除掉单位，再乘自己的因子',ice,1400,z=48)
    for i,x in enumerate([290,800,1310]):
        a=1 if not i else max(.3,cue(i,.5))
        q=[mint,blue,gold][i]
        with layer(opacity=a):
            box(x-120,250,240,200,GLASS,16,5)
            box(x-113,300,226,143,q,10,a=.3)
            for k in range(24):
                hit=k in(4,13,19)
                dot(x-90+36*(k%6)+4*sin(g.T+k),322+33*(k//6)+4*cos(g.T*1.2+k),11 if hit else 7,gold if hit else q,a=1 if hit else .75)
            if i==1:
                box(x-140,454,280,46,ALLOY,8)
                tag(x,478,'溶剂 1 kg',navy,260,z=36)
            elif i==2:
                line(x-120,300,x-160,300,gold,6)
                tag(x,478,'溶液 1 L',gold,260,z=40)
            else:
                tag(x,478,'数分子',mint,260,z=40)
            tag(x,560,['x','m ÷ 1 mol/kg','c ÷ 1 mol/L'][i],q,470,1 if not i else cue(3),52)
            tag(x-12,646,'× γ',ice,300,cue(4),50)
            tag(x+46,660,['x','m','c'][i],ice,60,cue(4),34)
    tag(800,724,'三个因子不一样，各配各的',ice,1300,cue(4),40)


def s18():
    tag(800,142,'起点不同，落到同一个高度',ice,1400,z=48)
    b=m.log(.02)
    h=m.log(2)
    s,d=cue(2,.8),cue(4,1.)
    Y=ladder61(640,[(b,'这瓶香料',mint,1,1)])
    for X,top,q,t,a,side in((420,0,blue,'纯液作标准',1,1),(1010,h,gold,'亨利标准',s,-1)):
        if a>.02:
            line(X-90,Y(top),X+90,Y(top),q,9,a)
            tag(X-20 if side>0 else X+30,Y(top)-44 if side>0 else Y(top)-44,t,q,360,a,44)
            e=d if X>600 else max(d,cue(1))
            if e>.02:
                arr(X,Y(top)+8,X,mix(Y(top)+8,Y(b)-6,e),q,9)
                tag(X+(-145 if side>0 else 170),(Y(top)+Y(b))/2,['RT ln 0.02','RT ln 0.01'][side<0],q,260,e,44)
    dash(330,Y(b),575,Y(b),mint,5)
    dash(925,Y(b),1120,Y(b),mint,5)
    if s>.3:
        bracket(1180,Y(0),1180,mix(Y(0),Y(h),s),gold,5)
        txt(1204,Y(h/2),'高 RT ln 2',44,gold,-1,b=1,a=s,maxw=340)
    tag(1340,520,'标准变了',ice,360,cue(3),44)
    tag(1340,600,'化学势没变',mint,380,cue(5),50)


def s19():
    tag(801,147,'另换水溶液　·　从溶剂求活度',ice,1444,z=45)
    for j,x in enumerate([428,1169]):
        q=[blue,mint][j]
        tag(x,245,['同温蒸气压法','定压初冻点法'][j],q,682,z=46)
        box(x-191,351,382,187,GLASS,16,4)
        box(x-181,449,362,80,blue,9,a=.36)
        if not j:
            for i in range(9):
                dot(x-137+33*i,400+11*sin(i+g.T),9,blue)
        else:
            for i in range(10):
                dot(x-141+31*i,431,14,ice,a=cue(-2))
        tag(x,641,['量水蒸气的分压','只析出纯冰'][j],q,673,z=45)
    tag(805,735,'两种方法都看同一种溶剂',gray,1447,z=36)


def s20():
    tag(804,145,'等温等压　·　双液系　·　借用上一集的关系',ice,1444,z=43)
    xy=graph(142,588,756,331,[],[],grid=False)
    tag(354,206,'活度因子的对数',ice,607,z=38)
    end=.08+.92*during(1,-2)
    for i,q in enumerate([blue,mint]):
        f=lambda x:.82*(x if i else 1-x)**2
        curve(xy,f,0,end,q,6)
        point(*xy(end,f(end)),q)
        tag(1232,288+i*96,['蓝色　·　香料','绿色　·　基底'][i],q,626,z=43)
    tag(1252,514,'需要沿途数据',ice,594,z=46)
    tag(1251,618,'还要边界值',gold,590,z=46)
    tag(543,652,'香料摩尔分数　·　0 → 1',ice,672,z=42)
    tag(795,734,'两线取自完整组成模型　·　各自纯端归一',gray,1468,z=36)


def s21():
    duo61(2)


def s22():
    tag(806,144,'下一集　·　水的活度因子靠近 1 就够了吗？',ice,1443,z=46)
    for j,x in enumerate([426,1172]):
        box(x-206,308,412,208,GLASS,17,5)
        box(x-196,405,392,103,blue,9,a=.38)
        if j:
            for i in range(21):
                dot(x-153+52*(i%7)+5*sin(i+g.T),426+32*(i//7)+4*cos(i+g.T),11,gold)
        tag(x,240,['同温纯水','糖浆'][j],mint,526,z=44)
        tag(x,598,['1','接近 1'][j],ice,498,z=48)
    closing_note()


def poster():
    for j,x in enumerate([978,1380]):
        flask61(x,311,348,j)
    tag(1194,684,'分压读数　·　教学模型',ice,648,z=40)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
