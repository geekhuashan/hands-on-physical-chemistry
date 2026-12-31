"""Episode 014 · original vector animation. Run from the episode folder."""
from pathlib import Path
import sys
from math import atan2, cos, exp, floor, hypot, log, pi, sin, sqrt

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from gasboard import *
import model as m
import scaled

PAPER_SHOTS = set()


FIRST=m.amount(100,m.Z1)
SECOND=m.amount(200,m.Z2)

def bottle(x,y,s,p,kind,heat=0,show=False,count=0):
    local(x,y,s)
    a,b,o,d=colors()
    ellipse(0,4,144,21,'040d18',a=.53)
    body=grad(-94,0,94,0,*(['195989','4dc8dc','3ca4be','184970'] if not kind else
                           ['ad4e22','ffbd5d','df8d2b','8c4225']))
    metal=grad(-42,0,45,0,'385465','d1e0dc','7999ab','3f5561')
    box(-26,-373,52,135,metal,7)
    box(-63,-363,122,36,metal,9)
    box(-96,-371,45,55,'bb4238',8)
    for j in range(4):
        line(-89,-360+j*10,-57,-360+j*10,'f49765',3)
    box(-98,-298,196,291,body,45)
    box(-96,-255,192,231,body,9)
    line(-79,-255,-79,-66,ice,4,.42)
    box(-101,-44,202,51,'182e41',12)
    box(-101,-34,202,9,'456275',4)
    if show:
        box(-70,-232,140,164,navy,21)
        gas(-63,-214,126,137,count,scale=.51,r=5.1)
    else:
        box(-97,-228,194,82,'eff4e3',6)
        tag(0,-190,'AIR',navy,173,1,42)
        tag(0,-98,'10 L',navy,152,1,35)
    if heat>.001:
        for j in (-1,1):
            path([(j*130+8*sin(i*.24+g.T*6),-230+i*2) for i in range(77)],o,5,heat)
    gauge(67,-368,84,p,0,250,'bar',5,False,True)
    g.c.restore()

def pair(n):
    a,b,o,d=colors()
    if n==2:
        warm=1-cue(3,1.87)
        bottle(391,672,1.15,200+22*warm,1,warm)
        tag(740,319,'降温中' if warm>.1 else '同温后',o,257)
        tag(740,402,f'{200+22*warm:.0f} bar',o,286,1,39)
        tag(1219,238,'定容降温　·　示意',mint,591,z=41)
        tag(1219,384,'先等温度相同',gold,630,cue(3),55)
        tag(1219,537,'假设值　·　不作潜水依据',ice,652,cue(4),42)
    elif n==4:
        for j in range(2):
            y=275+j*216
            start=154+192*j*cue(3,1.3)
            tag(427,y-66,'绝对压强' if not j else '表压',b if not j else o,641)
            line(start,y,766,y,g.sub,3)
            for k in range(4-j):
                X=start+192*k
                line(X,y,X,y-19,g.ink,3)
                tag(X,y+42,f'{k} bar',g.sub,173,z=29)
            point(start,y,b if not j else o)
        dash(346,270,346,499,o)
        tag(460,659,'例取外界气压 1 bar',g.sub,694,z=40)
        side('别加两遍大气压',4,-1)
    elif n==7:
        bottle(260,642,1,200,1,show=True,count=30)
        dash(324,466,567,255,g.sub)
        dash(324,566,567,643,g.sub)
        dot(624,447,210,'092437')
        dot(624,447,210,b,4)
        for j in range(6):
            x,y=624+133*cos(pi*j/3),447+133*sin(pi*j/3)
            g.ball(x,y,38,GLASS)
            if cue(4)>.4:arr(624,447,mix(624,x,.62),mix(447,y,.62),o,4)
        g.ball(624,447,33,gold)
        side('能一直沿着直线走吗？',2,-1)
    elif n==21:
        for j in range(2):bottle(269+j*327,626,.87,(j+1)*100,j)
        tag(447,696,'环境压强　·　呼吸用量　·　安全余量',g.sub,804,cue(3),40)
        tag(1199,310,'瓶内总量 ≠ 可用时长',gold,703,z=54)
        tag(1199,531,'不用于充装、潜水或供气决策',ice,680,cue(2),41)


