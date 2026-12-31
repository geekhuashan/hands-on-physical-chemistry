"""EP13 改版 v2 的 19 镜动画。放进 studio/，从 ep013-fx6-s1.9 目录运行。
  python3 -B studio/cut.py list            打印并导出时间线
  python3 -B studio/cut.py stills 20,55,95 导出静帧
  python3 -B studio/cut.py shot 8 12       渲染指定镜头（无声）
环境变量 EP13_BEATS 指向配音后的 beats.json 时改用实际声音时间；EP13_FINAL=1 去掉“无声校读版”。
"""
import os
import sys,json,re,subprocess
ARGS=sys.argv[1:]; sys.argv=['x']; sys.path[:0]=['../pipeline','studio']
import gasboard as gb
from gasboard import *
import model as m, importlib.util, cairo
spec=importlib.util.spec_from_file_location('art13','studio/art.py'); art=importlib.util.module_from_spec(spec); spec.loader.exec_module(art)
g.COUNT=19; FPS=30; TC=m.TC; MID=(m.LIQ+m.GAS)/2
OUTD=os.environ.get('EP13_OUT','renders/v2')
# 粒子速度按归一化坐标算，体积变化时不会突然加速
def gas2(x,y,w,h,count,t=None,r=6,scale=1,single=False,arrows=False):
    t=g.T if t is None else t
    q1,q2,q3,_=colors()
    if h<2*r+2:return
    for j in range(count):
        a=j*2.399963+.55; sp=scale*(103+(j*53)%128)/250
        X=x+r+(w-2*r)*fold(.54+j*.609+sp*cos(a)*t); Y=y+r+(h-2*r)*fold(.2+j*.772+sp*sin(a)*t)
        q=q3 if j==0 else (q2 if j%3 or single else q1)
        g.ball(X,Y,r,q)
gb.gas=gas2; gas=gas2

SHOTS16=[
('两百个大气压，压不出一滴？',0,0,'潜水员背的气瓶|压到两百个大气压|里面还是气|一滴液态空气都没有|你家空调的室外机里|不到三十个大气压|制冷剂就变成了液体'),
('你先猜一猜',0,1.5,'压力明明更大|怎么反倒压不出来？|你先猜一个原因'),
('课本把它写在 1.9 节',1,.3,'课本第一章第九节|讲的就是气和液怎么转变|咱们不背结论，自己压一次'),
('装一筒氮气，慢慢压',0,0,'空气是混合物，先挑出氮气|装进透明的筒里|外面是零下一百六十三度的冷浴|慢慢往里推|体积变小，压强上升|跟平时打气一样'),
('第一滴',0,.7,'推到这儿|筒底冒出了第一滴液体'),
('活塞在走，表针停了',0,1.2,'再推，怪事来了|活塞在走|压力表不动了'),
('地方是怎么腾出来的',0,0,'表没坏|同样多的氮，变成液体以后|占的地方小得多|活塞每推一点|就有一些气变成液体|把地方腾出来'),
('压强为什么不变',0,.4,'可压强为什么不变？|看液面，分子一直在进进出出|你推一点，气变挤了|撞回液体的分子就多起来|直到进出又一样多|能飞出来多少，只看温度|所以温度不变，压强就不变|这个压强，叫饱和蒸气压'),
('平台走完以后',0,.3,'等最后一点气也变成液体|再推，表针立刻往上冲|记住中间这段平台|气和液同时在，才有它'),
('把冷浴一点点调暖',0,0,'现在把冷浴一点点调暖|每次从头再压一遍|平台越来越短|因为温度越高|液体越松，蒸气越密|两边越来越像'),
('液面去哪儿了？',0,1.5,'到零下一百四十七度|平台缩成了一个点|看液面，它越来越淡|然后不见了|两边一样密|再也分不出谁是气，谁是液|这个温度，叫临界温度'),
('把整张图看全',0,.5,'把这些线画全，就是一张地图|圆顶里面，气和液同时在|左边是液体|右边是气体|这条金线，正好擦过圆顶|它在临界点平了一下，又继续走|这一点的压强和体积|就叫临界压强、临界体积'),
('范德华方程也画得出来',0,.6,'上一集的范德华方程，也能画这些线|低温时，它画出一道波浪|平衡时，氮气不走波浪，走平台|温度升高，波浪越来越浅|到临界温度，只剩一个拐点|抓住这个拐点，就能算出临界温度'),
('室温下再压一次',0,0,'再暖一些，一直到室温|这回怎么推|氮气都只是越来越密|始终不出现液面|所以缺的不是力气|是温度太高了'),
('一根温度尺',0,.8,'把它们放到一根温度尺上|氮气的界线在零下一百四十七度|氧气在零下一百一十九度|室温远远在右边|空调常用的制冷剂，界线是七十八度|它在四十五度左右冷凝|正好在界线左边|二十八个大气压就够了'),
('那股热风',0,0,'变成液体的时候，它放出热量|风扇把热吹走|你路过室外机碰到的热风|就是这么来的'),
('回到开头那两只',0,0,'回到开头那两只|气瓶压力大|可室温比空气的界线高得多|空调压力小|制冷剂却在自己的界线下面'),
('先问温度',0,.8,'所以想知道能不能压出液体|先别问压力多大|先问温度有没有低于它的临界温度'),
('下一集，还是这只气瓶',0,1.2,'零下一百四十七度怎么算出来|文章里有推导和一道考题|下一集还是这只气瓶|压力翻一倍|气真的多一倍吗？'),
]
def rows():
    out=[];start=0
    for i,(title,paper,pause,s) in enumerate(SHOTS16):
        t=.38 if i==0 else .24; cues=[]
        for p in s.split('|'):
            d=max(.95,len(re.findall('[\u4e00-\u9fff]',p))/4.35+.22*len(re.findall('[，？]',p))+.12)
            cues.append([round(t,3),round(t+d,3),p]); t+=d
        fr=round((t+.5+pause)*FPS)
        out.append({'id':i+1,'start':start/FPS,'frames':fr,'cues':cues}); start+=fr
    return out
