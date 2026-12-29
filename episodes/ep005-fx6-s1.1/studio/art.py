"""Episode 005 · original vector animation. Run from the episode folder."""
from pathlib import Path
import sys
from math import atan2, cos, exp, floor, hypot, log, pi, sin, sqrt

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from gasboard import *
import model as m

PAPER_SHOTS = {7, 8, 9, 10, 12, 13, 17, 18, 19, 20, 21, 22}


def basketball(x,y,r,cut):
    """Projected sections of a basketball and a toy gas with specular wall collisions."""
    local(x,y,r/200)
    c=g.c
    glow(-8,-4,340,"f68938",.1)
    dot(0,0,204,"1e100c")
    ball=cairo.RadialGradient(-74,-109,12,0,0,213)
    for i,q in ((0,"ffbd67"),(.52,"dc682b"),(.88,"a94422"),(1,"602817")):
        ball.add_color_stop_rgb(i,*g.color(q))
    dot(0,0,200,ball)
    c.save()
    c.arc(0,0,200,0,2*pi)
    c.clip()
    c.rotate(-.29)
    for i in range(-18,19):
        for j in range(-18,19):
            if i*i+j*j<294:
                dot(11.5*i+3*(j%2),11.5*j,1.84,"47291d",0,.34)
    for q,w in [("f29a51",13),("271d1e",9)]:
        for i in [-1,1]:
            path([(u,i*(119-.0033*u**2)) for u in range(-210,211,4)],q,w)
        path([(u,23*cos(u*pi/400)) for u in range(-200,201,3)],q,w)
        path([(-34*cos(u*pi/400),u) for u in range(-200,201,3)],q,w)
    c.restore()
    if cut>.003:
        c.save()
        c.push_group()
        dot(0,0,184,navy)
        dot(0,0,184,"ec9f67",4)
        glow(0,0,200,"08778d",.45)
        # Chords have constant speed. At each endpoint only the normal velocity flips.
        for j in range(28):
            delta=pi*(.48+((47*j)%29)/28*.52)*(-1 if j%2 else 1)
            dist=2*176*sin(abs(delta)/2)
            v=141+(j*67)%134
            frac=(j*.707+v*g.T/dist)
            u=frac-int(frac)
            a=j*2.29+int(frac)*delta
            b=a+delta
            def at(t):
                return (176*mix(cos(a),cos(b),t),176*mix(sin(a),sin(b),t))
            xx,yy=at(u)
            if u<.08:
                z=1-u/.08
                glow(184*cos(a),184*sin(a),35,gold,z*.65)
                dot(184*cos(a),184*sin(a),10,gold,3,z)
            line(*at(max(0,u-.112)),xx,yy,mint,2,.52)
            g.ball(xx,yy,6.8,GLASS)
        c.pop_group_to_source()
        c.paint_with_alpha(cut)
        c.restore()
    c.restore()


def desk(x,y,w):
    ellipse(x,y,w*.57,37,'020e19',a=.25)
    ellipse(x,y,w*.39,22,'020d1a',a=.43)
    line(x-w*.72,y+1,x+w*.72,y+1,g.sub,2,.48)

def hose(x,y,X,Y):
    for color,w in [('050f18',24),('395362',13),('718b96',3)]:
        g.c.new_path()
        g.c.move_to(x,y)
        g.c.curve_to(x+116,y+88,X,Y+185,X,Y)
        finish(color,w)
    box(X-20,Y-23,40,52,grad(X-20,0,X+20,0,'53768a',ice,'415960'),5)

