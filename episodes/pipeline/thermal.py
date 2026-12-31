"""Reusable, cue-driven instruments and plots for the thermodynamics studios.

Coordinates are in a 1600 × 900 design grid. Input values come from the
episode model. A moving marker on a qualitative diagram is not a time axis.
"""
from gasboard import *
from math import log, log10
from contextlib import contextmanager


HOT, COOL = 'ed7041', '1685b7'
ALLOY, HIGHLIGHT, DARK = '779bac', 'e0f4f4', '26405a'



def closing_note():
    """Only credit the voice on a cut that actually has one."""
    if getattr(g, "voiced_cut", False):
        endline()
    else:
        line(110,655,1490,655,g.sub,1.5,.6)
        txt(800,710,"无声校读　·　字幕按分镜稿估时",30,g.sub)


visibility=1.0  # Combined opacity for layout measurement.


@contextmanager
def layer(x=0, y=0, scale=1, turn=0, opacity=1):
    global visibility
    previous=visibility
    visibility=previous*clamp(opacity)
    local(x,y,max(.0001,scale))
    c=g.c
    if turn:
        c.rotate(turn)
    if opacity<1:
        c.push_group()
    try:
        yield
    finally:
        visibility=previous
        if opacity<1:
            c.pop_group_to_source()
            c.paint_with_alpha(clamp(opacity))
        c.restore()


def desk(x,y,w=680):
    ellipse(x,y+5,.47*w,15,navy,0,.15 if light() else .45)
    line(x-w/2,y,x+w/2,y,g.sub,2,.48)
    line(x-w/2+35,y+11,x+w/2-35,y+11,g.sub,2,.14)


def sheen(x,width):
    return grad(x,0,x+width,0,'395a71','97b5c2','f7f8e8','9ec0c7','4c6f86')


def dashed_box(x,y,w,h,q=None,z=3,a=1,r=22):
    with layer():
        g.c.set_dash([13,11])
        box(x,y,w,h,q or colors()[1],r,z,a)


def flow(x,y,X,Y,q,amt=1,w=5,dots=3):
    """Directional energy transfer. Width may encode a quantity; speed never does."""
    if amt<.005 or hypot(X-x,Y-y)<19:
        return
    with layer(opacity=min(1,amt*4)):
        arr(x,y,X,Y,q,w)
        for i in range(dots):
            t=((g.T*.52+i)/dots)%1
            dot(mix(x,X,t),mix(y,Y,t),(w*.45+3)*sin(pi*t)**.5,q)
            dot(mix(x,X,t),mix(y,Y,t),w*.32*sin(pi*t)**.5,PAPER if not light() else navy)


def display(x,y,value,w=228,h=88,scale=1,dark=True):
    """LCD in a bevelled metal housing, with a glass reflection."""
    with layer(x,y,scale):
        box(-w/2,-h/2+4,w,h,navy,13)
        box(-w/2,-h/2,w,h,grad(0,-h/2,0,h/2,'d6f2ec','648692'),13)
        box(-w/2+6,-h/2+6,w-12,h-12,'082638' if dark else 'c2e4cc',9)
        box(-w/2+8,-h/2+8,w-16,h*.25,ice,6,a=.054)
        txt(0,0,value,h*.46,mint if dark else navy,b=1,maxw=w-30)


def dish(x,y,s=1,fill=.68,soup=False,thick=False,wave=.45,steam=0):
    """A cutaway bowl. y is the base of the foot."""
    with layer(x,y,s):
        c=g.c
        ellipse(0,1,218,18,navy,a=.22)
        bowl=('465874','afbdc4','fef4de','b8b6a7','4c6882') if thick else ('235572','267b96','89cbd2','3b8996','24455c')
        box(-110,-37,220,38,grad(-110,0,110,0,*bowl),14)
        line(-97,-9,97,-9,'f4cf82',3)
        def inside(offset):
            c.new_path()
            c.move_to(-235+offset,-201)
            c.curve_to(-220+offset,-76,-156+offset,-21-offset,0,-21-offset)
            c.curve_to(156-offset,-21-offset,220-offset,-76,235-offset,-201)
            c.close_path()
        inside(0)
        finish(grad(-235,0,235,0,*bowl))
        rim=23 if thick else 9
        inside(rim)
        finish(grad(0,-195,0,-41,'294252','659399','90bbbc'))
        surface=-27-rim-145*clamp(fill)
        with layer():
            inside(rim)
            c.clip()
            if fill>0:
                ocean=('ffcb73','df713c','87351d') if soup else ('6de0e5','147fa7','115a92')
                crest=[(j,surface+wave*(sin(.027*j+g.T*3)*4+sin(.06*j-g.T*4)*1.8)) for j in range(-240,245,5)]
                poly(crest+[(245,12),(-240,12)],grad(0,surface,0,-24,*ocean))
                path(crest,'ffe3b4' if soup else GLASS,4)
                for j in range(3):
                    a=-148+j*102
                    line(a,surface+10+(j%2)*8,a+58+14*sin(g.T+j),surface+10+(j%2)*8,ice,3,.42)
            poly([(-200,-226),(-186,-222),(-82,9),(-117,10)],ice,a=.13)
        box(-245,-211,490,18,grad(-245,0,245,0,*bowl),9)
        line(-236,-208,229,-208,'f3edcf',2.5,.84)
        line(-210,-192,216,-192,'041725',1,.34)
        if steam:
            vapour(0,surface-16,1,steam)


