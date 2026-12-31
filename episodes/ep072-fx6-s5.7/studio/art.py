"""Episode 072 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def glass72(x,y,s,t):
    with layer(x,y,s):
        beaker(0,0,1,.67,0,'75b9cf')
        for j in range(12):
            sugar(-79+j%6*31,-18-j//6*20,.138)
        probe(39,-94,.71,f'{t:g} K')
        for j in range(8):
            X=-73+j*19+6*sin(.74*g.T+3*j)
            Y=-79-37*sin(g.T*.75+1.4*j)
            dot(X,Y,4,GLASS)


def result72(show):
    tag(803,141,'糖水模型　·　热容差单位 J/(mol·K)' if show else '假想糖水模型　·　有余晶　·　同一温度',ice,1463,z=46)
    glass72(381,647,1.27,338)
    tag(370,713,'338 K　糖晶共存',ice,567,z=45)
    tag(1068,241,'标准平衡常数 K°　·　无量纲',ice,815,z=48)
    for j,(cp,q) in enumerate([(0,blue),(100,gold)]):
        y=373+153*j
        left=['第一份','第二份'][j] if not show else ['热容差 0','热容差 +100'][j]
        tag(873,y,left,q,465,z=48)
        tag(1281,y,f'{m.solute(338,cp)[3]:.3f}',q,376,z=63)
        line(695,y+73,1454,y+73,gray,2,.55)
    if show:tag(1064,689,'要换克数，另需活度与浓度的关系',mint,874,cue(4,.61,.77),44)
    else:tag(1059,694,'两种估算差在哪儿？',mint,859,cue(-1,.52,.83),50)


def s01():
    result72(False)


def s02():
    tag(803,146,'饱和溶液　·　晶体和溶液共存',ice,1490,z=48)
    box(145,254,708,426,blue,23,a=.09)
    line(145,260,854,260,blue,5)
    for i in range(16):
        sugar(207+83*(i%8),631-63*(i//8),.386)
    for i in range(18):
        dot(189+36*i,369+54*sin(i*2.7+g.T*.73),8,GLASS)
    a=cue(2,1.51,.39)
    flow(326,523,326,333,blue,a,5,5)
    flow(655,333,655,523,gold,a,5,5)
    tag(318,300,'溶解',blue,276,z=43)
    tag(667,300,'析出',gold,276,z=43)
    tag(502,729,'平衡　·　进出速率相同',mint,750,cue(-1,.57,.72),44)
    box(967,230,518,456,PAPER,15)
    for i,t in enumerate(['上册 §5.7','近似计算','337–342 页']):
        tag(1229,323+122*i,t,TEAL if i==1 else navy,455,z=54)


def table72(last=False):
    tag(801,145,'糖晶 → 溶液中的糖　·　假想标准态数据' if last else '糖晶模型　·　标准平衡常数 K° 无量纲',ice,1462,z=47)
    glass72(380,651,1.26,298)
    tag(371,720,'起点 298 K',ice,584,z=47)
    tag(1069,250,'按 1 mol 糖计算' if last else '给定室温下的标准数据',mint,839,z=48)
    for i,(name,val) in enumerate([('标准焓差','12 000 J/mol'),('标准熵差','30 J/(mol·K)')]):
        y=379+i*133
        a=cue(3+i,.49,.7) if last else cue(3,.49,.66)
        tag(813,y,name,blue if not i else gold,327,z=47)
        tag(1232,y,val,ice,502,a,52)
        line(669,y+65,1470,y+65,gray,2,.61)
    tag(1060,682,'差值　·　溶液中减晶体中' if last else '升到 338 K　·　K° ＝ ？',mint,851,cue(-1,.53,.69),45)


def s03():
    table72()


def s04():
    table72(True)


def two72(i):
    far=i in (14,15)
    kd=i==13
    end=400 if far else 338
    xlabels=[298,320,340,360,380,400] if far else [298,308,318,328,338]
    yticks=[.3,.4,.5,.6] if kd else ([-1,0,1,2,3] if far else [1.5,2,2.5,3])
    low,high=(.24,.65) if kd else ((-2,3.5) if far else (1.3,3.35))
    tag(800,142,'糖晶模型　·　'+('数学外推　·　不换相　·　热容差用 J/(mol·K)' if far else '无相变　·　热容差用 J/(mol·K)' if i>=11 else '标准反应热容差取零'),ice,1462,z=47)
    xy=graph(196,620,805,358,[(x,str(x)) for x in xlabels],[(v,str(v).replace('-','−')) for v in yticks],xi=298,xf=end,yi=low,yf=high,fs=35)
    tag(451,210,'标准平衡常数 K°' if kd else 'ΔᵣG°ₘ　kJ/mol',ice,724,z=43)
    tag(615,723,'温度 T / K',ice,776,z=47)
    if far:line(*xy(298,0),*xy(400,0),ice,4)
    for j,(q,c) in enumerate([(blue,0),(gold,100)]):
        if i<11 and j:continue
        def fn(t):
            _,_,g,k=m.solute(t,c)
            return k if kd else g/1000
        u=cue(1 if j else 2,3.75,.15) if i in [5,11] and (i==5 or j) else 1
        t=298+(end-298)*u
        if u>.001:curve(xy,fn,298,t,q,6)
        if not far:point(*xy(t,fn(t)),q,11)
        if far:
            root=m.cross(c)
            if i==15:
                a=cue(1+2*j,.42,.71)
                if a>.63:
                    dash(*xy(root,0),*xy(root,low),q,4)
                    point(*xy(root,0),q,14)
        if i in (11,13,15):
            y=283+190*j
            tag(1257,y,['热容差 0','热容差 +100'][j],q,478,z=46)
            label=(f'{m.cross(c):.1f} K' if far else f'{fn(338):.3f}' if kd else f'{1000*fn(338):.0f} J/mol')
            tag(1258,y+86,label,q,486,cue(1+2*j,.47,.68) if far else float(u>=.99999),51)
    if i in (11,13):tag(1255,202,'338 K　终值',ice,479,z=43)
    if i==5:
        tag(1253,285,'ΔᵣG°ₘ',mint,461,z=52)
        tag(1255,389,'＝ 焓差 − T × 熵差',ice,494,cue(3,.54,.59),45)
        tag(1257,507,'＝ 12000 − 30 × T',ice,484,cue(4,.53,.65),46)
        tag(1258,634,'T 用 K　右式 J/mol',mint,472,cue(4,.52,.66),43)
    elif i==6:
        tag(1245,273,'338 K',blue,470,z=49)
        for j,(x,v,q) in enumerate([('焓差',12000,ice),('温度 × 熵差',10140,gold),('相减',1860,blue)]):
            y=363+124*j
            a=cue([2,3,4][j],.46,.65)
            tag(1255,y,x+f'　{v}',q,491,a,42)
            box(1051,y+42,410*v/12000,16,q,5,a=a)
        tag(1170,721,'1.860 kJ/mol ＝ 1860 J/mol',ice,669,cue(4,.46,.74),41)
    elif i==14:
        for j,(z,q) in enumerate([('ΔᵣG°ₘ ＝ 0',ice),('K° ＝ 1',mint),('转折温度',gold)]):
            tag(1250,323+131*j,z,q,486,cue(-3+j,.48,.66),51)
    else:
        tag(1257,694,{11:'金线低约 257 J/mol',13:'金线高约 0.049',15:'相差约 28 K'}[i],ice,493,cue(-1,.48,.69),43)


def s05():
    two72(5)


def s06():
    two72(6)


def area72(step):
    entropy=step==9
    tag(802,144,'换假设　·　标准反应热容差恒为 +100 J/(mol·K)',ice,1472,z=44)
    xy=graph(195,613,817,361,[(x,str(x)) for x in (298,308,318,328,338)],[(v,str(v)) for v in ([0,.1,.2,.3] if entropy else [0,50,100])],xi=298,xf=338,yi=0,yf=.38 if entropy else 120,fs=35)
    tag(550,203,'热容差 ÷ T　J/(mol·K²)' if entropy else '热容差　J/(mol·K)',ice,898,z=43)
    tag(613,723,'温度 T / K',ice,675,z=44)
    count=(1 if step==7 else 40 if step==8 else max(1,int(40*cue(2,5.22,.24))))
    def fn(t):return 100/t if entropy else 100
    for j in range(count):
        X,Y=xy(298+j,fn(298.5+j))
        box(X+1,Y,18.36,613-Y,gold,1,a=.56)
    curve(xy,fn,298,338,gold,6)
    tag(1252,271,['升 1 K','升 40 K','每格先除以 T'][step-7],gold,476,z=48)
    if step==7:
        tag(1252,387,'多吸收的热量',ice,491,cue(3,.49,.66),44)
        tag(1256,503,'100 J / mol',gold,467,cue(-1,.48,.63),53)
        tag(1252,663,'只看糖的差值',ice,466,cue(-1,.51,.42),42)
    elif step==8:
        tag(1253,380,'100 × 40',ice,460,z=47)
        tag(1254,484,'＝ 4000 J/mol',gold,488,cue(2,.44,.67),48)
        tag(1253,618,'焓差变成',ice,460,cue(-2,.45,.69),43)
        tag(1253,703,'16 000 J/mol',mint,487,cue(-1,.49,.69),48)
    else:
        t=298+count
        tag(1256,395,'累计熵修正',ice,481,z=49)
        tag(1258,500,f'{100*log(t/298):.3f}',gold,465,z=53)
        tag(1259,604,'J/(mol·K)',ice,475,z=45)
        tag(1259,708,'计算用未舍入值',mint,488,cue(-2,.55,.68),42)


def s07():
    area72(7)


def s08():
    area72(8)


def s09():
    area72(9)


def s10():
    tag(804,143,'338 K　·　标准反应值的两项修正　·　J/mol',ice,1464,z=47)
    for j,(label,val,q) in enumerate([('加　焓差修正',4000,blue),('减　T × 熵差修正',4257.1914,gold)]):
        y=303+141*j
        a=1 if j==0 else cue(2,.48,.69)
        tag(338,y,label,q,515,a,44)
        box(634,y-24,val*.145,48,q,6,a=a)
        tag(1385,y,f'{val:.0f}',q,236,a,50)
    tag(806,211,'338 × 12.595 ≈ 4257',gold,1240,z=44)
    x1,x2=634+4000*.145,634+4257.1914*.145
    for x in (x1,x2):dash(x,267,x,559,ice,3,.76)
    line(x1,535,x2,535,ice,5,cue(3,.53,.52))
    tag(801,613,'4000 − 4257 ≈ −257 J/mol',mint,1344,cue(-2,.49,.61),53)
    tag(798,718,'标准反应自由能更低',ice,1426,cue(-1,.48,.66),44)


def s11():
    two72(11)


def s12():
    tag(798,145,'338 K　·　R ＝ 8.314 J/(mol·K)',ice,1442,z=48)
    tag(795,251,'ln K° ＝ −ΔᵣG°ₘ / (RT)',mint,1384,z=56)
    arr(196,549,1443,549,ice,5)
    for k in range(6):
        x=238+224*k
        line(x,533,x,569,ice,4)
        tag(x,619,f'−{.75-.05*k:.2f}',ice,188,z=39)
    for i,(cp,q) in enumerate([(0,blue),(100,gold)]):
        u=log(m.solute(338,cp)[3])
        x=238+4480*(u+.75)
        a=cue(1+i,.68,.69)
        tag(x,394,f'{u:.3f}'.replace('-','−'),q,321,a,55)
        if a>.81:
            line(x,452,x,540,q,5)
            point(x,549,q,13)
    tag(799,724,'K° ＝ exp(−ΔᵣG°ₘ / RT)　·　往右越大',ice,1422,cue(-2,.48,.71),45)


def s13():
    two72(13)


def s14():
    two72(14)


def s15():
    two72(15)


def dec72(index):
    tag(794,140,'教材模型　·　理想气体　·　不计凝结　·　热容差为零',ice,1482,z=44)
    tag(796,223,'NH₄HCO₃(s) ⇌ NH₃(g) ＋ H₂O(g) ＋ CO₂(g)',ice,1498,z=49)
    tag(795,297,'仍有纯固体　·　无其他气体',mint,1464,z=41)
    if index in [16,17]:
        for j,(q,u) in enumerate([(blue,'氨气'),(mint,'水蒸气'),(gold,'二氧化碳')]):
            x=361+434*j
            tag(x,374,u,q,361,z=46)
            for k in range(6):
                dot(x-82+82*(k%3)+7*sin(2*g.T+k),436+57*(k//3)+5*cos(2*g.T+2*k),18,q)
            tag(x,581,'100/3 kPa' if index==16 else 'pᵢ / p° ＝ 1/3',q,386,cue(1,.6,.45),45)
        if index==16:tag(798,697,'总压 100 kPa　·　平衡温度约 335 K',ice,1433,cue(2,.46,.66),49)
        else:tag(801,697,'K° ＝ (1/3) × (1/3) × (1/3) ＝ 1/27',ice,1460,cue(-3,.49,.67),49)
    else:
        for i,(v,q) in enumerate([(100,blue),(300,gold)]):
            x=440+713*i
            K,t=m.solid(v)
            a=1 if i==0 else cue(1,.43,.46)
            tag(x,383,['K° ＝ 1/27','K° ＝ 1'][i],q,587,a,50)
            tag(x,477,f'{t:.2f} K',ice,543,a,54)
            tag(x,560,['每种 100/3 kPa','每种 100 kPa'][i],q,603,1 if not i else cue(-2,.49,.68),43)
            tag(x,638,f'总压　{v} kPa',q,578,1 if i==0 else cue(-1,.46,.72),46)
        tag(796,729,'三种气体等量　·　标准压力 100 kPa',ice,1462,z=43)


def s16():
    dec72(16)


def s17():
    dec72(17)


def s18():
    dec72(18)


def s19():
    result72(True)


def s20():
    tag(794,144,'下一集　·　同一个反应　·　表头换了',ice,1467,z=48)
    for j,x in enumerate([448,1153]):
        box(x-270,230,540,366,PAPER,15)
        tag(x,319,'ΔᵣG°ₘ' if j==0 or cue(3,.33,.25)<.5 else 'ΔᵣG°′ₘ',TEAL,449,z=77)
        line(x-215,402,x+215,402,TEAL,4)
        tag(x,505,'？' if not j or cue(3,.35,.12)<.5 else '多一个撇',navy,423,z=56)
    closing_note()


def poster():
    glass72(1161,647,1.31,338)
    tag(1156,718,'0.516　与　0.565',mint,599,z=51)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