def box_motion(n):
    a,b,o,_=colors()
    x,y,w,h=115,245,666,354
    line(x,y,x+w,y,g.sub,3)
    line(x,y+h,x+w,y+h,g.sub,3)
    line(x,y,x,y+h,b,7)
    line(x+w,y,x+w,y+h,o,9)
    tag(x+w-14,y-44,'右壁',o,z=28)
    if n==5:
        gas(x+4,y+4,w-8,h-8,18,scale=.82)
        point(x+126+191*during(2),y+122,o,13)
        dot(x+126+191*during(2),y+122,28,o,2.5,.85*late())
    elif n==6:
        r=min(1,during(1,1))+during(2,-1)
        X,Y=x+w-12-482*abs(r-1),y+59+r*122
        for sign in [-1,1]:
            dash(x+w-12,y+181,x+w-494,y+181+sign*122,g.sub,2,.52)
        g.ball(X,Y,14,gold)
        arr(X,Y,X+(131 if r<1 else -131),Y+33,o,4.5)
        dash(X,Y+33,X+(131 if r<1 else -131),Y+33,b)
        arr(X,Y,X+(131 if r<1 else -131),Y,b,3.8)
        tag(435,666,'法向反向　·　切向不变',b,690,cue(3),29)
    elif n==7:
        for j,(q,sgn,label) in enumerate(((a,1,'碰前'),(b,-1,'碰后'))):
            yy=340+j*143
            tag(205,yy,label,g.ink,150,cue(j+1))
            arr(516-157*sgn,yy,516+157*sgn,yy,q,6)
            point(516-157*sgn,yy,q,14)
            number(520,yy-45,('+' if sgn>0 else '−')+'m∣vₓ∣',q=q,size=28,appear=cue(j+1))
        if cue(3)>.02:
            arr(x+w+9,413,x+w+13+102*cue(3),413,o,6)
    else:
        u=during()*2
        X=x+17+(w-34)*abs(u-1)
        Y=y+154+54*u
        dash(x+17,y+208,x+w-17,y+154,b)
        dash(x+17,y+208,x+w-17,y+262,b)
        g.ball(X,Y,13,gold)
        bracket(x+2,y+h+50,x+w-2,y+h+50,a)
        tag(x+w/2,692,'横向往返距离  2L',a,650,cue(-1))

def track(x,y,t,fast,q,alpha=1):
    W=492
    box(x,y,W,84,q,9,3,.65)
    count=t*(2 if fast else 1)
    pos=x+15+(W-30)*fold(count*2+1)
    point(pos,y+42,q,13)
    if count%1<.07:
        dot(x+W,y+42,28,q,4,1-count%1/.07)
    X=735
    for j in range(1,int(count)+1):
        xx=X+717*j/(4 if fast else 2)
        line(xx,y+76,xx,y+76-34*(2 if fast else 1),q,7)
    line(X,y+76,X+720,y+76,g.sub,2)
    line(X+718*t/2,y-12,X+718*t/2,y+88,g.ink,2,.6)

