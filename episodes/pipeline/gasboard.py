"""Shared visual vocabulary for Chapter 1. All geometry is in 1600 × 900 units.
Shot-specific drawing and numerical models are held beside the spoken script.
"""
from math import atan2, cos, exp, floor, hypot, pi, sin, sqrt
from functools import lru_cache
from pathlib import Path
import cairo
import graphics as g
from settings import OUT, PLAN, STYLE, NUMBER, COUNT, CHAPTERS
from graphics import (arr, box, blue, clamp, col, dot, ease, finish, glow,
                      gold, grad, gray, ice, line, local, mint, navy, poly, red, txt)

SHOTS = PLAN["shots"]
TITLES = [s[0] for s in SHOTS]
COBALT, TEAL, BRICK, PLUM, PAPER = '225d9c', '04706b', 'b44224', '825284', 'fff7e7'
GLASS, GRAPE, BRASS = 'b9f9f5', 'c19bfd', 'b26d1b'

def mix(a,b,t):
    return a+(b-a)*t

def cue(which=1,seconds=.58,advance=.04):
    """1-based phrase index, negative indices count back from the end."""
    if which==0: return 1.
    start = g.playing[which-1 if which>0 else which][0]
    return ease((g.T-start+advance)/seconds)

def during(first=1,last=-1):
    """Interpolate on the actual voice clock, not assumed speaking speed."""
    a=g.playing[first-1 if first>0 else first][0]
    b=g.playing[last-1 if last>0 else last][1]
    return ease((g.T-a+.05)/max(.35,b-a-.22))

def late():
    return cue(-1)

def light():
    return g.ink!=ice

def colors():
    return (COBALT,TEAL,BRICK,PLUM) if light() else (blue,mint,gold,GRAPE)

def path(pts,q,w=4,a=1,dotted=False):
    if len(pts)<2:return
    if dotted:g.c.set_dash([10,10])
    poly(pts,q,w,a)
    if dotted:g.c.set_dash([])

def dash(x,y,X,Y,q=None,w=2,a=.68):
    path([(x,y),(X,Y)],q or g.sub,w,a,True)

def point(x,y,q,r=9,ring=False):
    dot(x,y,r+3,PAPER if light() else navy)
    dot(x,y,r,q,3 if ring else 0)

def ellipse(x,y,rx,ry,q,w=0,a=1):
    if min(rx,ry)<=0:return
    g.c.new_path()
    g.c.save()
    g.c.translate(x,y)
    g.c.scale(rx,ry)
    g.c.arc(0,0,1,0,2*pi)
    g.c.restore()
    finish(q,w,a)

def bar(x,y,w,h,f,q,back=True):
    if back:box(x,y,w,h,g.sub,4,a=.13)
    if f>0:box(x,y,w*clamp(f),h,q,4)

def bracket(x,y,X,Y,q,w=3,r=10):
    if hypot(X-x,Y-y)<.005:return
    angle=atan2(Y-y,X-x)
    dx,dy=r*sin(angle),r*cos(angle)
    line(x,y,X,Y,q,w)
    for a,b in [(x,y),(X,Y)]:line(a-dx,b+dy,a+dx,b-dy,q,w)

def tag(x,y,text,q=None,w=640,appear=1,z=29):
    txt(x,y,text,z,q or g.sub,b=1,a=appear,maxw=w)

def note(x,y,s,w=720,q=None,z=28,a=1):
    txt(x,y,s,z,q or g.sub,maxw=w,a=a)

def side(kicker='',first=1,second=-1,x=1213,w=585,y=423,extra='',size=59):
    """A right-hand reading, or a formula in the worked example."""
    _,title,caption=SHOTS[g.i-1]
    q=colors()[2]
    a,b=cue(first),cue(second)
    if kicker:
        tag(x,y-146,kicker,g.accent,w,1,31)
    txt(x,y-34+10*(1-a),title,size,q,b=1,a=a,maxw=w)
    line(x-w*.41,y+38,x-w*.41+w*.82*a,y+38,g.sub,2,.44*a)
    txt(x,y+103+10*(1-b),caption,33,g.ink,b=1,a=b,maxw=w)
    if extra:note(x,y+183,extra,w,g.sub,28,b)

