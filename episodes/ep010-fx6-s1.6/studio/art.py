"""Episode 010 · original vector animation. Run from the episode folder."""
from pathlib import Path
import sys
from math import atan2, cos, exp, floor, hypot, log, pi, sin, sqrt

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from gasboard import *
import model as m

PAPER_SHOTS = set()


def jitter(u):
    """One signal for the digital reading and the magnified trace."""
    return .042*sin(32*u)*(1-ease(u*1.5))


def phone(x,y,scale,p,history=0):
    local(x,y,scale)
    body=grad(-135,-185,126,199,'8fb3ba','3b5b76','d6ebed','719ca8')
    box(-136,-221,272,450,body,40)
    box(-132,-217,264,442,'071725',36)
    box(-121,-206,242,420,grad(-107,-190,111,232,'173747','1a5365','153744'),31)
    box(-41,-191,82,15,'071725',8)
    dot(24,-184,4,'36556c')
    box(-142,-84,6,52,'94c0c2',3)
    box(-142,-19,6,52,'94c0c2',3)
    tag(0,-127,'当地气压',mint,205,z=25)
    number(0,-52,f'{p:.2f}',q=ice,size=54,w=212)
    tag(0,0,'kPa',gray,177,z=28)
    # High pressure is up. The same pressure drives the number and the marker.
    for i,label in enumerate(['101.30','100.95','100.90']):
        v=[m.P0,m.P1,m.P1-.05][i]
        y=48+240*(m.P0-v)
        if i==1:continue
        tag(42,y,label,gray,144,z=23)
        line(-94,y,-34,y,gray,2,.8)
    h=48+240*(m.P0-p)
    line(-66,144,-66,48,gray,3,.55)
    point(-66,h,gold,8)


    line(-36,191,36,191,ice,4)
    g.c.restore()

def building(x,y,w,h,z,annotate=0,air=False,down=False):
    """Cutaway elevation with ten intervals and eleven landings."""
    a,b,o,d=colors()
    local(x,y,w/310)
    ht=h*310/w
    step=ht/10
    box(-155,-ht-43,310,ht+59,'416476',7)
    box(-124,-ht-79,88,45,'4f7384',6)
    line(-65,-ht-78,-65,-ht-104,gray,4)
    dot(-65,-ht-105,5,red)
    for i in range(11):
        yy=-i*step
        line(-151,yy,151,yy,gray,2.3)
        for j in (-1,1):
            for k in (0,1):
                X=j*(89+35*k)
                box(X-13,yy-step*.71,26,step*.52,gold if (i*21+j*k)%5==0 else '0a2535',3,a=.84)
                line(X,yy-step*.65,X,yy-step*.22,'436278',2)
        if annotate:
            line(157,yy,183,yy,g.sub,3)
            if i%5==0:tag(233,yy,str(3*i)+' m',g.ink,120,z=25)
            if i<10 and i<10*z:
                box(161,yy-step+5,17,step-10,o,4)
    box(-53,-ht-40,106,ht+42,'092133',4)
    if air:
        gas(-49,-ht-36,98,ht+33,46,scale=.59)
        line(-54,-ht,-54,0,b,4)
        line(54,-ht,54,0,b,4)
    else:
        Y=-ht*z
        line(0,-ht-35,0,Y-20,g.sub,4)
        box(-46,Y-step*.9,92,step*.85,b,4)
        line(0,Y-step*.89,0,Y-2,navy,3)
        if not annotate:
            arr(207,-ht*(.77 if down else .28),207,-ht*(.28 if down else .77),o,6)
    g.c.restore()