R=rows()
if os.environ.get('EP13_BEATS'):
    new=json.load(open(os.environ['EP13_BEATS'],encoding='utf-8'))
    if [[c[2] for c in x['cues']] for x in new]!=[[c[2] for c in x['cues']] for x in R]:
        raise SystemExit('分句与脚本不一致：动画按句序触发，只能改起止时间')
    R=new
def end(k): return g.playing[k-1][1]
def ramp(t0,d=.6): return ease((g.T-t0)/d)
class fade:
    def __init__(s,a,dy=0): s.a=a; s.dy=dy
    def __enter__(s): g.c.save(); g.c.translate(0,s.dy*(1-s.a)); g.c.push_group()
    def __exit__(s,*e): g.c.pop_group_to_source(); g.c.paint_with_alpha(s.a); g.c.restore()
def tank(x,y,s=1.0):
    local(x,y,s)
    ellipse(0,10,96,13,'051f2b',a=.62)
    box(-18,-292,36,91,grad(-18,0,18,0,'517183','deeeec','627e8b'),7)
    box(-53,-283,96,23,gray,4); box(-70,-290,33,37,red,7)
    box(-76,-222,152,215,grad(-69,0,69,0,'1e658c','66d2db','196587'),32)
    box(-76,-168,152,63,'f7f4e9',3); txt(0,-136,'空气',34,navy,b=1)
    box(-77,-18,154,23,'456675',6); g.c.restore()
def tape(x,y,w,ang):
    local(x,y); g.c.rotate(ang); box(-w/2,-14,w,28,'d9bd7a',2,a=.72); g.c.restore()
def big(x,y,s,q,a=1,z=40,w=640): tag(x,y,s,q,w,a,z)

def s1():
    tank(270,600,1.25); gauge(560,390,118,200*during(2,2),0,250,'atm',5,False,True)
    big(420,690,'潜水气瓶　仍是气体',mint,cue(3),38)
    with fade(cue(5,.7)):
        line(800,190,800,650,gray,2,.35)
        art.exchanger(1130,410,.6); gauge(1440,390,105,28*during(6,6),0,250,'atm',5,False,True)
        big(1200,690,'空调室外机　变成了液体',gold,cue(7),38)
def s2():
    for x,v,a,b,q in ((470,200,'气瓶','没有液体',mint),(1130,28,'空调','有液体',gold)):
        gauge(x,365,165,v,0,250,'atm',5,False,True)
        big(x,585,a,ice,1,36); big(x,645,b,q,cue(2),42)
    a=cue(3)
    txt(800,365,'?',150,gold,b=1,a=a)
    t0=end(3); k=clamp((g.T-t0)/1.7)
    line(700,520,900,520,gray,6,.3*a)
    if k>.01: line(700,520,700+200*k,520,gold,6)
def s3():
    a=ramp(0,.7)
    g.c.save(); g.c.translate(-900*(1-a),0)
    local(520,455); g.c.rotate(-.025-.12*(1-a))
    box(-338,-262,690,560,'8a7a5c',4,a=.28); box(-350,-275,690,560,'fffdf6',4); line(-300,-275,-300,285,'d8c9a6',2)
    txt(-262,-232,'052　　第一章　气体',20,'546b71',-1)
    h=cue(1,1.1,-.5)
    if h>.01: box(-268,-192,470*h,50,'ffd877',3,a=.75)
    txt(-258,-167,'1.9　气液间的转变',36,'0f6d9a',-1,1,serif=True)
    for k in range(9):
        box(-262,-96+k*36,[560,575,548,570,390,560,572,540,300][k],9,'c9cdc8',3,a=.7)
    g.c.restore(); tape(210,190,130,-.5); g.c.restore()
    b=cue(2,.45)
    with fade(b,-60):
        local(1160,420); g.c.rotate(.03)
        box(-268,-142,560,310,'8a7a5c',3,a=.28); box(-280,-155,560,310,'fffaf0',3)
        txt(-240,-98,'这一节要回答',28,'546b71',-1)
        txt(-240,-30,'什么时候，',44,'132e3c',-1,1,serif=True); txt(-240,38,'加压能压出液体？',44,'ab482e',-1,1,serif=True)
        k=cue(3,.8)
        if k>.02: line(-240,78,-240+360*k,78,'ab482e',4)
        txt(-240,120,'傅献彩　第六版上册　P052–057',24,'546b71',-1); g.c.restore(); tape(1130,262,150,-.05)