def foot(first=1,second=-1,top=608,wide=False):
    _,title,caption=SHOTS[g.i-1]
    a,b=cue(first),cue(second)
    line(90,top,1510,top,g.sub,1.5,.56)
    if wide:
        txt(800,top+50,title,43,colors()[2],b=1,a=a,maxw=1390)
        note(800,top+112,caption,1390,g.ink,32,b)
    else:
        txt(100,top+79+9*(1-a),title,43,colors()[2],-1,1,a,maxw=700)
        txt(1498,top+79+9*(1-b),caption,34,g.ink,1,1,b,maxw=670)

def endline():
    line(110,655,1490,655,g.sub,1.5,.6)
    txt(800,710,'旁白采用花衫本人授权的 AI 复刻音色',27,g.sub)

def close_card(draw):
    """The last shot ends with a preview or a chapter transition."""
    _,head,small=SHOTS[-1]
    txt(106,276,head,48,mint,-1,1,cue(2),maxw=735)
    txt(106,422,small,52,ice,-1,1,cue(-2),maxw=785,serif=True)
    if late()>.01: line(106,525,106+430*late(),525,gold,6)  # 长度为零时圆头线会画成一个点
    draw()
    endline()

def compose(row,t,scene,papers,close,burn=True):
    n=row['id']
    def draw():
        if n==COUNT: close_card(close)
        else: scene(n)
    return g.compose(row,t,TITLES[n-1],draw,paper=n in papers,burn=burn)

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
    txt(526,110,'气体　'+PLAN['section'],36,ice,-1)
    txt(1502,109,f'EP. {NUMBER:03}',35,gray,1,1)
    line(98,178,1500,178,gray,2,.46)
    one,two,question=PLAN['cover']
    txt(92,328,one,110,ice,-1,1,maxw=764,serif=True)
    txt(92,505,two,117,gold,-1,1,maxw=768,serif=True)
    line(100,615,834,615,gray,2,.52)
    txt(98,713,question,41,ice,-1,1,maxw=745)
    illustrate()
    surface.write_to_png(str(OUT/'cover.png'))

def number(x,y,value,unit='',q=None,size=66,w=500,appear=1):
    txt(x,y,str(value)+((' '+unit) if unit else ''),size,q or colors()[2],b=1,a=appear,maxw=w)

def graph(x,y,w,h,xticks,yticks,xname='',yname='',xi=0,xf=1,yi=0,yf=1,grid=True,fs=24):
    """Origin at bottom left. Ticks are (value,label) tuples in actual data units."""
    def xy(a,b):return (x+(a-xi)*w/(xf-xi),y-(b-yi)*h/(yf-yi))
    for b,label in yticks:
        _,Y=xy(xi,b)
        if grid and Y!=y:line(x,Y,x+w,Y,g.sub,1.5,.22)
        line(x-7,Y,x,Y,g.sub,2.4)
        if label!='':txt(x-15,Y,str(label),fs,g.sub,1,maxw=115)
    for a,label in xticks:
        X,_=xy(a,yi)
        line(X,y,X,y+8,g.sub,2.4)
        if label!='':txt(X,y+31,str(label),fs,g.sub,maxw=130)
    line(x,y,x+w,y,g.sub,2.4)
    line(x,y,x,y-h,g.sub,2.4)
    if xname:txt(x+w,y+76,xname,26,g.sub,1,1,maxw=w)
    if yname:txt(x,y-h-34,yname,26,g.sub,-1,1,maxw=w)
    return xy

def curve(xy,func,a,b,q,w=4,alpha=1,steps=140,dotted=False):
    path([xy(x,func(x)) for x in (mix(a,b,j/steps) for j in range(steps+1))],q,w,alpha,dotted)

def under(xy,func,a,b,q,base=0,opacity=.36):
    if b-a<.00001:return
    poly([xy(a,base)]+[xy(x,func(x)) for x in (mix(a,b,j/60) for j in range(61))]+[xy(b,base)],q,0,opacity)

def guides(xy,x,y,q,x0=0,y0=0):
    X,Y=xy(x,y)
    dash(*xy(x,y0),X,Y,q)
    dash(*xy(x0,y),X,Y,q)
    point(X,Y,q)

