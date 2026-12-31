"""Episode 009 · original vector animation. Run from the episode folder."""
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


def rulers(x,y,w,space,square=False,focus=0,n=0):
    a,b,o,d=colors()
    for j in range(2):
        yy=y+space*j
        line(x,yy,x+w,yy,[a,b][j],3)
        tag(x-51,yy,'E' if j else 'v',[b,a][j],85,z=32)
        if square:
            for k in range(1+(9 if j else 3)):
                X=x+w*k/(9 if j else 3)
                line(X,yy,X,yy-18,g.sub,2)
        if n==6:
            for val in ([0,2,4,6,8,10] if j else [0,300,600]):
                X=x+w*val/(m.energy(700) if j else 700)
                line(X,yy,X,yy-13,g.sub,2)
                tag(X,yy+43,str(val),g.sub,86,z=32)
    if n==6:
        for j,p in enumerate((300,600)):
            t=cue(1+2*j,.39,.41)
            q=[a,b][j]
            for k in (p-5,p+5):
                X=x+w*k/700
                XX=x+w*m.energy(k)/m.energy(700)
                line(X,y-33,X,y,q,3,t)
                dash(X,y+7,XX,y+space-9,q,2,cue(-1))
                line(XX,y+space-31,XX,y+space,q,3,cue(-1))
        tag(x+w-60,y-58,'m/s',a)
        for j,q in enumerate((a,b)):
            tag(x+135+j*326,653,['295–305','595–605'][j],q,326,cue(1+2*j),40)
        tag(x+w-60,y+space-58,'zJ',b)
        return
    values=[0,1/3,2/3,1] if square else ([.24,.54,.84] if n==3 else [.311,.48,.60,.746,.856])
    for j,v in enumerate(values):
        q=(o if j==2 or square and j==1 else a if j%2 else b)
        X,Y=x+w*v,y
        xx,yy=x+w*v*v,y+space
        z=cue(3,1.56) if square and n==5 else (during(2,-2) if n==3 else cue(2))
        if n!=4:
            dash(X,Y+14,xx,yy-16,q,2,z*.76)
            if z>.01:point(mix(X,xx,z),mix(Y,yy,z),q,9)
        point(X,Y,q,10)
        if square:
            tag(X,Y-58,str(j),q,135,cue(2) if n==4 else 1,43)
            if n==5:
                tag(xx,yy+58,str(j*j),q,59,z,36)
                if j>0:
                    st=x+w*((j-1)/3)**2
                    tag((xx+st)/2,yy+123,str(2*j-1)+' 格',q,114,cue(j-4),34)

def photo(n):
    vp=m.speed(m.theta(300))
    tag(502,171,'同一批氮分子　·　300 K　·　三维平动',ice,876,z=40)
    for j,(label,unit,stop,q) in enumerate((('速率','m/s',800,gold),('动能','zJ',10,mint))):
        y=309+231*j
        tag(125,y-16,label,q,172,z=45)
        tag(125,y+36,unit,ice,170,z=33)
        for k in range(5 if not j else 6):
            v=k*(2 if j else 200)
            x=250+640*v/stop
            line(x,y-14,x,y+14,gray,3)
            tag(x,y+54,str(v),ice,115,z=36)
        line(250,y,890,y,gray,4)
    X=250+640*vp/800
    Y=250+640*m.theta(300)/10
    A=250+640*m.theta(300)/20
    for i in range(-2,3):
        dot(X+i*9,309,6,gold)
    point(X,309,gold,13)
    tag(X,244,'约 422 m/s',gold,464,z=45)
    if n in (1,2):
        x=518+148*sin(1.34*g.T) if n==1 else (A if cue(3)>.28 else Y)
        tag(x,468,'？',mint,196,z=65)
        if n==1:
            tag(1234,249,'只换一把尺',ice,575,z=44)
            tag(1234,384,'速率峰附近涂金色',gold,580,cue(3),45)
            tag(1234,507,'它们还是峰顶吗？',mint,585,cue(-2),50)
        elif cue(-2)<.01:
            tag(1234,313,'峰对上',gold,499,z=54)
            tag(1234,462,'还是错开？',mint,591,z=55)
        else:
            box(962,199,550,414,'f6eedc',23)
            tag(1235,278,'§1.5　图 1.10',navy,494,z=49)
            tag(1235,399,'分子平动能的分布',navy,519,z=46)
            tag(1235,527,'第 35 页',navy,473,z=48)
        tag(551,691,'照片定格　·　同一种分子',ice,870,z=39)
        return
    dash(X,320,Y,533,gold,3)
    point(Y,540,gold,12)
    point(A,540,mint,12)
    tag(A-50,448,'青峰',mint,193,z=38)
    tag(A-50,494,'2.07',mint,193,z=39)
    tag(Y+62,446,'金点',gold,193,z=38)
    tag(Y+62,493,'4.14',gold,193,z=39)
    if cue(-3)<.01:
        tag(1222,310,'投到更宽的格子',ice,594,z=47)
        tag(1222,452,'动能峰在左边',mint,593,cue(3),54)
    else:
        closing()
    endline()