def volumes(n):
    a,b,o,d=colors()
    for j,q in enumerate((a,b)):
        y=274+j*206
        w=72+41*j*cue(2,1.22)
        tag(429,y-72,'原来每份的体积' if j==0 else ('把每份放大' if w<108 else '每份变大，份数减少'),q,602,z=39)
        for i in range(10):
            X=135+i*w
            if X<850:box(X,y-25,min(w-3,850-X),64,q,5,a=.84)
        bracket(135,y+65,850,y+65,q)
    tag(482,665,'示意　·　固定容积 10 L',g.sub,661,z=40)
    tag(1201,243,'给定同一组 p、V、T',mint,626,z=42)
    tag(1201,395,'n = pV / (ZRT)',gold,622,cue(2),59)
    tag(1201,550,'每摩尔越大，装得越少',ice,650,cue(3),43)

def adjust(n):
    a,b,o,d=colors()
    if n==15:
        tag(461,297,'p₂  V  Z₁  R  T',b,643,cue(1),57)
        tag(461,488,'p₁  V  Z₂  R  T',b,643,cue(1),57)
        line(147,392,792,392,g.sub,3)
        for X in (369,573,659):
            for y in (297,488):line(X-21,y+36,X+22,y-36,o,5,cue(3))
        tag(464,646,'同温、同体积，约去公因子',g.ink,715,cue(2),41)
        side('两个状态相除',4,-1)
    elif n==16:
        ratio=SECOND/FIRST
        for j,q in enumerate((b,o)):
            u=[1,1+(ratio-1)*cue(1,1.6)][j]
            y=292+184*j
            tag(144,y,'甲' if j==0 else '乙',q,102,z=34)
            bar(233,y-32,603,64,u/2,q)
            tag(384,y,'1 份',navy,209,z=40)
            if j:tag(675,y,'+ 88.46%',navy,236,cue(4),38)
        dash(534.5,205,534.5,550,g.ink)
        tag(483,638,'1.8846 − 1 ≈ 0.8846',b,713,cue(4),42)
        side('先算是几倍，再算多几成',2,-1)

def tables(n):
    for j in range(2):
        x=264+735*j
        q=mint if not j else gold
        bottle(x,610 if n==22 else 592,.79 if n==22 else .91,100+100*j,j,show=n==22,count=(20,38)[j])
        tag(x+295,233,'甲瓶' if not j else '乙瓶',q,310,z=44)
        tag(x+295,322,['100 bar','200 bar'][j],q,384,z=59)
        if n==22:
            tag(x+295,426,['Z₁ = 0.98','Z₂ = 1.04'][j],ice,385,z=44)
            tag(x+295,527,[f'{FIRST:.1f}',f'{SECOND:.1f}'][j]+' mol',q,387,cue(2+j,.36,.45),52)
        else:
            tag(x+295,427,'10 L　300 K',ice,386,z=47)
            tag(x+295,529,'同组成空气',g.sub,352,z=38)
    if n==1:
        if cue(3)>.05:
            for j in range(2):
                line(387+j*735,376,727+j*735,376,[mint,gold][j],4,cue(3))
        tag(800,675,'绝对压强翻倍，瓶内气量也翻倍吗？',gold,1396,1,53)
    elif n==3:
        tag(800,671,'先把温度和体积排齐',mint,1416,1,48)
        tag(800,737,'同温　同容积　比较总物质的量',g.sub,1358,cue(2),39)
    else:
        tag(800,172,'10 L　·　300 K　·　绝压　·　Z 为练习值',ice,1381,z=39)
        tag(800,676,'两瓶之比约 1.88　·　这次没翻倍',gold,1345,cue(4),50)
        tag(800,735,'乙瓶的 Z 更大',mint,1093,cue(-1),40)


