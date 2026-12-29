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

PAPER_SHOTS = {3, 5, 6, 7, 8, 9, 13, 14, 15, 16, 21, 22}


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
    for i in range(4):
        line(-99,52+i*28,99,52+i*28,gray,1.6,.36)
    trail=[]
    for k in range(70):
        u=clamp(history*1.7-1+k/69)
        v=ease(u)
        trail.append((-94+2.7*k,59+69*v+3.1*sin(k*.75)))
    path(trail,mint,4.3)
    point(*trail[-1],gold,5)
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

def lift(n):
    a,b,o,d=colors()
    if n==3:
        for j,p in enumerate([m.P0,m.P1]):
            y=248+j*151
            tag(211,y,('大堂','楼上')[j],g.sub,219,z=34)
            number(500,y,f'{p:.2f}','kPa',[b,o][j],54,452)
        line(112,480,790,480,g.sub,2.4)
        tag(452,553,'上升　1、10、100 段？',o,664,cue(4),45)
        side('先猜一个数',2,3)
        return
    z=0 if n==1 else during(1,1)
    if n==18:z=1-during(2,4)
    if n==4:z=0
    city(436,693,653,391)
    if n==4:
        building(415,684,329,389,0,True,True)
        side('把走廊和大堂连起来',2,4)
    else:
        building(332,668,298,382,z,down=n==18)
        p=m.pressure(z*m.height())
        if n==2:p+=.022*sin(18*g.T)*(cue(2,.13)-cue(3,.45))
        phone(695,474,.91,p,z)
        side({1:'先盯住手机',2:'上下两次读数',18:'原路返回'}[n],5 if n==1 else (4 if n==2 else 2),1 if n==1 else (-2 if n==2 else -1))

def forces(n):
    a,b,o,d=colors()
    factor=1+cue(1,1.24) if n==7 else 1
    w=269*factor
    x=457-w/2
    y=431
    box(x,y-35,w,70,b,5,a=.19)
    box(x,y-35,w,70,b,5,3)
    gas(x+7,y-29,w-14,58,round(9*factor),r=4,scale=.39)
    if n in (5,7):
        for k in range(1+int(factor>1.35)):
            X=457 if factor<1.35 else x+w*(.25+.5*k)
            if cue(2 if n==5 else 1)>.02:
                arr(X-67,y+224,X-67,y+36,a,7)
            if n==7 or cue(3)>.02:arr(X+64,y-169,X+64,y-36,o,7)
            if n==7 or cue(5)>.02:arr(X+64,y+7,X+64,y+62,d,7)
        tag(458,208,'上表面向下',o,526,cue(3 if n==5 else 1))
        tag(452,707,'下表面向上',a,494,cue(2 if n==5 else 1))
        tag(639,545,'重力',d,182,cue(-1 if n==5 else 2))
    else:
        for j,(q,height,name) in enumerate(((a,235,'向上'),(o,165,'向下'),(d,70,'重力'))):
            X=202+j*253
            if j==0:arr(X,343,X,343-height*.7,q,6)
            else:arr(X,179,X,179+height*.7,q,6)
            tag(X,565,name,q,189,cue(1+j))
        for x0,y0,w0,q in ((178,631,541,a),(178,667,379,o),(557,667,162,d)):
            box(x0,y0,w0,16,q,4,a=cue(3))
    side(('切出一片空气','各力平衡','除以薄层面积')[n-5],2 if n!=7 else 3,-1,
         extra='箭头长度仅示意' if n!=7 else 'ρ 为空气密度，h 向上增大')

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
        tag(369,699,'近地面估算',b)
        side('底面积 1 m²',3,5)
    else:
        z=during(2,4) if n==10 else (m.height()/30)*during(1,2)
        building(366,662,335,377,z,1)
        if n==17:
            bracket(723,662,723,662-377*z,o)
        side('刚才少了 350 Pa' if n==10 else '8 563 × 0.003 461',2 if n==17 else 3,-1)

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
        side('到山顶还这么算吗？',3,5)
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
        tag(421,717,'每上升 2 km，气压乘约 0.792',b,660,cue(4))
        side('等温模型',3,5)
    elif n in (13,14):
        wide=n==13
        maxh=12 if wide else 40
        minp,maxp=(0,112) if wide else (100.8,101.4)
        xy=graph(225,589,591,351,[(x,x) for x in ([0,4,8,12] if wide else [0,10,20,30,40])],
                 [(x,x) for x in ([0,50,100] if wide else [100.9,101.1,101.3])],
                 '高度 / km' if wide else '高度 / m','绝对气压 / kPa',0,maxh,minp,maxp)
        f=lambda x:m.pressure(x*(1000 if wide else 1))
        curve(xy,f,0,maxh*(during(1,3) if wide else 1),b,5)
        if wide:
            for j in range(3):
                x=4*j
                u=cue(2+j,1.1)
                if u>.04:
                    dash(*xy(x,f(x)),*xy(x+4*u,f(x)),o)
                    line(*xy(x+4*u,f(x)),*xy(x+4*u,f(x+4*u)),o,5)
                    point(*xy(x,f(x)),o)
        else:
            h=m.height()*during(1,3)
            guides(xy,h,m.pressure(h),o,0,minp)
            tag(648,256,'放大最前面 40 m',b,362,cue(2),26)
        side('同样的高度差' if wide else '反过来找高度差',2,-1)
    elif n==15:
        for j,(q,s) in enumerate(((a,'8.314 × 293'),(b,'0.029 × 9.81'))):
            tag(443,329+j*163,s,q,584,cue(1+2*j),55)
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
        t=cue(4,1.28) if n==19 else 1
        phone(255,453,1.02,m.P1-.05*t,1)
        for k in range(3):
            y=568-144*k
            line(486,y,803,y,g.sub,2)
            tag(831,y,f'{3*k} m',g.ink,124,z=24)
        yy=568-48*m.height(m.P1,m.P1-.05*t)
        if t>.1:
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
        side('通风扰动' if n==19 else '把气压变动当成高度',4 if n==19 else 1,-1)
    else:
        for j,(label,q) in enumerate(zip(('大堂','楼上','返回大堂'),(b,d,b))):
            y=251+153*j
            tag(228,y,label,q,291,cue(1+j if n==21 else 1),39)
            line(371,y+29,665,y+29,q,3)
            tag(748,y,'kPa',g.sub,214,z=29)
        if n==22:bracket(115,252,115,560,b)
        tag(452,668,'等读数稳定后，再填写',g.sub,556,cue(3))
        side('做三次记录',1,-1)

def scene(n):
    if n in (1,2,3,4,18):lift(n)
    elif n<8:forces(n)
    elif n in (8,9,10,17):estimate(n)
    elif n<17:longview(n)
    else:airflow(n)

def closing():
    u=cue(2,1.16)
    for j in range(4):
        path([(995+4.42*i,269+69*j+9*u*sin(i*.12+g.T+1.1*j)) for i in range(101)],mint,3,.48)
    for j in range(24):
        v=(max(0,g.T-g.playing[1][0])*.17+j*.149)%1
        x=994+461*v
        y=374+77*sin(3*v+j*1.7)
        dot(x,y,4+3*(j%3),gold,a=sin(v*pi))
    if g.T>=g.playing[3][0]:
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

def poster():
    city(1158,748,581,389)
    building(1072,729,308,402,.76)
    phone(1378,537,.98,m.P1,1)


def frame(row,t,burn=True):
    return compose(row,t,scene,PAPER_SHOTS,closing,burn)

if __name__=='__main__':
    g.main(TITLES,frame)
