"""EP004. Draw at the spoken cue boundaries, with all energy transfers driven by model.py."""
from math import cos, sin, pi, exp, sqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if Path.cwd() != HERE:
    raise SystemExit("请在第四集目录运行 studio/art.py")
sys.path.insert(0, str((HERE if (HERE/"pipeline").is_dir() else HERE.parent)/"pipeline"))
import cairo
import graphics as g
from graphics import (
    E, arr, box, blue, clamp, col, dot, ease, finish, glow, gold, grad, gray,
    ice, line, local, mint, navy, poly, red, txt,
)
from model import COLD, WARM, EVEN, HOT, CASES, PREHEAT, GAIN, Flask, thin

TITLES = [
    "七十度，能再热一点吗？", "杯子自己也吸热", "两只内胆的初温",
    "同一壶，各两百克", "先碰到哪一层？", "真空隔开了谁？",
    "把时间停在这里", "先只算两样东西", "能取平均数吗？",
    "把茶当水算", "一格，六十焦耳", "一度换十四度",
    "两头一起走", "温差缩小十五度", "同样的热量，传三回",
    "两边各算一遍", "谁的初温更有分量？", "换到暖过的杯子",
    "只走一回", "这两度，跟谁比？", "预热的能量去了哪儿？",
    "哪一边该更热？", "热流掉了头", "七十变七十一",
    "回到开头的问号", "把内胆想得再薄些", "用温水，做两回",
    "在同一时刻读数", "公式管到什么时候？", "下一问 · 球皮里面",
]
AMBER, GLASS, INK = "ed9c48", "a7eeed", "0b2738"
PAPER, BROWN, TEAL, RUST, COBALT = "fff9e9", "865222", "086d71", "ad402a", "235f9a"


def cue(n, span=.56, advance=.02):
    """Cue numbers start at one within each take."""
    return ease((g.T-g.playing[n-1][0]+advance)/span)


def mix(x,y,p):
    return x+(y-x)*p


def ellipse(x, y, rx, ry, color, w=0, alpha=1):
    c=g.c
    c.new_path()
    c.save()
    c.translate(x,y)
    c.scale(rx,ry)
    c.arc(0,0,1,0,2*pi)
    c.restore()
    finish(color,w,alpha)


def dash(x,y,X,Y,color,w=2,a=.55):
    g.c.set_dash([9,9])
    line(x,y,X,Y,color,w,a)
    g.c.set_dash([])


def path(ps,color,weight=4,alpha=1,dotted=False):
    if len(ps)<2:
        return
    if dotted:
        g.c.set_dash([10,10])
    poly(ps,color,weight,alpha)
    if dotted:
        g.c.set_dash([])


def point(x,y,q,solid=True,r=10):
    glow(x,y,r*3.6,q,.25)
    dot(x,y,r+2,navy if g.ink==ice else PAPER)
    dot(x,y,r,q,0 if solid else 4)


def label(x,y,s,q=None,w=None,z=25,a=1):
    q=q or g.accent
    w=w or max(129,len(s)*(z+1)+42)
    box(x-w/2,y-24,w,48,q,24,a=a*.115)
    txt(x,y,s,z,q,b=1,a=a,maxw=w-21)


def lead(x,y,s,q=None,a=1,width=660,z=29):
    q=q or g.accent
    line(x,y,x+39,y,q,5,a)
    txt(x+57,y,s,z,q,-1,1,a=a,maxw=width)


def note(s,y=702,q=None,z=32,a=1):
    txt(800,y,s,z,q or g.sub,b=1,a=a,maxw=1400)


def fraction(x,y,up,low,w,q,z=38,a=1):
    txt(x,y-z*.88,up,z,q,b=1,a=a,maxw=w-8)
    line(x-w/2,y,x+w/2,y,q,3,a)
    txt(x,y+z*.88,low,z,q,b=1,a=a,maxw=w-8)


def vapour(x,y,s,amp):
    if amp<=0: return
    for k in range(3):
        pts=[(x+(k-1)*44*s+14*s*sin(6*j/23+1.8*g.T+k),y-j/23*112*s)
             for j in range(24)]
        path(pts,ice,5*s,.32*amp)


def sealed(x,y,progress=0,w=190,h=96):
    if progress>=1: return
    c=g.c
    c.save()
    c.translate(x,y-h/2)
    c.scale(1,max(.001,1-progress))
    box(-w/2,0,w,h,grad(0,0,0,h,"ffdf90","f5ae50"),8)
    poly([(w/2-21,h),(w/2,h-21),(w/2-21,h-21)],"fff0c3")
    line(-w*.34,10,w*.34,10,BROWN,1,.35)
    txt(0,h*.52,"?",min(55,h*.58),INK,b=1)
    c.restore()


def clock(x,y,r,minute,cap=10):
    dot(x,y,r,navy)
    dot(x,y,r,GLASS,3,.72)
    for j in range(60):
        t=j*pi/30-pi/2
        w=r-(15 if j%5==0 else 8)
        line(x+w*cos(t),y+w*sin(t),x+(r-4)*cos(t),y+(r-4)*sin(t),
             ice,2.6 if j%5==0 else 1,.6)
    t=2*pi*minute/cap-pi/2
    if minute>0:
        g.c.new_path()
        g.c.arc(x,y,r-19,-pi/2,t)
        finish(gold,5)
    line(x,y,x+(r-26)*cos(t),y+(r-26)*sin(t),gold,4)
    dot(x,y,6,ice)


def tint(a,b,k):
    return ''.join(f'{round(mix(int(a[j:j+2],16),int(b[j:j+2],16),clamp(k))):02x}'
                   for j in range(0,6,2))


def metal(l,r):
    return grad(l,0,r,0,"647d8a","daf0ec","9cb8bf","f8f8e8","56717f")


