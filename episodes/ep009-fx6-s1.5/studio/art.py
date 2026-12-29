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

PAPER_SHOTS = {4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 21}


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
                tag(X,yy+43,str(val),g.sub,86,z=24)
    if n==6:
        for j,p in enumerate((300,600)):
            t=cue(2+2*j)
            q=[o,d][j]
            for k in (p-5,p+5):
                X=x+w*k/700
                XX=x+w*m.energy(k)/m.energy(700)
                line(X,y-33,X,y,q,3,t)
                dash(X,y+7,XX,y+space-9,q,2,cue(-1))
                line(XX,y+space-31,XX,y+space,q,3,cue(-1))
        tag(x+w-60,y-58,'m/s',a)
        tag(x+w-60,y+space-58,'zJ',b)
        return
    values=[0,1/3,2/3,1] if square else ([.25+.2*focus,.55+.1*focus,.86+.08*focus] if n==3 else [.311,.48,.60,.746,.856])
    for j,v in enumerate(values):
        q=(o if j==2 or square and j==1 else a if j%2 else b)
        X,Y=x+w*v,y
        xx,yy=x+w*v*v,y+space
        z=cue(3,1.56) if square and n==5 else (0 if n==4 and j else cue(2))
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
                    tag((xx+st)/2,yy+123,str(2*j-1)+' 格',q,104,cue(-2 if j==1 else -1),26)

def first(n):
    a,b,o,d=colors()
    if n==1:
        specimen(435,445,1.25,clock=2.15,highlight=cue(5)>.2)
        side('上一回的测速照片',2,3,extra='速率峰约 422 m/s')
    elif n in (2,3,4,5,6):
        rulers(219,282,599,224,n in (4,5),during(2,-1),n)
        side({2:'同一次快照',3:'谁先谁后？',4:'100 m/s 当一格',5:'把每个数平方',6:'两道小门'}[n],
             2 if n in (2,3,4) else 3,-1,extra='上排一格为 100 m/s' if n==5 else '')
    elif n==7:
        for j,p in enumerate((300,600)):
            q=[a,b][j];y=288+j*184
            width=m.energy(p+5)-m.energy(p-5)
            start=338+j*229*(1-cue(1,1.31))
            span=2470*width
            box(start,y-30,span,60,q,6,a=.74)
            tag(209,y,str(p)+' m/s',q,219,z=31)
            tag(start+span+158,y,['0.1395 zJ','0.2790 zJ'][j],q,264,cue(2),32)
            if j:line(start+span/2,y-46,start+span/2,y+46,g.ink,3)
        dash(338,197,338,548,g.sub,3,cue(1,1.31))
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
            tag(x,y,str(k+1),PAPER,63,1,32)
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
        side('除以新的格宽',3,-1)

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
        side('保持小区间内的概率' if n==11 else '留下一个 v',2,-1,
             extra='纵轴单位随横轴改变' if n==11 else 'g(E) ∝ √E exp(−E/kT)')

def energy_plot(n):
    a,b,o,d=colors()
    ratio=n<=15
    t=600. if n==20 else 300.
    if n==19:t=300+300*cue(2,2.55)
    k=m.theta(t)
    xx=3 if ratio else 14
    x0=1 if ratio else k
    yt=.556 if ratio else .139
    f=(lambda x:m.fe(x*k,t)*k) if ratio else (lambda x:m.fe(x,t))
    xy=graph(171,602,661,359,[(x,x) for x in ([0,.5,1,2,3] if ratio else [0,2,4,6,8,10,12])],
             [], '能量 / kT' if ratio else '能量 / zJ','概率密度' if ratio else '概率密度 / zJ⁻¹',0,xx,0,yt)
    curve(xy,f,0,xx,b,5)
    if n==13:
        u=.118+.84*during(1,2)-.458*cue(3,1.29)
        derivative=f(u)*(.5/u-1)
        curve(xy,lambda v:f(u)+(v-u)*derivative,max(.01,u-.32),u+.32,o,5)
        guides(xy,u,f(u),o)
    else:
        z=cue(3,1.42) if n==14 else 1
        if n in (19,20):
            curve(xy,m.fe,0,xx,g.sub,2.3,.58,112,True)
        for j,(v,q) in enumerate(((x0*.5,b),(x0,o))):
            if j and z<.33:continue
            label=('青峰','金点')[j] if ratio else f'{v:.2f}'
            if n==15 and cue(2+j)<.4:label=''
            flag(xy,v,f(v),label,q,offset=-19 if not j else 32,z=27)
        if n in (15,19,20):
            X,Y=xy(x0*.5,.22*yt)
            XX,_=xy(x0,.22*yt)
            bracket(X,Y,XX,Y,o,3)
            if not ratio:tag(684,339,f'{t:.0f} K',g.sub,200,z=34)
            if n==20:
                tag(658,256,'初态 300 K（虚线）',g.sub,373,z=25)
    side({13:'先找能量分布的峰',14:'把金点带过来',15:'青的是新峰，金的是旧峰的投影',
          17:'T = 300 K',19:'只改温度',20:'T = 600 K'}[n],2 if n!=14 else 3,-1)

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
        t=300 if n==18 else 300+300*cue(2,1.95)
        curve(xy,lambda v:m.fv(v,t),0,1250,o,4.3)
        if n==18:
            v=m.speed(m.theta(t)*.5)
            flag(xy,v,m.fv(v,t),'298',b,offset=-47,z=27,appear=cue(3))
        else:
            curve(xy,m.fv,0,1250,g.sub,3,.65,127,True)
            tag(660,216,f'{t:.0f} K',g.ink,250)
        v=m.speed(m.theta(t))
        flag(xy,v,m.fv(v,t),f'{v:.0f}',o,offset=38,z=28)
        side('换回速率尺',3,-1)
    elif n==22:
        size=[.4,1,2][min(2,int(during(2,4)*3))]
        xy=graph(179,604,641,353,[(x,x) for x in range(0,13,2)],[], '能量 / zJ','每格平均概率密度',0,12,0,.146)
        for j in range(round(12/size)):
            f=sum(m.fe((j+(k+.5)/40)*size) for k in range(40))/40
            x,y=xy(j*size,f)
            box(x+1,y,641*size/12-2,604-y,b,2,a=.52)
        curve(xy,m.fe,0,12,o,4)
        tag(694,243,f'格宽 {size:.1f} zJ',b,238)
        side('同一批氮分子',2,4)

def scene(n):
    if n<8:first(n)
    elif n in (8,9):coins(n)
    elif n<=12:jacobian(n)
    elif n in (16,18,21,22):return_axis(n)
    else:energy_plot(n)

def closing():
    u=cue(1,1.27)
    local(1141,391)
    g.c.rotate(-.5*pi*u)
    line(-177,0,177,0,gray,4)
    for k in range(-5,6):
        line(34*k,0,34*k,(-23 if k%2 else -11),mint,3)
        line(34*k,0,34*k,18 if k%2 else 10,gold,2)
    g.c.restore()
    if g.T<g.playing[1][0]:
        return
    lift=during(2,3)
    y=562-278*lift
    for k in range(6):
        line(960,563-k*56,1106,563-k*56,gray,2,.38)
    box(986,y-52,96,52,mint,5)
    offset=39*(1-cue(2,.55))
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
    return compose(row,t,scene,PAPER_SHOTS,closing,burn)

if __name__=='__main__':
    g.main(TITLES,frame)
