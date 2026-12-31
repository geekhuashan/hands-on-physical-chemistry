"""Episode 027 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = {4, 5, 6, 7, 8, 9, 11, 12, 14, 15, 16, 17, 18, 19}


def dough(x,y,s=1):
    with layer(x,y,s):
        ellipse(0,0,293,23,navy,a=.3)
        path([(-331,-11),(310,-11)],g.sub,5)
        g.c.new_path()
        g.c.move_to(-265,-14)
        g.c.curve_to(-386,-266,212,-427,283,-53)
        g.c.curve_to(284,-15,262,-11,221,-11)
        g.c.close_path()
        finish(grad(-60,-288,11,0,'f4c97a','ffe7b7','d3984b'))
        for j in range(52):
            a=(j%10)*46-187
            b=-37-37*(j//10)
            if (a*.004)**2+(b/249)**2>.8:continue
            r=5+(j*13.8)%11+1.8*sin(g.T*2+j)
            ellipse(a+14*sin(j),b,r,r*.81,'a56c32',a=.56)
            ellipse(a+14*sin(j)-3,b+4,r*.8,r*.53,'8a532d',a=.68)
        for j in range(10):
            v=(j*.618+g.T*.22)%1
            dot(-130+j*27,-256-125*v+27*cos(j),5+9*v,mint,2,sin(v*3.14))


def match(answer=False):
    tag(449,167,'1 mol 固体葡萄糖　·　25 ℃',ice,733,z=36)
    sugar(166,396,.63)
    for j,(x,title,col) in enumerate([(363,'直接氧化',mint),(679,'经过乙醇',gold)]):
        tag(x,249,title,col,291,z=36)
        line(x-110,305,x+110,305,blue,5)
        tag(x,604,'液态水 + CO₂',ice,282,z=28)
        if not j:
            flow(x,317,x,520,col,1)
        else:
            flow(x,317,x,355,col,1)
            line(x-73,366,x+73,366,GRAPE,5)
            flow(x,377,x,520,col,1)
        line(x-110,532,x+110,532,col,6)
    dash(468,532,570,532,ice,3)
    tag(446,693,'起点含 6 mol 氧气　·　路径示意',gray,727,z=31)
    tag(1210,207,'恒压　·　只有体积功',mint,631,z=36)
    tag(1210,336,'两条路各放约 2803 kJ',ice,642,z=46)
    tag(1210,482,'起点终点相同' if answer else '多走一步，怎么没差？',gold,624,cue(2 if answer else 4),43)
    if answer:
        tag(1210,605,'氧气和水的状态也要相同',mint,656,cue(4),37)


def s01():
    match()


def fork(x,y,s=1,open_end=False):
    b,c,r,p=colors()
    with layer(x,y,s):
        sugar(-216,0,.72)
        flow(-106,0,145,0,c,cue(2))
        path([(-115,-25),(-27,-123),(90,-123),(156,-35)],r,5,cue(4))
        tag(36,-180,'经乙醇',r,291,cue(4),33)
        tag(12,80,'完全氧化',c,266,cue(2))
        if open_end:
            tag(236,0,'？',g.ink,123,1,77)
        else:
            droplet(238,-3,41)
            tag(236,87,'水',g.ink,111)
        tag(-223,118,'葡萄糖',g.ink,195)


def s02():
    dough(445,628,1.05)
    tag(458,188,'面团里的小泡　·　CO₂',mint,628,z=36)
    tag(447,694,'乙醇是中间产物',ice,633,cue(2),36)
    tag(1209,234,'产物中的水',mint,628,z=41)
    droplet(1057,392,46)
    for j in range(16):
        dot(1294+j%4*34,337+37*(j//4)+9*sin(g.T*2+j),7,blue)
    tag(1057,494,'液态',blue,232,z=33)
    tag(1343,494,'气态',ice,232,z=33)
    tag(1213,637,'最后放热一样多吗？',gold,639,cue(-2),42)


def s03():
    fork(440,468,1.10,True)
    tag(1205,219,'1840 年　·　测热实验',mint,630,z=40)
    tag(1205,356,'反应热能分段相加吗？',ice,629,cue(2),42)
    with layer(opacity=cue(3)):
        box(908,480,596,158,PAPER,10)
        tag(1205,533,'§2.12　上册第 111–112 页',navy,556,z=32)
        tag(1205,590,'赫斯定律',navy,529,z=45)


def portion(x,y,n,lab,col,a):
    tag(x-125,y+24,lab,col,195,1)
    blocks(x,y,n,col,1,59,54,12)
    tag(x+501,y+23,f'{n} mol',g.ink,149,1)


def s04():
    b,c,r,p=colors()
    tag(450,197,'A    /    起点',g.ink)
    tag(455,400,'1 mol 固体葡萄糖  ≈  180 g',gold,644,cue(4,.36,.4),34)
    portion(299,308,1,'固体葡萄糖',r,cue(3))
    portion(299,501,6,'氧气',b,cue(5))
    tag(455,678,'25 ℃  ·  各物质的标准态',g.sub)
    side('整盘物质一起算',2,4)


def s05():
    b,c,r,p=colors()
    tag(450,185,'B    /    中间站',g.ink)
    portion(299,281,2,'液态乙醇',r,cue(3))
    portion(299,413,2,'二氧化碳',p,cue(4))
    portion(299,545,6,'氧气',b,cue(5))
    tag(449,695,'这 6 mol 去了哪里？',b,670,cue(-1))
    side('第一段结束',1,3)


def s06():
    b,c,r,p=colors()
    tag(459,190,'第二段  ·  单独列出新生成的量',g.ink)
    portion(299,270,2,'消耗乙醇',r,cue(2))
    portion(299,374,6,'消耗氧气',b,cue(3))
    line(116,465,841,465,g.sub,2,.4)
    portion(299,510,4,'新增 CO₂',p,cue(4))
    portion(299,612,6,'新增水',c,cue(5))
    side('两摩尔乙醇完全氧化',1,3)


def s07():
    b,c,r,p=colors()
    tag(450,187,'C    /    终点',g.ink)
    portion(299,311,6,'二氧化碳',p,cue(2))
    bracket(300,295,430,295,r,3,-11)
    tag(365,249,'原有 2',r,202)
    portion(299,507,6,'液态水',c,cue(3))
    tag(455,676,'25 ℃  ·  各物质的标准态',g.sub,692,cue(4))
    side('2 + 4 = 6',2,3)


def drop_chart(split=False,up=0,show=False):
    b,c,r,p=colors()
    y=612-up*354*264/2802.7
    line(179,258,784,258,b,6)
    line(179,y,784,y,c,6)
    tag(126,258,'A',b,82,z=38)
    tag(126,y,'C',c,82,z=38)
    if up:
        dash(153,612,782,612,g.sub,2)
    flow(274,271,274,y-17,r,during(1,2))
    if split:
        mid=359 if not show else 258+354*69.1/2802.7
        line(425,mid,740,mid,p,4)
        tag(796,mid+(34 if show else 0),'B',p,83,z=29)
        if not show:flow(551,272,551,mid-13,b,cue(2))
        flow(551,mid+11,551,y-13,c,cue(3))
        if not show:
            tag(465,693,'两段长度只作示意',g.sub,650)
    if show:
        tag(474,686,f'总焓变  −{2802.7-264*up:.1f} kJ',r,673,1,36)
    tag(450,173,'整盘的相对焓',g.ink,573)


def s08():
    drop_chart()
    tag(541,440,'终点低于起点',colors()[2],398,cue(4),36)
    side('清点完再做减法',3,4)


def s09():
    v=during(1,3)
    drop_chart()
    dash(148,258+354*v,375,258+354*v,g.sub,3)
    tag(532,315,f'{v*2802.7:.1f} kJ',colors()[0],386)
    tag(532,552,f'{(v-1)*2802.7:.1f} kJ',colors()[1],386)
    tag(453,699,'两条色线的高度差固定',g.ink)
    side('任选参考点',1,4)


def s10():
    tank(389,411,396,262,mint,'系统','ΔH < 0')
    for y in [360,411,462]:
        flow(602,y,800,y,gold,cue(5))
    tag(737,288,'外界',gold,192,cue(5))
    tag(442,650,'封闭系统',g.ink)
    side('吸热为正',4,5)


def s11():
    drop_chart(True)
    side('第一段接上第二段',2,3)


def s12():
    b,c,r,p=colors()
    entries([('第一段','H(B) − H(A)',b,1),('第二段','H(C) − H(B)',c,2),('合起来','H(C) − H(A)',r,3)])
    side('赫斯定律',3,5)


def s13():
    beaker(252,563,.94,.71,0,'52abc9')
    beaker(664,563,.94,.71,0,'9cd0c8')
    tag(250,640,'与水混合',mint,311,cue(2))
    tag(664,640,'纯液态',mint,309,cue(3))
    tag(458,403,'≠',gold,102,cue(4),79)
    side('少了哪一段',3,5)


def s14():
    tag(455,185,'A → B　·　取近似数据',g.ink,637,z=36)
    tag(452,307,'1 mol 固体葡萄糖',gold,621,cue(2),43)
    flow(451,350,451,427,ice,cue(3,.27,.32))
    tag(452,501,'2 mol 液态乙醇',mint,640,cue(3,.3,.37),43)
    tag(452,589,'+ 2 mol 二氧化碳',mint,641,cue(4,.3,.37),42)
    tag(1211,248,'6 mol 氧气原样带到 B',ice,637,z=35)
    tag(1211,368,'第一段焓变 ΔH₁',mint,637,cue(4),45)
    number(1211,522,'−69.1','kJ',blue,78,619,cue(5))


def s15():
    b,c,r,p=colors()
    ans=g.T>=g.playing[5][0]
    for j in range(1+int(ans)):
        passport(264+j*389,423,'液态乙醇 1 mol','−1366.8 kJ',r,'完全氧化　·　ΔH',333,1)
    tag(459,200,'水按液态计',g.sub)
    tag(1214,230,'盘里有几份？' if not ans else '两份液态乙醇',mint,639,z=40)
    tag(1214,358,'每摩尔的焓变',ice,620,cue(2),40)
    tag(1214,459,'−1366.8 kJ/mol',gold,669,cue(3),48)
    if ans:tag(1214,617,'ΔH₂ = −2733.6 kJ',mint,655,z=48)


def strips(x,y,w,s=1):
    a=w*69.1/2802.7
    for i,v in enumerate([a,(w-a)/2,(w-a)/2]):
        X=x+(a+(w-a)*(i-1)/2 if i else 0)
        box(X,y,v-1,77,colors()[[0,2,3][i]],4,a=s)
    bracket(x,y+108,x+w,y+108,g.ink)
    tag(x+w*.5,y+176,'放热量  2802.7 kJ',colors()[1],w,cue(2,.32,.46),43)


def s16():
    strips(127,360,670)
    tag(457,256,'69.1  +  1366.8  +  1366.8',g.sub,712,cue(2),36)
    side('两段的焓变 ΔH₁ + ΔH₂',2,4)


def s17():
    b,c,r,p=colors()
    entries([('直达参考','约 −2803 kJ',b,0),('分两步算','−2802.7 kJ',p,1),('取到整数','−2803 kJ',c,4)])
    side('取近似值',2,4)


def s18():
    b,c,r,p=colors()
    for j in range(6):
        x=174+j*114
        droplet(x,289,24)
        tag(x,367,'1 mol',b,105)
        blocks(x-46,455,1,r,during(3,5)*6-j,92,89)
        tag(x,597,'44 kJ',r,110,cue(3),28)
    tag(458,693,'标准态  ·  25 ℃',g.sub)
    side('水从液态改成气态',3,6)


def endpoints(one=False):
    tag(458,159,'起点 A　·　相对焓',ice,587,z=37)
    line(177,233,743,233,ice,5)
    dash(151,602,777,602,gray,3)
    dash(151,567,777,567,mint,2)
    for i,x in enumerate([299,616]):
        y=602 if i and one else 567
        col=[blue,gold][i]
        flow(x,249,x,y-16,col,1)
        line(x-131,y,x+131,y,col,6)
        tag(x,670,'液态水' if y==602 else '水蒸气',col,271,z=37)
        tag(x+87,390,['直接','两段'][i],col,128,z=33)
    tag(1210,207,'只改一条路' if one else '两条路都改成水蒸气',mint,653,z=38)
    tag(1210,338,'气态水　ΔH = −2538.7 kJ',gold,640,z=40)
    tag(1210,458,'液态水　ΔH = −2802.7 kJ' if one else '两条路终点齐平',ice,650,z=40)
    tag(1210,602,'相差 264.0 kJ' if one else '各少放 264.0 kJ',mint,633,z=46)


def s19():
    endpoints(g.T>=g.playing[3][0])


def s20():
    dough(439,615,.99)
    tag(453,690,'反应程度  ·  含水量  ·  散热',mint,706,cue(2))
    side('回到那盆面团',3,5)


def s21():
    if g.T < g.playing[4][0]:
        match(True)
    elif g.T < g.playing[6][0]:
        endpoints(False)
    else:
        beaker(1181,588,1.15,.63)
        for i in range(44):
            t=clamp(during(-3,-1)*1.66-.014*i)
            box(1123+i*47%118,165+368*t,7,7,ice,2,a=1-t)
        tag(454,232,'下一集　·　往水里加盐',mint,658,z=39)
        tag(454,375,'两种盐',ice,655,z=51)
        tag(454,520,'为什么一凉一热？',gold,683,cue(-2),47)
        closing_note()


def poster():
    sugar(1158,460,1.28)
    path([(968,558),(1133,684),(1425,646)],mint,6)
    path([(968,558),(995,323),(1360,285),(1425,646)],gold,6)
    droplet(1426,646,35)
    tag(1192,774,'两条路  ·  一份葡萄糖',ice,588,1,41)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