def flask(x,y,s=1,fill=.85,cap=1,wall=25,cut=1,tag=None,water=False,probe=False):
    """Cutaway, centred at the foot. Rim is 370 units up. The thin gap is evacuated."""
    c=g.c
    local(x,y,s)
    ellipse(3,1,166,13,"03111d",alpha=.27)
    stripe=mint if tag!="乙" else gold
    liner=tint("59bbdc","ff9b50",(wall-25)/46)
    if wall>71:
        liner=tint(liner,"fa6457",(wall-71)/14)
    shell=grad(-128,0,128,0,"10364c","237281","358697","1d5c6c","0f384f")
    box(-129,-331,258,330,shell,35)
    box(-129,-331,258,330,"99d5d8",35,2.2,.8)
    box(-116,-381,232,74,metal(-116,116),11)
    for k in (0,1,2):
        line(-113,-364+k*9,113,-364+k*9,INK,2,.6)
    box(-125,-29,250,27,metal(-125,125),12)
    box(-116,-15,232,11,INK,5,a=.9)
    ellipse(0,-378,117,10,"bcd7d9")
    ellipse(0,-378,102,7,navy)
    # The shell opens horizontally along the centre, revealing wall and tea.
    if cut>0:
        c.save()
        c.rectangle(-140*cut,-389,280*cut,390)
        c.clip()
        box(-114,-337,228,308,navy,23)
        box(-111,-337,222,308,GLASS,23,1.4,.85)
        box(-94,-365,188,318,grad(0,-352,0,-50,liner,tint(liner,"fff4d6",.4),liner),23)
        box(-94,-377,188,51,liner)
        box(-80,-379,160,317,"112b3b",13)
        if fill>.005:
            h=300*fill
            c.save()
            c.new_path()
            c.rectangle(-80,-375,160,300)
            c.rectangle(-68,-87,136,25)
            for i in [-68,68]:
                c.arc(i,-74,12,0,2*pi)
                c.new_sub_path()
            c.clip()
            q=grad(0,-62-h,0,-62,*(["87f5e8","3bacc4","187596"] if water
                                   else ["ffce69","de8735","af4d21"]))
            box(-81,-62-h,162,h,q)
            for k in range(4):
                xx=-49+k*32
                z=-73-(g.T*12+69*k)%max(1,h-18)
                dot(xx+5*sin(z*.03),z,2+k%3,ice,0,.3)
            if h>7:
                box(-71,-62-h,12,h-7,ice,6,a=.17)
            ellipse(0,-62-h,80,6,GLASS if water else "ffdf8f")
            c.restore()
        c.restore()
    if probe:
        line(29,-440,29,-187,INK,12)
        line(29,-440,29,-187,"d4e6e9",7)
        dot(29,-184,7,"fffaf0")
    if cap>0:
        dy=-53*(1-cap)
        c.save()
        c.translate(0,dy)
        c.push_group()
        box(-132,-424,264,92,shell,22)
        box(-132,-424,264,92,"92cdd3",22,2,.92)
        for j in range(-116,118,8):
            line(j,-410,j,-367,ice,2,.16)
        box(-134,-354,268,22,metal(-133,133),6)
        line(-128,-334,128,-334,stripe,4)
        if tag:
            box(-33,-413,66,49,stripe,13)
            txt(0,-389,tag,33,INK,b=1)
        c.pop_group_to_source()
        c.paint_with_alpha(min(1,cap*2))
        c.restore()
    c.restore()


def heat_path(x,y,X,Y,q=gold,power=1,count=4):
    """Moving dots follow exactly the direction of net transfer."""
    if power<=.01: return
    c=g.c
    c.push_group()
    arr(x,y,X,Y,q,4)
    for k in range(count):
        p=(g.T*.63+k/count)%1
        u,v=mix(x,X,p*.84),mix(y,Y,p*.84)
        glow(u,v,20,q,.52)
        dot(u,v,3+3*sin(pi*p),q)
    c.pop_group_to_source()
    c.paint_with_alpha(clamp(power))


def spout(x,y,z,alpha):
    if alpha<.001: return
    c=g.c
    c.push_group()
    local(x,y,z)
    c.rotate(.19)
    ellipse(-258,-7,77,60,GLASS,10)
    poly([(-137,30),(-34,-10),(-8,-37),(7,-31),(-22,23),(-148,89)],"afdcd3")
    path([(-123,42),(-37,7),(0,-29)],ice,5,.45)
    box(-290,-75,193,173,grad(-283,-72,-125,65,"e0efe4","84c9c0","417b80"),51)
    box(-270,-91,158,33,metal(-269,-115),14)
    box(-212,-109,39,24,"79b5b1",8)
    txt(-191,14,"茶",49,INK,b=1,serif=True)
    c.restore()
    c.pop_group_to_source()
    c.paint_with_alpha(clamp(alpha))


def flow(x,y,Y,s,p,q=gold):
    """Short liquid stream ending at the growing meniscus."""
    if p<.005 or p>.995: return
    a=clamp(min(p,1-p)*12)
    line(x,y,x,Y,q,21*s*a,.94)
    line(x-4*s,y,x-4*s,Y,ice,3*s*a,.55)
    for i in range(5):
        dot(x+6*s*sin(i*1.9),mix(y,Y,(i/5+g.T*1.7)%1),5*s*a,"ffe6a6")