def city(x,y,w,h):
    for j in range(11):
        X=x-w*.5+j*w*.093
        height=h*(.23+((j*47)%139)/193)
        Y=y-height
        box(X,Y,w*.087,height,'22536b',2,a=.64)
        if j in (2,7,9):
            line(X+w*.042,Y,X+w*.042,Y-48,gray,2,.57)
        for i in range(1,int(height//21)):
            for k in range(2):
                if (i*3+j*5-k)%9<4:box(X+9+k*w*.037,Y+21*i,9,8,'d5e5d0',a=.54)
    line(x-w*.53,y,x+w*.58,y,gray,3)

def ledger(n):
    # A single phone with a time-stamped memory, never two instruments.
    local(475,404 if n==23 else 428,.88 if n==23 else 1)
    box(-361,-271,722,544,'82a7b5',47)
    box(-353,-263,706,528,'081c2d',41)
    box(-78,-248,156,14,navy,7)
    tag(0,-184,'气压记录　/　kPa',ice,579,z=40)
    vals=[('大堂',m.P0,mint),('楼上',m.P1,gold)]
    if n in (21,22):vals.append(('回大堂',m.P0 if n==22 else None,GRAPE))
    for j,(where,p,q) in enumerate(vals):
        y=-89+j*110
        if j==1 and n==2:p+=jitter(during(1,-3))
        tag(-190,y,where,q,250,z=49)
        tag(143,y,'？' if p is None else f'{p:.2f}',q,311,z=59)
        line(-290,y+49,282,y+49,gray,2,.33)
    if len(vals)<3:
        label='上升了几层？'
        if n>=2 and (n!=2 or cue(-2)>.02):label='−0.35 kPa　=　−350 Pa'
        if n==2 and cue(-2)<.02:label='等读数稳定'
        if n==23:label='约 29.6 m　·　十段层高'
        tag(0,151,label,ice,631,z=46)
    line(-58,233,58,233,gray,5)
    g.c.restore()


def lift(n):
    a,b,o,d=colors()
    if n<4:
        ledger(n)
        if n==1:
            z=during(1,-2)
            box(988,197,160,443,navy,4)
            line(1006,197,1006,640,gray,3)
            line(1130,197,1130,640,gray,3)
            y=536-308*z
            box(1017,y,102,79,b,6)
            for j in range(2):box(1025+j*45,y+8,42,63,'194453',2)
            arr(1191,543,1191,292,gold,6)
            tag(1369,353,'上升',gold,278,z=50)
            tag(1371,470,'几层？',ice,319,z=51)
        elif n==2:
            tag(1201,230,'门刚开，先别记',ice,611,z=42)
            x=951
            for j in range(3):
                line(x,336+75*j,x+491,336+75*j,g.sub,2,.34)
            tag(1199,289,'中线 100.95 kPa',gray,550,z=33)
            def y(u):return 411-1720*jitter(u)
            u=during(1,-3)
            path([(x+491*u*i/109,y(u*i/109))for i in range(110)],mint,5)
            point(x+491*u,y(u),gold,10)
            tag(1201,594,'稳定在 100.95 kPa',mint,619,cue(-3),42)
            tag(1201,691,'示意　·　放大末位波动',gray,637,z=34)
        elif cue(-2)<.01:
            tag(1205,229,'每段层高　3 m',ice,601,z=46)
            for j,k in enumerate((1,10,100)):
                y=359+j*111
                dot(1008,y,18,mint,3)
                if cue(-3)<.03:dot(1008,y,25,mint,3,.46+.42*cos(2.7*g.T-j*1.6))
                tag(1237,y,str(k)+' 段',gold,390,z=51)
        else:
            box(937,204,537,435,'fff2d4',16)
            tag(1204,282,'§1.6　第 37 页',navy,475,z=46)
            tag(1204,399,'气体分子在重力场',navy,487,z=44)
            tag(1204,464,'中的分布',navy,492,z=44)
            tag(1204,563,'图 1.12',navy,479,z=45)
        return
    if n==4:
        city(433,692,641,349)
        building(417,677,319,366,0,False,True)
        arr(157,649,157,232,mint,4)
        tag(166,188,'h',mint,136,z=41)
        arr(712,264,712,616,gold,4)
        tag(711,205,'g',gold,121,z=45)
        tag(1213,231,'连通的空气柱',mint,601,z=50)
        tag(1213,371,'等温　293 K',ice,630,cue(2),51)
        tag(1213,500,'静止　·　成分不变',ice,649,cue(-2),43)
        tag(1213,646,'理想气体',gold,578,cue(-1),48)
        return
    z=1-during(2,3)
    city(436,693,653,391)
    building(332,668,298,382,z,down=True)
    phone(684,474,.91,m.pressure(z*m.height()),z)
    tag(1208,246,'下楼　·　把起终点调过来',mint,657,z=40)
    tag(1208,380,'ln(100.95 / 101.30)',ice,642,cue(2),46)
    tag(1208,510,'Δh ≈ −29.6 m',gold,623,cue(4,.32,.38),54)
    tag(1208,635,'负号表示向下',gray,550,cue(-1),41)


def forces(n):
    a,b,o,d=colors()
    # The slice stays in its column. Same scale for all three force arrows.
    box(186,211,245,425,b,9,a=.09)
    box(186,211,245,425,b,9,4)
    gas(193,217,229,410,37,r=5,scale=.53)
    y=399
    box(186,y-23,245,46,b,4,a=.49)
    for j in (-1,1):
        line(186,y+23*j,431,y+23*j,b,4)
        dash(431,y+23*j,684,y+49*j,gray,3,.89)
    arr(108,638,108,218,ice,4)
    tag(108,172,'h',ice,101,z=39)
    tag(301,695,'图 1.12　·　气柱',ice,457,z=39)
    tag(300,325,'h + dh',ice,225,z=37)
    tag(302,484,'h',ice,205,z=42)
    if n==7:
        u=cue(1,1.73)
        factor=1+u
    else:factor=1.
    w=232*factor
    x=687
    box(x,350,w,98,b,4,a=.14)
    box(x,350,w,98,b,5,3)
    gas(x+7,357,w-15,84,round(12*factor),r=5,scale=.49)
    if factor>1:dash(919,351,919,447,b,3)
    for j in range(1+int(factor>1.04)):
        v=1 if j==0 else factor-1
        cx=x+116 if j==0 else x+232+116*v
        if n!=5 or cue(3)>.01:arr(cx-48*v,452+155*v,cx-48*v,452,a,6)
        if n!=5 or cue(4)>.01:arr(cx+31*v,346-107*v,cx+31*v,346,o,6)
        if n!=5 or cue(-1)>.01:arr(cx+31*v,388,cx+31*v,388+48*v,d,6)
    tag(851,177,'上面　p + dp',o,505,z=44)
    tag(823,666,'下面　p',a,474,z=44)
    if n==5:
        tag(1257,229,'底面积 A',ice,424,z=43)
        tag(1257,337,'薄层厚 dh',ice,449,z=43)
        tag(1257,457,'重量 ρg A dh',d,513,cue(-1),44)
        tag(1257,597,'力的长度为示意',gray,503,z=34)
    if n==6:
        tag(1256,222,'下托 = 上压 + 重量',ice,542,z=42)
        box(1038,295,434,22,a,4)
        box(1038,348,434*107/155,22,o,4,a=cue(2))
        box(1038+434*107/155,348,434*48/155,22,d,4,a=cue(2))
        tag(1256,444,'dp < 0',gold,482,cue(3),51)
        tag(1256,540,'−dp × A = ρg A dh',ice,566,cue(-2),42)
        tag(1256,655,'dp 为上面减下面',gray,524,cue(-1),38)
    if n==7:
        tag(1344,243,'面积及各力',ice,411,z=40)
        tag(1344,340,f'× {factor:.2f}',gold,400,z=50)
        tag(1344,512,'约去面积 A',ice,387,cue(3),40)
        tag(1344,635,'dp = −ρg dh',gold,454,cue(3),44)


def estimate(n):
    a,b,o,d=colors()
    if n==8:
        x,y,h=222,311,323
        box(x+91,y-108,h,h,b,3,2,.61)
        for i,j in ((0,0),(1,1),(0,1),(1,0)):
            X,Y=x+i*h,y+j*h
            line(X,Y,X+91,Y-108,b,3)
        box(x,y,h,h,b,4,a=.087)
        box(x,y,h,h,b,4,4)
        gas(x+5,y+5,h-10,h-10,31,scale=.52)
        tag(390,688,'1 m × 1 m × 1 m',b,428)
        tag(702,236,'293 K',a,225,cue(2))
        side('p = 101 300 Pa',3,-1,extra='空气 M ≈ 0.029 kg/mol')
        tag(705,599,'1.21 kg',o,312,cue(-1,.33,.37),43)
    elif n==9:
        for j in range(4):
            Y=632-139*j
            line(229,Y,503,Y,g.sub,2)
            tag(155,Y,str(j)+' m',g.ink,128,z=26)
            if j<3:
                box(247,Y-138,238,137,b,4,a=.12)
                gas(251,Y-135,230,130,13,scale=.44,r=4.7)
            if j in (1,3):
                tag(658,Y,f'−{m.G*m.density()*j:.1f} Pa',o,282,cue(4 if j==1 else 5),35)
        tag(419,699,'三米心算取 35 Pa',b,664,cue(5),40)
        side('底面积 1 m²',3,5)
        tag(1208,664,'1 m³　约重 11.8 N',b,678,cue(2,.33,.37),44)
    else:
        z=during(2,3) if n==10 else (m.height()/30)*cue(1,1.68)
        building(366,662,335,377,z,1)
        if n==17:
            bracket(723,662,723,662-377*z,o)
        side('刚才少了 350 Pa' if n==10 else '8 563 × 0.003 461',2 if n==17 else 3,3 if n==17 else -1)
        if n==17:tag(1209,650,'29.6 m ÷ 3 m ≈ 9.9',ice,587,cue(3),43)

def longview(n):
    a,b,o,d=colors()
    if n==11:
        for j,q in enumerate(('315572','28626d','154554')):
            pts=[(98+i*7.3,466+j*70-117*sin(i/17+j*.62)-43*sin(i/6+j*.3)) for i in range(101)]
            poly(pts+[(828,693),(98,693)],q)
        for j in (0,1):
            x=174+363*j
            y=496-270*j
            box(x,y,191,159,navy,9,a=.72)
            box(x,y,191,159,b,9,3)
            gas(x+6,y+7,179,145,27-14*j,r=4,scale=.48)
        tag(286,195,'相同的 1 m³',b,354,cue(3))
        tag(287,279,'同种气体　·　同温',ice,431,cue(2),37)
        tag(287,361,'撞墙次数随 n 减少',gold,445,cue(4),37)
        tag(1209,214,'293 K　·　相同体积',mint,652,z=45)
        tag(1209,347,'p = nkT',ice,643,cue(2),59)
        tag(1209,464,'n 是单位体积里的分子数',gray,668,cue(3),40)
        tag(1209,593,'p₂ / p₁ = n₂ / n₁',gold,677,cue(-3),48)
        tag(1209,702,'同一组成　·　也等于 ρ₂ / ρ₁',ice,693,cue(-1),36)
    elif n==12:
        for j in range(4):
            yy=636-j*133
            p=m.pressure(2000*j)
            tag(159,yy,str(j*2)+' km',g.sub,166,z=28)
            tag(681,yy,f'{p:.1f} kPa',b,292,z=34)
            line(276,yy,473,yy,a,3)
            if j<3:
                gas(277,yy-130,192,126,round(26*p/m.P0),scale=.43,r=4.5)
                tag(685,yy-66,f'−{p-m.pressure(2000*(j+1)):.1f} kPa',o,257,cue(1+j))
        tag(421,717,'每段高度 2 km',b,650,z=40)
        tag(1213,182,'293 K　·　等温模型',ice,688,z=44)
        for i in range(3):
            h=2000*i
            tag(1213,300+104*i,f'{2*i} → {2*i+2} km　× {m.pressure(h+2000)/m.pressure(h):.3f}',gold,664,cue(1+i),46)
        tag(1213,659,'每次还剩约 79%',ice,645,cue(-2),52)
    elif n in (13,14):
        wide=n==13
        maxh=6 if wide else 40
        minp,maxp=(0,112) if wide else (100.8,101.4)
        xy=graph(225,589,591,351,[(x,x) for x in ([0,2,4,6] if wide else [0,10,20,30,40])],
                 [(x,x) for x in ([0,50,100] if wide else [100.9,101.1,101.3])],
                 '高度 / km' if wide else '高度 / m','绝对气压 / kPa',0,maxh,minp,maxp,fs=31)
        f=lambda x:m.pressure(x*(1000 if wide else 1))
        curve(xy,f,0,maxh*(during(1,3) if wide else 1),b,5)
        if wide:
            for j in range(3):
                x=2*j
                u=cue(2+j,1.1)
                if u>.04:
                    dash(*xy(x,f(x)),*xy(x+2*u,f(x)),o)
                    line(*xy(x+2*u,f(x)),*xy(x+2*u,f(x+2*u)),o,5)
                    point(*xy(x,f(x)),o)
        else:
            h=m.height()*during(1,2)
            guides(xy,h,m.pressure(h),o,0,minp)
            tag(677,440,'100.95',gold,230,cue(-1),33)
            tag(648,256,'放大最前面 40 m',b,362,cue(2),26)
        side('每次上升 2 km' if wide else '反过来找高度差',2,-1)
        if not wide:tag(1201,660,'上楼　p₁ > p₂　·　Δh > 0',mint,659,cue(-2),39)
        if wide:tag(1210,651,'每段比值约 0.792',ice,656,cue(-2),43)
    elif n==15:
        for j,(q,s) in enumerate(((a,'8.314 × 293'),(b,'0.029 × 9.81'))):
            tag(443,329+j*163,s,q,584,cue(1+2*j),55)
        tag(458,209,'29 g/mol → 0.029 kg/mol',ice,760,cue(2),46)
        line(141,408,753,408,g.sub,3)
        tag(454,628,'J ÷ N = m',o,446,cue(4),42)
        side('长度 H',5,3)
    else:
        for j,v in enumerate([m.P0,m.P1]):
            tag(372,301+181*j,f'{v:.2f}',b,450,cue(1),57)
            tag(627,301+181*j,'kPa',g.sub,205)
            line(571,317+181*j,684,283+181*j,o,5,cue(2))
        line(194,390,722,390,g.sub,3)
        number(447,644,'1.003 467',q=a,size=53,appear=cue(3))
        side('单位相同再比',2,-1)

def airflow(n):
    a,b,o,d=colors()
    if n in (19,20):
        t=cue(4,.58,.61) if n==19 else 1
        phone(255,453,1.02,m.P1-.05*t,1)
        for k in range(3):
            y=568-144*k
            line(486,y,803,y,g.sub,2)
            tag(831,y,f'{3*k} m',g.ink,124,z=24)
        yy=568-48*m.height(m.P1,m.P1-.05*t)
        if n==20:
            dash(471,yy,787,yy,o,4)
            arr(591,558,591,yy+7,o,5)
        point(591,568,b,11)
        for k in range(4):
            u=k*pi/2+g.T*2.35
            local(552,224)
            g.c.rotate(u)
            ellipse(31,4,29,13,b)
            g.c.restore()
        dot(552,224,9,ice)
        if n==19:
            tag(1211,217,'换回楼上走廊',mint,608,z=49)
            tag(1211,342,'人还在原地',ice,610,cue(2),45)
            tag(1211,461,'气压额外下降 50 Pa',gold,629,cue(4),46)
            tag(1211,608,'手机以为你往哪儿走？',ice,662,cue(-1),47)
        else:
            side('把气压变动当成高度',1,-1)
    else:
        ledger(n)
        if n==21:
            tag(1222,243,'同一部手机',mint,601,z=51)
            tag(1222,376,'短时间内往返',ice,592,cue(2),49)
            tag(1222,513,'回到大堂会读到多少？',gold,637,cue(-3),46)
            tag(1222,652,'站稳　·　等数值稳定',gray,584,cue(-2),36)
        else:
            tag(1212,219,'首尾相差 0 Pa',mint,597,z=53)
            tag(1212,352,'若差得远，先查气流和天气',ice,638,cue(3),39)
            tag(1212,487,'上行约 29.6 m',gold,606,cue(-3),51)
            tag(1212,622,'约 10 段 3 m 的层高',ice,602,cue(-2),44)


def scene(n):
    if n in (1,2,3,4,18):lift(n)
    elif n<8:forces(n)
    elif n in (8,9,10,17):estimate(n)
    elif n<17:longview(n)
    else:airflow(n)

def closing():
    ledger(23)
    endline()
    if cue(-3)<.01:
        tag(1223,319,'293 K 等温静止　·　每层 3 m',mint,683,z=43)
        tag(1223,464,'约上了十层',gold,564,cue(2),59)
        return
    u=cue(-3,1.16)
    for j in range(4):
        path([(995+4.42*i,269+69*j+9*u*sin(i*.12+g.T+1.1*j)) for i in range(101)],mint,3,.48)
    for j in range(24):
        v=(max(0,g.T-g.playing[1][0])*.17+j*.149)%1
        x=994+461*v
        y=374+77*sin(3*v+j*1.7)
        dot(x,y,4+3*(j%3),gold,a=sin(v*pi))
    if g.T>=g.playing[-3][0]:
        local(1049,422)
        g.c.rotate(-.18)
        for q,r in [('df6b22',95),('ffb447',87),('fff3d0',79),('fb9a34',70)]:
            g.c.new_path()
            g.c.arc(0,0,r,0,pi)
            g.c.close_path()
            finish(q)
        for j in range(1,6):
            z=j*pi/6
            line(0,0,74*cos(z),74*sin(z),'fff3d0',3)
        dot(0,0,10,'fff3d0')
        g.c.restore()
    if u>.01:arr(1035,576,1035+381*u,576,mint,4)
    tag(1235,228,'隔 1 m　·　为什么要等？',ice,622,cue(-2),40)

def poster():
    city(1158,748,581,389)
    building(1072,729,308,402,.76)
    phone(1378,537,.98,m.P1,1)


def frame(row,t,burn=True):
    if row['id']==23:
        return g.compose(row,t,TITLES[-1],closing,paper=False,burn=burn)
    return compose(row,t,scene,PAPER_SHOTS,closing,burn)

if __name__=='__main__':
    g.main(TITLES,frame)