def fold(z):
    """Specular reflections at walls 0 and 1, constant speed between collisions."""
    return 1-abs(z%2-1)

def gas(x,y,w,h,count,t=None,r=6,scale=1,single=False,arrows=False):
    """A kinematic illustration. Density counts here never stand for measured frequencies."""
    if t is None:t=g.T
    q1,q2,q3,_=colors()
    for j in range(count):
        a=(j*2.399963)+.55
        speed=scale*(103+(j*53)%128)
        u=.54+j*.609+speed*cos(a)*t/(w-2*r)
        v=.20+j*.772+speed*sin(a)*t/(h-2*r)
        X=x+r+(w-2*r)*fold(u);Y=y+r+(h-2*r)*fold(v)
        q=q3 if j==0 else (q2 if j%3 or single else q1)
        dx,dy=(1 if u%2<1 else -1)*cos(a),(1 if v%2<1 else -1)*sin(a)
        if arrows:
            arr(X,Y,X+dx*speed*.21,Y+dy*speed*.21,q,3.4)
        elif not light():
            line(X-dx*speed*.055,Y-dy*speed*.055,X,Y,q,2.7,.42)
        if light():dot(X,Y,r,q)
        else:g.ball(X,Y,r,q)
        if min(X-x,x+w-X,Y-y,y+h-Y)<r+4 and not arrows:
            dot(X,Y,r*1.8,q,2.5,.48)

def gauge(x,y,r,value,lo=0,hi=150,unit='kPa',ticks=6,hidden=False,integer=False,labels=None):
    """Calibrated live dial. Never rotate beyond the tick range."""
    local(x,y,r/150)
    outer='132d41'
    dot(0,6,155,'020d1a',a=.22)
    dot(0,0,154,grad(-100,-150,100,150,'d2f3ef','527584','d8e8de'))
    dot(0,0,142,outer)
    dot(0,0,131,'78939b',1.5,.55)
    def theta(s):return pi*(.78+1.44*s)
    for j in range(ticks*4+1):
        a=theta(j/(ticks*4))
        ca,sa=cos(a),sin(a)
        big=j%4==0
        u=105 if big else 116
        line(u*ca,u*sa,124*ca,124*sa,ice if big else gray,3.5 if big else 2)
        if big:
            k=j//4
            text=labels[k] if labels else f'{mix(lo,hi,k/ticks):g}'
            txt(86*ca,86*sa,text,18,ice,b=1,maxw=52)
    txt(0,-41,unit,21,gray,b=1,maxw=88)
    if not hidden:
        assert lo-1e-5<=value<=hi+1e-5,(value,lo,hi)
        a=theta(clamp((value-lo)/(hi-lo)))
        poly([(114*cos(a),114*sin(a)),(-14*cos(a)-6*sin(a),-14*sin(a)+6*cos(a)),(-14*cos(a)+6*sin(a),-14*sin(a)-6*cos(a))],gold)
        dot(0,0,12,red);dot(0,0,6,ice)
    if hidden:
        txt(0,6,'?',68,gold,b=1)
    else:
        val=f'{value:.0f}' if integer else f'{value:.1f}'
        txt(0,75,val,31,gold,b=1,maxw=87)
    g.c.restore()