def opening():
    n=g.i
    if n==1:
        p=E(.03,.268)
        lid=cue(2,.75)
        q=cue(3)
        last=cue(4,.72)
        glow(1110,444,440,"157380",.28)
        flask(1110,703,1.04,.84*p,lid,25,probe=False)
        spout(1110-65*lid,257-32*lid,.75,1-lid)
        flow(1110,232,703-1.04*(62+252*p),1,p)
        lead(120,206,"刚倒进杯子",gold,a=1-.38*q)
        txt(118,341,"70 ℃",130,gold,-1,1)
        line(118,455,676,455,gray,2,.68)
        txt(120,529,"等一会儿",47,ice,-1,1,a=cue(2))
        txt(116,630,"会更烫吗？",73,mint,-1,1,a=q,serif=True)
        if lid>.01:
            clock(862,291,63,2.5*E(.315,.64))
        if q>.01:
            line(1142,521,1142,212,ice,6,q)
            dot(1142,521,10,ice,0,q)
            box(1029,159,226,97,"193b4b",18,a=q)
            box(1029,159,226,97,mint,18,3,q)
            h=q*1.02
            sealed(1142,207,w=204*h,h=83*h)
        if last>0:
            txt(1391,207,"> 70 ℃",42,gold,b=1,a=last)
    elif n==2:
        p=cue(2,1.14)
        flask(1173,694,1.13,.86,1,25,p)
        box(90,145,817,88,PAPER,10)
        txt(498,189,"§0.4  物理化学课程的学习方法 · 第 7–8 页",39,INK,b=1)
        lead(117,272,"上一集",gray)
        txt(117,333,"茶怎样变凉？",50,ice,-1,1,serif=True)
        box(118,384,562,5,gray,2,a=.26)
        lead(117,440,"这一次",mint,cue(2))
        txt(117,528,"先算杯子吸的热",55,mint,-1,1,a=cue(3),serif=True)
        for sign in (-1,1):
            for i in range(3):
                heat_path(1173+30*sign,425+65*i,1173+93*sign,425+65*i,INK,p,2)
        if p>0:
            path([(1077,405),(982,405),(936,449),(850,449)],GLASS,3,p)
            point(1077,405,GLASS,r=7)
            txt(828,448,"内胆",36,GLASS,1,1,a=p)
        txt(117,639,"茶   →   内胆",41,gold,-1,1,a=cue(3,.8))
    else:
        line(800,180,800,696,gray,2,.3)
        for j,(f,tag,x,color) in enumerate([(COLD,"甲",326,mint),(WARM,"乙",1026,gold)]):
            p=cue(2 if j==0 else 3) if n==3 else 1
            b=cue(2 if j==0 else 4) if n==3 else 1
            r=(cue(1,1.24) if j==0 else cue(2,1.16,-.47)) if n==4 else 0
            if j and n==3:
                warm=cue(5,.68)
                # The pour is timed to the spoken verb. The last frame has no water.
                at=next(a for a,b,s in g.playing if "全倒掉" in s)
                pour=ease((g.T-at)/1.7)
                angle=1.68*sin(pi*pour)**2
                c=g.c
                c.save()
                c.translate(x,476)
                c.rotate(-angle)
                flask(0,178,.91,0,0,25+30*warm,water=True)
                c.restore()
                # Keep the surface horizontal. It meets the low rim, then
                # follows that rim down until even the last corner drains.
                co,sn=cos(angle),sin(angle)
                corners=[(x+u*co+v*sn,476-u*sn+v*co)
                         for u,v in [(-72,-166),(72,-166),(72,121),(-72,121)]]
                x0,y0=corners[0]
                if 0<warm and pour<.5 and co>0:
                    top=max(y0,476+(121-196*warm)*co)
                    c.save()
                    c.move_to(*corners[0])
                    for pt in corners[1:]:
                        c.line_to(*pt)
                    c.close_path()
                    c.clip()
                    box(x-220,top,440,370,grad(x,top,x,top+140,"85eced","2589ae"))
                    line(x-220,top,x+220,top,GLASS,5)
                    c.restore()
                    if top==y0:
                        path([(x0,y0),(x0-12,y0+22),(x0-21,655)],GLASS,8)
                if .18<pour<.78:
                    line(807,659,947,659,GLASS,5)
                b=ease((pour-.72)/.23)
            else:
                flask(x,654,.91,r*.84,0 if n==3 else cue(3,.62,-.04),
                      25+(f.liner-25)*p,tag=tag,water=n==3)
            if n==4:
                if j==1:
                    move=cue(2,.65,.18)
                    spout(326+700*move-48*cue(3),208-15*sin(pi*move),.43,1-cue(3,.52))
                flow(x,196,654-.91*(62+r*252),.95,r)
            a=x+(235 if j and n==3 else 170)
            label(a+70,262,tag+" 杯",color,w=140)
            txt(a,326,"内胆初温",31,g.sub,-1,1)
            txt(a,408,f"{f.liner:g} ℃",56,color,-1,1,a=b)
            if n==3:
                txt(a,537,("回到室温" if j==0 else "温水预热"),39,ice,-1,1,a=warm if j else p)
                if j:
                    txt(a,601,"预热水已倒空" if pour>.74 else "倒掉预热水",39,GLASS,-1,1,a=cue(6,.22))
            else:
                txt(a,519,"茶  70 ℃",33,ice,-1,1,a=cue(1))
                txt(a,590,"200 g",48,ice,-1,1,a=cue(2))
                q=cue(3) if j==1 else cue(3,.68)
                if q>.005: sealed(x,487,w=109*q,h=96*q)
        if n==4:
            note("乙杯会比甲杯热几度？",710,gold,36,cue(4))
        else:
            note("同样的杯子，不同的内胆初温",710,gray,30,cue(1))


def layers(x,y,s,h,phase=1):
    """Enlarged side wall, from liquid to ambient air."""
    local(x,y,s)
    box(0,0,227,h,grad(0,0,0,h,"ffc860","bf5a25"),4)
    box(227,0,63,h,metal(227,290))
    box(290,0,144,h,"05192b")
    box(434,0,58,h,metal(434,492))
    for j in range(21):
        line(230,j*h/21,285,j*h/21+12,navy,1,.14)
        line(440,j*h/21,487,j*h/21+12,navy,1,.14)
    for j in range(14):
        dot(22+(j*63)%184,21+(j*101-g.T*10)%(h-42),3,ice,0,.43)
    for u,k,q in [(90,"茶",gold),(260,"内胆",ice),(362,"真空",mint),(475,"外壳",ice)]:
        txt(u,-38,k,30,q,b=1)
    if phase>0:
        line(226,3,226,h-3,"fff0b4",7,phase)
        for k in [1,2,3]:
            heat_path(96,k*h/4,257,k*h/4,INK,phase,4)
    g.c.restore()


