"""Episode 074 · original animation. Render from the episode folder."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from thermal import *
import model as m

PAPER_SHOTS = set()


def crystals74(x,y,count,size=1):
    """Same crystalline phase. The drawings count grains, not volumes."""
    with layer(x,y,size):
        if count==1:sugar(0,-56,.434)
        if count==10:
            for j in range(10):sugar(-78+(j%5)*39,-27-38*(j//5),.174)


def twins74(answer=False):
    tag(798,144,'同一晶型　·　同温同压　·　只数液体和晶体' if answer else '教学模型　·　同温同压　·　只数液体和晶体',ice,1454,z=47)
    for j,num in enumerate((1,10)):
        x=425+752*j
        beaker(x,571,1.12,.8,0,'67b7c4')
        crystals74(x,571,num,1.12)
        tag(x,209,f'{num} 粒糖晶',gold,543,z=49)
        tag(x,630,'余晶 20 g',ice,549,z=48)
        if answer:tag(x,722,'1 液相 ＋ 1 固相 ＝ 2 相',mint,702,cue(-3,.46,.68),44)
    if not answer:
        tag(802,394,'？',mint,215,cue(-1,.5,.66),85)
        tag(797,721,'同一晶型　·　相数会多 9 吗？',mint,1345,cue(-1,.57,.74),47)


def s01():
    twins74()


def s02():
    tag(799,143,'换到第六章　·　相平衡',ice,1483,z=47)
    beaker(439,618,1.3,.73,0,'67b7c4')
    crystals74(439,618,10,1.3)
    tag(441,217,'气相暂不计',gray,635,z=47)
    dashed_box(252,387,375,251,mint,4,cue(1,.68,.3),17)
    tag(442,705,'水 ＋ 糖',mint,551,cue(2,.43,.61),47)
    box(838,212,575,493,PAPER,15)
    for j,v in enumerate(('上册　§6.1','引言','358–359 页')):
        tag(1127,321+132*j,v,TEAL if j==1 else navy,479,z=51)


def stamp74(x,y,q=mint):
    point(x,y,navy,19)
    point(x,y,q,17,True)
    point(x,y,q,7)


def s03():
    tag(797,143,'教学模型　·　均匀饱和糖水　·　忽略重力和表面效应',ice,1480,z=45)
    beaker(409,660,1.48,.87,0,'67b7c4')
    crystals74(409,660,1,1.35)
    u=2*during(1,2)
    pts=[(308,423),(506,477),(328,542)]
    j=min(1,int(u))
    x,y=(mix(a,b,u-j) for a,b in zip(pts[j],pts[j+1]))
    path(pts,GLASS,3,.61,True)
    for i,(a,b) in enumerate(pts):
        tag(934,283+125*i,f'样品 {i+1}　·　3 g 糖水',ice,510,z=44)
        if u>=i:
            point(a,b,mint,8)
            tag(1331,283+125*i,'糖 2 g',mint,261,cue(2,.58,.65),48)
    stamp74(x,y)
    tag(1045,699,'糖的质量分数　2 / 3',mint,812,cue(-1,.51,.69),47)


def scan74(i):
    b=i==7
    tag(795,143,'教学模型　·　从糖水到晶体　·　忽略界面厚度',ice,1478,z=47)
    xy=graph(767,620,605,313,[(0,'0'),(.5,'0.5'),(1,'1')],[(.5,'1/2'),(2/3,'2/3'),(1,'1')],xi=0,xf=1,yi=.44,yf=1.1,fs=39)
    tag(1049,222,'糖的质量分数',ice,847,z=44)
    tag(1075,716,'已走路程 / 总路程',ice,891,z=44)
    box(139,301,422,304,'296078',18)
    tag(345,235,'同一晶型　·　局部放大',gray,596,z=39)
    u=1 if i in [5,6] else cue(1,7.1,.18) if b else cue(1,4.12,.2)
    if b:
        cuts=[0.,.14,.26,.44,.56,.74,.86,1.]
        def loc(v):return 148+407*v,461
        for j in (1,3,5):
            x,y=loc(cuts[j])
            box(x,373,407*.12,165,'f6d992',4)
    else:
        cuts=[0.,.6,1.]
        def loc(v):return 349,307+291*v
        box(145,loc(.6)[1],410,119,'f6d992',7)
        tag(244,382,'糖水',ice,167,z=45)
        tag(230,552,'纯糖',navy,167,z=45)
    line(*loc(0),*loc(1),navy,8,.88)
    line(*loc(0),*loc(u),GLASS,4,.92)
    stamp74(*loc(u))
    for j,(lo,hi) in enumerate(zip(cuts,cuts[1:])):
        if u<lo:break
        val=1 if j%2 else 2/3
        q=gold if j%2 else blue
        line(*xy(lo,val),*xy(min(u,hi),val),q,6)
        if lo:
            dash(*xy(lo,2/3),*xy(lo,1),gray,3)
            for v in [1,2/3]:point(*xy(lo,v),ice,7,True)
    if i==4 or b:stamp74(*xy(u,m.cross(u,3 if b else 1)))
    if i==6:
        tag(*xy(.29,.78),'液相',blue,240,cue(3,.47,.64),46)
        tag(*xy(.81,.9),'固相',gold,232,cue(-1,.47,.67),46)
    if i==5:tag(*xy(.385,.85),'界面 →',ice,201,cue(-2,.46,.59),43)
    tag(351,699,{4:'从上到下',5:'界面两侧各自均匀',6:'两个相',7:'六次穿过　·　仍是两相'}[i],mint,585,cue(-1,.47,.62) if i!=4 else 1,44)


def s04():
    scan74(4)


def s05():
    scan74(5)


def s06():
    scan74(6)


def s07():
    scan74(7)


def balance74(i):
    tag(795,143,'假设　·　固定温压　·　100 g 水最多溶 200 g 糖',ice,1467,z=46)
    low,high=[(180,180),(180,200),(200,220),(220,260)][i-8]
    t=cue(2,6.48,.35) if i==11 else cue(1,1.43,.21)
    s=round(mix(low,high,t))
    d,c,l,w,f=m.split(s)
    beaker(368,580,1.35,.83*l/300,0,'67b7c4')
    if c:sugar(366,550-42*(c/60)**(1/3),.65*(c/60)**(1/3))
    tag(367,651,f'共加糖 {s} g',ice,578,z=47)
    if i==8:
        tag(366,453,'水 100 g',ice,351,cue(2,.49,.64),46)
    if i==9 and cue(2,.55,.61)>.47:
        dashed_box(1280,469,235,94,mint,4,.98,19)
    tag(363,722,'平衡后　'+str(f)+' 相',mint,502,cue(-1,.49,.65) if i==8 else 1,47)
    if i<11:
        tag(1078,263,'平衡时　·　糖的去向',ice,896,z=47)
        for j,(q,a,title) in enumerate(((blue,d,'已溶'),(gold,c,'余晶'))):
            y=374+145*j
            p=cue(4+j,.64,.75) if i==8 else 1
            tag(781,y,title,q,202,p,45)
            box(882,y-19,418,38,'183b57',6,a=p)
            if a:box(882,y-19,418*a/220,38,q,5,a=p)
            tag(1409,y,f'{a:.0f} g',q,180,p,41)
        tag(1091,678,['还没饱和','饱和　·　无余晶','饱和溶液与晶体共存'][i-8],mint,867,cue(-1,.56,.68),46)
    else:
        xy=graph(729,618,659,339,[(v,str(v)) for v in range(180,261,20)],[(v,str(v)) for v in (0,60,120,200)],xi=180,xf=260,yi=0,yf=226,fs=38)
        tag(1038,224,'已溶糖和余晶的质量 / g',ice,939,z=41)
        tag(1063,724,'总加糖 / g',ice,871,z=44)
        for j,q in enumerate([blue,gold]):
            path([xy(v,m.split(v)[j]) for v in (180,200,260)],q,6)
            point(*xy(s,m.split(s)[j]),q,13)
        dash(*xy(s,d),*xy(s,c),gray,3)
        tag(980,399,'已溶 200 g',blue,303,cue(2,.52,.62),42)
        tag(984,490,'余晶 '+str(round(c))+' g',gold,312,cue(3,.54,.66),42)


def s08():
    balance74(8)


def s09():
    balance74(9)


def s10():
    balance74(10)


def s11():
    balance74(11)

def s12():
    tag(800,145,'换成油和水　·　忽略乳化剂和界面贡献',ice,1476,z=47)
    p=cue(4,1.11,.01)
    beaker(442,646,1.54,.77,0,'61a7c2')
    with layer(442,646,1.54):
        if p>.001:box(-103,-181,206,34*p,gold,7)
        for j in range(12):
            a=-69+45*(j%4)
            b=-42-48*(j//4)
            dot(a+12*sin(g.T+j)*(1-p),mix(b,-165,p),13.6*max(.01,sqrt(1-p)),gold)
    tag(441,701,'油滴　→　油层',gold,594,z=44)
    for j,(s,q) in enumerate([('油相',gold),('水相',blue),('两种液相',mint)]):
        tag(1073,307+154*j,s,q,729,1 if j==0 else cue(2 if j==1 else -1,.55,.67),55)
    tag(1081,717,'同类油滴的组成相同',ice,793,cue(-1,.52,.72),42)


def s13():
    tag(802,142,'换回糖水　·　把混合气体也算进来',ice,1476,z=46)
    beaker(459,669,1.55,.56,0,'68b2c2')
    crystals74(459,669,10,1.56)
    box(272,258,375,19,'afc9d8',6)
    a=cue(1,2.16,.24)
    dashed_box(257,454-221*a,403,231+221*a,mint,5,1,26)
    for j in range(18):
        x=323+(j%6)*53+12*cos(g.T+3*j)
        y=318+(j//6)*49+16*sin(g.T*1.4+11*j)
        dot(x,y,10,(GRAPE,blue,GLASS)[(j+j//6)%3])
    tag(1123,269,'氮气 ＋ 氧气 ＋ 水蒸气',ice,791,cue(2,.54,.68),46)
    tag(1122,387,'均匀混合　·　1 气相',mint,748,cue(-2,.46,.59),48)
    tag(1123,508,'糖水和糖晶　·　2 相',ice,751,z=47)
    tag(1128,659,'合计　3 相',gold,624,cue(-1,.52,.62),54)


def s14():
    tag(802,143,'换成冰水　·　只计凝聚部分　·　冰水共存',ice,1470,z=46)
    tag(802,237,'成分都为 H₂O',mint,928,z=53)
    box(164,298,1274,292,'265476',20)
    box(164,298,626,292,'426588',20)
    for i in range(5):
        for j in range(8):
            x=220+j*71+29*(i%2);y=337+53*i
            dot(x,y,14,GLASS)
            dot(654+x+21*sin(g.T*1.4+j*i+3*i+j),y+15*cos(.93*g.T+3*j+1.3*i),14,blue)
    line(794,297,794,594,ice,4)
    tag(472,655,'冰　·　有序',ice,595,z=50)
    tag(1117,655,'液态水　·　无长程有序',blue,674,z=45)
    tag(805,723,'排列示意　·　一种物质，两个相',gold,1425,cue(-1,.53,.67),44)


def water74(i):
    tag(803,141,'纯水　·　压力温度图局部示意　·　略去重力与曲率',ice,1479,z=45)
    def sat(x):return .16+.49*x*x
    def loc(x,y):return (220+652*x,609-342*y)
    arr(*loc(0,0),*loc(1.11,0),ice,4)
    arr(*loc(0,0),*loc(0,1.1),ice,4)
    tag(191,207,'压力',ice,253,z=41)
    tag(870,682,'温度',ice,221,z=44)
    curve(loc,sat,0,1,blue,6)
    tag(*loc(.236,.427),'液态水',mint,227,z=41)
    tag(*loc(.88,.108),'水蒸气',blue,261,z=41)
    tag(*loc(.34,-.22),'蓝线　液气共存',blue,499,z=43)
    if i<17:
        u=cue(2,1.58,.21) if i==16 else 0
        v=cue(3,1.39,.31) if i==16 else 0
        x=.43+.29*u;y=.69+.21*v
        xx,yy=loc(x,y)
        dash(*loc(x,.2 if i>=17 or x>.65 else 0),xx,yy,gray,3)
        if i<17 or x>.43:dash(*loc(.43 if i>=17 else 0,y),xx,yy,gray,3)
        if u>.03:line(*loc(.43,.69),*loc(x,.69),gold,5)
        if v>.03:line(*loc(x,.69),*loc(x,y),gold,5)
    else:
        x=.48+.32*(cue(3,2.51,.11) if i==17 else 1)
        y=sat(x)
        xx,yy=loc(x,y)
        dash(*loc(x,.2 if i>=17 or x>.65 else 0),xx,yy,gray,3)
        if i<17 or x>.43:dash(*loc(.43 if i>=17 else 0,y),xx,yy,gray,3)
    point(xx,yy,gold,14)
    if i==15:
        beaker(1095,504,.59,.77,0,'5fb7c7')
        beaker(1350,504,1,.77,0,'5fb7c7')
        tag(1092,564,'10 g',blue,211,z=47)
        tag(1353,564,'1000 g',blue,231,z=47)
        tag(1203,699,'同温同压　·　容器示意',mint,631,cue(-1,.56,.71),44)
    if i in (16,17):
        for j,s in enumerate([['单液相','温度可调','压力也可另调','2 个自由度'],['液气两相共存','先选温度','压力随之确定','1 个自由度']][i-16]):
            tag(1221,274+128*j,s,[ice,blue,blue,gold][j],586,1 if not j else cue(min(j+1,len(g.playing)),.48,.64),47)
    if i==18:
        for j in range(2):
            x=1087+j*258
            h=164+j*57
            box(x-76,503-h,152,h,'2a4a62',10)
            box(x-74,503-.44*h,148,.44*h,'55b0be',7)
            for z in range(6):
                dot(x-53+46*(z%3)+6*sin(g.T+z),518-h+32*(z//3),5,GLASS)
            box(x-88,489-h,176,19,'d7deec',4)
            line(x,489-h,x,440-h,'d7deec',11)
        tag(1220,575,'同一平衡点',mint,641,z=47)
        tag(1219,685,'相量须另算',gold,621,cue(-1,.55,.71),48)


def s15():
    water74(15)


def s16():
    water74(16)


def s17():
    water74(17)


def s18():
    water74(18)


def s19():
    twins74(True)


def s20():
    tag(796,142,'下一集　·　同温同压　·　薄膜只许水通过',ice,1457,z=46)
    box(331,234,926,328,'294963',27)
    box(345,349,449,201,'276a7d',6)
    box(810,349,434,201,'366e93',6)
    for i in range(2):
        for j in range([18,6][i]):
            dot(389+i*461+68*(j%6)+11*cos(g.T+3*j),388+61*(j//6 if not i else j%3)+16*sin(1.3*g.T+4*j),12,gold)
    line(802,237,802,553,GLASS,10)
    tag(568,302,'浓糖水',ice,391,z=45)
    tag(1023,302,'淡糖水',ice,391,z=45)
    tag(798,607,'刚接通，水往哪边走？',mint,1249,cue(-1,.53,.68),48)
    closing_note()


def poster():
    beaker(1177,613,1.4,.72,0,'67b7c4')
    crystals74(1177,613,10,1.4)
    tag(1170,697,'10 粒糖晶',gold,534,z=52)


FN = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    def draw():
        FN[i-1]()
    return g.compose(row,t,TITLES[i-1],draw,paper=False,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
