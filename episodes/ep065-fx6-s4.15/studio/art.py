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


def box65(x=300,w=420,eq=1,top=236):
    """The right-hand box stays on screen while the formula changes."""
    humid65(x,top,w,300,.5,eq)
    tag(x,top+356,'右盒　·　还剩纯水',ice,520,z=40)


def rule65(x,marks,top=245,bot=610,lo=-4.4,hi=1.2,name=''):
    """A vertical ruler; each mark is (value, text, colour, side, show)."""
    Y=lambda v:bot-(v-lo)*(bot-top)/(hi-lo)
    line(x,top-12,x,bot,g.sub,6)
    for k in range(8):
        v=lo+(hi-lo)*k/7
        line(x-13,Y(v),x+13,Y(v),g.sub,3)
    for v,t,q,s,a in marks:
        if a>.02:
            line(x-46,Y(v),x+46,Y(v),q,9,a)
            txt(x+62*s,Y(v),t,44,q,-s,b=1,a=a,maxw=300)
    tag(x,bot+48,name,ice,420,z=42)
    return Y


def jar65(x,n,q,name,a=1):
    """A closed jar with n moving dots: the crowding shows the pressure."""
    with layer(opacity=a):
        box(x-165,232,330,250,GLASS,18,5)
        box(x-172,226,344,22,sheen(x-172,344),7)
        for k in range(n):
            j=k*(40//n)+(k%5 if n<40 else 0)
            dot(x+(j%8-3.5)*37+6*cos(1.3*g.T+j),280+36*(j//8)+6*sin(g.T+j*.8),8,q)
        tag(x,528,name,q,360,z=46)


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
    tag(800,147,'先把单位消掉，再放进指数',ice,1400,z=48)
    a,b=cue(3),cue(-1,.7)
    box65(262,350)
    v=-.35+.1*sin(1.1*g.T)
    Y=rule65(600,[(-1.6,'',gold,1,1)],name='化学势 μ')
    tag(600,216,'J/mol',g.sub,260,z=38)
    Z=rule65(890,[(-1.6,'',mint,1,a)],name='μ / RT')
    tag(890,216,'没有单位',mint,300,cue(5),40)
    if a>.05:
        arr(662,Y(-1.6),662+162*a,Y(-1.6),gold,7)
        tag(744,Y(-1.6)-54,'÷ RT',gold,220,a,48)
    if b>.05:
        xy=graph(1110,604,390,345,[(0,'0'),(1,'1')],[(1,'1')],xi=-1.7,xf=1.25,yf=3.3,fs=34)
        curve(xy,exp,-1.6,-1.6+2.72*b,mint,7)
        X=-1.25+1.9*(.5-.5*cos(.9*g.T))
        if b>.95:
            dash(*xy(X,0),*xy(X,exp(X)),gold,4)
            point(*xy(X,exp(X)),gold,13)
        tag(1310,212,'exp(μ / RT)',gold,430,b,50)
        tag(1310,690,'μ / RT',ice,300,b,42)


def s09():
    back=cue(4)
    tag(800,147,'同一条曲线，来回都能读',ice,1400,z=48)
    xy=graph(230,604,760,370,[(-1,'−1'),(0,'0'),(1,'1')],[(1,'1'),(2,'2'),(3,'3')],xi=-1.5,xf=1.35,yf=3.75,fs=38)
    f=cue(3)
    X0,Y0=xy(-1.5,3.75)
    box(X0,Y0,760,370,mint,0,a=.13*f*(1-back))
    curve(xy,exp,-1.5,1.31,mint,7)
    x=.72
    p=during(1,2) if back<.01 else 1
    q=during(5,7)*(back>.01)
    A,B,C=xy(x,0),xy(x,exp(x)),xy(-1.5,exp(x))
    def leg(P,Q,u,c):
        if u>.02:
            arr(*P,mix(P[0],Q[0],u),mix(P[1],Q[1],u),c,7)
    if back<.5:
        leg(A,B,clamp(2*p),gold)
        leg(B,C,clamp(2*p-1),gold)
    else:
        leg(C,B,clamp(2*q),blue)
        leg(B,A,clamp(2*q-1),blue)
    point(*B,gold if back<.5 else blue,14)
    tag(150,216,'λ',mint,140,z=58)
    tag(610,700,'μ / RT',ice,400,z=46)
    tag(1290,292,'λ ＝ exp(μ / RT)',gold,540,1-back,54)
    tag(1290,292,'μ ＝ RT ln λ',blue,540,cue(5),60)
    tag(1290,430,'λ ＞ 0',mint,420,f,58)
    tag(1290,556,'式 4.129' if back<.5 else '式 4.130',ice,420,z=42)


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
    tag(800,147,'同一种水，跟标准态比一比',ice,1400,z=48)
    a,b,d=cue(5),cue(3),cue(-1,.7)
    jar65(300,8,gold,'现在的 λ',max(.3,a))
    jar65(790,40,mint,'标准态的 λ°',max(.3,b))
    line(120,672,990,672,g.sub,4,.7)
    for x,h,q,z in((300,26,gold,a),(790,92,mint,b)):
        box(x-70,672-h*z,140,h*z+.1,q,5)
    tag(1290,276,'相对活度 a',ice,460,cue(4),50)
    if d>.03:
        tag(1290,396,'λ',gold,260,d,70)
        line(1190,452,1390,452,ice,6,d)
        tag(1290,512,'λ°',mint,260,d,66)
    tag(1290,642,'λ ＝ λ° × a',gold,460,d,50)


def s13():
    tag(800,147,'零点由我们来定',ice,1400,z=48)
    jar65(290,40,blue,'100 kPa 的水蒸气')
    z=cue(3,.8)
    Y=rule65(690,[(0,'μ°气',blue,-1,1),(0,'选作 0',gold,1,z)],name='化学势')
    glow(690,Y(0),90,gold,.4*z)
    e=cue(4,.7)
    if e>.03:
        box(1030,604-250*e,110,250*e,mint,8)
        line(980,604,1190,604,g.sub,4)
        tag(1085,310,'1',mint,160,e,62)
        tag(1085,652,'λ°气',mint,260,e,46)
    tag(1372,420,'exp(0) ＝ 1',mint,330,e,50)


def s14():
    tag(800,147,'现在的水汽，跟标准压力比',ice,1400,z=48)
    a,b,d=cue(2),cue(3),cue(4,.8)
    L=860
    b=max(.3,b)
    box(120,262,L*b+.1,92,GLASS,8,5)
    box(120,262,L*b+.1,92,mint,8,a=.38)
    tag(550,309,'标准压力　100 kPa',ice,700,b,48)
    box(120,452,max(1,L*.0317*a),92,gold,4)
    txt(180,500,'饱和水汽　3.17 kPa',48,gold,-1,b=1,a=a,maxw=620)
    if d>.03:
        dash(120+L*.0317,262,120+L*.0317,544,gold,4,d)
    for j in range(32):
        on=j<1
        X=150+(j%16)*53
        dot(X+4*cos(g.T+j),624+54*(j//16)+4*sin(1.3*g.T+j),11,gold if on else mint,a=(1 if on else .4*b))
    tag(1290,300,'相对活度',ice,420,d,50)
    tag(1290,412,'3.17 ÷ 100',gold,420,d,54)
    tag(1290,524,'0.0317',gold,420,d,72)
    tag(1290,650,'大约三十二分之一',ice,440,d,42)


def s15():
    tag(800,147,'两块面积一样大',ice,1400,z=48)
    S=300
    w=S*.0317
    gasx,liqx=170,650
    b,d=cue(3),cue(-2,.9)
    for x,q,name in((gasx,blue,'水汽'),(liqx,mint,'液态水')):
        box(x,262,S,S,g.sub,0,3,a=.5)
        tag(x+S/2,222,name,q,340,z=48)
        tag(x+S/2,604,'标准态因子 λ°',ice,360,z=38)
        g.c.save()
        g.c.translate(x-36,262+S/2)
        g.c.rotate(-pi/2)
        tag(0,0,'相对活度 a',ice,300,z=38)
        g.c.restore()
    box(gasx,262+S-w,S,w,blue,0)
    box(liqx,262+S-S*max(.03,b),w,S*max(.03,b),mint,0)
    glow(gasx+S*.5,262+S-w/2,70,blue,.35*d)
    glow(liqx+w/2,262+S/2,70,mint,.35*d)
    tag(gasx+S/2,440,'1 × 0.0317',blue,290,1,46)
    tag(liqx+S/2+20,440,'0.0317 × 1',mint,270,b,46)
    tag(1290,330,'都是',ice,300,cue(5),50)
    tag(1290,450,'0.0317',gold,420,cue(5),76)
    tag(1290,580,'两相的 λ 相等',gold,440,cue(5),48)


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
    tag(800,147,'左盒要补多少水汽',ice,1400,z=48)
    u=during(1,4)
    p,_=humid65(330,232,460,330,0,u)
    tag(330,612,f'{p:.2f} kPa　×　10 L',blue,560,z=50)
    tag(330,690,'蒸发中，气相体积近似不变',ice,600,z=38)
    a,b,d=cue(2),cue(3),cue(4,.8)
    box(700,262,640*a+.1,84,blue,8,a=.85)
    tag(1020,305,'3.17 × 10 ＝ 31.7 J',navy,620,clamp(2*a-1),50)
    if b>.03:
        for k in range(13):
            line(700+640*k/12.8,384,700+640*k/12.8,400 if k%5 else 412,gold,4,b)
        line(700,384,1340,384,gold,4,b)
        tag(1020,452,'每毫摩尔　RT 约 2.48 J',gold,700,b,46)
    for k in range(13):
        z=clamp(14*d-k)
        if z>.02:
            dot(725+50*k,540,19 if k<12 else 16,mint,a=z)
    tag(1020,640,'约 12.8 毫摩尔，就是 0.0128 mol',mint,800,d,48)


def s18():
    twin65(3)


def s19():
    tag(800,147,'四根横线，一起往上抬',ice,1400,z=48)
    s=.6931*cue(2,1.6)
    t=.6931*during(4,4)*(cue(4)>.01)
    l=-3.45
    Y=rule65(330,[(0+t,'标准 μ°',ice,-1,1),(l+s,'现在 μ',blue,-1,1)],name='水汽')
    rule65(860,[(l+t,'标准 μ°',ice,1,1),(l+s,'现在 μ',mint,-1,1)],name='液态水')
    for v in(l,0):
        dash(390,Y(v),510,Y(v),gold,3)
    if s>.05:
        arr(450,Y(l),450,Y(l+s),gold,7)
        tag(540,Y(l+s/2)-44,'＋ln 2',gold,190,cue(2),44)
    if t>.05:
        arr(450,Y(0),450,Y(t),gold,7)
    f=exp(s)
    box(1200,604-90*f,100,90*f,gold,8)
    line(1120,604,1480,604,g.sub,4)
    f2=exp(t)
    box(1340,604-90*f2,100,90*f2,ice,8,a=.8)
    tag(1250,652,'λ',gold,140,z=50)
    tag(1390,652,'λ°',ice,140,z=50)
    tag(1320,708,'跟原来比',ice,400,z=40)
    tag(1320,346,f'× {f:.1f}',gold,320,cue(3),62)
    tag(1320,246,'两个都翻倍',ice,420,cue(4),48)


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