def vapour(x,y,s=1,strength=.75):
    with layer(x,y,s):
        for j in range(6):
            f=(g.T*.43+j*.37)%1
            a=sqrt(sin(pi*f))*strength
            path([((j-2.5)*46+10*sin(i*.26+g.T*2+j),-i*2.3-f*85) for i in range(24)],g.sub,5,a*.55)


def ladle(x,y,s=1,tilt=0,amount=1,pour=0):
    """Graduated straight-sided dipper. Rotate about its pouring lip."""
    with layer(x,y,s):
        if pour>.01:
            path([(t*26,t*t*216)for t in [i/28 for i in range(29)]],blue,14,pour)
            path([(t*26-4,t*t*216)for t in [i/28 for i in range(29)]],GLASS,3,pour)
            for j in range(8):
                t=(g.T*1.32+j/8)%1
                dot(t*26+8*sin(j*4.1),t*t*212,4*pour,GLASS)
        with layer(turn=tilt):
            line(-142,37,-334,-21,navy,27)
            line(-142,35,-334,-23,'c27740',23)
            line(-149,31,-326,-23,'ffc78a',6)
            dot(-327,-21,6,navy)
            box(-182,0,182,132,sheen(-182,182),24)
            box(-175,4,168,121,DARK,14)
            f=clamp(amount)
            if f:
                box(-172,121-110*f,162,110*f,grad(0,7,0,123,'9bf0ed','258fc4','154f78'),8)
                line(-169,121-110*f,-15,121-110*f,ice,3)
            for j in range(5):
                line(-163,121-27.5*j,-119 if j%2==0 else -137,121-27.5*j,ice,3)
            line(-184,1,0,1,HIGHLIGHT,8)


def probe(x,y,s=1,value='',tilt=0):
    """Food thermometer. Coordinates mark the sensing tip."""
    with layer(x,y,s,tilt):
        line(0,-253,0,-11,'234053',17)
        line(-2,-250,-2,-11,HIGHLIGHT,9)
        poly([(-7,-11),(7,-11),(0,2)],'b6dcd9')
        box(-23,-266,46,70,sheen(-23,46),9)
        box(-101,-352,202,110,grad(0,-352,0,-242,'faebc8','bc7840'),25)
        display(0,-303,value,200,80,.87)
        dot(0,-255,5,navy)


def therm(x,y,h,level,lo=0,hi=100,q=None,ticks=5,labels=True):
    """Upright thermometer. y and y-h are the lowest and highest tick."""
    q=q or (BRICK if light() else red)
    box(x-13,y-h-21,26,h+61,ALLOY,13)
    box(x-10,y-h-18,20,h+53,'e9f5ee',10)
    dot(x,y+31,25,HIGHLIGHT)
    dot(x,y+31,22,DARK)
    dot(x,y+31,17,q)
    dot(x-6,y+24,4,PAPER,a=.85)
    height=h*clamp((level-lo)/(hi-lo))
    box(x-6,y-height,12,height+28,q,6)
    for k in range(5*ticks+1):
        Y=y-h*k/(5*ticks)
        big=not k%5
        line(x+18,Y,x+(40 if big else 27),Y,g.sub,2.6 if big else 1.6)
        if big and labels:
            txt(x+48,Y,f'{mix(lo,hi,k/(5*ticks)):g}',22,g.sub,-1)