def walls():
    n=g.i
    if n==5:
        p=cue(2,1.15)
        r=cue(3,.9)
        flask(443-58*p,699,1.12,.83,1,25,p)
        if p<.999:
            for k in range(3):
                path([(622+10*sin(5*t/24+g.T),389+80*t/24-73*k)
                      for t in range(25)],blue,4,1-p)
            lead(745,270,"手碰的是外壳",GLASS,1-p)
            txt(739,400,"外面摸着不烫",66,ice,-1,1,a=1-p,serif=True)
            txt(744,534,"里面呢？",55,gold,-1,1,a=1-p)
        if p>.005:
            c=g.c
            c.push_group()
            for m in [0,1]:
                dash(523,418+80*m,841,271+305*m,GLASS)
            box(454,418,68,80,ice,6,3)
            layers(840,271,1.08,285,r)
            txt(1092,655,"热茶先接触内胆",44,mint,b=1,a=r)
            c.pop_group_to_source()
            c.paint_with_alpha(p)
        return
    if n==6:
        p=cue(2)
        q=cue(3)
        r=cue(4)
        layers(128,265,1.20,299,r)
        x=128+362*1.2
        for k in range(3):
            y=352+99*k
            dash(x-78,y,x+79,y,gray,2,.35)
            dot(x-78+157*((g.T*.14+k*.35)%1),y,5,red,0,.72*p)
        label(562,682,"真空夹层",mint,214,29)
        lead(888,232,"向外散热",GLASS)
        txt(890,318,"慢下来",58,ice,-1,1,a=p,serif=True)
        txt(892,396,"杯口导热和热辐射仍在",30,gray,-1,a=p)
        line(887,454,1463,454,gray,2,.35)
        lead(888,519,"杯内传热",gold,q)
        txt(892,608,"茶   →   内胆",55,gold,-1,1,a=r)
        return
    if n==7:
        p=.09+.91*cue(2,3.52,.4)
        stop=cue(3,.75)
        dash(1198,192,1198,631,mint,3,stop)
        label(1270,191,"先停在这里",mint,257,30,stop)
        arr(234,632,1458,632,gray,3)
        arr(234,632,234,174,gray,3)
        txt(108,167,"温度",31,ice,b=1)
        txt(1447,685,"时间",29,gray,1,1)
        for j,color in enumerate((gold,blue)):
            def value(u):
                # An illustrative approach to one temperature, not a fitted time constant.
                r=(1-exp(-5.3*u))/(1-exp(-5.3))
                st=COLD.at(r)
                return st.tea if not j else st.liner
            def link(u):
                return (253+945*u,228+(70-value(u))*7.32)
            x,y=link(p)
            txt(195,link(0)[1],["热茶","内胆"][j],32,color,1,1)
            path([link(k/150) for k in range(int(150*p)+1)]+[(x,y)],color,6)
            point(x,y,color,r=10)
        if stop>.01:
            dot(1198,250,22,mint,3,stop)
            txt(1233,266,"近似同温",36,mint,-1,1,a=stop)
        if cue(4)>.001:
            for k in (-1,1):
                box(1214+k*17-9,430,18,62,mint,5,a=cue(4))
        note("只看刚倒入后的一小段   ·   曲线示意",705,ice,41)
        return
    p=cue(2)
    q=cue(3)
    r=cue(4)
    lead(122,202,"短时间内，先算杯内",TEAL,z=41)
    c=g.c
    c.set_dash([12,10])
    box(119,296,739,245,TEAL,40,3)
    c.set_dash([])
    for j,(name,k,color) in enumerate([("茶",279,RUST),("内胆",694,COBALT)]):
        dot(k,418,86,color,0,.14)
        dot(k,418,86,color,3,.8)
        txt(k,418,name,49,color,b=1,serif=True)
    heat_path(376,418,595,418,RUST,r)
    txt(488,359,"传热",28,RUST,b=1,a=r)
    txt(480,602,"各自温度均匀   ·   没有额外加热",41,g.sub,b=1)
    line(928,189,928,626,g.sub,2,.3)
    lead(1008,202,"这几项暂略",RUST,p)
    for j,msg in enumerate(["杯盖吸收的热","蒸发带走的热","传向外界的热"]):
        y=304+j*116
        a=cue(2,.42,-.64*j)
        txt(985,y,msg,41,g.ink,-1,1,a=.45+.55*a)
        txt(1416,y,"≈ 0",41,TEAL,b=1,a=q)
    line(130,649,1470,649,g.sub,1,.5)
    note("茶放出的热量   =   内胆吸收的热量",701,RUST,39,r)


def block(x,y,w,h,q,a=1):
    box(x-w/2,y-h/2,w,h,q,7,a=a)
    line(x-w*.36,y-h*.32,x+w*.36,y-h*.32,PAPER,2.3,a*.55)


def blocks(x,y,count,q,rise=1,pitch=60,h=64):
    for j in range(count):
        a=ease(clamp(rise*count-j)*1.4)
        block(x+j*pitch,y+12*(1-a),pitch-8,h,q,a)


def scale(x,X,y,lo,hi,step=1):
    line(x,y,X,y,g.sub,3,.7)
    for i in range(round((hi-lo)/step)+1):
        u=mix(x,X,i*step/(hi-lo))
        h=17 if i%5==0 else 8
        line(u,y-h,u,y+h,g.sub,2,.6)
    return lambda a:mix(x,X,(a-lo)/(hi-lo))