def units():
    bottle(288,660,1.02,100,0)
    tag(651,255,'甲瓶　·　理想估计',mint,476,z=44)
    tag(651,405,'100 bar',ice,421,z=62)
    tag(651,545,'10 L',ice,421,z=62)
    tag(1221,255,'pV　能量单位',gold,622,z=43)
    tag(1221,405,'10⁷ Pa',mint,541,cue(2,.28,.27),51)
    tag(1221,545,'0.010 m³',mint,541,cue(3,.28,.27),51)
    tag(928,684,'pV = 100 000 J',gold,933,cue(4,.28,.28),59)


def ideal_line():
    xy=graph(186,593,650,368,[(x,x)for x in (0,100,200)],[(x,x)for x in (0,40,80)],
             '','',0,220,0,100,fs=35)
    tag(342,163,'物质的量 / mol',ice,520,z=39)
    tag(539,693,'绝对压强 / bar',ice,584,z=39)
    line(*xy(0,0),*xy(220,m.amount(220,1)),gray,4,.7)
    tag(1203,212,'理想气体　300 K',mint,590,z=43)
    tag(1203,326,'n = pV / (RT)',ice,636,z=54)
    for j in range(2):
        p=100+100*j
        q=mint if not j else gold
        if not j or cue(3)>.02:
            guides(xy,p,m.amount(p,1),q)
            tag(1203,482+117*j,['甲','乙'][j]+f'　{m.amount(p,1):.1f} mol',q,607,z=54)


def heights(n):
    z=.98 if n!=10 else .98+.06*cue(3,.52,.55)
    stop=cue(-1,1.4,.15) if n==8 else 1.
    tag(478,171,'同温同压　·　各 1 mol' if stop>.99 else '等截面　·　各 1 mol　·　调至同温同压',mint,886,z=43)
    for j in range(2):
        x=167+390*j
        top=piston(x,596,201,327,mix((.988,.95)[j],.86*(1 if j else z),stop),16)
        bracket(x-41,590,x-41,top,blue if j else gold)
        tag(x+100,675,'理想' if j else '真实',blue if j else gold,264,z=45)
    dash(109,590-321*.86,809,590-321*.86,gray,3)
    if n==10:
        tag(1210,246,'假设练习',mint,479,z=43)
        tag(1210,365,f'Z = {z:.2f}',gold,628,z=63)
        tag(1210,486,'比理想值少 2%' if z<1 else '比理想值多 4%',ice,620,1 if z in (.98,1.04) else 0,47)
        tag(1210,628,'每摩尔占的体积',gray,626,z=41)
    else:
        tag(1210,248,'换成等截面活塞筒',mint,648,z=43)
        tag(1210,379,'只比高度',gold,620,cue(2),58)
        if n==8:tag(1210,540,'实际体积与理想体积',ice,637,cue(3),42)
        else:
            tag(1210,501,'Z = Vₘ ÷ (RT / p)',ice,633,cue(3),47)
            tag(1210,635,'单位约去，Z 无量纲',gray,621,cue(-2),40)


def endpoints(n):
    change=cue(2,1.69) if n==17 else float(n==18)
    z=mix(m.Z2,m.Z1,change)
    v=m.amount(200,z)
    xy=graph(178,594,667,368,[(x,x)for x in (100,150,200)],[(x,x)for x in (40,60,80)],
             '','',90,214,36,89,fs=32)
    tag(363,168,'物质的量 / mol',ice,532,z=41)
    tag(544,690,'绝对压强 / bar',ice,584,z=41)
    dash(*xy(100,FIRST),*xy(200,2*FIRST),gray,4,.85)
    if change<.98:
        curve(xy,lambda p:m.state(clamp((p-100)/100),z)[2],100,200,mint,5)
    point(*xy(100,FIRST),mint)
    X,Y=xy(200,2*FIRST)
    dot(X,Y,15,gray,3)
    point(*xy(200,v),gold,8)
    tag(354,275,'虚线　同一 Z',gray,328,z=38)
    tag(1184,195,'假设值　·　10 L　300 K',mint,667,z=39)
    tag(1201,298,f'Z₁ = 0.98　Z₂ = {z:.3f}',ice,637,z=42)
    if n==18:
        tag(975,476,'2  ×',ice,186,z=58)
        tag(1199,421,'0.98',mint,221,cue(2),52)
        line(1082,476,1316,476,ice,3,cue(2))
        tag(1199,529,'0.98',gold,221,cue(2),52)
        for y in (421,529):
            line(1134,y+32,1264,y-32,ice,5,cue(3,.6,-1.28))
        tag(1421,476,'= 2',gold,172,cue(3,.45,-1.8),58)
        tag(1204,657,'同温、同容积，储量翻倍',mint,697,cue(5),45)
        return
    tag(1201,411,f'两份甲　{2*FIRST:.1f} mol',gray,658,z=48)
    tag(1201,523,f'乙　{v:.1f} mol',gold,647,z=58)
    if n==14:tag(1201,645,'还差 4.7 mol',gold,634,cue(3),46)
    elif change>.99:tag(1201,645,'两端相同，正好两倍',mint,644,z=44)
    tag(799,748,'中间的 Z 按直线插值，仅作练习',g.sub,1236,z=36)