def scale(x,y,s=1,value=''):
    with layer(x,y,s):
        box(-138,-120,276,45,sheen(-138,276),14)
        box(-192,-91,384,91,grad(0,-91,0,0,'79b6bd','36657d','1d415d'),20)
        box(-222,-141,444,32,grad(0,-141,0,-109,'e7f5f5','a8c0c7','366080'),10)
        for a in (-158,158):
            dot(a,-49,16,navy)
            dot(a,-50,11,gold)
        display(0,-48,value,226,80,.96)


def blocks(x,y,n,q,progress=1,w=52,h=45,gap=6):
    for j in range(n):
        amount=clamp(progress*n-j)
        X=x+j*(w+gap)
        box(X,y,w,h,q,6,l=2,a=.35)
        if amount>.001:
            ht=h*amount
            box(X,y+h-ht,w,ht,q,6)
            if ht>15:
                line(X+5,y+h-ht+5,X+w-5,y+h-ht+5,ice,2,.55)


def entries(rows, x=465, y=427, w=680, gap=128):
    """Unboxed line-by-line working, left aligned labels, units beside values."""
    for j,(label,value,colr,when) in enumerate(rows):
        Y=y+(j-(len(rows)-1)/2)*gap
        a=cue(when)
        if j:
            line(x-w*.5,Y-gap*.5,x+w*.5,Y-gap*.5,g.sub,1.6,.34)
        txt(x-w*.48,Y,label,30,g.sub,-1,1,maxw=w*.36)
        txt(x+w*.48,Y+9*(1-a),value,46,colr,1,1,a,maxw=w*.60)


def track(x,y,w,labels,lo,hi,pos,q=None):
    q=q or colors()[2]
    line(x,y,x+w,y,g.sub,3)
    def xval(val):return x+w*(val-lo)/(hi-lo)
    for value,txtlabel in labels:
        X=xval(value)
        line(X,y-9,X,y+10,g.sub,3)
        tag(X,y+48,txtlabel,g.sub,154,z=25)
    X=xval(pos)
    bracket(x,y-35,X,y-35,q,4)
    point(X,y,q,11)
    return X


def trace(xy,fn,a,b,v,q=None,y0=0):
    q=q or colors()[0]
    curve(xy,fn,a,b,q,3,.26)
    curve(xy,fn,a,v,q,5)
    guides(xy,v,fn(v),colors()[2],a,y0)
def cover(illustrate):
    OUT.mkdir(exist_ok=True,parents=True)
    surface=cairo.ImageSurface(cairo.FORMAT_RGB24,g.W,g.H)
    g.c=c=cairo.Context(surface)
    c.scale(g.W/1600,g.H/900)
    c.set_line_cap(1);c.set_line_join(1)
    g.T=2.4;g.u=.64;g.i=1;g.playing=[[.2,2.,'']]*8
    g.ink,g.sub,g.accent=ice,gray,mint
    box(0,0,1600,900,grad(0,0,1600,810,*g.palette["cover"]))
    for x in range(0,1601,50):line(x,0,x,900,ice,1,.044)
    for y in range(0,901,50):line(0,y,1600,y,ice,1,.044)
    glow(1170,492,615,'187086',.54)
    txt(98,109,STYLE['series'],42,mint,-1,1)
    line(481,88,481,130,gray,2)
    txt(526,110,PLAN.get('unitTitle','热力学第一定律')+'　'+PLAN['section'],36,ice,-1)
    txt(1502,109,f'EP. {NUMBER:03}',35,gray,1,1)
    line(98,178,1500,178,gray,2,.46)
    one,two,question=PLAN['cover']
    txt(92,328,one,110,ice,-1,1,maxw=764,serif=True)
    txt(92,505,two,117,gold,-1,1,maxw=768,serif=True)
    line(100,615,834,615,gray,2,.52)
    txt(98,713,question,41,ice,-1,1,maxw=745)
    illustrate()
    surface.write_to_png(str(OUT/'cover.png'))



def droplet(x,y,r=14,q=blue):
    with layer(x,y,r/14):
        g.c.move_to(0,-23)
        g.c.curve_to(5,-9,14,-4,14,4)
        g.c.curve_to(14,21,-14,21,-14,4)
        g.c.curve_to(-14,-4,-5,-9,0,-23)
        finish(grad(-14,0,14,0,q,GLASS,COOL))
        ellipse(-6,4,2,5,ice,a=.88)