def comparisons(n):
    a,b,o,_=colors()
    if n==9:
        for j in range(1,6):
            x=132+227*j
            v=cue(2,.92)
            if during()*6>=j:
                box(x-12-93*v,546-282/(1+7.75*v),24+186*v,282/(1+7.75*v),o,3)
        line(166,546,1500,546,g.sub,3)
        arr(166,546,166,199,g.sub,3)
        tag(145,166,'力',g.ink)
        note(1450,575,'时间',180)
        if cue(3)>.1:
            dash(168,546-5*282*24/(1495-168),1495,546-5*282*24/(1495-168),b,3)
            tag(795,312,'每一块的面积，都等于一次冲量',b,880,cue(3),35)
    elif n==10:
        tag(366,187,'只改横向速率',g.sub)
        tag(1130,187,'同样一段时间，数右壁收到的冲量',g.sub,740)
        for j,q in enumerate((b,o)):
            y=251+198*j
            track(112,y,during()*2,j,q)
            tag(365,y+122,'速率 × 2' if j else '原来',q)
            tag(1090,y+122,'4 次　·　每次 2 份' if j else '2 次　·　每次 1 份',q,670,cue(-1))
    elif n in (11,12,13,14):
        x,y,w,h=194,256,499,310
        for a0,b0 in [(1,1),(0,1),(0,0),(1,0)]:
            line(x+a0*w,y+b0*h,x+a0*w+101,y+b0*h-70,g.sub,2,.75)
        box(x+101,y-70,w,h,g.sub,2,2,.4)
        gas(x+6,y+6,w-12,h-12,29)
        box(x,y,w,h,b,3,4)
        poly([(x+w,y),(x+w+101,y-70),(x+w+101,y+h-70),(x+w,y+h)],o,a=.28)
        if n==11:
            d=51+35*cue(2)
            for j in range(3):
                yy=y+49+j*105
                arr(x-5,yy,x-5-d,yy,b,5)
                arr(x+w+57,yy-31,x+w+57+d,yy-31,o,5)
            tag(481,665,'一面向左，一面向右',g.sub,670,cue(2))
        elif n==12:
            for i in range(1,4):
                line(x+w+25.25*i,y-17.5*i,x+w+25.25*i,y+h-17.5*i,o,2)
                line(x+w,y+i*h/4,x+w+101,y+i*h/4-70,o,2)
            bracket(x,y+h+48,x+w,y+h+48,b)
            tag(454,667,'边长 L　·　每面面积 L²',b)
        elif n==13:
            ox,oy=411,428
            for j,(x1,y1,k) in enumerate(((691,428,'x'),(411,233,'y'),(238,548,'z'))):
                t=cue(j+1)
                if t>.04:
                    arr(ox,oy,mix(ox,x1,t),mix(oy,y1,t),o,4)
                    tag(x1+22,y1-18,k,o)
            note(470,656,'取平方，再取平均',625,g.sub,31,cue(-1))
        else:
            tag(460,648,'示意轨迹，统计所有分子的贡献',b,703,cue(2))
        return
    else:
        for j,q in enumerate((a,b)):
            x=135+735*j
            box(x,211,606,316,q,13,4)
            gas(x+8,y=224,w=590,h=291,count=(22 if j else 20),t=g.T,scale=1,arrows=n==15)
            tag(x+303,569,['气量 1.00 份','气量 1.10 份'][j],q)
            tag(x+303,168,'补气前' if not j else '恢复同温后',q)
    foot(2,-1)

def rulers(n):
    a,b,o,_=colors()
    if n in (17,18):
        y=390;X=158
        for j,label in enumerate(('绝对压强','压力表读数')):
            yy=y+158*j
            x=X+485*j
            tag(x+120,yy-96,label,b if not j else a,390)
            line(x,yy,1370,yy,g.sub,3)
            for i in range(0,26-10*j):
                xx=x+48.5*i
                line(xx,yy,xx,yy-(22 if i%5==0 else 11),g.ink,2)
                if i%5==0:tag(xx,yy+33,str(i*10),g.ink,120,z=24)
        v=0 if n==17 else cue(3,1)
        XX=X+485+485*v
        dash(XX,277,XX,549,o,3)
        for yy in (390,548):point(XX,yy,o,11)
        bracket(X,225,X+485,225,b)
        tag(X+242,180,'外界气压 100 kPa',b,520)
        if v>.1:
            bracket(X+485,225,XX,225,o)
            tag(X+728,180,'表压 100 kPa',o,455,v)
    elif n in (19,20,21,22):
        p=180 if n==22 else 200
        u=cue(2,1.38)
        if n==21:u=1
        if n==20:
            u=cue(3,1.12)
            gauge(1294,456,133,100+20*u,integer=True)
        for j,q in enumerate([b,o]):
            y=259+j*179
            v=p-j*m.OUTSIDE
            end=m.fill(p,1+.1*(1 if n==20 and not j else u))[j]
            tag(233,y,('绝对压强','压力表')[j],q,274,z=33)
            box(412,y-27,4*v,54,q,5,a=.81)
            box(412+4*v,y-27,4*(end-v),54,q,a=.28)
            line(412+4*v,y-37,412+4*v,y+37,q,4)
            line(412+4*end,y-33,412+4*end,y+33,q,3)
            tag(412+2*v,y,f'{v:.0f} kPa',ice if light() else navy,z=29)
            reveal=cue(-2) if j or n==22 else cue(2)
            if n==19 and j==1:tag(945,y,'？',o,120,z=52)
            else:
                number(412+4*end+104,y,f'{end:.0f}','kPa',q,36,178,reveal)
                if n in (21,22):
                    tag(412+2*v,y+76,f'增加 {end-v:.0f} kPa，约 {(end/v-1)*100:.1f}%',q,545,late())
    else:raise AssertionError(n)
    foot(2,-1)