def piston(x,y,w,h,f,count=18,q=None,liquid=0,bath=False,temp='',show=True):
    """Cylinder with a moving sealed piston. y is the fixed base; f is the occupied fraction.
    liquid is the fraction of the occupied volume that is liquid, measured from the bottom.
    """
    assert 0<f<=1.001 and -.0001<=liquid<=1.0001
    a,b,o,_=colors()
    q=q or b
    cold=COBALT if light() else '99dafa'
    if bath:
        box(x-45,y-h+22,w+90,h+13,cold,16,a=.105)
        path([(x-45,y-h-5),(x-45,y+38),(x+w+45,y+38),(x+w+45,y-h-5)],cold,4,.65)
        for j in (-1,1):
            left=x-41 if j<0 else x+w+5
            path([(left+k,y-h+24+3*sin(k/6+g.T*1.7)) for k in range(36)],cold,2.5)
    wall='678e97' if light() else '9dcbd7'
    box(x,y-h,w,h,wall,7,a=.07)
    bottom=y-6
    top=y-(h-6)*f-6
    fluid_h=(bottom-top)*liquid
    box(x+4,top,w-8,bottom-top,q,3,a=.13)
    if show and count>0 and bottom-top-fluid_h>18:
        gas(x+9,top+1,w-18,bottom-top-fluid_h-2,max(1,round(count*(1-liquid))),r=5,scale=.67)
    if fluid_h>.15:
        box(x+5,bottom-fluid_h,w-10,fluid_h,cold,a=.62)
        line(x+5,bottom-fluid_h,x+w-5,bottom-fluid_h,GLASS if not light() else COBALT,3)
    for j in range(11):
        Y=y-6-(h-6)*j/10
        line(x,Y,x+(20 if j%5==0 else 10),Y,wall,2)
    path([(x,y-h-22),(x,y),(x+w,y),(x+w,y-h-22)],wall,5)
    line(x+w-7,y-12,x+w-7,y-h-18,g.ink,2,.3)
    metal=grad(x,0,x+w,0,'608c99','f3fffb','6797a4')
    handle=y-h-48+.18*(1-f)*h
    box(x+w*.5-11,handle,22,top-handle,wall,4)
    line(x+w*.5-4,handle,x+w*.5-4,top-10,ice,3,.8)
    box(x+3,top-17,w-6,17,metal,4)
    line(x+4,top-1,x+w-4,top-1,navy,4)
    box(x+w*.5-53,handle-13,106,15,o,6)
    if temp:tag(x+w/2,y+(76 if bath else 39),temp,q,w+100,z=28)
    return top

def waterline(x,y,w,q,bump=0):
    path([(x+k*w/100,y+(2+bump)*sin(6*pi*k/100+g.T)) for k in range(101)],q,3)

def specimen(x,y,scale,kind='N₂',clock=None,arrows=1,highlight=False):
    """Stylised sealed optical cell with speed vectors. Molecules are illustrative samples."""
    local(x,y,scale)
    if clock is None:clock=g.T
    a,b,o,d=colors()
    ellipse(0,184,256,23,'091928',a=.22)
    body=grad(-188,0,188,0,'31566b','18374a','0c2234','204355','345769')
    box(-188,-158,376,310,body,32)
    ellipse(0,144,188,31,'264557')
    ellipse(0,144,188,31,'90bec4',3)
    box(-188,-158,376,310,'92d3cf',28,4)
    ellipse(0,-142,188,32,grad(-188,-156,184,-145,'548999','c6e3df','809da6'))
    ellipse(0,-142,166,23,'16344a')
    box(-175,-188,350,53,grad(-175,0,175,0,'355466','c7dfde','63828f','326173'),10)
    ellipse(0,-188,175,20,'cee3e0')
    ellipse(0,-188,152,15,'719ba6')
    for j in range(17):
        x0=-115+57*(j%5)+(j//5%2)*17
        y0=-70+54*(j//5)
        angle=2.39996*j+.1
        speed=(31+((j*13)%37))*(1.25 if kind=='He' else .9)
        # A short exposure, with reflected positions on either side of t=0.
        u=(x0+134+cos(angle)*speed*clock)/268
        v=(y0+78+sin(angle)*speed*clock)/174
        X,Y=-134+268*fold(u),-78+174*fold(v)
        dx,dy=cos(angle)*(1 if u%2<1 else -1),sin(angle)*(1 if v%2<1 else -1)
        q=o if highlight and j in (0,4,12) else (GRAPE if kind=='He' else GLASS)
        if arrows>.05:
            distance=arrows*speed*.86
            arr(X,Y,X+dx*distance,Y+dy*distance,q,2.6)
        if kind!='He':
            g.ball(X-dy*5,Y+dx*5,8,q)
            g.ball(X+dy*5,Y-dx*5,8,q)
        else:g.ball(X,Y,7,q)
    line(-170,-111,-170,116,ice,4,.35)
    line(-161,-103,-161,112,ice,2,.36)
    tag(0,134,kind,ice,194,1,27)
    g.c.restore()

def flag(xy,x,y,label,q,base=0,offset=0,z=30,appear=1):
    X,Y=xy(x,y)
    dash(*xy(x,base),X,Y,q)
    point(X,Y,q,9)
    tag(X+offset,Y-41,label,q,241,appear,z)