def bottle(x,y,s=1,level=.73,cap=True,label='',tilt=0):
    with layer(x,y,s,tilt):
        ellipse(0,2,99,10,navy,a=.42)
        box(-45,-359,90,96,sheen(-45,90),11)
        box(-110,-310,220,312,grad(-110,0,110,0,'34718b','adced1','ecf5ee','50889b','37677d'),47)
        box(-98,-299,196,285,DARK,36)
        if level>0:
            h=clamp(level)*269
            with layer():
                g.c.new_path()
                g.c.arc(-64,-265,34,pi,1.5*pi)
                g.c.arc(64,-265,34,1.5*pi,2*pi)
                g.c.arc(64,-48,34,0,.5*pi)
                g.c.arc(-64,-48,34,.5*pi,pi)
                g.c.close_path()
                g.c.clip()
                box(-98,-14-h,196,h,grad(0,-14-h,0,0,'80e1e7','267da7','114e7d'))
                ellipse(0,-h-14,106,7,GLASS,a=.76)
        for j in range(6):
            Y=-47-42*j
            line(-93,Y,-64+(j%2)*11,Y,ice,3,.82)
        line(68,-253,68,-49,ice,10,.21)
        if cap:
            box(-57,-393,114,57,grad(-57,0,57,0,'a74229','ffcc83','ad442c'),8)
            for j in range(-43,44,11):
                line(j,-384,j,-345,navy,3,.23)
        else:
            ellipse(0,-361,44,9,DARK)
            ellipse(0,-361,45,10,ice,3)
        if label:
            box(-84,-194,168,76,navy,12,a=.87)
            tag(0,-156,label,ice,149,z=33)


def compare(rows,top='',width=688,x=462,y=420,gap=163):
    """Bars start at zero. f is a fraction of a shared full scale."""
    if top:tag(x,y-(len(rows)-1)*gap/2-103,top,g.sub,width)
    for j,(label,value,f,q,when) in enumerate(rows):
        a=cue(when,.85)
        Y=y+(j-(len(rows)-1)/2)*gap
        txt(x-width*.5,Y-30,label,30,g.ink,-1,1,maxw=width*.52)
        txt(x+width*.5,Y-30,value,37,q,1,1,a,maxw=width*.46)
        bar(x-width*.5,Y+14,width,26,f*a,q)


def passport(x,y,label,val,q=None,sub='',w=324,show=1):
    q=q or colors()[1]
    with layer(x,y,opacity=show):
        tag(0,-65,label,g.sub,w,z=28)
        txt(0,5,val,46,q,b=1,maxw=w-8)
        line(-w*.46,62,w*.46,62,g.sub,2,.45)
        if sub:tag(0,109,sub,g.ink,w-10,z=29)


