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

PAPER_SHOTS = {4, 5, 6, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20}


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
        side('温度还在变',3,-1,extra='不作为潜水计划依据')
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
        tag(460,659,'例取外界气压 1 bar',g.sub)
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
        tag(447,696,'环境压强　·　呼吸用量　·　安全余量',g.sub,752,cue(3))
        side('题目没有给的量',2,-1)
    else:
        for j in range(2):
            X=371+734*j
            bottle(X,568,.89,(j+1)*100,j,show=n!=1,count=round((FIRST if not j else SECOND)*.48))
            tag(X+257,300,'甲瓶' if not j else '乙瓶',[b,o][j],196,z=33)
            tag(X+257,377,str(100+100*j)+' bar',[b,o][j],217,cue(2),35)
            tag(X+257,475,'300 K' if n==3 else ('10 L' if n==1 else ['Z₁ = 0.98','Z₂ = 1.04'][j]),g.ink,221,cue(1 if n<22 else 4),32)
        foot(1 if n==3 else 2,-1)

def reference(n):
    a,b,o,d=colors()
    if n==5:
        for j,(start,end,q) in enumerate((('100 bar','10 000 000 Pa',a),('10 L','0.010 m³',b))):
            y=311+164*j
            tag(233,y,start,q,219,cue(1+j),39)
            if cue(2+j)>.15:arr(370,y,455,y,q,4)
            tag(660,y,end,q,369,cue(2+j),40)
        tag(470,632,'Pa·m³ = J',g.ink,621,cue(4),40)
        side('先按理想气体算',3,4)
    elif n==6:
        xy=graph(188,603,630,373,[(x,x) for x in (0,100,200)],[(x,x) for x in (0,40,80)],
                 '绝对压强 / bar','物质的量 / mol',0,220,0,96)
        u=cue(1,1.57)+cue(3,1.37)
        X=100*u
        line(*xy(0,0),*xy(X,m.amount(max(X,.001),1)),b,5)
        for j in range(2):
            p=100*(1+j)
            if X>=p-.1:
                guides(xy,p,m.amount(p,1),o)
                tag(*xy(p-21,m.amount(p,1)+9),f'{m.amount(p,1):.1f}',o,146,z=28)
        side('Z 先取 1',1,4)

def volumes(n):
    a,b,o,d=colors()
    if n in (8,9,10):
        z=.98 if n!=10 else .98+.06*cue(3,1.42)
        for j in range(2):
            X=172+j*357
            f=.84*(z if not j else 1)
            top=piston(X,579,191,321,f,14,temp='真实' if not j else '理想')
            bracket(X-41,573,X-41,top,b if j else o)
            tag(X+91,682,'1 mol',g.ink,244)
        dash(143,573-315*.84,767,573-315*.84,g.sub)
        tag(446,170,'保持同温、同压',g.ink,609)
        side({8:'换成可动活塞',9:'高度之比',10:f'练习假设　Z = {z:.2f}'}[n],3 if n!=8 else 2,-1,
             extra='数字只为练习设置' if n==10 else '')
    else:
        for j,q in enumerate((a,b)):
            y=274+j*206
            w=72+41*j*cue(2,1.22)
            tag(429,y-72,'每一份占得较小' if j==0 else '每一份占得较大',q,602)
            for i in range(10):
                X=135+i*w
                if X<850:box(X,y-25,min(w-3,850-X),64,q,5,a=.84)
            bracket(135,y+65,850,y+65,q)
        tag(482,665,'示意　·　固定容积 10 L',g.sub,661)
        side('给定同一个 p、V、T',3,-1)