def heat():
    n=g.i
    if n==9:
        p=cue(2)
        r=cue(3)
        m=cue(4)
        pos=scale(226,1374,365,25,70)
        for k,v,q,label_ in [(0,25,COBALT,"内胆"),(1,70,RUST,"茶")]:
            x=pos(v)
            point(x,365,q,r=15)
            txt(x,199,label_,34,q,b=1)
            txt(x,280,f"{v} ℃",57,q,b=1)
            if r>0:
                txt(x,460,"升高 1 K",35,q,b=1,a=r)
                txt(x,528,"需要多少热？",34,q,b=1,a=r)
        txt(800,218,"(25 + 70) ÷ 2",51,g.ink,b=1,a=cue(1))
        txt(820,298,"47.5 ℃ ？",52,g.sub,b=1,a=p)
        dot(800,365,14,g.sub,3,p)
        if p>.01:
            dash(800,389,800,490,g.sub,a=.4*p)
            label(800,526,"只有热容相等才这样算",RUST,382,29,m)
        line(159,612,1441,612,g.sub,2,.3)
        note("温度变化一样，需要的热量却可能不同",681,TEAL,41,m)
    elif n==10:
        p=1
        q=cue(3)
        m=cue(4,1.25)
        r=cue(5)
        label(248,201,"把茶当水算",RUST,285,41)
        txt(1469,202,"每升高 1 K",30,g.sub,1,1)
        # One amber square per gram. Two hundred form a rectangular array.
        for j in range(200):
            a=clamp(m*222-j*1.06) if j else p
            if a>.01:
                col0=j%20
                row0=j//20
                block(mix(317,130,m)+col0*31,mix(407,301,m)+row0*31,
                      26+(1-m)*58,26+(1-m)*58,RUST if j==0 else "d88032",a)
        txt(418,646,"1 g" if m<.2 else "200 g",46,RUST,b=1,a=p)
        line(802,266,802,672,g.sub,2,.35)
        lead(883,291,"比热容（近似）",TEAL,p)
        txt(879,370,"4.2 J / (g·K)",50,g.ink,-1,1,a=q)
        lead(883,485,"这份茶的热容",RUST,m)
        txt(886,549,"200 g × 4.2 J/(g·K)",42,g.ink,-1,1,a=m)
        txt(879,640,"= 840 J/K",62,RUST,-1,1,a=r)
    elif n==11:
        lead(109,187,"升高 1 K，要给多少热？",TEAL)
        txt(1475,187,"茶的热容   840 J/K",43,RUST,1,1)
        p,q,r=cue(2),cue(3),cue(4)
        for j,(name,color,count,Q,a) in enumerate([("茶",RUST,14,840,1),("内胆",COBALT,1,60,q)]):
            y=323+178*j
            txt(122,y,name,49,color,-1,1,a=1 if not j else p,serif=True)
            blocks(364,y,count,color,cue(1,1.42) if not j else a)
            txt(1475,y,f"{Q} J",51,color,1,1,a=cue(1,1) if not j else a)
            if j:
                txt(467,y,"本例假设",30,g.sub,-1,1,a=p)
        line(121,595,1474,595,g.sub,2,.28)
        block(564,675,49,57,TEAL,r)
        txt(622,675,"1 格  =  60 J",45,TEAL,-1,1,a=r)
        txt(1462,675,"温差 1 K = 1 ℃",30,g.sub,1,1,a=r)
    else:
        p=cue(2,.67)
        q=cue(3,.82)
        r=cue(4,1.5,.08)
        txt(112,192,"1 格  =  60 J",36,TEAL,-1,1)
        txt(1484,192,"同样的热量，换个方向看",31,g.sub,1,1,a=p)
        txt(119,301,"茶",48,RUST,-1,1,serif=True)
        txt(119,542,"内胆",48,COBALT,-1,1,serif=True)
        for j in range(14):
            x=368+60*j
            t=ease((q*.37+r*.93-.3*(j/13)))
            box(x-26,266,52,70,RUST,7,2,.5)
            block(x,mix(301,542,t),52,70,tint(RUST,COBALT,t))
        block(368,542,52,70,COBALT,1-p)
        txt(1492,301,"14 格",45,RUST,1,1,a=1-p)
        txt(1492,542,"1 格",45,COBALT,1,1,a=1-p)
        txt(1492,301,"−1 K",50,RUST,1,1,a=p)
        txt(1492,542,"+14 K",50,COBALT,1,1,a=r)
        label(800,421,"同为 840 J",TEAL,256,31,ease((r-.71)/.29))
        line(114,628,1483,628,g.sub,2,.3)
        note("840 J ÷ (60 J/K) = 14 K",693,TEAL,45,r)


def reading(v):
    return f"{round(v)}" if abs(v-round(v))<.049 else f"{v:.1f}"


def track(f,p,step,caption,second=None):
    """Common temperature axis. The two markers approach until their temperatures coincide."""
    st=f.at(p)
    hot=f==HOT
    start=55 if f==WARM else 70 if hot else 25
    end=85 if hot else 70
    q=red if hot else blue
    pos=scale(203,1397,433,start,end)
    x,X=pos(st.liner),pos(st.tea)
    # The difference must equal the two displayed readings, even mid-step.
    terr=abs(round(st.tea,1)-round(st.liner,1)) if g.i in (14,24) else abs(st.tea-st.liner)
    for i in range(start,end+1,5):
        txt(pos(i),488,str(i),28,gray,b=1)
    txt(1520,433,"℃",30,gray,1,1)
    for u,v,k,color in [(pos(f.liner),x,"内胆",q),
                         (pos(f.tea),X,"茶",gold)]:
        line(u,433,v,433,color,9,.75)
        dot(u,433,8,color,2)
        line(v,433,v,401 if k=="茶" else 465,color,3)
        point(v,433,color,r=12)
    if terr<.01:
        dot(X,433,20,mint,4)
    if g.i==13 and cue(4)>.01:
        for a,b,col_ in [(x,x+130,q),(X,X-69,gold)]:
            arr(a,379,mix(a,b,cue(4)),379,col_,4)
    for j,(name,v,k,col_) in enumerate([("内胆",st.liner,326,q),("茶",st.tea,1274,gold)]):
        if hot: k=1600-k
        txt(k,194,name,34,col_,b=1)
        txt(k,291,f"{reading(v)} ℃",67,col_,b=1)
    txt(800,206,"温差" if terr>.01 else "共同温度",28,g.sub,b=1,a=step)
    txt(800,288,(f"{reading(terr)} K" if terr>.01 else f"{f.common:g} ℃"),
        55,mint,b=1,a=step)
    line(552,183,552,326,gray,2,.24)
    line(1048,183,1048,326,gray,2,.24)
    if terr>.01:
        line(x,433,X,433,ice,3,.85)
        point(x,433,q,r=11)
        point(X,433,gold,r=11)
    if g.i!=13:
        k=pos(f.tea)
        txt(k,371,f"始于 {f.tea:g}",24,gold,b=1)
        k=pos(f.liner)
        txt(k,371,f"始于 {f.liner:g}",24,q,b=1)
    if caption:
        txt(800,594,caption,45,ice,b=1,maxw=1370)
    if second:
        txt(800,695,second,31,g.sub,b=1,maxw=1380)