A0=m.GAS+.15; A1=m.GAS-.4; A2=4.7; A3=3.1
def rig(v,t=110.,vmax=12,pmax=4,trace=True,temp='氮气　110 K（−163 °C）',arrow=0,count=26,plateau=0,vstart=11.6,shake=0,model=True):
    p,x,fill=m.state(v,t)
    piston(150,590,290,370,v/12,count,liquid=fill,bath=True)
    big(295,672,temp,mint,1,32,560)
    if arrow>.02:
        with fade(arrow): arr(512,290+6*sin(5*g.T),512,400+6*sin(5*g.T),gold,6)
    gauge(790,400,142,min(p,pmax),0,pmax,'',4 if pmax==4 else 6)
    big(790,194,f'{p:.1f} MPa' + (' · 量程改为 30 MPa' if pmax==30 else ' · 量程 4 MPa'),ice,1,37,561)
    xy=graph(1080,560,420,300,[(z,'') for z in (2,4,6,8,10,12)],[(pmax*z/4,'') for z in range(5)],'体积','压强',1,12,0,pmax)
    if trace:
        curve(xy,lambda q:min(pmax,m.state(q,t)[0]),v,vstart,blue,5,steps=300)
        if plateau>0 and v<m.GAS: line(*xy(max(v,m.LIQ),m.PSAT),*xy(m.GAS,m.PSAT),gold,8,plateau)
        guides(xy,v,min(p,pmax),gold,1)
    if model: big(1290,692,'读数来自范德华模型',gray,1,26,420)
    return xy,p,fill
def s4():
    a=cue(2,.8)
    v=11.6-(11.6-A0)*during(4,6)
    with fade(a):
        rig(v,arrow=cue(4)*(1-ramp(end(6)-.1,.3)),model=False)
        big(1145,693,'读数来自范德华模型',ice,1,42,762)
    if a<.98:
        with fade(1-a):
            for k,(s,q,f) in enumerate((('氮气',blue,.78),('氧气',mint,.21),('其他',gray,.01))):
                w=1000*f; x=300+1000*(0,.78,.99)[k]; box(x,360,max(w-4,6),90,q,6,a=.8 if k==0 else .45)
                if k<2: big(x+w/2,405,s,navy,1,36,w)
            big(800,300,'空气里的气体（按体积）',ice,1,34)
            big(690,520,'约 78%',blue,1,40)
def s5():
    v=A0-(A0-A1)*during(1,2)
    rig(v,arrow=1-ramp(end(2)-.2,.3),plateau=1)
    a=cue(2,.5,.25)
    if a>.01:
        with fade(a):
            X,Y,r=790,400,172
            line(330,588,X-r*.8,Y+r*.6,gold,3,.8); dot(300,586,22,gold,4)
            dot(X,Y,r+5,gold); dot(X,Y,r,navy)
            g.c.save(); g.c.new_path(); g.c.arc(X,Y,r,0,2*pi); g.c.clip()
            k=cue(2,1.8,0)
            gas(X-r,Y-r,2*r,1.35*r,9,r=9,scale=.5)
            rx,ry=20+115*k,8+34*k; cy=Y+r*.88-ry
            ellipse(X,cy,rx,ry,'99dafa',a=.75)
            for j in range(int(3+16*k)):
                dot(X+rx*.8*cos(j*2.4)*sqrt((j+.5)/19),cy+ry*.68*sin(j*2.4)*sqrt((j+.5)/19)+1.5*sin(3*g.T+j),7,'3f87b8')
            box(X-r,Y+r*.88,2*r,r,'678e97',a=.9)
            g.c.restore(); big(X,Y+r+45,'第一滴液体',gold,1,38)
def s6():
    v=A1-(A1-A2)*ease((g.T-g.playing[0][0])/(g.playing[2][1]+.7-g.playing[0][0]))
    xy,_,_=rig(v,arrow=cue(1),plateau=1)
    big(575,350,'还在推',gold,cue(2),30,160); big(790,592,'表针不动',gold,cue(3),38)
    big(1290,330,'平台',gold,cue(3),34,160)