def corresponding():
    tag(800,165,'换成纯气体　·　各除以自己的临界量',ice,1392,z=48)
    f=cue(3,.62);u=cue(4,.62)
    for j,q in enumerate((mint,gold)):
        x=436+j*723
        tag(x,262,['氮气','甲烷'][j],q,533,z=46)
        tag(x,342,['5.10 ÷ 3.40','6.90 ÷ 4.60'][j] if f>.02 else ['5.10 MPa','6.90 MPa'][j],ice,596,z=48)
        tag(x,424,['189 ÷ 126','285.9 ÷ 190.6'][j] if u>.02 else ['189 K','285.9 K'][j],ice,612,z=48)
    tag(800,342,'p ÷ pc' if f>.02 else 'p',blue,268,z=41)
    tag(800,424,'T ÷ Tc' if u>.02 else 'T',blue,268,z=41)
    tag(800,706,'临界量取约数　·　MPa 与 K　·　NIST',g.sub,1334,1-cue(7),36)
    f=cue(5,1.47)
    tag(800,524,'pᵣ = 1.50　　Tᵣ = 1.50',ice,1014,u,45)

    for j,q in enumerate((mint,gold)):
        x=800+(-1 if j==0 else 1)*361*(1-f)
        dot(x,601,[26,13][j],q,6 if j==0 else 0)
    tag(800,705,'对比状态定律　·　此时 Z 往往接近',gold,1406,cue(7),48)


def chart():
    small=cue(-4,.35)>.5
    xmax=.4 if small else 4
    ymin=.90 if small else .50
    ticks=(0,.1,.2,.3,.4) if small else (0,1,1.5,2,3,4)
    levels=(.90,.94,.98,1.) if small else (.6,.8,1.)
    xy=graph(182,622,792,365,[(x,x) for x in ticks],[(x,f'{x:.2f}') for x in levels],
             '','',0,xmax,ymin,1.02 if small else 1.04,fs=35)
    tag(266,178,'Z',ice,297,z=50)
    tag(607,720,'对比压强　pᵣ',ice,555,z=42)
    tag(1198,171,'范德华模型　·　纯气体',mint,701,z=42)
    for j,(t,q) in enumerate(((1.2,blue),(1.5,gold),(2.,mint))):
        curve(xy,lambda x:scaled.reduced_z(x,t),0,xmax,q,6 if j==1 else 4)
        tag(1259,262+67*j,f'Tᵣ = {t:.2f}',q,457,z=41)
    p=round(mix(.34,.2,during(-4,-3)),2) if small else 1.5
    z=scaled.reduced_z(p,1.5)
    x,y=xy(p,z)
    if cue(2)>.01:
        dash(x,622,x,y,gold,4)
        dot(x,622,8,gold)
    if cue(3)>.01:
        point(x,y,gold)
    if cue(4)>.01:
        dash(182,y,x,y,gold,4)
        tag(1253,506,f'pᵣ = {p:.2f}',ice,525,z=46)
        tag(1253,599,f'Z ≈ {z:.3f}' if small else 'Z ≈ 0.84',gold,602,z=56)
    if small:tag(1207,716,'放大低压端' if cue(-2)<.05 else '空气是混合物，另查',gray,693,z=42)