def meet():
    n=g.i
    if n==13:
        track(COLD,0,cue(3),"甲杯   ·   内胆和茶，一冷一热",
              "同一把温度尺，两头往中间靠" if cue(4)>.2 else "")
        d=cue(4)
        if d>.001:
            for v,k in [(203,1),(1397,-1)]:
                dot(v+60*k*d,433,7,ice,0,d)
        return
    if n==14 or n==15:
        if n==14:
            p=cue(1,2.78)/3
            title="第 1 份    ·    840 J"
            if cue(2)>.3: title="这一步共    茶 −1 K     内胆 +14 K"
            if cue(4)>.25: title="温差少了  1 + 14 = 15 K"
        else:
            p=(1+cue(1,1.48)+cue(2,1.50))/3
            title="第 2 份    ·    840 J" if cue(2)<.12 else "第 3 份    ·    840 J"
            if cue(3)>.15: title="茶一共降了 3 K"
            if cue(4)>.15: title="茶 −3 K      内胆 +42 K"
        track(COLD,p,1,title)
        for i in range(3):
            x=247+125*i
            box(x,661,112,38,gold,7,2,.48)
            w=109*clamp(p*3-i)
            if w>.5:
                box(x+1,662,w,36,gold,6)
        txt(674,681,"每份 840 J   ·   每份用时未必相同",31,gray,-1,1)
        return
    if n==16:
        txt(119,200,"甲杯 · 共同温度",39,TEAL,-1,1)
        pos=scale(500,1160,213,25,70,3)
        for temp,q in [(25,COBALT),(70,RUST)]:
            point(pos(temp),213,q,r=10)
            txt(pos(temp),166,f"{temp}",32,q,b=1)
        v=pos(COLD.common)
        line(v,183,v,242,TEAL,5)
        point(v,213,TEAL,r=12)
        txt(1480,201,f"{COLD.common:g} ℃",59,TEAL,1,1)
        line(129,269,1478,269,g.sub,2,.4)
        for j,(q,title,expr) in enumerate([(RUST,"茶放热","840 × (70 − 67)"),
                                            (COBALT,"内胆吸热","60 × (67 − 25)")]):
            y=354+149*j
            txt(125,y,title,43,q,-1,1)
            txt(507,y,expr,47,g.ink,-1,1,a=cue(2,.35,.18-.56*j))
            txt(1479,y,f"= {COLD.heat:.0f} J",50,q,1,1,a=cue(4,.26,.22))
        line(129,587,1478,587,g.sub,2,.4)
        txt(126,659,"两边传递的热量相等，温度变化相差 14 倍。",38,TEAL,-1,1,a=cue(4,.78,-.55))
        txt(1476,708,"热容用 J/K，温差用 K",41,g.sub,1)
        return
    p=cue(2)
    q=cue(3)
    r=cue(4,1.0)
    txt(803,199,"840 × (70 − T)   =   60 × (T − 25)",43,g.ink,b=1)
    txt(231,359,"T  =",52,g.ink,b=1,a=p)
    fraction(738,359,"840 × 70  +  60 × 25","840 + 60",723,TEAL,49,p)
    txt(1325,359,"= 67 ℃",55,RUST,b=1,a=p)
    pos=scale(186,1414,587,25,70,3)
    for v,s,qc in [(25,"内胆   25 ℃",COBALT),(70,"茶   70 ℃",RUST)]:
        point(pos(v),587,qc,r=12)
        txt(pos(v),670,s,31,qc,b=1)
    txt(752,675,"热容比    840 ∶ 60  =  14 ∶ 1",38,TEAL,b=1,a=q)
    if r>.001:
        x=pos(mix(47.5,COLD.common,r))
        point(x,587,TEAL,r=14)
        line(x,572,x,539,TEAL,3)
        txt(x,502,"67 ℃" if r>.999 else "",37,TEAL,b=1)


