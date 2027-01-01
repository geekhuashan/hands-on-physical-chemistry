"""Episode 089 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


from math import log10,exp,sin,cos

S89='98b8ca'
W89='23597b'
R89='f18c68'


def top89(t):
    tag(800,145,t,ice,1484,z=47)


def say89(x,y,s,q=ice,n=0,w=677,z=48):
    tag(x,y,s,q,w,cue(n,.34,.41),z)


def cup89(x,y,liquid,mate,scale=1,zero=True):
    with layer(x,y,scale):
        if liquid:
            box(-128,-liquid,256,liquid,W89,3)
            ellipse(0,-liquid,128,11,mate,4)
            line(-125,-liquid,125,-liquid,mate,3)
        poly([(-132,-170),(-132,0),(132,0),(132,-170)],S89,7)
        ellipse(0,-170,132,13,GLASS,4)
        for j in range(9):
            line(130,-j*18,82 if j in (0,5) else 103,-j*18,ice,3)
        if zero:
            tag(53,-20,'0',ice,76,z=48)


def shelf89(end):
    top89('两只杯底各写零　·　同一张桌面')
    if not end:say89(1060,273,'杯底　0　和　0',ice,3,722,54)
    base=636
    line(125,base,1468,base,S89,8)
    for j,x in enumerate((336,915)):
        h=229-168*j
        q=(mint,gold)[j]
        y=base-h
        box(x-168,y+2,336,15,q,4)
        for k in (-1,1):box(x+147*k-8,y+16,16,h-16,S89,5)
        cup89(x,y-4,90,q)
        dash(x+137,y,1286,y,q,4)
    with layer(opacity=1 if end else cue(3,.46,.22)):
        bracket(1256,407,1256,575,ice,5,19)
    if not end:
        say89(1382,490,'？',gold,2,151,78)
        say89(800,711,'反应前后各自写零　·　反应热还能算对吗？',gold,-2,1456,46)
    else:
        say89(1393,496,'基态差',ice,2,203,44)
        say89(1047,283,'零温　−40.4 kJ/mol',mint,3,830,48)
        say89(812,711,'800 K　恒压仅做体积功　·　标准反应焓 −36.8 kJ/mol',gold,-1,1477,45)


def s01():
    shelf89(False)


def s02():
    top89('单独数状态　·　每个分子选自己的基态作零点')
    for j,x in enumerate((413,1161)):
        q=(mint,gold)[j]
        tag(x,243,('二氧化碳','另一种分子')[j],q,550,z=51)
        y=525+96*j
        for i in range(4):
            Y=y-i*(59+18*j)
            line(x-201,Y,x+173,Y,q,6 if not i else 4,1 if not i else .7)
        v=round(3*during(4,5) if j else 3*during(3,3))
        dot(x-63,y-v*(59+18*j),16,q)
        tag(x+240,y,'0',ice,107,z=52)
        say89(x,706,'向上数　'+str(v)+' 层',q,1 if not j else -1,650,45)


def s03():
    top89('分子种类变了　·　两把尺如何对齐？')
    box(775,220,718,509,PAPER,21)
    for j,s in enumerate(('上册　§7.8','用配分函数计算','标准反应吉布斯能','和反应的平衡常数','477–486 页')):
        tag(1131,291+92*j,s,navy if j in (0,4) else TEAL,671,z=50)
    for j,t in enumerate(('恒压反应热　？','平衡组成　？')):
        x=403
        y=315+j*242
        q=(mint,gold)[j]
        tag(x,y,t,q,611,z=59)
        v=cue(1+j,1.28,.11)
        if v>.01:line(150,y+77,150+504*v,y+77,q,6)
    with layer(opacity=cue(3,.68,.09)):
        dash(184,467,640,467,ice,3)
        line(219,430,366,430,mint,5)
        line(455,509,608,509,gold,5)
        arr(410,430,410,509,ice,4)


def lift89(raised=False):
    tag(1030,139,'沿杯壁量水深' if not raised else '换一把长尺　·　从桌面向上量',ice,965,z=45)
    a=1 if raised else during(3,3)
    base=698
    h=10+10*a
    y=base-18*h
    x=453
    line(100,base,926,base,S89,7)
    line(1008,base,1452,base,S89,7)
    cup89(x,y,90,mint,zero=False)
    box(x-173,y,346,14,gold,3)
    for i in range(2):box(x-139+i*268,y+11,14,base-y-11,S89,4)
    tag(x-224,y-1,'0',ice,68,z=45)
    tag(x-224,y-91,'5',ice,68,z=45)
    for off in (0,90):line(x-155,y-off,x-75,y-off,ice,4)
    for Y,q in ((y,gold),(y-90,mint)):dash(601,Y,925,Y,q,4)
    arr(887,698,887,199,S89,4)
    for i in range(0,26):
        Y=base-i*18
        line(888,Y,852 if i%5==0 else 872,Y,S89,4)
        if i%5==0:tag(955,Y,str(i),ice,121,z=39)
    tag(959,189,'cm',ice,128,z=37)
    if raised:
        say89(1259,277,'杯底　20 cm',gold,4,426)
        say89(1259,424,'水深　 5 cm',mint,5,426)
        say89(1259,581,'液面　25 cm',ice,-1,426)
    else:
        tag(1259,334,'水深　5 cm',mint,481,z=55)
        tag(1259,518,f'杯底　{h:.1f} cm',gold,491,z=48)


def s04():
    lift89()


def s05():
    lift89(True)


def wells89(full):
    top89('图 7.3　·　分子的基态与公共能量零点' if full else '杯底变成基态线　·　各看一次激发')
    if full:
        line(109,618,1493,618,S89,5)
        tag(1350,579,'公共零点',ice,294,z=41)
    for j,x in enumerate((406,1163)):
        y=472-j*103
        q=(mint,gold)[j]
        pts=[]
        for i in range(-65,68):
            v=i/65
            pts.append((x+209*v,y+30-182*v*v))
        poly(pts,q,6)
        line(x-101,y,x+101,y,q,7)
        line(x-179,y-85,x+179,y-85,q,4)
        tag(x,y+74,['甲的基态','乙的基态'][j],q,410,z=42)
        tag(x+266,y-88,'激发态',q,173,z=39)
        if full:
            arr(x-158,618,x-158,y,q,5)
            dash(x-158,y,x-89,y,q,3)
            tag(x-248,(y+618)/2,('ε₀甲','ε₀乙')[j],q,144,z=42)
        else:
            arr(x,y-5,x,y-80,ice,5)
            dot(x,y-85*cue(3,1.7,.21),13,ice)
    if full:
        dash(506,472,759,472,mint,3)
        dash(759,369,1079,369,gold,3)
        bracket(759,369,759,472,ice,4,16)
        say89(842,422,'Δε₀',ice,2,119,43)
        say89(800,707,'每个物种　q公共 ＝ exp(−ε₀ / kT) × q自身',gold,-2,1459,51)
    else:
        say89(800,707,'选哪个零点　·　同一分子的激发能都不变',ice,-2,1462,49)


def s06():
    wells89(False)


def s07():
    wells89(True)


def sphere89(x,y,name,r):
    q={'H':ice,'C':mint,'O':R89}[name]
    dot(x,y,r,q)
    dot(x-.26*r,y-.55*r,.22*r,ice,0,.55)
    tag(x,y+3,name,navy,int(1.71*r),z=round(1.18*r))


def s08():
    top89('相同的原子　·　气相水煤气变换')
    a=during(2,-1)
    for j,x in enumerate((430,1177)):
        tag(x,251,['CO ＋ H₂O','CO₂ ＋ H₂'][j],(mint,gold)[j],649,z=54)
        start=[(-232,469),(-129,469),(152,418),(74,508),(236,508)] if not j else [(-115,464),(-218,464),(-12,464),(145,464),(237,464)]
        ranks=[0,1,3,2,4] if not j else [1,0,2,3,4]
        points=[(x+mix(b,129*(ranks[i]-2),a),mix(v,447-(ranks[i]%2)*51,a)) for i,(b,v) in enumerate(start)]
        for u,v in ([(0,1),(2,3),(2,4)] if not j else [(1,0),(0,2),(3,4)]):
            line(*points[u],*points[v],ice,12,1-a)
        for i,k in enumerate('COOHH'):sphere89(*points[i],k,42 if k!='H' else 34)
        say89(x,627,'1 个碳　2 个氧　2 个氢',ice,-1,651,45)
    say89(801,726,'分离的气态原子作共同参考',gold,-1,1273,43)


def atoms89(back):
    top89('图 7.4　·　原子化能合计 D　·　本例放热')
    tag(793,233,'同一组分离的气态原子',ice,1362,z=45)
    line(128,282,1472,282,ice,5)
    for j,x in enumerate((400,1187)):
        q=(mint,gold)[j]
        y=482+122*j
        line(x-260,y,x+260,y,q,7)
        tag(x,y+53,['反应物基态','产物基态'][j],q,552,z=42)
        v=cue(2+j,1.29,.4) if back else during(1,-2)
        start,end=(282,y) if j and back else (y,282)
        if v>.03:arr(x-182,start,x-182,mix(start,end,v),q,7)
        say89(x+49,(282+y)/2,['拆开　D反','拼合　−D生' if back else '拆开　D生'][j],q,2+j if back else 1,392,44)
    dash(652,482,898,482,mint,4)
    dash(898,604,794,604,gold,4)
    if cue(-2)>.12:arr(804,482,804,604,ice,5)
    say89(795,723,'ΔU₀ ＝ D反 − D生　＜ 0' if back else '解离至相同原子　·　能量差示意',gold,-2,1412,50)


def s09():
    atoms89(False)


def s10():
    atoms89(True)


def s11():
    top89('例 7.4　·　零温标准生成焓　kJ/mol')
    for j,x in enumerate((427,1173)):
        q=[mint,gold][j]
        tag(x,263,['CO(g) ＋ H₂O(g)','CO₂(g) ＋ H₂(g)'][j],q,669,z=52)
        tag(x,377,['−113.8　−239.0','−393.2　　 0'][j],ice,684,z=52)
        line(x-290,441,x+290,441,S89,4)
        say89(x,510,['−352.8','−393.2'][j],q,3,598,61)
    arr(742,264,842,264,ice,4)
    say89(786,652,'产物 − 反应物　＝　−40.4 kJ/mol',gold,-2,1467,60)
    say89(790,738,'按反应式计　·　气态水',ice,-2,1181,42)


def row89(vals,y,color,u=1):
    for i,v in enumerate(vals):
        x=260+i*364
        tag(x,y,v,color,336,u,z=49)


def data89(energy):
    vals=m.FREE if energy else m.HEAT
    top89(('例 7.4　自由能函数' if energy else '例 7.5　热函数')+'　·　800 K　·　J/(mol·K)')
    row89(['CO','H₂O','CO₂','H₂'],248,ice)
    row89([f'{z:.1f}'.replace('-','−') if energy else f'{z:.2f}' for z in vals],348,mint)
    for j,x in enumerate((442,1170)):
        u=cue(2+j,.39,.43)
        line(x-302,409,x+302,409,S89,4)
        s=sum(vals[2*j:2*j+2])
        tag(x,482,('产物　' if j else '反应物　')+f'{s:.{1 if energy else 2}f}'.replace('-','−'),gold,681,u,z=50)
    say89(798,593,'产物 − 反应物　＝　+42.2' if energy else '产物 − 反应物　＝　+4.48',ice,-2,1373,55)
    if energy:
        say89(798,701,'也计入可选状态　·　(G° − H°₀) / T',ice,-1,1464,44)
    else:
        say89(802,668,'理想气体　·　(H° − H°₀) / T　·　H ＝ U ＋ pV',ice,3,1464,42)
        say89(802,738,'两边气体物质的量相同　·　pV 项做差时抵消',gold,-1,1464,41)


def s12():
    data89(False)


def s13():
    top89('先只算升温这一步　·　示数为每摩尔焓增量')
    for j,x in enumerate((408,1134)):
        q=(mint,gold)[j]
        a=sum(m.HEAT[2*j:2*j+2])*.8
        tag(x,263,('反应物','产物')[j],ice,473,z=54)
        box(x-295,339,590,51,S89,8,a=.2)
        box(x-295,339,590*a/60,51,q,8)
        tag(x,467,f'{a:.3f} kJ/mol',q,632,z=56)
    say89(798,589,'差值　+3.584 kJ/mol',ice,2,1116,56)
    say89(798,706,'漏了基态差　→　误判吸热',R89,-2,1324,53)


def combine89(free):
    top89(('标准反应吉布斯能' if free else '标准反应焓')+'　·　800 K　·　kJ/mol')
    x=699
    y=286 if not free else 494
    sc=7.8
    a=33.76 if free else 3.584
    b=-40.4
    i=cue(2,.57,.64) if free else 1
    v=cue(-2,1.25,.26) if free else cue(1,1.24,.18)
    Y=y-sc*a
    z=Y-sc*b*v
    dash(215,y,1477,y,S89,3)
    box(126,y-31,99,63,'112c3c',4)
    tag(174,y-2,'0',ice,117,z=50)
    if i>.05:
        arr(x-145,y,x-145,y-sc*a*i,mint,7)
        line(x-145,y-sc*a*i,x+95,y-sc*a*i,mint,5)
    say89(354,288 if free else 344,'+33.76' if free else '+3.584',mint,2 if free else 0,407,63)
    if v>.01:
        arr(x+95,Y,x+95,z,gold,8)
        line(x+95,z,x+413,z,gold,5)
        tag(944,(Y+z)/2,'−40.4' if v>.999 else f'−{40.4*v:.1f}',gold,254,1,z=49)
    if v>.999:
        tag(1308,z,'−6.64' if free else '−36.816',gold,374,z=63)
    if free:
        tag(799,670,'800 K × 42.2 J/(mol·K)',ice,1451,z=49)
        say89(802,742,'与反应焓图同尺　·　基态差相同',ice,-2,1269,39)
    else:say89(794,708,'恒压　·　只做体积功　·　正向放热',ice,3,1432,49)


def s14():
    combine89(False)


def s15():
    data89(True)


def s16():
    combine89(True)


def equilibrium89(reveal):
    top89('例 7.4　·　标准平衡常数　·　800 K')
    tag(800,247,'K° ＝ exp(−ΔᵣG° / RT)',ice,1305,z=61)
    for j,x in enumerate((436,1167)):
        q=(R89,mint)[j]
        tag(x,340,['漏掉基态差','补回基态差'][j],q,572,z=47)
        with layer(opacity=1 if not j or reveal else .72):
            line(x-245,381,x-245+490*cue(1+j,.96,.16),381,q,3)
        tag(x,432,['+33.76 kJ/mol','−6.64 kJ/mol'][j],ice,593,z=54)
        text=['0.00625','2.71'][j]
        on=cue(2 if j else -2,.33,.48) if (reveal and j or not reveal and not j) else (1 if reveal else 0)
        tag(x,543,text if on>.22 else '？',q,552,z=70)
    if not reveal:
        say89(796,692,'标准压力 100 kPa　·　理想气体　·　K° 无量纲',ice,1,1455,46)
    else:
        say89(791,645,'四种气体等分压　·　反应商 Q ＝ 1',ice,-2,1358,48)
        say89(434,730,'误判向左',R89,-1,636,47)
        say89(1170,730,'向右',mint,-1,636,47)


def s17():
    equilibrium89(False)


def s18():
    equilibrium89(True)


def pressure89(returning):
    top89('800 K　·　定温定容　·　理想气体　·　分压 / 100 kPa')
    u=m.reverse_extent()*cue(2,4.12,.15) if returning else 0
    a=1+u
    b=(2-u if returning else 1+during(3,-2))
    Q=(b/a)**2
    for j,(t,v) in enumerate(zip(['CO','H₂O','CO₂','H₂'],[a,a,b,b])):
        x=223+j*238
        q=mint if j<2 else gold
        h=v*143
        box(x-68,615-h,136,h,q,5)
        tag(x,555-h,f'{v:.3f}',q,223,z=47)
        tag(x,672,t,ice,223,z=51)
    line(109,615,1056,615,S89,4)
    tag(1290,291,'K° ≈ 2.714',ice,432,z=50)
    tag(1290,365,'每侧两种气体等分压',ice,445,z=37)
    tag(1290,416,'Q ＝ (p产 / p反)²',ice,431,z=40)
    tag(1290,491,f'Q ≈ {Q:.3f}',gold,460,z=49)
    tag(565,746,'按未舍入分压计算 Q',ice,980,z=39)
    if returning:
        if Q>m.shift()[2]+5e-4:
            arr(1421,583,1167,583,mint,6)
            tag(1288,672,'净反应向左',mint,453,z=45)
        else:
            tag(1288,645,'净变化为零',mint,462,z=48)
            arr(1181,556,1395,556,ice,4)
            arr(1395,582,1181,582,ice,4)
    else:tag(1290,641,'产物同时加入',gold,438,z=44)


def s19():
    pressure89(False)


def s20():
    pressure89(True)


def s21():
    shelf89(True)


def s22():
    top89('下册　·　串联电解池　·　比较电极增重')
    for j,x in enumerate((450,1140)):
        cup89(x,496,118,(mint,gold)[j],1.25,False)
        for k in (-1,1):
            box(x+87*k-16,249,32,211,S89,5)
            if k>0:
                a=cue(3,3.99,.2)
                box(x+87*k-21,452-62*a,42,62*a,(ice,R89)[j],4,a=a)
        say89(x,569,'增重　？',ice,-2,625,53)
    with layer(opacity=cue(2,.86,.21)):
        poly([(537,251),(537,239),(1053,239),(1053,251)],ice,5)
        for i in range(5):
            a=(i*.2+max(0,g.T-3)*.18)%1
            dot(542+506*a,239,7,gold)
    say89(793,405,'相同电量',gold,3,351,46)
    say89(793,488,'颜色示意',ice,3,337,39)
    say89(793,546,'不表示质量',ice,3,337,39)
    u=cue(2,.66,.37)
    poly([(363,250),(363,202),(773,202)],ice,5,u)
    poly([(1227,250),(1227,202),(803,202)],ice,5,u)
    line(773,183,773,221,ice,5)
    line(803,192,803,213,ice,5)
    closing_note()


def poster():
    for x,y,q in [(1024,405,mint),(1364,606,gold)]:
        cup89(x,y,90,q)
        line(x-144,y+5,x+144,y+5,q,9)
        line(x,y+5,x,694,S89,8)
    line(853,694,1516,694,S89,7)
    tag(1185,781,'两把尺　·　两个零',ice,726,z=52)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