def adjust(n):
    a,b,o,d=colors()
    if n in (12,13):
        j=n-12
        z=mix(1,[m.Z1,m.Z2][j],cue(2,1.61))
        p=(j+1)*100
        original=m.amount(p,1)
        final=m.amount(p,z)
        limits=[[39.5,41.5],[76,81]][j]
        y=459
        for k in range(11):
            X=167+k*64
            line(X,y,X,y-23,g.sub,3)
            if k%5==0:tag(X,y+45,f'{mix(*limits,k/10):.1f}',g.sub,136,z=24)
        line(167,y,807,y,g.sub,3)
        for v,q in ((original,a),(final,o)):
            x=167+640*(v-limits[0])/(limits[1]-limits[0])
            point(x,y,q,12)
        tag(459,266,f'{original:.1f} ÷ {z:.2f}',b,558,1,49)
        tag(456,591,'蓝点理想值　·　金点修正值　/　mol',g.sub,658)
        side('甲瓶' if not j else '乙瓶',1,3)
    elif n==15:
        tag(461,297,'p₂  V  Z₁  R  T',b,643,cue(1),57)
        tag(461,488,'p₁  V  Z₂  R  T',b,643,cue(1),57)
        line(147,392,792,392,g.sub,3)
        for X in (369,573,659):
            for y in (297,488):line(X-21,y+36,X+22,y-36,o,5,cue(3))
        tag(464,646,'同温、同体积，约去公因子',g.ink,628,cue(2))
        side('两个状态相除',4,-1)
    elif n==16:
        ratio=SECOND/FIRST
        for j,q in enumerate((b,o)):
            u=[1,1+(ratio-1)*cue(2,1.8)][j]
            y=292+184*j
            tag(144,y,'甲' if j==0 else '乙',q,102,z=34)
            bar(233,y-32,603,64,u/2,q)
            tag(384,y,'1 份',ice,209,z=31)
            if j:tag(675,y,'+ 88.46%',ice,228,cue(4))
        dash(534.5,205,534.5,550,g.ink)
        tag(483,638,'1.8846 − 1 ≈ 0.8846',b,713,cue(4),42)
        side('先算是几倍，再算多几成',2,-1)
    else:
        z=m.Z1 if n==18 else m.Z2-.06*(cue(2,1.93) if n==17 else 0)
        xy=graph(202,604,605,352,[(p,p) for p in (100,150,200)],[(v,v) for v in (40,60,80)],
                 '绝对压强 / bar','物质的量 / mol',90,216,36,87)
        dash(*xy(100,FIRST),*xy(200,2*FIRST),g.sub,3,.9)
        curve(xy,lambda p:m.state(clamp((p-100)/100),z)[2],100,200,b,5)
        p,_,n2=m.state(1,z)
        point(*xy(100,FIRST),b)
        point(*xy(200,2*FIRST),g.sub,10,True)
        point(*xy(200,n2),o,10)
        tag(324,270,f'Z₂ = {z:.2f}',o,224,z=34)
        tag(355,341,f'乙瓶 {n2:.1f} mol',g.ink,269)
        tag(429,706,'中间各点按 Z 线性插值，仅供练习',g.sub,706,z=24)
        side({14:'虚线代表两份甲瓶',17:'让 Z₂ 逐渐减小',18:'两端都取 0.98'}[n],2,-1)

def source(n):
    a,b,o,d=colors()
    if n==19:
        for j,(q,s) in enumerate(((a,'压强'),(b,'温度'))):
            y=284+j*211
            tag(229,y,s,q,264,cue(j+2),34)
            tag(589,y-44,s,q,396,cue(j+2),38)
            line(391,y,797,y,q,3,cue(j+2))
            tag(589,y+49,'临界'+s,q,395,cue(j+3),38)
        tag(461,662,'按各自的临界值换算',g.sub,586,cue(4))
        side('对比压强和对比温度',3,5)
    else:
        xy=graph(177,599,648,373,[(0,'0')],[(1,'1')],'对比压强','Z（读图示意）',0,3,.35,1.31)
        for j,q in enumerate([b,o,d]):
            fn=lambda p:1-(.51-.17*j)*p*exp(-.51*p)+.041*p*p
            curve(xy,fn,0,3,q,4)
            if j==1:y=fn(1.73)
        dash(*xy(1.73,.35),*xy(1.73,y),o,4,cue(1))
        dash(*xy(1.73,y),*xy(0,y),o,4,cue(3))
        point(*xy(1.73,y),o)
        tag(531,257,'每条线对应一个对比温度',g.ink,587,cue(2),28)
        side('示意图，不提供物性读数',3,-1)

def scene(n):
    if n<5 or n in (7,21,22):pair(n)
    elif n<=6:reference(n)
    elif n<=11:volumes(n)
    elif n<=18:adjust(n)
    else:source(n)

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
    return compose(row,t,scene,PAPER_SHOTS,closing,burn)

if __name__=='__main__':
    g.main(TITLES,frame)