def compare():
    n=g.i
    if n==18:
        p,q,r=cue(2,.93),cue(3),cue(4)
        for j,(x,f,sign,color,a) in enumerate([(306,COLD,"甲",mint,1),(985,WARM,"乙",gold,p)]):
            flask(x,639,.91,.83,1,f.liner,tag=sign)
            k=x+167
            txt(k,303,"内胆初温",30,g.sub,-1,1)
            txt(k,375,f"{f.liner:g} ℃",50,color,-1,1,a=a)
            txt(k,486,"茶  70 ℃",35,ice,-1,1,a=q if j else 1)
            txt(k,569,"差 15 K" if j else "差 45 K",35,color,-1,1,a=r if j else 1)
        line(803,201,803,632,g.sub,2,.35)
        note("只改一个数    ·    内胆的初始温度",704,gold,34,p)
    elif n==19:
        p=cue(2,2.16,.24)
        s="乙杯   ·   只传 1 份，840 J" if p<.995 else "乙杯   ·   茶 −1 K，内胆 +14 K"
        track(WARM,p,1,s)
        a=cue(4)
        txt(784,692,"甲杯   67 ℃",37,mint,1,1,a=a)
        txt(1008,692,"乙杯   69 ℃",37,gold,1,1,a=a)
        txt(1082,692,"多 2 ℃",37,ice,-1,1,a=a)
    elif n==20:
        pos=scale(230,1370,428,67,70,.2)
        p,q,r=cue(2,.92),cue(3),cue(4,.8)
        for v,s,col_,a in [(67,"甲杯",COBALT,p),(69,"乙杯",TEAL,1),(70,"刚倒出",RUST,q)]:
            x=pos(v)
            line(x,428,x,387,col_,4,a)
            dot(x,428,14,col_,0,a)
            txt(x,202,s,35,col_,b=1,a=a)
            txt(x,305,f"{v} ℃",64,col_,b=1,a=a)
        if p>.01:
            arr(pos(67),512,pos(67+2*p),512,TEAL,6)
            txt(pos(68),577,"比甲杯高 2 ℃",42,TEAL,b=1,a=p)
        if r>.01:
            arr(pos(70),512,pos(70-r),512,RUST,6)
            txt(pos(69.5),577,"比壶里低 1 ℃",42,RUST,b=1,a=r)
        note("同一个 69 ℃，先看跟谁比。",703,g.ink,37,r)
    else:
        p=cue(1,1.35)
        q=cue(2,.89)
        r=cue(3,.94)
        w=cue(4)
        lead(129,193,"同一只内胆    ·    25 ℃ → 55 ℃",TEAL)
        txt(128,285,"60 J/K × 30 K",49,g.ink,-1,1,a=p)
        txt(1482,283,f"多储存  {PREHEAT:.0f} J",53,RUST,1,1,a=p)
        line(126,358,1473,358,g.sub,2,.48)
        lead(129,416,"合计热容   (840 + 60) J/K",TEAL,q)
        txt(130,505,"1800 J ÷ (900 J/K)",46,g.ink,-1,1,a=q)
        txt(1480,502,f"高  {GAIN:g} K",56,TEAL,1,1,a=r)
        # Keep the 60 J unit introduced in shots 11–12. One row per kelvin.
        for j in range(15):
            for row in range(2):
                block(152+j*47,580+43*row,40,36,RUST if j<14 else COBALT,ease(16*r-j))
        txt(920,578,"每格 60 J     两排共 1800 J",40,TEAL,-1,1,a=r)
        txt(920,632,"茶多 1680 J",38,RUST,-1,1,a=r)
        txt(1486,632,"内胆多 120 J",38,COBALT,1,1,a=r)
        note("这份额外的能量来自预热用的水。",704,TEAL,38,w)


def reverse():
    n=g.i
    if n==22:
        p=cue(2)
        q=cue(3)
        r=cue(4)
        txt(800,208,"茶的初温固定",35,gray,b=1)
        txt(800,308,"70 ℃",83,gold,b=1)
        pos=scale(232,1368,473,55,85)
        for k,c,word in [(55,blue,"更低？"),(70,mint,"一样热"),(85,red,"更高？")]:
            x=pos(k)
            a=.6+.4*(r if k!=70 else q)
            dot(x,473,13,c,0,a)
            txt(x,410,f"{k} ℃",35,c,b=1,a=a)
            txt(x,560,word,40,c,b=1,a=a)
        if q>0:
            v=pos(70-15*r)
            dot(v,473,22,ice,3,q)
        note("内胆也是 70 ℃ 时，净传热为零。",690,g.sub,33,q)
    elif n==23:
        p=cue(2,2.22)
        q=cue(3)
        r=cue(4)
        tb=55+30*p
        x=116+687*p
        label(308,184,"只做推演   ·   不动手",RUST,422,41)
        txt(121,299,"内胆初温",34,g.sub,-1,1)
        txt(814,299,f"{reading(tb)} ℃",61,RUST,1,1)
        pos=scale(116,803,420,55,85)
        for k in (55,70,85):
            txt(pos(k),488,f"{k}",29,g.sub,b=1)
        point(x,420,COBALT if tb<70 else RUST,r=17)
        line(918,177,918,651,g.sub,2,.32)
        flask(1214,655,1.02,.81,1,tb,tag=None)
        for k in range(3):
            y=425+k*62
            for sign in [-1,1]:
                a=1214+29*sign
                b=1214+89*sign
                if tb<70:
                    heat_path(a,y,b,y,INK,(70-tb)/15,2)
                elif tb>70:
                    heat_path(b,y,a,y,INK,(tb-70)/15,2)
        txt(119,597,"茶的初温仍是 70 ℃",39,g.ink,-1,1,a=cue(1))
        txt(1213,699,"内胆   →   茶",37,RUST,b=1,a=r)
        if q>0:
            lead(113,693,"看箭头",RUST,q)
    elif n==24:
        p=cue(1,2.81)
        track(HOT,p,1,"这一步共    内胆 −14 K      茶 +1 K" if p>.75 else "内胆给茶 840 J")
        txt(800,692,"70 ℃  <  71 ℃  <  85 ℃",39,gold,b=1,a=cue(3))
    elif n==25:
        for x,title in [(213,"内胆初温"),(577,"传热方向"),(990,"共同温度"),(1367,"茶的变化")]:
            txt(x,197,title,32,g.sub,b=1)
        line(101,247,1499,247,g.sub,2,.65)
        for i,f in enumerate(CASES):
            y=307+98*i
            q=RUST if i==3 else TEAL if i==2 else COBALT
            a=1 if i==0 else cue(1,.52,-i*.78) if i<3 else cue(2,.75,-.35)
            if i==3:
                box(97,y-42,1401,85,RUST,12,a=.09*a)
            txt(213,y,f"{f.liner:g} ℃",42,q,b=1,a=a)
            txt(577,y,("茶 → 内胆","茶 → 内胆","无净传热","内胆 → 茶")[i],39,g.ink,b=1,a=a)
            txt(990,y,f"{f.common:g} ℃",43,q,b=1,a=a if i!=3 else cue(3))
            txt(1367,y,("−3 K","−1 K","0 K","+1 K")[i],42,q,b=1,a=a if i!=3 else cue(3))
        note("茶从 70 ℃ 开始。要暖它，内胆得更热。",708,RUST,36,cue(3))
    else:
        p=cue(2,3.1)
        r=cue(5,1.1,.25)
        cb=60-54*p
        lead(114,191,"再看甲杯   ·   内胆仍从 25 ℃ 开始",TEAL)
        txt(114,310,"内胆热容",32,g.sub,-1,1)
        txt(770,307,f"{reading(cb)} J/K",50,COBALT,1,1)
        txt(114,422,"共同温度",32,g.sub,-1,1)
        txt(770,418,f"{thin(cb):.2f} ℃",54,RUST,1,1)
        txt(112,552,"热容越小，茶降得越少。",37,TEAL,-1,1,a=cue(4))
        x,y=1200,546
        box(x-208,y-320,416,380,g.sub,27,2,.56)
        w=cb*.85
        box(x-131-w,y-308,262+w*2,304+w,COBALT,11)
        box(x-131,y-308,262,304,PAPER,9)
        box(x-131,y-254,262,250,"e69d47",10)
        ellipse(x,y-251,130,11,"f9cf75")
        txt(x,y-132,"200 g",43,INK,b=1)
        line(101,636,1496,636,g.sub,2,.45)
        note("继续取极限    内胆热容 → 0    共同温度 → 70 ℃",701,TEAL,42,r)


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