def cooker(x,y,s=1,value='600 W',thick=False,heat=0,cut=False):
    """Rice cooker in elevation. The vessel is stationary; no vapour is vented."""
    with layer(x,y,s):
        ellipse(0,0,236,20,navy,a=.38)
        g.c.new_path()
        g.c.move_to(-156,-219)
        g.c.curve_to(-156,-453,156,-453,156,-219)
        finish('28485c',26)
        g.c.new_path()
        g.c.move_to(-154,-218)
        g.c.curve_to(-154,-451,154,-451,154,-218)
        finish('c9e0e2',6)
        for i in [-1,1]:
            box(i*117-34,-32,68,32,DARK,10)
            box(i*201-34,-232,68,62,sheen(i*201-34,68),17)
        box(-196,-282,392,265,grad(-196,0,196,0,'678494','d2ded6','fff7df','c9d5ce','5e8291'),64)
        if thick:box(-193,-248,386,216,'287885',50,23)
        box(-199,-305,398,61,grad(-202,0,200,0,'224963','558693','87b2b5','31687b','254960'),34)
        box(-199,-258,398,21,navy,9)
        box(-74,-317,148,49,grad(0,-319,0,-272,'efc081','c0713e'),17)
        line(-53,-307,52,-307,ice,4,.72)
        if cut:
            box(-162,-231,324,187,'395163',37)
            box(-151,-219,302,158,ALLOY,24)
            box(-140,-210,280,137,'062c3a',18)
            box(-140,-182,280,109,'73bec3',13)
            for k in range(72):
                ellipse((k%12-5.5)*22.8,-94-(k//12)*12+3*sin(k*68),10,5,'fff2ce')
            box(-120,-57,240,16,HOT,8)
            line(-111,-50,111,-50,gold,8,heat)
            glow(0,-52,164,red,.29*heat)
        else:
            display(0,-148,value,231,92,1.05)
            dot(0,-65,19,navy)
            dot(0,-65,12,red if heat else ALLOY)
            if heat:glow(0,-65,43,red,.62*heat)
        line(-132,-27,129,-27,DARK,3,.86)


def cable(x,y,X,Y,q=None):
    for a,b in [(navy,15),(q or ALLOY,8)]:
        g.c.move_to(x,y)
        g.c.curve_to(mix(x,X,.5),y,mix(x,X,.5),Y,X,Y)
        finish(a,b)


def brass(x,y,s=1):
    """Mass on a plate, anchored by its bottom centre."""
    with layer(x,y,s):
        box(-31,-85,62,26,grad(-31,0,31,0,'865524','fff1a8','c4872b'),7)
        poly([(-42,-65),(42,-65),(68,-7),(68,-1),(-68,-1),(-68,-7)],
             grad(-69,0,69,0,'74441f','e9a54c','ffdb83','e69234','8c5222'))
        line(-52,-9,57,-9,'83522b',3)
        line(-37,-60,37,-60,'ffdf9c',4)


def load_piston(x,y,s,v,force=100,lift=0,bath=True,temp='',particles=23):
    """Cylinder under a gravity load, v measured in L. End stops are at 2.25 L."""
    b,c,r,p=colors()
    with layer(x,y,s):
        height=360
        top=-height*v/2.25
        if bath:
            box(-180,-341,360,362,b,8,a=.09)
            path([(-180,-358),(-180,21),(180,21),(180,-358)],b,4,.7)
            for k in [-1,1]:
                path([(k*(135+i),-335+3*sin(i*.19+g.T*1.86)) for i in range(45)],b,3)
        path([(-133,-377),(-133,0),(133,0),(133,-377)],ALLOY,10)
        box(-127,top,254,-top,c,4,a=.13)
        if particles>0 and top<-26:gas(-119,top+6,238,-top-12,particles,r=5.5,scale=.7)
        for k in range(9):line(-130,-40*k,-104 if not k%2 else -115,-40*k,g.sub,2)
        box(-127,top-20,254,22,grad(0,top-22,0,top,'edfdfb','8598a5','315b75'),4)
        if force:
            # In the two-stage example a permanent 50 kPa load is supplemented
            # by one to three equal 50 kPa plates. A plate can lift off separately.
            plates=max(0,(force-50)/50)
            for k in range(3):
                f=clamp(plates-k)
                if not f:continue
                with layer(175*lift if k else 0,top-20-k*30-(80*lift if k else 0),opacity=(1-lift if k else 1)):
                    box(-86,-30*f,172,30*f,grad(-86,0,86,0,'914923','f1b64c','ffea9c','b96828'),4)
                    line(-82,-2,82,-2,'753d24',3)
        if temp:tag(0,65,temp,g.ink,396,z=31)
        return y+top*s


def ledger(parts,*,unit,x=451,y=409,full=36,w=656,gap=143):
    """Energy strips drawn on one nonnegative scale, one interval per category."""
    for i,(label,amount,q,when) in enumerate(parts):
        a=cue(when,.75)
        Y=y+(i-(len(parts)-1)/2)*gap
        txt(x-w*.5,Y-27,label,28,g.ink,-1,1,maxw=w*.51)
        txt(x+w*.5,Y-27,f'{amount:g} {unit}',38,q,1,1,a,maxw=w*.48)
        bar(x-w*.5,Y+16,w,28,abs(amount)/full*a,q)
        if full%4==0 and full/4<=15:
            for k in range(1,int(full/4)):
                X=x-w*.5+w*4*k/full
                line(X,Y+16,X,Y+44,PAPER if light() else navy,2.5,.65)


def pump(x,y,s=1,fill=1,hot=0,blocked=True):
    """A section through a pump barrel; dimensionless fill is the volume ratio."""
    with layer(x,y,s):
        height=332*fill
        box(-99,-350,198,338,'77b7c8',11,a=.12)
        top=-18-height
        box(-83,top,166,height,blue,2,a=.17)
        box(-83,top,166,height,HOT,2,a=.26*hot)
        if height>22:gas(-75,top+8,150,height-15,18,r=5,scale=.75+.25*hot)
        for j in [-1,1]:
            box(j*94-10,-375,20,367,sheen(j*94-10,20),4)
        for k in range(13):
            Y=-18-332*k/12
            line(-83,Y,-60 if k%2==0 else -71,Y,g.sub,2)
        box(-82,top-22,164,24,grad(0,top-20,0,top,'afc3c9','2f4e6b','99bdd2'),6)
        box(-12,top-129,24,108,sheen(-12,24),5)
        box(-112,top-148,224,31,grad(0,top-148,0,top-117,'ffc24e','99581c'),14)
        box(-138,-23,276,30,sheen(-138,276),9)
        if blocked:
            box(109,-23,56,23,'ad5528',6)
            line(136,-33,136,7,gold,6)
        return y+top*s


def fridge(x,y,s=1,cold='277 K',warm='298 K',power=1):
    """Refrigerator cutaway. Hot coil is open to the room on the right."""
    with layer(x,y,s):
        for k in [-1,1]:
            box(k*106-23,-17,46,18,ALLOY,8)
        box(-165,-431,330,416,sheen(-165,330),27)
        box(-150,-415,300,317,grad(0,-415,0,-98,'124461','277894','a2dce1'),18)
        for Y in [-236,-145]:
            box(-142,Y,278,10,'d6e6d8',4)
        for j in [-2,-1,0,1,2]:
            line(-113,-366+j*10,112,-366+j*10,'abd4e6',6,.44)
        for x0 in (-61,43):
            poly([(x0-38,-209),(x0+38,-209),(x0+29,-149),(x0-28,-149)],'eff8e9')
            box(x0-44,-215,88,11,'559ed4',5)
            dot(x0,-179,14,'b74d61')
            ellipse(x0+6,-191,10,4,'88b744')
        display(-22,-293,cold,196,80,.92)
        box(-92,-84,184,61,navy,19)
        box(-81,-78,162,39,ALLOY,12,a=.36+.12*power*sin(4*g.T))
        tag(0,-54,'压缩机',ice,149,z=22)
        path([(81,-56),(197,-56),(197,-102)],'cd784e',12)
        for j in range(6):
            Y=-104-37*j
            path([(184,Y),(244,Y),(244,Y-19),(184,Y-19),(184,Y-36)],'f18c54',9)
            line(188,Y-1,237,Y-1,'ffcd83',2,.9)
        line(184,-326,163,-343,ALLOY,9)
        if warm:tag(213,-386,warm,colors()[2],142,z=25)
        if power:
            flow(255,-265,340,-307,colors()[2],power)
            flow(255,-175,340,-150,colors()[2],power)
            flow(-277,-53,-111,-53,colors()[1],power)
            flow(-110,-215,-110,-332,blue,power)


def tank(x,y,w,h,q,label,caption='',v=1):
    with layer(x,y,opacity=v):
        box(-w/2,-h/2,w,h,q,15,a=.13)
        box(-w/2,-h/2,w,h,q,15,3)
        txt(0,-h*.12 if caption else 0,label,39,q,b=1,maxw=w-22)
        if caption:tag(0,h*.22,caption,g.ink,w-18,z=26)


def throttle(x,y,s=1,progress=1,quality=.26,detail=True):
    """Tube and two observation windows. Bubbles indicate phases, not volume or mass fractions."""
    with layer(x,y,s):
        box(-327,-86,213,172,sheen(-327,213),21)
        box(114,-86,213,172,sheen(114,213),21)
        for X in [-309,129]:
            box(X,-70,181,140,grad(0,-70,0,70,'227f9d','5ed0cc','147b9d'),12)
            line(X+18,-59,X+153,-59,GLASS,4,.5)
        box(-132,-37,264,74,grad(0,-37,0,37,'8a5022','ffd497','b15c29'),8)
        box(-144,-13,288,26,COOL,3)
        for j in range(14):
            t=(g.T*.57+j/14)%1
            dot(274*t-137,4*sin(j),3.8,GLASS)
        with layer(opacity=progress):
            for j in range(round(118*quality)):
                p=(j*.618+g.T*.24)%1
                r=3+(j*19%11)
                xx=145+p*146
                yy=(-45+j*71%93)+4*sin(j+g.T*3)
                dot(xx,yy,r,'c6f6f4',a=.51)
                dot(xx,yy,r,ice,1.8)
                dot(xx-3,yy-3,r*.25,ice)
        if detail:
            tag(-222,-145,'入口',g.ink,226)
            tag(222,-145,'出口',g.ink,226)
            flow(-215,157,215,157,colors()[1])


def beaker(x,y,s=1,fill=.55,bubbles=0,liquid='59c2c5',label=''):
    """Open laboratory glass. A point of contact at the foot keeps the baseline fixed."""
    with layer(x,y,s):
        ellipse(0,3,123,14,navy,a=.18)
        box(-112,-253,224,247,ALLOY,16,a=.2)
        if fill:
            h=224*clamp(fill)
            with layer(0,-8):
                box(-104,-h,208,h,grad(0,-h,0,0,liquid,COOL),10,a=.71)
                ellipse(0,-h,102,8,GLASS,a=.85)
                for j in range(int(32*bubbles)):
                    f=(g.T*.77+j*.37)%1
                    r=(3+6*f)*(1-.3*cos(j))
                    XX=80*sin(j*33.4)+7*sin(j+g.T*4)
                    yy=-12-f*(h-18)
                    dot(XX,yy,r,ice,1.9,.83)
                    dot(XX-1,yy-2,1.5,ice)
        path([(-138,-273),(-113,-239),(-113,-21),(-98,-6),(97,-6),(111,-21),(111,-264)],ALLOY,6)
        ellipse(-12,-266,124,9,HIGHLIGHT,4)
        line(90,-222,90,-38,ice,5,.57)
        for j in range(10):
            y=-229+j*21
            line(-104,y,-75 if not j%2 else -87,y,HIGHLIGHT,2.2,.85)
        if label:
            box(-72,-147,146,76,'edf1dd',5)
            tag(0,-109,label,navy,129,z=29)


def sugar(x,y,s=1):
    """Small glucose tablet drawn as a faceted cutaway block."""
    with layer(x,y,s):
        ellipse(2,63,126,18,navy,a=.21)
        for pts,q in [
            ([(-102,-52),(34,-31),(34,82),(-102,60)],grad(-98,0,22,0,'e4c785','fff9da')),
            ([(34,-31),(100,-70),(100,42),(34,82)],'c19c69'),
            ([(-102,-52),(-32,-88),(100,-70),(34,-31)],'fff9df')]:
            g.c.new_path()
            for a,b in pts:g.c.line_to(a,b)
            g.c.close_path()
            finish(q)
        for i in range(82):
            a=(i*.618)%1
            b=(i*.31545)%1
            dot(-97+125*a,-47+b*99+22*a,1.3+.7*sin(i),'826542',a=.27)
        line(-101,-52,33,-31,ice,3,.77)
        line(33,-31,99,-70,ice,3,.8)
        line(33,-31,33,80,ice,2,.66)


def crystal(x,y,s=1,spread=0):
    """Two alternating sublattices, projected into the plane."""
    with layer(x,y,s):
        for i in range(4):
            for j in range(4):
                left=(i-1.5)*(59+72*spread)+12*spread*sin(g.T*2+j+5*i)
                top=(j-1.5)*(59+72*spread)+14*spread*cos(g.T*1.7+3*j+i)
                pos=(i+j)%2
                col='37639e' if pos else '158077'
                r=24 if pos else 33
                dot(left,top,r,navy,a=.25)
                dot(left,top-3,r-1,col)
                dot(left-r*.35,top-r*.6,r*.16,ice,a=.34)
                line(left-9,top-2,left+9,top-2,ice,3.4)
                if pos:line(left,top-11,left,top+7,ice,3.4)


def saltwater(x,y,s=1,dissolved=1,temp='',jacket=False):
    with layer(x,y,s):
        if jacket:
            path([(-135,-205),(-135,10),(135,10),(135,-205)],'b76538',35)
            path([(-135,-205),(-135,10),(135,10),(135,-205)],'f4b26b',12)
        beaker(0,0,1,.7,0,'73bacc')
        for i in range(52):
            u=(i*351.42)%177-90
            v=-20-(i%5)*6
            size=7*(1-dissolved)
            if size>0:box(u,v,size,size,ice,1)
            dot(u+5*sin(i+g.T*1.4),v-dissolved*(i*17%89),2.4,ice if i%2 else mint,a=dissolved*.58)
        if temp:probe(11,-64,.91,temp)


def molecule(x,y,kind,sz=1,theta=0):
    """Simple ball and stick symbols in projection, separated in display order."""
    geom={
        'CH₄':[(0,0,'C'),(-59,15,'H'),(11,-62,'H'),(32,54,'H'),(58,-22,'H')],
        'O₂':[(-30,0,'O'),(30,0,'O')],
        'H₂O':[(0,-10,'O'),(-46,27,'H'),(46,27,'H')],
        'CO₂':[(0,0,'C'),(-65,0,'O'),(65,0,'O')],
        'N₂':[(-28,0,'N'),(28,0,'N')],
    }
    atoms=geom[kind]
    with layer(x,y,sz,theta):
        for a,b,s in atoms[1:]:
            line(*atoms[0][:2],a,b,'7896a6',11)
            line(*atoms[0][:2],a,b,'dce3d6',4)
        for a,b,s in atoms:
            rad={'C':32,'O':28,'H':17,'N':29}[s]
            col={'C':'334460','O':'cd5736','H':'ebf3f7','N':'3476ac'}[s]
            dot(a,b,rad+1.3,'8ea8ba')
            dot(a,b,rad,col)
            dot(a-rad*.29,b-rad*.32,.32*rad,ice,a=.37)


def chemrow(x,y,product=False,scale=1,show=1):
    with layer(x,y,scale,opacity=show):
        for j,k in enumerate(['CO₂','H₂O','H₂O'] if product else ['CH₄','O₂','O₂']):
            molecule((j-1)*213,0,k,1,.13*sin(.97*g.T+j))
            tag((j-1)*213,112,k,g.ink,177,z=33)


def hotplate(x,y,s=1):
    with layer(x,y,s):
        ellipse(0,117,309,18,navy,a=.23)
        box(-283,-17,566,127,sheen(-283,566),59)
        ellipse(0,-15,282,91,'9db9c1')
        ellipse(0,-23,276,88,grad(-236,0,239,0,'628591','e6f4f0','527185'))
        box(-70,-121,140,63,sheen(-70,140),26)
        for j in range(18):
            v=(g.T*.21+j*.19)%1
            a=68+j*152%165
            xx=(a+23*v)*cos(j*1.71)
            yy=-7+56*sin(1.71*j)+22*v
            if (xx/260)**2+(yy/78)**2>1 or (abs(xx)<78 and yy<0): continue
            dot(xx,yy,v*8+7,'226686',a=.79)
            dot(xx-1,yy-3,v*7+5,'84d8e3')
            dot(xx-3,yy-6,3,ice)


def coin(x,y,s=1,turn=0,warmth=0):
    """A ridged, unbranded coin in shallow perspective."""
    with layer(x,y,s,turn):
        ellipse(3,9,115,107,navy,a=.26)
        ellipse(1,5,114,107,'77542b')
        ellipse(0,0,114,106,grad(-77,-86,68,109,'a88350','ffdf95','ac782a','f6d899'))
        for i in range(60):
            a=i*6.283185/60
            line(102*cos(a),94*sin(a),110*cos(a),102*sin(a),'846134',2,.79)
        ellipse(0,0,95,87,'78512f',3)
        ellipse(0,0,89,81,'fff7c8',2,.79)
        for X,Y in [(-37,22),(37,22),(0,-43)]:
            line(0,1,X,Y,'784821',8)
            dot(X,Y,16,'fff4af')
            dot(X,Y-3,16,'915e29')
        dot(0,0,27,'fff2ae')
        dot(0,-3,26,'ad753b')
        ellipse(0,0,114,106,'f7632e',a=.25*warmth)


def stopwatch(x,y,s,secs,scale=10):
    with layer(x,y,s):
        box(-17,-197,34,37,sheen(-17,34),5)
        box(-41,-210,82,28,grad(0,-210,0,-184,'d9824e','bc4320'),8)
        with layer(131,-131,1,.785):
            box(-12,-8,24,41,ALLOY,4)
            box(-26,-20,52,19,sheen(-26,52),6)
        dot(0,8,177,'0a1e2b',a=.25)
        dot(0,0,174,grad(-125,-135,115,138,'9eafaf','f1f7f7','637586','384457'))
        dot(0,0,155,'112c3c')
        dot(0,0,150,'fff4d8')
        for k in range(100):
            a=k*3.14159265/50
            i=124 if k%10==0 else 133
            line(i*sin(a),-i*cos(a),142*sin(a),-142*cos(a),'334354',3.8 if k%10==0 else 1.5)
            if k%10==0:tag(104*sin(a),-104*cos(a),f'{scale*k/100:g}',navy,50,z=22)
        a=6.283185*secs/scale
        line(-19*sin(a),19*cos(a),118*sin(a),-118*cos(a),'c44525',5)
        dot(0,0,11,navy)
        dot(0,0,6,'deb04c')