def first(n):
    a,b,o,d=colors()
    if n in (1,2):
        photo(n)
    elif n in (3,4,5,6):
        rulers(214,265,614,232,n in (4,5),during(2,-1),n)
        side({3:'谁先谁后？',4:'100 m/s 当一格',5:'把每个数平方',6:'两道小门'}[n],
             2 if n in (3,4) else 3,-1,extra='上排一格为 100 m/s' if n==5 else '')
    elif n==7:
        for j,p in enumerate((300,600)):
            q=[a,b][j];y=288+j*184
            width=m.energy(p+5)-m.energy(p-5)
            start=338+j*229*(1-cue(1,1.31))
            span=2470*width
            box(start,y-30,span,60,q,6,a=.74)
            tag(209,y,str(p)+' m/s',q,219,z=36)
            tag(start+span+158,y,['0.1395 zJ','0.2790 zJ'][j],q,264,cue(2),40)
            if j:line(start+span/2,y-46,start+span/2,y+46,g.ink,3)
        tag(775,175,'同一比例放大　·　只比影子的长度',ice,1264,z=42)
        dash(338,213,338,548,g.sub,3,cue(1,1.31))
        tag(750,557,'ΔE = mv Δv　·　v 取中心速率',gold,993,cue(3),40)
        foot(2,4)