def signpost():
    if cue(3)>.08:
        box(852,198,670,477,PAPER,20)
        tag(1187,284,'§ 1.10　压缩因子图',TEAL,598,z=52)
        tag(1187,391,'第 58–59 页',navy,569,z=43)
        for j,w in enumerate((521,490,530,372)):
            line(926,477+39*j,926+w,477+39*j,'aaa596',7,.76)
        for j in range(2):
            x=245+358*j
            bottle(x,561,.79,100+100*j,j)
            tag(x,642,['100 bar','200 bar'][j],[mint,gold][j],277,z=47)
        tag(429,166,'同组成空气　300 K',ice,705,z=47)
    else:tables(3)


def corrected(n):
    j=n-12
    z=(m.Z1,m.Z2)[j]
    p=(1+j)*100
    first=m.amount(p,1);end=m.amount(p,z)
    lo,hi=[(39.5,41.5),(76,81)][j]
    y=452
    for k in range(11):
        x=174+k*66
        line(x,y,x,y-24,gray,3)
        if k%5==0:tag(x,y+46,f'{mix(lo,hi,k/10):.1f}',gray,160,z=35)
    line(174,y,834,y,gray,3)
    t=cue(3,1.04,.98)
    a=174+660*(first-lo)/(hi-lo)
    b=174+660*(end-lo)/(hi-lo)
    point(a,y,blue,13)
    if t>.02:
        line(a,y-50,mix(a,b,t),y-50,gold,5)
    if t>.98:
        point(b,y,gold,13)
    tag(510,254,f'{first:.1f} ÷ {z:.2f}',ice,720,z=66)
    tag(510,608,'蓝点　理想值　·　金点　修正值' if t>.98 else '蓝点　理想值',gray,834,z=39)
    tag(510,704,'用未舍入值计算，单位 mol',gray,752,z=38)
    tag(1231,211,'练习　·　'+['甲瓶','乙瓶'][j],mint,565,z=48)
    tag(1231,348,f'{p} bar　Z = {z:.2f}',ice,582,z=47)
    tag(1231,496,f'约 {end:.1f} mol',gold,595,cue(3,.27,0),61)
    tag(1231,631,'修正后更多' if not j else '修正后更少',mint,599,cue(-1),43)


def scene(n):
    if n in (1,22):tables(n)
    elif n==2 and g.T<1.12:tables(1)
    elif n==3:signpost()
    elif n==5:units()
    elif n==6:ideal_line()
    elif n in (8,9,10):heights(n)
    elif n in (12,13):corrected(n)
    elif n in (14,17,18):endpoints(n)
    elif n==19:corresponding()
    elif n==20:chart()
    elif n==23:
        closing()
        tag(472,261,'下一集　§1.11　分子间作用力',mint,800,z=43)
        tag(468,396,'拉远一点',ice,744,cue(2),62)
        tag(468,514,'还拉得住吗？',gold,769,cue(2),62)
        endline()
    elif n in (2,4,7,21):pair(n)
    elif n==11:volumes(n)
    else:adjust(n)


def closing():
    d=84+119*during(1,3)
    for j,q in enumerate((mint,gold)):
        x=1192+[-1,1][j]*d
        g.ball(x,362,49,q)
        X=x+(-1 if j else 1)*58
        arr(X,362,X+(-1 if j else 1)*(23+34*(1-during(1,3))),362,q,4)
    line(929,514,1475,514,gray,5)
    path([(934+i*5.5,491-53*exp(-((i-50)/10)**2)) for i in range(99)],GLASS,6)
    dot(1209,480,27,gold)

def poster():
    for j in range(2):
        x=1020+293*j
        bottle(x,720,1.03,100+100*j,j)
        tag(x,792,str(100+j*100)+' bar',mint if not j else gold,260,z=36)


def frame(row,t,burn=True):
    n=row['id']
    return g.compose(row,t,TITLES[n-1],lambda:scene(n),paper=False,burn=burn)

if __name__=='__main__':
    g.main(TITLES,frame)