def hands():
    n=g.i
    if n==27:
        p=cue(2)
        q=cue(3)
        r=cue(4)
        extra=ease((g.T-g.playing[3][0])/.8)*(1-ease((g.T-g.playing[3][0]-2.1)/.85))
        flask(1182,629,1.12,.76*extra,0,mix(25,51,r),water=True)
        lead(121,204,"动手只用温水",mint)
        txt(116,314,"一只杯子，做两回",55,ice,-1,1,a=p,serif=True)
        for j,(k,b,t,color) in enumerate([(q,"甲","空杯先回到室温",mint),
                                          (r,"乙","用温水暖杯，再倒净",gold)]):
            y=449+121*j
            dot(158,y,33,color,0,k)
            txt(158,y,b,32,INK,b=1,a=k)
            txt(233,y,t,41,color,-1,1,a=k)
        line(117,649,1477,649,gray,2,.37)
        note("留在杯里的水，会改变下一杯的水量和温度。",708,gray,31,r)
    elif n==28:
        p,q,r=cue(2),cue(3),cue(4)
        flask(306,665,.87,.8,0,47,water=True,probe=p>.01)
        if p>.02:
            box(282,234,98,65,TEAL,10,a=p)
            txt(331,267,"℃",30,PAPER,b=1,a=p)
            line(332,500,363,500,INK,2,p)
            dot(332,500,6,INK,0,p)
        lead(573,202,"同水量、同初温",TEAL)
        txt(583,292,"探针同深，不碰壁、不触底",35,g.ink,-1,1,a=p)
        txt(582,364,"倒完开始计时，等同样长的时间",35,g.ink,-1,1,a=q)
        clock(1393,261,77,2.35*cue(3,1.83))
        if r>.002:
            for j,(x,name) in enumerate([(640,"条件"),(856,"初温"),(1100,"读数"),(1363,"降幅")]):
                txt(x,468,name,31,g.sub,b=1,a=r)
                for idx in range(2):
                    y=553+82*idx
                    if j==0:
                        txt(x,y,["室温杯","暖过杯"][idx],32,[COBALT,RUST][idx],b=1,a=r)
                    else:
                        line(x-60,y+12,x+21,y+12,g.sub,2,r)
                        txt(x+55,y,"℃",26,g.sub,b=1,a=r)
            line(554,507,1480,507,g.sub,2,.4*r)
        note("降幅  =  水的初温  −  同一时刻的读数",710,TEAL,34,cue(5))
    elif n==29:
        p=cue(1,1.96)
        q=cue(2)
        r=cue(3)
        flask(410,644,1.02,.85,1,64-25*p)
        for sign in [-1,1]:
            for j in range(3):
                y=381+j*68
                heat_path(410+148*sign,y,410+269*sign,y,red,p)
        clock(648,244,71,3.8*cue(1,3.1),12)
        lead(833,211,"放上几小时",red)
        txt(834,307,"67 ℃    69 ℃",56,ice,-1,1,a=q*(1-r*.67))
        line(830,310,1246,310,red,5,r)
        txt(833,424,"向外散热不能再忽略",44,gold,-1,1,a=r)
        line(838,498,1462,498,g.sub,2,.48)
        txt(833,563,"读一个公式，先问",35,g.sub,-1,1,a=cue(4))
        txt(833,656,"在哪一步，省掉了什么？",43,mint,-1,1,a=cue(5))
        note("保温只能减慢散热",711,g.sub,31,r)
    else:
        p=cue(2,1.05,.37)
        q=cue(3,1.26)
        r=cue(4,1)
        lead(119,198,"下一集   ·   气体",mint)
        txt(119,317,"没人拍篮球，",60,ice,-1,1,a=p,serif=True)
        txt(119,440,"里面是谁",66,gold,-1,1,a=q,serif=True)
        txt(119,548,"在不停拍球皮？",66,gold,-1,1,a=r,serif=True)
        if p<.58:
            g.c.push_group()
            flask(1174,625,.91,.78,1,55)
            g.c.pop_group_to_source()
            g.c.paint_with_alpha(1-ease(p/.58))
        if p>.33:
            basketball(1174,408+45*(1-p),231*ease((p-.33)/.67),r)
        line(123,667,1476,667,g.sub,1,.5)
        note("旁白采用花衫本人授权的 AI 复刻音色",713,gray,28)


def frame(row, t):
    n = row["id"]
    drawers = ("opening", "walls", "heat", "meet", "compare", "reverse", "hands")
    name = drawers[sum(n >= k for k in (5,9,13,18,22,27))]
    return g.compose(row, t, TITLES[n-1], globals()[name], paper=n in (8, 9, 10, 11, 12, 16, 17, 20, 21, 23, 25, 26, 28))


if __name__ == "__main__":
    g.main(TITLES, frame)