def coins(n):
    a,b,o,d=colors()
    t=cue(3,1.73)
    if n==8:
        for k in range(12):
            u=ease((t-.015*k)/.833)
            x=mix(335+(k%3)*117,193+(k%6)*107,u)
            y=mix(258+104*(k//3),479+104*(k//6),u)-88*sin(pi*u)
            q=b if k<6 else o
            ellipse(x,y+9,42,39,q,a=.75)
            dot(x,y,42,q)
            dot(x,y,34,PAPER,3,.75)
            tag(x,y,str(k+1),navy,71,1,37)
        side('同一张桌上的筹码',1,4)
    else:
        w,h=307*(1+t),326/(1+t)
        box(184,587-h,w,h,b,8,a=.64)
        box(184,587-h,w,h,b,8,4)
        tag(184+w/2,587-h/2,'面积不变',g.ink,301,cue(2),38)
        bracket(184,630,184+w,630,b)
        bracket(143,587-h,143,587,o)
        tag(184+w/2,684,f'宽度 × {1+t:.2f}',b,450)
        tag(330,587-h-51,f'高度 × {1/(1+t):.2f}',o,440)
        side('除以新的格宽',4,-1)

def jacobian(n):
    a,b,o,d=colors()
    if n==10:
        xy=graph(174,602,663,386,[(x,x) for x in (0,300,600)],[(x,x) for x in (0,4,8)],
                 '速率 / (m/s)','能量 / zJ',0,690,0,11.6)
        curve(xy,m.energy,0,685,b,5)
        v=300+300*during(2,4)
        for p,q in [(300,a),(v,o)]:
            slope=m.M*p/m.ZJ
            curve(xy,lambda u:m.energy(p)+slope*(u-p),p-77,p+77,q,5)
            guides(xy,p,m.energy(p),q)
        side('小段可以看成直线',2,4)
    elif n in (11,12):
        for j,q in enumerate((o,b)):
            y=363+269*j
            xy=graph(188,y,606,147,[],[],'',('按速率　f(v)','按能量　g(E)')[j],0,1150 if not j else 13,0,.00229 if not j else .135)
            fn=m.fv if not j else m.fe
            end=1150 if not j else 13
            curve(xy,fn,0,end*(cue(2,1.72) if j and n==11 else 1),q,4)
            if not j:
                u=m.speed(m.theta(300))
                top=xy(u,0)
            else:
                u=m.theta(300)*.5
                dash(*top,*xy(2*u,m.fe(2*u)),o)
                point(*xy(2*u,m.fe(2*u)),o,9)
            flag(xy,u,fn(u),'',q)
            tag(795,y+34,'E' if j else 'v',q,58)
        if n==11:
            side('保持小区间内的概率',2,-1,extra='纵轴单位随横轴改变')
        else:
            tag(1198,212,'f(v) ∝ v² exp(−E/kT)',gold,705,z=47)
            tag(1198,343,'v² ÷ v = v',ice,656,cue(3),48)
            tag(1198,476,'v = √(2E / m)',mint,704,cue(-2),45)
            tag(1198,615,'g(E) ∝ √E exp(−E/kT)',mint,689,cue(-1),47)

def threshold():
    # The threshold never moves. Integrate all the way to infinity off screen.
    e=8.28
    top=26
    xy=graph(161,602,805,360,[(v,v) for v in (0,4,8,12,16,20,24)],
             [(v,v) for v in (0,.05,.1)],'','',0,top,0,.139,fs=33)
    tag(522,158,'平动能密度 / zJ⁻¹　·　三维',ice,825,z=41)
    tag(549,705,'能量 / zJ',ice,652,z=40)
    u=during(-3,-2)
    tag(1264,185,'固定门槛　8.28 zJ',gold,558,z=45)
    for j,(t,q) in enumerate(((300,blue),(600,mint))):
        def f(x):return m.fe(x,t)
        if u>0:under(xy,f,e,e+u*(top-e),q,opacity=.29 if j else .86)
    for j,(t,q) in enumerate(((300,blue),(600,mint))):
        def f(x):return m.fe(x,t)
        curve(xy,f,0,top,q,5)
        if j==1 and cue(-4)<.03:
            tag(1271,643,'两条曲线下的总面积各为 1',ice,570,cue(3),36)
        val=f'右侧　{100*m.tail(e,t):.2f}%' if u>.75 else ('初态' if not j else '升温后')
        tag(1276,309+105*j,f'{t} K　{val}',q,570,z=41)
    dash(*xy(e,0),*xy(e,.138),gold,4,1)
    for j,(v,q) in enumerate(((4.14,mint),(8.28,gold))):
        x,y=xy(v,m.fe(v,600))
        point(x,y,q,11)
        tx=x+(-34 if not j else 112)
        ty=y-(66 if not j else 113)
        line(x,y-15,tx,ty+24,q,2)
        tag(tx,ty,f'{v:.2f}',q,171,z=39)
    tag(1264,536,'600 K　间隔 4.14 zJ',ice,575,cue(4),42)
    tag(1264,653,'右侧面积一直算到无穷远',gold,564,cue(-3),37)
    v=4.14+4.14*during(2,3)
    bracket(*xy(4.14,.015),*xy(v,.015),gold,3)


def energy_plot(n):
    if n==20:
        return threshold()
    a,b,o,d=colors()
    ratio=n<=15
    t=300.
    k=m.theta(t)
    xx=3 if ratio else 14
    x0=1 if ratio else k
    yt=.556 if ratio else .139
    f=(lambda x:m.fe(x*k,t)*k) if ratio else (lambda x:m.fe(x,t))
    xy=graph(171,602,661,359,[(x,x) for x in ([0,.5,1,2,3] if ratio else [0,2,4,6,8,10,12])],
             [], '能量 / kT' if ratio else '能量 / zJ','概率密度' if ratio else '概率密度 / zJ⁻¹',0,xx,0,yt)
    curve(xy,f,0,xx,b,5)
    if n in (17,19):
        for i in range(1,14,2):
            line(*xy(i,.0057),*xy(i,-.0028),ice,3)
        tag(679,220,'1 小格 = 1 zJ',ice,329,z=37)
    if n==13:
        u=.14+.82*during(1,2)-.46*cue(3,1.29)
        derivative=f(u)*(.5/u-1)
        span=min(.30,.072/max(.001,abs(derivative)))
        curve(xy,lambda v:f(u)+(v-u)*derivative,max(.01,u-span),u+span,o,5)
        guides(xy,u,f(u),o)
    else:
        z=cue(3,1.42) if n==14 else 1
        for j,(v,q) in enumerate(((x0*.5,b),(x0,o))):
            if j and z<.33:continue
            label=('青峰','金点')[j] if ratio else f'{v:.2f}'
            if n==15 and cue(2+j)<.4:label=''
            flag(xy,v,f(v),label,q,offset=-19 if not j else 32,z=27)
        if n in (15,19):
            X,Y=xy(x0*.5,.22*yt)
            XX,_=xy(x0,.22*yt)
            bracket(X,Y,XX,Y,o,3)
            if not ratio:tag(684,304,f'{t:.0f} K',g.sub,200,z=34)
            if n==19:
                tag(667,392,'相隔 2.07 zJ',gold,345,z=39)
                tag(1190,648,'600 K　间隔 ？ zJ',mint,621,cue(-3),44)
    if n==17:
        tag(1211,234,'T = 300 K',ice,693,z=51)
        tag(1211,353,'金点 4.14 zJ',gold,672,cue(2,.33,.37),55)
        tag(1211,475,'青峰 2.07 zJ',mint,671,cue(3,.32,.36),55)
        tag(1211,625,'两者之比为 2',ice,645,cue(4),45)
        return
    if n==15:
        tag(1203,245,'先看横坐标',ice,662,z=44)
        tag(1203,359,'青峰　kT / 2',mint,654,cue(2),48)
        tag(1203,475,'金点　kT',gold,647,cue(3),48)
        tag(1203,615,'金点的能量是青峰的 2 倍',ice,674,cue(4),43)
        return
    side({13:'先找能量分布的峰',14:'把金点带过来',19:'300 K → 600 K'}[n],2 if n!=14 else 3,-1)

def return_axis(n):
    a,b,o,d=colors()
    if n==16:
        tag(443,250,'用焦耳计',g.sub,562)
        txt(443,340,'0.000 000 000 000 000 000 001',39,b,b=1,maxw=703)
        if cue(3)>.05:arr(445,403,445,490,o,5)
        tag(443,571,'1 zJ',o,656,cue(3),81)
        side('给单个分子选个单位',3,4)
    elif n in (18,21):
        xy=graph(191,598,652,361,[(v,v) for v in (0,400,800,1200)],[],'速率 / (m/s)','概率密度',0,1250,0,.00237)
        t=300 if n==18 else 300+300*cue(1,1.03)
        curve(xy,lambda v:m.fv(v,t),0,1250,o,4.3)
        if n==18:
            v=m.speed(m.theta(t)*.5)
            flag(xy,v,m.fv(v,t),'298',b,offset=-47,z=27,appear=cue(3))
        else:
            curve(xy,m.fv,0,1250,g.sub,3,.65,127,True)
            tag(660,216,f'{t:.0f} K',g.ink,250)
        v=m.speed(m.theta(t))
        flag(xy,v,m.fv(v,t),f'{v:.0f}',o,offset=38,z=28)
        side('换回速率尺',2 if n==21 else 3,-1)
    elif n==22:
        size=[.4,1,2,3][min(3,int(during(3,-1)*4))]
        xy=graph(179,604,641,353,[(x,x) for x in range(0,13,2)],[], '能量 / zJ','每格平均概率密度',0,12,0,.146)
        for j in range(round(12/size)):
            f=sum(m.fe((j+(k+.5)/40)*size) for k in range(40))/40
            x,y=xy(j*size,f)
            box(x+1,y,641*size/12-2,604-y,b,2,a=.52)
        curve(xy,m.fe,0,12,ice,4)
        tag(694,243,f'格宽 {size:.1f} zJ',b,270,z=35)
        for e,q in ((2.07,mint),(4.14,gold)):
            guides(xy,e,m.fe(e),q)
        tag(1205,643,'300 K　·　2.07 和 4.14 zJ',ice,693,z=38)
        side('同一批氮分子',2,4)

def scene(n):
    if n<8:first(n)
    elif n in (8,9):coins(n)
    elif n<=12:jacobian(n)
    elif n in (16,18,21,22):return_axis(n)
    else:energy_plot(n)

def closing():
    u=cue(-3,1.27)
    local(1141,391)
    g.c.rotate(-.5*pi*u)
    line(-177,0,177,0,gray,4)
    for k in range(-5,6):
        line(34*k,0,34*k,(-23 if k%2 else -11),mint,3)
        line(34*k,0,34*k,18 if k%2 else 10,gold,2)
    g.c.restore()
    if g.T<g.playing[-2][0]:
        return
    lift=during(-2,-1)
    y=562-278*lift
    for k in range(6):
        line(960,563-k*56,1106,563-k*56,gray,2,.38)
    box(986,y-52,96,52,mint,5)
    offset=39*(1-cue(-2,.55))
    box(990,y-48,88,47,'245266',4)
    for k in (-1,1):box(1034+(-43 if k<0 else 1)+k*offset,y-48,42,47,'b7e9ef',2)
    arr(1199,562,1199,229,gold,4)
    box(1263,232,188,319,'628497',28)
    box(1269,239,176,305,'0a1e2e',22)
    box(1331,250,53,11,'325569',5)
    tag(1357,309,'气压',gray,159,1,27)
    tag(1357,382,'p₁' if lift<.8 else 'p₂',mint,125,1,45)
    path([(1290+i*3,449+lift*41*i/42+2*sin(.7*i)) for i in range(43)],mint,3)
    line(1329,524,1383,524,ice,3)
    tag(1357,600,'p₂ < p₁',gold,218,cue(-1),31)

def poster():
    for j,q in enumerate((gold,mint)):
        y=444+283*j
        xy=graph(935,y,551,190,[],[], '',('速率','平动能')[j],0,1050 if j==0 else 11,0,.00222 if not j else .139)
        fn=m.fe if j else m.fv
        curve(xy,fn,0,1050 if not j else 11,q,6)
        if j==0:
            v=m.speed(m.theta(300))
            top=xy(v,0)
        else:
            v=m.theta(300)*.5
            dash(*top,*xy(2*v,m.fe(2*v)),gold,4)
            point(*xy(2*v,m.fe(2*v)),gold,11)
        flag(xy,v,fn(v),'',q)


def frame(row,t,burn=True):
    if row['id']==23:
        return g.compose(row,t,TITLES[-1],lambda:photo(23),paper=False,burn=burn)
    return compose(row,t,scene,PAPER_SHOTS,closing,burn)

if __name__=='__main__':
    g.main(TITLES,frame)
