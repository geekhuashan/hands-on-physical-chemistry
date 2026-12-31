"""The two thermodynamic questions survive the change from basin to vessel."""
from math import sin

import graphics as g
from art import label, layer, tub, COOL, HOT, GLASS
from gasboard import cue, path
from graphics import line, box, dot, gold, gray, mint, ice, clamp, poly, grad


def vessel(a):
    with layer(a, 800, 622):
        rim = [(-32,-143),(-32,-93),(-105,29),(-109,46),(-102,58),(102,58),(109,46),(105,29),(32,-93),(32,-143)]
        poly(rim,GLASS,0,.09)
        poly([(-77,-16),(-101,30),(-104,46),(-97,52),(97,52),(104,46),(101,30),(77,-16)],grad(0,-16,0,53,"50d8c2","147d98"))
        for j in range(8):
            p=(g.T*.52+j*.416)%1
            dot(-68+19*j+4*sin(p*4+j),40-53*p,3+3*p,ice,2,.83)
        path(rim,GLASS,5)
        line(-62,-24,-94,32,ice,4,.72)
        box(-43,-153,86,15,GLASS,5,3)
        for k in range(3):
            line(67+12*k,-5+20*k,45+12*k,-5+20*k,ice,3)


def mark(x,y,amount,text,colour):
    box(x-24,y-24,48,48,colour,9,4)
    if amount>.02:
        k=clamp(amount*3)
        line(x-13,y,x-13+9*k,y+11*k,colour,6)
    if amount>.33:
        k=clamp((amount-.33)*1.5)
        line(x-4,y+11,x-4+20*k,y+11-25*k,colour,6)
    label(x+55,y,text,colour,1,43,540,-1)


def draw():
    label(388,195,"热力学回答",mint,1,41,460)
    label(1210,195,"还要借助别的模型",gray,1,39,570)
    line(800,175,800,435,gray,2,.36)
    mark(135,297,cue(2),"能量收支",ice)
    label(557,297,"第一定律",gold,cue(2),43,270)
    mark(135,404,cue(4),"方向和限度",ice)
    label(557,404,"第二定律",gold,cue(4),43,270)
    mark(977,297,0,"分子怎么走？",mix_color(cue(5)))
    mark(977,404,0,"要等几秒？",mix_color(cue(6)))
    k=cue(-2,.7)
    if k<.99:
        with layer(1-k,800-60*k,667,.69):
            tub(0,0,COOL)
    if k>.005:
        vessel(k)
    label(406,602,"冷热水混合" if k<.5 else "换成化学反应",gold,1,39,460)
    label(1192,602,"先问左边两件事",mint,cue(-1),40,490)
    label(800,725,"热力学给出方向和限度，快慢还要看动力学",ice,cue(7),42,1410)


def mix_color(k):
    return ice if k>.12 else gray


def frame(row,t,base):
    return g.compose(row,t,"把水盆换成反应瓶",draw)