def s7():
    a=0
    if a<.99:
        with fade(1-a):
            k=during(2,3); H=370; ratio=m.LIQ/m.GAS; n=20
            for j,(x,l,q,h) in enumerate(((130,'气体',mint,H),(450,'液体',blue,H*ratio))):
                al=1 if j==0 else k
                with fade(al):
                    box(x,600-h,240,h,q,5,a=.16); box(x,600-h,240,h,q,5,4)
                    if j==0: gas(x+4,600-h+3,232,h-6,n,r=8,scale=.5,single=True)
                    else:
                        for d in range(n): dot(x+24+(d%10)*21+2*sin(3*g.T+d),600-h+22+(d//10)*32+2*cos(3*g.T+d*2),8,q)
                    big(x+120,650,l,q,1,36)
            big(410,190,'同样多的氮',ice,cue(2),36)
            b=cue(4,.6)
            v=A2-(A2-A3)*during(4,6); _,_,fill=m.state(v)
            with fade(b):
                piston(1010,590,270,370,v/12,26,liquid=fill)
                arr(1330,300+6*sin(5*g.T),1330,410+6*sin(5*g.T),gold,6)
                big(1145,672,'气变成液体，腾出地方',gold,cue(5),36)
    if a>.01:
        with fade(a):
            piston(230,590,270,370,A3/12,26,liquid=m.state(A3)[2]); gauge(730,400,150,m.PSAT,0,4,'MPa',4)
            big(365,672,'气和液同时在',mint,1,36); big(730,600,'压强由温度定',ice,1,36)
            big(1220,360,'饱和蒸气压',gold,cue(8),74,600); big(1220,455,'纯物质，温度不变，气液共存',ice,cue(8),32)
def s8():
    v=A3-(A3-m.LIQ)*during(1,1)-(m.LIQ-1.598)*during(2,2)
    pl=cue(3); xy,p,fill=rig(v,arrow=1-ramp(end(2)-.2,.3),plateau=1)
    if pl>.01:
        A,B=xy(m.LIQ,m.PSAT),xy(m.GAS,m.PSAT)
        glow((A[0]+B[0])/2,A[1],150,gold,.22*pl*(.75+.25*sin(5*g.T)))
        big((A[0]+B[0])/2,A[1]-46,'平台',gold,pl,38,200)
        big((A[0]+B[0])/2,A[1]+48,'气液共存',ice,cue(4),30,240)
def tube(x,y,w,h,t,lab,q,note=''):
    """密封管，总密度取临界密度；颜色深浅随模型密度变化。"""
    al=lambda r:.10+1.05*r
    box(x,y,w,h,navy,30)
    if t>=TC-.004: box(x,y,w,h,'99dafa',30,a=al(1/3)); d=0
    else:
        lo,hi,_=m.coexistence(round(t,4)); rl,rv=1/lo,1/hi; f=(1/3-rv)/(rl-rv); d=rl-rv
        Y=y+h*(1-f); g.c.save(); g.c.new_path(); g.c.rectangle(x,y,w,h*(1-f)); g.c.clip(); box(x,y,w,h,'99dafa',30,a=al(rv)); g.c.restore()
        g.c.save(); g.c.new_path(); g.c.rectangle(x,Y,w,h*f); g.c.clip(); box(x,y,w,h,'99dafa',30,a=al(rl)); g.c.restore()
        line(x+4,Y,x+w-4,Y,ice,4,clamp(d/.22))
    box(x,y,w,h,'9dcbd7',30,4)
    big(x+w/2,y+h+42,lab,q,1,34,280)
    if note: big(x+w/2,y+h+88,note,ice,1,28,260)
def deg(t): return f'−{round(273.15-t)} °C'
DOME=[(t,)+m.coexistence(round(t,3)) for t in [110+(TC-.02-110)*(1-(1-k/50)**2) for k in range(51)]]
def dome(ts,crit=0,al=1,live=None):
    xy=graph(900,600,600,340,[(v,'') for v in (2,3,4,6,8)],[(z,'') for z in (2,2.5,3,3.5)],'体积','压强',1,9.2,1.5,3.7)
    if al>.01: path([xy(a,p) for _,a,_,p in DOME]+[xy(3,m.PC)]+[xy(b,p) for _,_,b,p in DOME[::-1]],gray,3,.7*al,True)
    for t,k in ts:
        if k<.02: continue
        lo,hi,p=m.coexistence(t); L=mix(hi,lo,k); line(*xy(L,p),*xy(hi,p),blue,6)
        point(*xy(hi,p),blue,7); point(*xy(L,p),blue,7)
    if live and live<TC-.03:
        lo,hi,p=m.coexistence(round(live,3)); line(*xy(lo,p),*xy(hi,p),gold,7)
        for v in (lo,hi):point(*xy(v,p),gold,8)
    if crit>.01:
        point(*xy(3,m.PC),gold,13*crit); X,Y=xy(3,m.PC); big(X+150,Y-26,'临界点',gold,crit,38,240)
    return xy
def s9():
    big(401,160,'定容管 · 平均密度取临界密度',ice,1,37,734)
    big(1197,162,'活塞筒 · 每换一个温度重新压',mint,1,38,745)
    p=during(1,6); t=110+14*p
    tube(150,200,190,380,110,'−163 °C',mint,'最初')
    tube(470,200,190,380,t,deg(t),gold,'正在调暖')
    ts=[(T,ease((g.T-g.playing[k][0]-o)/1.0)) for T,k,o in ((110,0,.1),(115,1,0),(120,1,1.0),(124,2,.3))]
    dome(ts,al=cue(4)); big(1350,300,'越暖，平台越短',ice,cue(3),32,360)
def s10():
    big(401,160,'定容管 · 平均密度取临界密度',ice,1,37,734)
    big(1197,162,'活塞筒 · 平台缩到临界点',mint,1,38,730)
    s=g.playing[0][0]; e=g.playing[3][0]+.5; p=clamp((g.T-s)/(e-s)); t=124+(TC-124)*(1-(1-p)**3)
    tube(150,200,190,380,110,'−163 °C',mint,'两边差很多')
    tube(470,200,190,380,t,deg(t),gold,'液面消失' if p>=1 else '液面变淡')
    dome([(110,1),(115,1),(120,1),(124,1)],crit=ease((t-(TC-.3))/.28),live=t)
    a=cue(7)
    if a>.01: big(1010,695,'临界温度',gold,a,48,300); big(1260,697,'氮气 −147 °C',ice,a,34,300)
def s11():
    v=11.6-8.75*during(2,4)
    with fade(ramp(0,.5)):
        xy,p,_=rig(v,298.,pmax=30,temp='氮气　298 K（25 °C）',arrow=cue(2)*(1-ramp(end(4)-.1,.3)),count=34)
        path([xy(a,q) for _,a,_,q in DOME]+[xy(3,m.PC)]+[xy(b,q) for _,_,b,q in DOME[::-1]],gold,4)
        X,Y=xy(5.2,1.2); big(X+90,Y-42 if False else 604,'金线以内才有气液共存',gold,cue(3),26,420)
    big(790,592,'没有液面',mint,cue(4),40)
    big(1290,170,'缺的不是力气，是温度太高',gold,cue(5),36,460)
def s12():
    f=lambda c:150+(c+180)*1300/290.; y=430
    k=ramp(.1,.9); line(130,y,130+1350*max(k,.01),y,gray,5)
    for c in range(-150,101,50):
        a=ramp(.2+(c+150)/300,.3)
        if a>.02: line(f(c),y-10,f(c),y+10,gray,3,a); big(f(c),y+38,f'{c}'.replace('-','−')+' °C',gray,a,24,130)
    def mark(c,l,q,Y,dx,a,up=True):
        if a<.02:return
        line(f(c),y,f(c),mix(y,Y+(30 if up else -28),a),q,4); point(f(c),y,q,12*a); big(f(c)+dx,Y,l,q,a,36,420)
    mark(-147,'氮气 −147',blue,300,-10,cue(2)); mark(-119,'氧气 −119',blue,235,30,cue(3)); big(f(-133),178,'临界温度',gray,cue(2),28,300)
    mark(25,'室温 25',mint,560,-40,cue(4),False)
    a=cue(4,1.0,-.4)*(1-cue(5))
    if a>.02:
        with fade(a): arr(f(-112),350,f(18),350,mint,5); big(f(-47),312,'高出一百四十多度',mint,1,32,420)
    mark(78,'R32　78',gold,250,20,cue(5)); big(f(78)+20,195,'制冷剂的临界温度',gray,cue(5),28,330)
    # The 45 °C leader leaves the axis horizontally, outside the 50 °C tick label.
    b=cue(6)
    if b>.02:
        with fade(b):
            point(f(45),y,gold,12)
            path([(f(45),y+12),(f(45)+107,y+15),(f(45)+130,523)],gold,4)
            big(f(45)+130,560,'制冷剂冷凝 约 45',gold,1,36,420)
    b=cue(7)
    if b>.02:
        with fade(b): arr(f(74),350,f(49),350,gold,5); big(f(60),312,'低于界线',gold,1,30,220)
    big(f(45)+130,625,'约 28 atm，变成液体',ice,cue(8),36,440); big(f(-133),560,'室温怎么压都没有液面',ice,cue(4,.6,-1),34,440)
def s13():
    art.exchanger(410,400,.86,cue(2,.8)); big(410,670,'空调室外机',ice,1,34)
    a=cue(1,.8)
    with fade(a):
        x0,x1,y,h=850,1490,400,120
        box(x0,y-h/2,x1-x0,h,'c98a4b',8,a=.35); box(x0,y-h/2+12,x1-x0,h-24,navy,4)
        g.c.save(); g.c.new_path(); g.c.rectangle(x0,y-h/2+12,x1-x0,h-24); g.c.clip()
        W=x1-x0; top=lambda q:y+h/2-12-(h-24)*ease((q-.12)/.85)
        poly([(x0+W*.1,y+h/2-12)]+[(x0+W*k/40,top(k/40)) for k in range(4,41)]+[(x1,y+h/2-12)],'63b9fd',0,.75)
        for j in range(46):
            q=((j*.618)+g.T*.055)%1; X=x0+W*q; T0=y-h/2+20; B=top(q)-8
            if B-T0>4: g.ball(X,T0+(B-T0)*fold(j*.37+g.T*.5*(1+j%3)),6,gold if j%5==0 else mint)
        g.c.restore()
        big(x0+70,y-h/2-36,'气体进',mint,1,30,200); big(x1-70,y-h/2-36,'液体出',blue,1,30,200)
        for j in range(5):
            X=x0+110+j*105; k=(g.T*.8+j*.2)%1
            arr(X,y+h/2+12+26*k,X,y+h/2+62+26*k,red,5)
        big((x0+x1)/2,y+h/2+130,'放出热量',red,1,38)
    big(1170,650,'制冷剂约 45 °C，比 35 °C 的室外空气热',ice,cue(2),32,680)
    big(1170,215,'热量被风带走，就是那股热风',gold,cue(3),36,680)
def s14():
    tank(300,600,1.1); art.exchanger(1240,410,.66)
    big(300,672,'200 atm',mint,cue(2),40,300); big(1240,672,'约 28 atm',gold,cue(4),40,300)
    big(735,300,'室温远高于氮、氧各自的临界温度',mint,cue(3),35,590); big(730,356,'只靠加压，没有气液分界',ice,cue(3,.6,-.8),34,531)
    line(520,420,945,420,gray,2,.5)
    big(730,494,'温度　低于临界温度',gold,cue(5),40,560); big(730,550,'压力够了，就变成液体',ice,cue(5,.6,-.8),32,520)
def s15():
    big(800,235,'纯物质等温加压，能不能压出液体？',ice,1,47,1150)
    a=cue(2); big(800,380,'压力多大？',gray,a,66,900); k=cue(2,.6,-.7)
    if k>.02: line(610,380,610+380*k,380,red,8)
    b=cue(3); txt(800,540+14*(1-b),'温度低于临界温度吗？',86,gold,b=1,a=b,maxw=1300)
    k=cue(3,1,-.6)
    if k>.02: line(800-430*k,618,800+430*k,618,gold,6)
    big(800,697,'低于临界温度，再看能否达到饱和蒸气压',mint,cue(3,.62,-.33),41,1290)
def s16():
    a=1-cue(3,.5)
    if a>.01:
        with fade(a*ramp(0,.5)):
            box(300,185,1000,460,'fffaf0',10); txt(360,250,'配套文章',30,'ab482e',-1,1)
            txt(800,345,'Tc = 8a/(27Rb)',76,'132e3c',b=1,maxw=800)
            txt(800,440,'氮气 ≈ 126 K ≈ −147 °C',42,'0f6d9a',b=1)
            k=cue(2); txt(800,555,'完整推导　＋　一道典型考题',40,'132e3c',b=1,a=k)
    b=cue(3)
    if b>.01:
        with fade(b):
            v=mix(100,200,during(4,4)); tank(470,610,1.35); gauge(850,390,150,v,0,250,'atm',5,False,True)
            big(1240,330,'压力　× 2',mint,cue(4),56,460); big(1240,440,'气　× 2 ？',gold,cue(5),64,460)
            big(1240,560,'下一集见',ice,cue(5,.6,-.6),34,300)
def seq():
    x,w,y0,H=150,470,640,430; Y=470
    push=during(3,3); top=y0-H+34+26*push
    box(x,top,w,Y-top,mint,0,a=.10+.05*push); box(x,Y,w,y0-Y,'99dafa',0,a=.55); line(x,Y,x+w,Y,ice,4)
    gas(x+6,top+4,w-12,Y-top-8,16,r=8,scale=.55)
    for j in range(39): dot(x+22+(j%13)*36+3*sin(2.4*g.T+j),Y+30+(j//13)*48+3*cos(2.1*g.T+2*j),9,'3f87b8')
    path([(x,y0-H),(x,y0),(x+w,y0),(x+w,y0-H)],'9dcbd7',5); box(x+3,top-22,w-6,22,grad(x,0,x+w,0,'608c99','f3fffb','6797a4'),4)
    a=cue(2); extra=cue(4,.7)*(1-cue(5,1.1))
    def fly(n,up,q,al,off):
        for j in range(n):
            k=(g.T*.55+j/n+off)%1; X=x+45+off*60+j*(w-90)/n; z=62*sin(pi*k)*0+130*k-65
            yy=Y-z if up else Y+z; g.c.save(); g.c.push_group(); arr(X,yy+(26 if up else -26),X,yy,q,5); g.ball(X,yy+(34 if up else -34),9,q); g.c.pop_group_to_source(); g.c.paint_with_alpha(al*sin(pi*k)); g.c.restore()
    if a>.02: fly(4,True,gold,a,0); fly(4,False,blue,a,.5)
    if extra>.02: fly(4,False,blue,extra,.9)
    big(x+w/2,700,'氮气 · 110 K · 液面附近（示意）',gray,1,33,575)
    if a>.02:
        with fade(a):
            for j,(l,q,h) in enumerate((('飞出液面',gold,150),('撞回液面',blue,150+75*extra))):
                X=760+j*210; box(X,600-h,110,h,q,6,a=.85); big(X+55,642,l,q,1,32,200)
            line(735,601,1105,601,gray,3)
            e=max((1-cue(3))*1,cue(5,.6,-.7)); big(920,340,'一样多，达到平衡',ice,e,34,420); big(920,340,'回来的变多了',blue,extra*(1-e),34,420)
    b=cue(6)
    if b>.02:
        with fade(b):
            big(1340,164,'取相同面积的液面',ice,1,34,440)
            big(1340,215,'每秒蒸发量随温度变',gold,1,36,446)
    b=cue(7)
    if b>.02:
        with fade(b):
            gauge(1340,379,127,m.PSAT,0,4,'',4)
            big(1340,555,f'范德华模型 · {m.PSAT:.1f} MPa',ice,1,40,446)
    big(1340,632,'饱和蒸气压',gold,cue(8),58,420)
    big(1120,710,'纯氮 · 恒温 · 气液共存且恢复平衡',mint,cue(6),39,870)
DOME2=[(t,)+m.coexistence(round(t,3)) for t in [102+(TC-.02-102)*(1-(1-k/60)**2) for k in range(61)]]
def smap():
    X0,Y0,W0,H0=170,640,1000,440
    xy=graph(X0,Y0,W0,H0,[(v,'') for v in (2,4,6,8,10)],[(z,'') for z in (1,2,3,4)],'','压强',0,11,.9,4.7)
    big(X0+W0-99,Y0+49,'摩尔体积 Vₘ',ice,1,33,236)
    top=[xy(a,p) for _,a,_,p in DOME2]+[xy(3,m.PC)]+[xy(b,p) for _,_,b,p in DOME2[::-1]]
    g.c.save(); g.c.new_path(); g.c.rectangle(X0,Y0-H0,W0,H0); g.c.clip()
    k2=cue(2); poly([(top[0][0],Y0)]+top+[(top[-1][0],Y0)],gold,0,.05+.17*k2)
    path(top,gold,3,.8,True)
    def iso(t,q,w,k,al=1):
        if k<.01:return
        v1=1.45 if t<=TC else 1.7; n=480; pts=[]
        for j in range(int(n*k)+1):
            v=11-(11-v1)*j/n; pts.append(xy(v,min(6,m.state(v,t)[0])))
        path(pts,q,w,al)
    for j,t in enumerate((108,114,120)): iso(t,blue,4,clamp((g.T-.15-.3*j)/1.4))
    iso(135,gray,4,clamp((g.T-1.1)/1.4),.8)
    kc=clamp((g.T-g.playing[4][0]+.1)/2.0); iso(TC,gold,7,kc)
    g.c.restore()
    big(*xy(4.4,1.45),'气液共存',gold,k2,42,300)
    c=cue(3)
    if c>.02: L=xy(1.72,2.55); big(232,L[1],'液体',ice,c,38,120); line(276,L[1],L[0],L[1],ice,3,.8*c)
    c=cue(4)
    if c>.02: big(1080,336,'气体',ice,c,42,140)
    big(*xy(7.6,4.35),'更高温度，没有平台',gray,ramp(2.2,.6),28,320)
    a=cue(5,.5,-1.2)
    if a>.02:
        big(838,325,'临界等温线',gold,a,37,300)
        I=xy(7.9,m.state(7.9,TC)[0]); line(859,352,*I,gold,3,.86*a)
    P=xy(3,m.PC); a=cue(6)
    if a>.02: line(P[0]-95*a,P[1],P[0]+95*a,P[1],ice,4); point(*P,gold,13*a); line(*P,P[0]+123,P[1]-115,gold,3,a); big(P[0]+151,P[1]-143,'临界点',gold,a,36,200)
    a=cue(7)
    if a>.02: dash(P[0],P[1],P[0],Y0,ice,3,a); dash(X0,P[1],P[0],P[1],ice,3,a)
    if a>.02:
        with fade(a):
            big(1385,246,'氮气实测临界值',ice,1,39,358)
            for j,(l,v) in enumerate((('临界温度','−147 °C'),('临界压强','约 3.4 MPa'),('临界摩尔体积','约 0.09 L/mol'))):
                big(1385,335+j*105,l,gray,1,28,340); big(1385,378+j*105,v,gold,1,40,340)
    big(435,699,'曲线取自范德华模型',gray,1,34,523)
def swave():
    X0,Y0,W0,H0=170,640,1000,440
    # Ease the lower bound down as the new curve grows. The 110 K trough must stay visible.
    floor=.9-.9*ease(g.T/1.7)
    xy=graph(X0,Y0,W0,H0,[(v,'') for v in (2,4,6,8,10)],[(z,'') for z in (1,2,3,4)],'','压强',0,11,floor,4.7)
    big(X0+W0-99,Y0+49,'摩尔体积 Vₘ',ice,1,33,236)
    t=m.COLD+(TC-m.COLD)*ease((g.T-g.playing[3][0])/(g.playing[4][0]+.9-g.playing[3][0]))
    crit=t>TC-.04; kp=cue(3,.8,-1.0)
    # 镜 12 原比例和坐标范围不变。先保留全图，再在原图上描出方程的波浪。
    kw=clamp((g.T-.28)/max(1.6,g.playing[1][0]+.8))
    g.c.save(); g.c.new_path(); g.c.rectangle(X0,Y0-H0,W0,H0); g.c.clip()
    dim=(.57-.30*ease(g.T/1.2))*(1-.86*kp)
    for temp in (108,114,120,135,TC):
        end=1.45 if temp<=TC else 1.7
        points=[]
        for j in range(301):
            v=11-(11-end)*j/300
            points.append(xy(v,min(6,m.state(v,temp)[0])))
        path(points,gold if temp==TC else (gray if temp==135 else blue),4,dim)
    dome=[xy(a,p) for _,a,_,p in DOME2]+[xy(3,m.PC)]+[xy(b,p) for _,_,b,p in DOME2[::-1]]
    path(dome,gold,3,dim,True)
    if not crit:
        lo,hi,p=m.coexistence(round(t,3))
        if kp>.02:
            N=60; vs=[mix(lo,hi,j/N) for j in range(N+1)]
            mid=next((j for j in range(1,N) if m.raw(vs[j],t)>p+1e-9),N//2)
            for A,B in ((0,mid),(mid,N)): poly([xy(vs[A],p)]+[xy(v,m.raw(v,t)) for v in vs[A:B+1]]+[xy(vs[B],p)],red,0,.28*kp)
    vv=[11-(11-1.45)*j/400 for j in range(401)]
    if kw>.026:
        path([xy(v,min(6,m.raw(v,t))) for v in vv[:1+int(400*kw)]],red if not crit else gold,5 if not crit else 7,min(1,(kw-.026)*15))
    if kp>.02 and not crit:
        L=mix(hi,lo,kp); line(*xy(L,p),*xy(hi,p),gold,8)
    g.c.restore()
    P=xy(3,m.PC); a=cue(5,.5,-.9)
    if a>.02: line(P[0]-95*a,P[1],P[0]+95*a,P[1],ice,4); point(*P,gold,13*a); big(P[0]+70,P[1]-62,'拐点',gold,a,38,160)
    big(1385,225,'范德华方程',red,cue(1),38,340)
    with fade(cue(1)): box(1205,262,360,84,ice,8,a=.08); txt(1385,304,'p = RT/(Vₘ−b) − a/Vₘ²',30,ice,b=1,maxw=343)
    big(1385,420,'平台 · 两相平衡',gold,kp*(1-cue(5)),30,350); big(1385,466,'上下两块面积相等',red,cue(3,.6,-1.6)*(1-cue(5)),26,340)
    big(1385,560,f'{t:.0f} K · {deg(t)}',gold if crit else mint,cue(2),36,360)
    a=cue(6)
    if a>.02:
        with fade(a): txt(1385,660,'Tc = 8a/(27Rb)',38,gold,b=1,maxw=340)
FN=[s1,s2,s3,s4,s5,s6,s7,seq,s8,s9,s10,smap,swave,s11,s12,s13,s14,s15,s16]
def frame(n,t):
    title,paper,_,_=SHOTS16[n-1]
    def draw():
        FN[n-1]()
        if os.environ.get('EP13_FINAL') != '1':
            txt(1150,65,'无声校读版',22,g.sub,1,1)
        elif n == 19:
            txt(800,706,'旁白采用花衫本人授权的 AI 复刻音色',26,g.sub,b=1,a=cue(3),maxw=1100)
    return g.compose(R[n-1],t,title,draw,paper=bool(paper),burn=True)
if __name__=='__main__':
    import os; os.makedirs(OUTD,exist_ok=True)
    if ARGS[0]=='list':
        for r in R: print(r['id'],f"{int(r['start']//60)}:{r['start']%60:05.2f}",round(r['frames']/30,2))
        T=sum(r['frames'] for r in R); print(T,T/30); json.dump(R,open(OUTD+'/beats.json','w'),ensure_ascii=False)
    elif ARGS[0]=='stills':
        g.W,g.H=800,450
        for r in R:
            for p in map(int,ARGS[1].split(',')): frame(r['id'],r['frames']/30*p/100).write_to_png(f"{OUTD}/s{r['id']:02}-{p}.png")
    else:
        g.W,g.H=1920,1080
        for n in map(int,ARGS[1:]):
            o=f'{OUTD}/{n:02}.mp4'
            p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s','1920x1080','-r','30','-i','-','-threads','1','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
            for k in range(R[n-1]['frames']): p.stdin.write(frame(n,k/30).get_data())
            p.stdin.close(); assert p.wait()==0; print('ok',n,flush=True)
