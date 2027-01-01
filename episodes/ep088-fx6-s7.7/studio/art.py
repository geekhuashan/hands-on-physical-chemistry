"""Episode 088 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


from math import sin,cos,pi,exp,log

BACK88='18394f'
LIGHT88='a2bfcd'
OX88='f18c69'
SURF88='275a72'


def top88(s):
    tag(800,145,s,ice,1489,z=47)


def say88(x,y,s,q=ice,n=0,w=693,z=47):
    tag(x,y,s,q,w,cue(n,.38,.46),z)


def atom88(x,y,r,q,letter=''):
    dot(x,y,r,q)
    dot(x-.14*r,y-.19*r,.72*r,ice,0,.12)
    dot(x-.31*r,y-.51*r,.22*r,ice,0,.55)
    if letter:tag(x,y+2,letter,navy,1.7*r,z=round(.93*r))


def co88(x,y,s,dx,dy,turn=0,marked=False,names=False):
    with layer(x,y,s):
        orbit=182*cos(turn)
        for j in (-1,1):
            u,v=j*orbit-.375*dx,-.375*dy
            line(dx,dy,u,v,ice,10)
        for j in (-1,1):
            q=OX88 if j<0 or not marked else gold
            atom88(j*orbit-.375*dx,-.375*dy,45,q,'O' if names else '')
        atom88(dx,dy,48,mint,'C' if names else '')


def cup88(x,y):
    with layer(x,y):
        poly([(-152,-210),(-118,198),(118,198),(152,-210)],LIGHT88,8)
        poly([(-136,-119),(-108,191),(108,191),(136,-119)],SURF88)
        ellipse(0,-119,135,17,blue,4)
        ellipse(0,-210,152,22,LIGHT88,5)
        for j in range(12):
            v=(j*.38+g.T*.23)%1
            a=-89+((j*124)%171)+9*sin(v*6+j)
            b=162-271*v
            dot(a,b,7+11*v,ice,3,.85)
            dot(a-3,b-3,2,ice)
        dot(54,-41,42,gold,5)
        dot(41,-55,6,ice)


def cross88(x,y,r,q=ice):
    arr(x-r,y,x+r,y,q,4)
    arr(x,y+r,x,y-r,q,4)
    dot(x,y,9,ice)


def question88(end):
    top88('苏打水里的气泡　·　只看稀薄气相中的 CO₂')
    cup88(294,461)
    line(391,418,523,306,LIGHT88,3)
    line(391,418,523,551,LIGHT88,3)
    for j in range(2):
        x=778+479*j
        q=mint if not j else gold
        tag(x,239,['朝上弯','朝前弯'][j],q,414,z=47)
        u=63*sin(3.6*g.T)
        if not end:
            co88(x,349,.79,0 if not j else -.46*u,u if not j else -.36*u)
            with layer(opacity=cue(3 if not j else 4,.55,.42)):
                cross88(x,480,48)
                arr(x,480,x+41*j,480-41*(1-j),q,7)
        else:
            cross88(x,389,98)
            arr(x,389,x+79*j,389-79*(1-j),q,8)
        tag(x,555,['方向一','方向二'][j],q,422,z=41)
    if end:
        cross88(279,478,94,ice)
        say88(1017,637,'第一层　(1, 0) 和 (0, 1)',ice,5,999,49)
        say88(1025,729,'所有层　弯曲因子 ＝ 单份的平方',gold,-1,1010,45)
    else:
        say88(1017,637,'弯曲频率相同　·　小图沿轴看',ice,5,993,46)
        say88(1018,729,'总共多一份能量　·　几种拿法？',gold,-2,1021,47)


def s01():
    question88(False)


def s02():
    top88('从分子的一端看过去　·　横截面')
    cup88(333,452)
    with layer(opacity=cue(4,.6,.35)):
        cross88(318,469,94,ice)
    arr(530,448,770,448,gold,7)
    cross88(1118,439,197,ice)
    u=128*sin(3.5*g.T)
    atom88(1118+u,439,21,gold)
    atom88(1118,439-u,21,mint)
    tag(1114,704,'两条互相垂直的线',ice,747,z=46)


def s03():
    top88('一个分子有哪些可选状态？')
    box(839,226,663,489,PAPER,18)
    for j,s in enumerate(('上册　§7.7','分子的全配分函数','476–477 页')):
        tag(1170,337+133*j,s,navy if j!=1 else TEAL,626,z=54)
    for j,s in enumerate(['平动','转动','振动','电子','核自旋']):
        x=438
        y=270+99*j
        box(152,y-41,573,82,BACK88,12)
        tag(x,y,s,gold if j==2 else ice,516,z=46)
        if j==2:box(152,y-41,573,82,gold,12,4,cue(-2,.45,.29))


def s04():
    top88('沿直线排列　·　用相对质量 16、12、16')
    a=-47*sin((g.T-5.8)*2.38)*cue(4,.54,.2)
    dash(261,390,1339,390,LIGHT88,4)
    co88(800,390,1.93,0,a,names=True)
    for j in range(3):
        x=800+351*(j-1)
        q=mint if j==1 else OX88
        tag(x,634,['氧','碳','氧'][j],q,291,z=48)
    say88(809,708,'小幅横向位移　·　质心保持不动',ice,-1,1426,42)


def s05():
    top88('绕分子轴换一个平面　·　简谐近似')
    a=2*pi*g.T*.42
    t=pi/2*cue(1,2.27,.28)
    cross88(394,420,192)
    dx=151*sin(t)
    dy=-151*cos(t)
    line(394-dx,420-dy,394+dx,420+dy,gold,8)
    atom88(394+dx*cos(a),420+dy*cos(a),33,mint)
    tag(389,701,'沿轴看　·　旋转 90°',gold,656,z=43)
    for j,q in enumerate((mint,gold)):
        y=302+224*j
        line(776,y,1465,y,LIGHT88,3)
        with layer(opacity=cue(1+j,.64,.29)):
            poly([(778+4*i,y+61*sin(2*pi*i/76-a)) for i in range(173)],q,6)
    say88(1110,689,'同样的回复力常数　·　同频',ice,-1,762,45)


def s06():
    top88('横截面　·　斜向位移可以分解')
    x,y=508,547
    cross88(x,y,188)
    dx=244
    dy=-236
    with layer(opacity=cue(2,.58,.38)):
        arr(x,y,x+dx,y+dy,ice,7)
    with layer(opacity=cue(3,.61,.39)):
        arr(x,y,x+dx,y,gold,8)
        arr(x,y,x,y+dy,mint,8)
        dash(x+dx,y,x+dx,y+dy,gold,4)
        dash(x,y+dy,x+dx,y+dy,mint,4)
    say88(1150,312,'朝前分量',gold,3,625,51)
    say88(1150,438,'朝上分量',mint,3,625,51)
    say88(1151,574,'没有第三个独立方向',ice,-1,684,48)


def s07():
    top88('二氧化碳　·　直线型三原子分子')
    for j in range(9):
        q=mint if j<3 else blue if j<5 else gold
        x=196+151*j
        ball=q if (j<5 and cue(5)>.38) or (j>=5 and cue(-1)>.2) else LIGHT88
        atom88(x,314,38,ball)
    for j,(x,w,q,s) in enumerate([(348,429,mint,'平动 3'),(723,277,blue,'转动 2'),(1176,566,gold,'振动 4')]):
        with layer(opacity=cue(5 if j<2 else -1,.48+.37*(j==1),.39)):
            box(x-w/2,250,w,130,q,14,4)
            tag(x,452,s,q,w,z=48)
    tag(798,589,'3 个原子　×　每个 3 个坐标',ice,1386,1-cue(5,.48,.31),z=51)
    say88(798,589,'3 × 3 − 3 − 2 ＝ 4',ice,-1,1369,56)
    say88(798,703,'两种伸缩　·　两种弯曲',gold,-1,1367,48)


def grid88(level,show,x=266,y=638,step=116,ratio=None):
    X=lambda i:x+i*step
    Y=lambda j:y-j*step
    arr(x-19,y,X(3.7),y,ice,4)
    arr(x,y+16,x,Y(3.7),ice,4)
    for i in range(4):
        for j in range(4):
            dot(X(i),Y(j),8,LIGHT88)
        tag(X(i),y+57,str(i),ice,67,z=38)
        tag(x-73,Y(i),str(i),ice,69,z=38)
    tag(x+step*1.7,y+104,'方向一　量子数',ice,615,z=39)
    tag(x-120,y-3.7*step,'方向二',ice,185,z=39)
    if ratio is not None:
        for j in range(4):
            for i in range(4):
                dot(X(i),Y(j),5+27*ratio**((i+j)/2),mint if j==0 else gold)
    if level<0:return
    if level and show>=level+1 and (level!=2 or cue(6,.31,.35)>.2):
        line(X(level),Y(0),X(0),Y(level),gold,6)
    order=m.sites(level)
    if level==2:order=[order[0],order[2],order[1]]
    for i,j in order[:show]:
        dot(X(i),Y(j),19,gold)
        dot(X(i),Y(j),9,navy)


def s08():
    top88('弯曲　·　总激发能从振动基态算起')
    grid88(0,1)
    say88(1133,331,'两个方向　两套编号',ice,2,715,47)
    say88(1133,461,'每份能量　hν',mint,3,753,52)
    say88(1134,601,'(0, 0)　激发能为零',gold,-1,748,46)


def s09():
    top88('总激发能　hν　·　每份相同')
    num=int(cue(2,.35,.37)>.16)+int(cue(3,.35,.37)>.16)
    grid88(1,num)
    say88(1134,314,'(1, 0)　向右一格',gold,2)
    say88(1134,428,'(0, 1)　向上一格',gold,3)
    say88(1134,564,'1 份能量　2 个状态',ice,-2,705,49)
    say88(1134,684,'二重简并',mint,-1,649,57)


def s10():
    top88('总激发能　2hν　·　有几种分法？')
    count=sum(int(cue(i,.35,.37)>.19) for i in (2,3,5))
    grid88(2,count)
    for j,n in enumerate((2,3,5)):
        say88(1120,285+110*j,['(2, 0)','(0, 2)','(1, 1)'][j],gold,n,618,50)
    say88(1124,665,'2 份能量　3 个状态',mint,-1,724,51)


def s11():
    top88('先只取一个弯曲方向　·　基态能量取零')
    for i in range(4):
        x=265+350*i
        v=cue(2,.5+i*.47,.38) if i else 1
        with layer(opacity=v):
            tag(x,290,['1','r','r²','r³'][i],gold,223,z=61)
            dot(x,396,17,gold)
            if i:arr(x-290,396,x-39,396,mint,5)
            if i:tag(x-178,343,'× r',ice,201,z=39)
    say88(800,522,'相邻权重比　r ＝ exp[−hν / (kT)]',ice,3,1437,49)
    say88(798,645,'单份因子　q单 ＝ 1 ＋ r ＋ r² ＋ … ＝ 1 / (1 − r)',gold,-2,1434,48)
    say88(797,735,'ν 是弯曲频率　·　k 是玻尔兹曼常数',ice,-1,1450,40)

def s12():
    top88('两个弯曲方向独立　·　各行的权重和')
    for j in range(3):
        y=550-j*125
        with layer(opacity=1 if not j else cue(j,.84,.22)):
            for i in range(4):
                x=231+185*i
                box(x-71,y-43,142,86,BACK88,7)
                tag(x,y,['1','r','r²','r³','r⁴','r⁵'][i+j],mint if j==0 else gold,119,z=47)
            tag(926,y,'…',ice,131,z=47)
            tag(1222,y,['行和　q单','行和　rq单','行和　r²q单'][j],ice,469,z=45)
    a=cue(3,.56,.43)*(1-cue(-2,.48,.06))
    with layer(opacity=a):
        for yy in (425,550):
            box(153,yy-49,156,98,ice,8,4)
        arr(107,544,107,428,mint,5)
        tag(106,380,'× r',mint,114,z=40)
    say88(829,686,'所有行　q单 × (1 ＋ r ＋ r² ＋ …) ＝ q单²',gold,-1,1474,52)


def counts88(warm):
    t=300 if not warm else round(300+300*cue(1,1.65,.24))
    a,b,c,_,_=m.bend(t)
    top88('简谐弯曲　·　取 hν / k ≈ 960 K　·　基态记零')
    grid88(-1,0,252,601,103,a)
    tag(1165,250,f'气温　{t} K',ice,684,z=50)
    say88(1165,358,f'公比　{a:.5f}',ice,1 if warm else 4,656,49)
    say88(1165,460,f'单份　{b:.5f}',mint,1 if warm else 5,656,53)
    say88(1165,571,f'两份　{c:.5f}',gold,1 if warm else -2,656,53)
    if warm:say88(1166,681,f'补乘　{b:.4f}',mint,-1,644,46)
    else:tag(1163,676,'同一斜线上权重相同',ice,746,z=41)
    tag(432,747,'只画四行四列　·　比大小',ice,798,z=38)


def s13():
    counts88(False)


def s14():
    counts88(True)


def s15():
    top88('稀薄气相　·　先取一个 CO₂ 分子')
    x=455+140*sin(1.22*g.T)
    y=448+92*sin(g.T*.77)
    box(120,217,674,492,SURF88,21,6)
    with layer(x,y,.62,turn=max(0,g.T-4.2)*.84):
        co88(0,0,.89,0,54*sin(3.8*g.T)*cue(4,.48,.31))
    for j,(s,u) in enumerate(zip(('平动','转动','振动','电子','核自旋'),('qₜ','qᵣ','qᵥ','qₑ','qₙ'))):
        v=cue([2,3,4,-2,-2][j],.56,.33)
        with layer(opacity=v):
            box(926,228+103*j,530,86,BACK88,13)
            tag(1081,271+103*j,s,ice,304,z=46)
            tag(1333,271+103*j,u,gold,197,z=52)


def s16():
    top88('两项独立　·　能量相加　·　权重相乘')
    tag(411,249,'两个二态因子的权重',ice,646,z=46)
    for k in range(2):
        tag(401,389+136*k,['第一项　1、0.5','第二项　1、0.25'][k],[mint,gold][k],691,z=50)
    for i in range(4):
        x=1035+267*(i%2)
        y=311+146*(i//2)
        with layer(opacity=cue(2,.53+.42*i,.17)):
            box(x-126,y-54,252,108,BACK88,10)
            tag(x,y,['1','0.5','0.25','0.125'][i],ice,214,z=50)
    say88(1164,580,'1.5 × 1.25 ＝ 1.875',gold,-2,692,42)
    say88(805,702,'q全 ＝ qₜ × qᵣ × qᵥ × qₑ × qₙ',ice,-1,1424,53)


def s17():
    top88('相同的两个氧原子　·　刚性线性转子')
    theta=pi*cue(4,1.2,.08)
    for j,x in enumerate((441,1156)):
        tag(x,222,['加标记','去标记'][j],ice,646,z=49)
        with layer(x,442,1,turn=theta):
            co88(0,0,.69,0,0,marked=not j)
        say88(x,668,['看似两种','实际一种'][j],gold if not j else mint,-2,618,49)


def s18():
    top88('转动用高温近似　·　弯曲为两个独立模式')
    tag(441,252,'转动',ice,628,z=49)
    tag(1158,252,'弯曲',ice,628,z=49)
    co88(444,394,.93,0,0)
    for i in range(2):
        for j in range(2):
            dot(1088+i*144,452-j*115,21,gold if i+j==1 else mint)
    say88(446,545,'对称数 σ ＝ 2',mint,2,616,47)
    say88(1158,545,'两个因子　q单 × q单',gold,3,681,47)
    say88(794,694,'振动全项 ＝ 对称伸缩 × q单² × 反对称伸缩',ice,-1,1473,46)


def s19():
    top88('N 个相同分子　·　独立近似　·　单分子全因子 q')
    a=cue(-2,1.92,.54)
    for j,x in enumerate((438,1152)):
        tag(x,252,['定域　·　按格子区分','稀薄气体　·　相同分子'][j],ice,679,z=44)
        if j:
            box(x-308,314,616,213,LIGHT88,18,4)
            for i in range(2):
                co88(x+(2*i-1)*154*cos(pi*a),419+(2*i-1)*61*sin(pi*a),.44,0,0)
        else:
            for i in range(2):
                u=x+(2*i-1)*155
                box(u-141,314,282,213,LIGHT88,15,4)
                co88(u,420,.44,0,0)
    say88(439,623,'Q ＝ qᴺ',mint,2,563,57)
    say88(1154,623,'Q ≈ qᴺ / N!',gold,-1,637,57)
    say88(798,729,'右图按经典极限计　·　交换粒子不添一种状态',ice,-1,1482,42)


def s20():
    question88(True)


def s21():
    top88('下一集　·　反应前后如何选能量零点？')
    line(143,273,1443,273,SOFT88,4,cue(4,.57,.22))
    say88(785,222,'共同参考',ice,4,721,42)
    for j,q in enumerate((mint,gold)):
        x=432+718*j
        y=423+j*84
        pts=[]
        for i in range(171):
            r=1.2+i*.015
            a=(1-exp(-2*(r-1.58)))**2
            pts.append((x-226+2.89*i,y-(y-273)*a))
        poly(pts,q,6)
        with layer(opacity=cue(2,.58,.49)):
            line(x-221,y-41,x+39,y-41,q,5)
            tag(x+191,y-43,'基态',q,212,z=42)
        with layer(opacity=cue(5,.55,.46)):
            arr(x+51,275,x+51,y-41,ice,5)
        tag(x,590,['反应前','反应后'][j],q,564,z=44)
    closing_note()


SOFT88='a2bfcd'


def poster():
    co88(1176,316,1.16,0,-62,names=True)
    cross88(1173,565,113)
    dot(1173,483,17,mint)
    dot(1256,565,17,gold)
    tag(1164,757,'同频　·　两个方向',ice,748,z=51)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