def scene(n):
    a,b,o,d=colors()
    if n in (1,2,3,4,23,24):
        x=407 if n in (1,4,24) else 311
        r=246 if n in (1,4,24) else 179
        y=435 if r>200 else 456
        desk(x,y+r,534 if r>200 else 420)
        if n in (2,3,23):
            hose(454,535,684,459)
            p=100 if n!=23 else 120+22*(1-during(2,-1))
            gauge(684,351,157,p,0,150,'kPa',6,False,True)
            if n==3:
                for v in (110,120):
                    ang=pi*(.78+1.44*v/150)
                    dot(684+121*cos(ang),351+121*sin(ang),7,red if v==110 else mint)
                note(657,574,'你会选哪一格？',374,o,27,cue(2))
        basketball(x,y,r,cue(-1,1.12) if n==1 else (.95 if n in (4,23) else 0))
        if n==4:tag(x,y,'7 L',gold,338,1,63)
        if n==24:
            arr(797,436,689,436,gold,6)
            arr(517,436,613,436,ice,6)
            dot(653,436,31,mint,4)
        side({1:'第一章　气体',2:'先读表压',3:'空气多了 10%',4:'教学假设',23:'同一份气，温度在变',24:'回到桌边'}[n],
             2 if n in (1,2,3) else 1,-1,extra='不作为实际充气建议' if n==24 else '')
    elif n in (5,6,7,8):
        box_motion(n)
        side(['一个理想方盒','垂直墙面的分量','墙收到的冲量','只看同一面墙'][n-5],2,-1)
    elif n in (11,12,13,14):
        comparisons(n)
        side(['总的，还是局部的？','把力摊开','三个方向','统计许多微小撞击'][n-11],2,-1)
    elif n in (9,10,15,16):comparisons(n)
    else:rulers(n)

def closing():
    if g.T<g.playing[1][0]:
        basketball(1191,402,167,1)
        gauge(1392,262,96,120,0,150,'kPa',6,False,True)
    elif g.T<g.playing[2][0]:
        for j in range(2):
            y=309+j*155
            line(973+145*j,y,1453,y,gray,3)
            for k in range(0,13-4*j):
                x=973+145*j+36.25*k
                line(x,y,x,y-19 if k%4==0 else y-9,ice,2)
                if k%4==0:tag(x,y+33,str(50*k//4),ice,97,z=23)
            point(973+145*j,y,[mint,gold][j],10)
        tag(1200,563,'零点可以不同',gold,520,1,32)
        dash(1118,290,1118,469,mint)
    else:
        tag(1238,190,'只测到两个正压读数',mint,492,1,29)
        line(1004,502,1470,502,gray,3)
        line(1004,502,1004,244,gray,3)
        tag(1004,546,'0',gray,68)
        tag(1374,594,'压强 / kPa',gray,255)
        for i in (1,2):
            x=1004+194*i
            y=290+63*i
            tag(x,546,str(20*i),ice,93)
            line(x,502,x,488,ice,3)
            point(x,y,mint,11)
        line(1198,353,1392,416,mint,4)
        u=cue(-1,.91)
        if u>.001:dash(1198,353,1198-194*u,353-63*u,gold,3)
        tag(1004,290,'？',gold,75,cue(-1),51)

def poster():
    hose(1233,621,1391,419)
    desk(1147,760,442)
    basketball(1131,507,246,.79)
    gauge(1399,357,144,100,0,150,'kPa',6,False,True)


def frame(row,t,burn=True):
    return compose(row,t,scene,PAPER_SHOTS,closing,burn)

if __name__=='__main__':
    g.main(TITLES,frame)
