"""第 120 集（§12.2 过渡态理论）原创动画。请从本集目录运行，每镜只用镜内时间。"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from lesson import *
import model as m

PAPER_SHOTS = {3}
from random import Random

NEG, NEGD, POS, POSD, NON, TAIL, OIL, OILD, SMOKE, SMOKED, CARB, CARBD = '58b7ec', '1b5b80', 'ff8f6b', '8c351d', '7fe0c6', 'f3dfae', 'f0b84a', '8a5a14', 'c3a9e8', '6a4f96', '30383e', '59656d'
coral = 'ff7f63'
SPOTS = {}
WAT, WAT2 = '7cc4ea', '58b7ec'



def arr(x,y,X,Y,q,w=6,a=1):
    """Arrow whose head grows with its weight."""
    L=hypot(X-x,Y-y)
    if a<.02 or L<2:return
    H=min(L,10+2.2*w);u,v=(X-x)/L,(Y-y)/L;B=H*.62
    with layer(opacity=a):
        line(x,y,X-u*H*.8,Y-v*H*.8,q,w)
        poly([(X,Y),(X-u*H-v*B,Y-v*H+u*B),(X-u*H+v*B,Y-v*H-u*B)],q)


def mix(a,b,k):return a+(b-a)*k


def wob(k,amp=5):return amp*sin(2.3*g.T+k*1.9),amp*cos(1.9*g.T+k*2.7)


def spots(seed,n,x,y,w,h,gap):
    """Random points that keep a minimum distance (repeatable)."""
    key=(seed,n,x,y,w,h,gap)
    if key not in SPOTS:
        R=Random(seed);p=[]
        while len(p)<n:
            for _ in range(4000):
                if len(p)==n:break
                X,Y=x+w*R.random(),y+h*R.random()
                if all(hypot(X-a,Y-b)>gap for a,b in p):p.append((X,Y))
            gap*=.93
        SPOTS[key]=p
    return SPOTS[key]


CHIP, CHIPD, PEA, PEAD = 'f2b84b', '8a5410', '8fd060', '35661c'
AQ, AD, BQ, BD, CQ, CD = 'ffc35c', '7a4f12', 'ff7f63', '7a2b20', '4d8dff', '1c3f8f'
E = lambda x:2.718281828**x


def ball(x,y,r,q,e,a=1):
    if a>.02:dot(x,y,r,q,a=a);dot(x,y,r,e,4,a=a)


# ---------- the saddle-shaped crisp ----------
def sz(u,v):return .32*u*u-.42*v*v


def sp(u,v,X,Y,s):return X+s*(u+.28*v),Y+s*(.62*v-sz(u,v))


def chip(X,Y,s,a=1,lines=True):
    """A crisp: left and right ends turn up, front and back edges drop."""
    if a<.02:return
    n=22;V=.6
    for j in range(18):
        v0,v1=-V*cos(pi*j/18),-V*cos(pi*(j+1)/18);w=lambda v:sqrt(max(0,1-(v/V)**2))
        for i in range(n):
            u=lambda k,v:w(v)*(-1+2*k/n);q=[sp(u(i,v0),v0,X,Y,s),sp(u(i+1,v0),v0,X,Y,s),sp(u(i+1,v1),v1,X,Y,s),sp(u(i,v1),v1,X,Y,s)];m=(v0+v1)/2;c=(i+.5)/n*2-1
            t=clamp(.5+.55*c*.5-.5*m);rgb=''.join(f'{int(mix(A,B,t)):02x}' for A,B in((168,250),(104,205),(28,110)));poly(q,rgb,a=a)
    path([sp(cos(2*pi*k/60),V*sin(2*pi*k/60),X,Y,s) for k in range(61)],CHIPD,6,a)
    if lines:
        path([sp(-.97+1.94*k/30,0,X,Y,s) for k in range(31)],'2f6fb5',5,.8*a);path([sp(0,-.58+1.16*k/30,X,Y,s) for k in range(31)],'b3471f',5,.8*a)


def pea(u,v,X,Y,s,r=22,a=1):
    x,y=sp(u,v,X,Y,s);ball(x,y-r*.8,r,PEA,PEAD,a)


def swing(t,a0=.42):return a0*cos(4.2*t)*E(-.25*t)


def roll(t):return .05*(E(2.3*t)+E(-2.3*t))/2


def falling(t,X,Y,s,r=22,a=1):
    """The pea leaves along the front edge and drops off the crisp."""
    v=roll(t)
    if v<.6:pea(0,v,X,Y,s,r,a)
    else:x,y=sp(0,.6,X,Y,s);d=t-1.38;ball(x+60*d,y-r*.8+260*d*d+150*d,r,PEA,PEAD,a*clamp(3-3*d))


# ---------- energy map of A + B-C (colinear model surface) ----------
def level(p,q):
    K=.18;S=[]
    for r in(p,q,p+q):
        x=E(-1.95*(r-.74));S.append((4.75*(x*x-2*x),2.37*(x*x+2*x)))
    Q=[(s*(1+K)+t*(1-K))/2 for s,t in S];J=[(s*(1+K)-t*(1-K))/2 for s,t in S]
    return (sum(Q)-sqrt(.5*((J[0]-J[1])**2+(J[1]-J[2])**2+(J[0]-J[2])**2)))/(1+K)


LO,HI,N=.5,2.5,56
GRID=[[level(LO+(HI-LO)*i/N,LO+(HI-LO)*j/N) for i in range(N+1)] for j in range(N+1)]


def contour(c):
    """Marching squares, then joined into polylines (grid units)."""
    nb={}
    for j in range(N):
        for i in range(N):
            z=(GRID[j][i],GRID[j][i+1],GRID[j+1][i+1],GRID[j+1][i]);k=((i,j,0),(i+1,j,1),(i,j+1,0),(i,j,1));e=[]
            for n,(A,B) in enumerate(((0,1),(1,2),(3,2),(0,3))):
                if (z[A]<c)!=(z[B]<c):
                    t=(c-z[A])/(z[B]-z[A]);e.append((k[n],(i+t,j) if n==0 else (i+1,j+t) if n==1 else (i+t,j+1) if n==2 else (i,j+t)))
            for m in range(0,len(e)-1,2):
                (ka,pa),(kb,pb)=e[m],e[m+1];nb.setdefault(ka,[pa,[]])[1].append(kb);nb.setdefault(kb,[pb,[]])[1].append(ka)
    out=[];seen=set()
    for s in sorted(nb,key=lambda k:len(nb[k][1])):
        if s in seen:continue
        L=[];k=s
        while k is not None:seen.add(k);L.append(nb[k][0]);k=next((m for m in nb[k][1] if m not in seen),None)
        if len(nb[s][1])==2:L.append(L[0])
        out.append(L)
    return out


LEV=[-4.6,-4.45,-4.25,-3.95,-3.5,-2.9,-2.2,-1.3,-.3]
CONT=[contour(c) for c in LEV]
def lowest(d):
    """Lowest point across the path for a given difference of the two distances."""
    return min(((level((s+d)/2,(s-d)/2),s) for s in [abs(d)+1.2+.01*i for i in range(160)]),key=lambda z:z[0])[1]
PATHD=[-1.7+3.4*i/80 for i in range(81)]
PATH=[((lowest(d)+d)/2,(lowest(d)-d)/2) for d in PATHD]


def mp(p,q,X,Y,S):return X+S*(p-LO)/(HI-LO),Y-S*(q-LO)/(HI-LO)


def along(t):
    x=clamp(t)*80;i=min(79,int(x));f=x-i;return mix(PATH[i][0],PATH[i+1][0],f),mix(PATH[i][1],PATH[i+1][1],f)


def chart(X=190,Y=640,S=460,v=1.,a=1.,dim=1.):
    """Contours of the energy; X axis is the B-C distance, Y axis the A-B distance."""
    if a<.02:return
    box(X,Y-S,S,S,'0b2431',4,a=a)
    for k,C in enumerate(CONT):
        w=clamp(v*len(CONT)-k)
        if w<.02:continue
        t=k/(len(CONT)-1);q=''.join(f'{int(mix(A,B,t)):02x}' for A,B in((63,255),(214,127),(192,99)))
        for L in C:
            m=int(w*(len(L)-1))
            if m>0:path([(X+S*i/N,Y-S*j/N) for i,j in L[:m+1]],q,5,a*dim)
    line(X,Y,X+S,Y,ALLOY,6,a);line(X,Y,X,Y-S,ALLOY,6,a)


def route(X=190,Y=640,S=460,v=1.,a=1.):
    n=int(81*v)
    for i in range(0,n-1,3):line(*mp(*PATH[i],X,Y,S),*mp(*PATH[min(i+1,80)],X,Y,S),'ffffff',5,a)


def trio(x,y,ab,bc,s=1.,a=1,bend=0.,names=True,bonds=None):
    """Three atoms in a row, B in the middle; ab and bc are distances in units of a bond."""
    if a<.02:return
    U=92*s;r=40*s;A=(x-U*ab,y-bend*.5);B=(x,y+bend);C=(x+U*bc,y-bend*.5)
    for P,d in((A,ab),(C,bc)):
        k=clamp((1.95-d)/.9)
        if k>.05:
            if d<1.18:line(*P,*B,'dfe7ea',14*s,a)
            else:dash(*P,*B,'dfe7ea',9*s,a*min(1,k*1.5))
    for P,q,e,t in((A,AQ,AD,'甲'),(B,BQ,BD,'乙'),(C,CQ,CD,'丙')):
        ball(*P,r,q,e,a)
        if names:txt(*P,t,40*s,'ffffff',b=1,a=a)


def stretch(t):
    """Distances in bond lengths while the reaction runs from 0 to 1."""
    p,q=along(t);return q/.76,p/.76


def watch(x,y,r,v,a=1):
    if a<.02:return
    dot(x,y,r,'12303d',a=a);box(x-10,y-r-26,20,24,'c9d3d8',4,a=a);dot(x,y,r,'c9d3d8',9,a=a)
    for k in range(12):s=pi*k/6;line(x+.8*r*cos(s),y+.8*r*sin(s),x+.9*r*cos(s),y+.9*r*sin(s),'c9d3d8',5,a)
    s=2*pi*v-pi/2;line(x,y,x+.72*r*cos(s),y+.72*r*sin(s),coral,9,a);dot(x,y,9,coral,a=a)


def s01():
    X,Y,s=560,400,400;chip(X,Y,s);a=cue(3,.05);c=cue(5,.05);t3=during(3,4)*3.2;t5=during(5,6)*2.1
    if c>.5:falling(t5,X,Y,s,26)
    elif a>.5:pea(.42*ease(min(1,3*t3)) if t3<.33 else .42*cos(4.6*(t3-.33))*E(-.45*(t3-.33)),0,X,Y,s,26)
    else:pea(0,0,X,Y-260*(1-ease(cue(2,.5))),s,26,cue(2,.2))
    tag(1310,260,'滚回来',ice,340,cue(4),60);tag(1310,400,'滚走了',coral,340,cue(6),60);qmark(1310,580,170,cue(8,.4))


def s02():
    X,Y,s=380,350,300;chip(X,Y,s);t=(g.T%2.6);pea(.03*sin(9*g.T),0,X,Y,s,22)
    watch(880,370,120,(g.T*.25)%1,max(.3,cue(3)));txt(380,655,'能待多久',50,gold,b=1,a=cue(3))
    for k,t in enumerate(('1 秒','1/1000 秒','不到 10⁻¹² 秒')):tag(1270,220+150*k,t,ice,430,.2+.8*cue(4+k,.4),56)
    qmark(1270,660,110,cue(7,.4))


def s03():
    def right():
        t=.5+.5*sin(1.1*g.T);ab,bc=stretch(mix(.2,.8,t));x=1160;ab,bc=min(ab,2.5),min(bc,2.5)
        A,B,C=(x-82*ab,420),(x,420),(x+82*bc,420)
        for P,d in((A,ab),(C,bc)):dash(*P,*B,'8a7a5a',8,clamp((2.1-d)))
        for P,q in((A,'c98a2b'),(B,'c0392b'),(C,'2f6f92')):dot(*P,36,q)
        txt(1160,590,'中间那一下',56,'8a4a28',b=1,a=cue(4,.5,.2))
    signpost('§12.2','过渡态理论','第六版下册　第 255–267 页','',right)


def runner(x,y,q,d,run,arm,a=1):
    with layer(x,y,1,opacity=a):
        k=sin(9*g.T)*run;path([(0,0),(-18*d+22*k,44),(-30*d+34*k,88)],'31556a',14);path([(0,0),(16*d-22*k,44),(14*d-34*k,88)],'31556a',14);line(0,0,8*d*run,-66,q,26);line(8*d*run,-54,8*d*run+arm,-40,q,11);dot(12*d*run,-98,23,'f0c6a4')


def s04():
    m=during(1,5);t=mix(.12,.5,ease(clamp(m*1.25)));ab,bc=stretch(t);trio(560,250,min(ab,3.2),bc,1.1)
    a=max(.25,cue(3));line(110,640,1010,640,ALLOY,6,a);v=ease(clamp(during(3,5)*1.15)) if cue(3,.05)>.02 else 0;x1=mix(200,500,v);runner(x1,548,AQ,1,1-v*.9,58,a);runner(620,548,CQ,1,.15,-58,a);box(520,494,80,16,coral,6,a=a)
    tag(1310,300,'甲拉走乙',gold,380,cue(2),56);tag(1310,540,'都攥着',coral,380,cue(5),64)


def s05():
    k=.1*sin(6*g.T);trio(560,260,1.27+k,1.27-k,1.25);dashed_box(330,180,460,160,coral,5,cue(3),16);txt(560,390,'过渡态',56,coral,b=1,a=cue(3))
    for x,i,t,q,n in((260,6,stretch(.15),ice,'又回去了'),(860,4,stretch(.85),mint,'成了')):
        a=max(.25,cue(i));ab,bc=(min(1.95,u) for u in t);trio(x+(30 if i==6 else -60),570,ab,bc,.8,a);txt(x,680,n,48,q,b=1,a=cue(i+1))
    arr(480,440,350,510,ice,11,cue(6));arr(640,440,770,510,mint,11,cue(4));tag(1310,290,'旧的没松',CQ,380,cue(1),56);tag(1310,430,'新的没紧',AQ,380,cue(2),56)


def axes(a=1,b=1):txt(430,690,'乙丙有多远',44,CQ,b=1,a=b);txt(205,150,'甲乙有多远',44,AQ,-1,b=1,a=a)


def s06():
    chart(v=during(3,8) if cue(3,.05)>.02 else .05);axes(max(.3,cue(1)),max(.3,cue(2)))
    u=cue(3);p,q=along(.5+.38*sin(1.2*g.T));x,y=mp(p,q,190,640,460);dash(x,640,x,y,CQ,4,u);dash(190,y,x,y,AQ,4,u);ball(x,y,15,'ffffff','173043',u)
    trio(980,300,min(2.4,q/.76),min(2.4,p/.76),.9,max(.3,cue(1)))
    for k in range(5):t=k/4;box(830+62*k,500,62,40,''.join(f'{int(mix(A,B,t)):02x}' for A,B in((63,255),(214,127),(192,99))),0,a=cue(5))
    txt(830,580,'省劲',42,mint,-1,b=1,a=cue(5));txt(1140,580,'费劲',42,coral,1,b=1,a=cue(5));tag(1340,420,'劲当海拔',gold,340,cue(6),54)


def spot(t,q,a):
    x,y=mp(*along(t),190,640,460);dot(x,y,46+6*sin(5*g.T),q,7,a=a)


def s07():
    chart(dim=.6);axes(.5,.5);pts=lambda a,b:[mp(*along(a+(b-a)*i/20),190,640,460) for i in range(21)]
    for a,b,q,i in((0,.36,ice,1),(.64,1,mint,3)):path(pts(a,b),q,26,.55*cue(i))
    c=cue(5);x,y=mp(*along(.5),190,640,460);line(x-130,y+130,x+190,y-190,coral,12,.45*c);spot(.5,gold,cue(7))
    txt(720,250,'一条谷：反应前',50,ice,-1,b=1,a=max(.2,cue(2)));txt(720,390,'山口',64,gold,-1,b=1,a=cue(7));txt(720,540,'一条谷：反应后',50,mint,-1,b=1,a=max(.2,cue(4)));
    tag(1330,390,'梁上最矮',coral,360,cue(6),54)


def s08():
    chart(dim=.7);axes(.5,.5);route(v=1,a=.8);t=during(2,4) if cue(2,.05)>.02 else 0;t=.04+.92*ease(clamp(t*1.05));x,y=mp(*along(t),190,640,460);ball(x,y,22,gold,'5a3a08')
    ab,bc=stretch(t);trio(1090,400,min(ab,2.9),min(bc,2.9),1.);spot(.5,gold,.5)
    tag(1100,230,'最省劲的路',gold,440,cue(1),58);txt(1090,560,'还是乙和丙' if t<.44 else '都拉着' if t<.56 else '换成甲和乙',54,ice if t<.44 else coral if t<.56 else mint,b=1,a=max(.4,cue(5)))


def s09():
    X,Y,s=520,390,390;chip(X,Y,s,1,False);f=cue(2);l=cue(4)
    path([sp(0,-.58+1.16*k/30,X,Y,s) for k in range(31)],'d8331a',12,.25+.75*f);path([sp(-.97+1.94*k/30,0,X,Y,s) for k in range(31)],'1f6fe0',12,.25+.75*l)
    v=.3*sin(1.8*g.T)
    if l>.3:pea(.6*sin(2.2*g.T),0,X,Y,s,20,.8)
    elif f>.1:pea(0,v,X,Y,s,20,.8)
    else:pea(0,0,X,Y,s,20)
    txt(660,690,'前后：反应的方向',46,coral,b=1,a=f);tag(1290,270,'前后看，最高',coral,420,cue(3),54);tag(1290,420,'左右看，最低','7fb2ff',420,cue(5),54);tag(1290,570,'就是薯片',gold,420,cue(6),58)


def hillf(u,h=300.,drop=60.):
    """Side view of the path: u 0..1, height in pixels."""
    b=E(-((u-.5)/.15)**2);return h*b-(drop*(1/(1+E(-22*(u-.55)))))


def hill(X,Y,W,h,q=gold,a=1,drop=60,w=10):path([(X+W*k/80,Y-hillf(k/80,h,drop)) for k in range(81)],q,w,a)


def s10():
    X,Y,W=180,570,800;v=cue(1,1.2);n=max(1,int(80*v));P=[(X+W*k/80,Y-hillf(k/80,330)) for k in range(n+1)];path(P,gold,11);line(X,670,X+W,670,ALLOY,6);line(X,670,X,150,ALLOY,6);txt(X+W,705,'走到哪儿了',42,ice,1,b=1);txt(X+14,145,'劲',48,ice,-1,b=1)
    t=.08+.42*ease(during(3,4)) if cue(3,.05)>.02 else .08;ball(X+W*t,Y-hillf(t,330)-28,26,mint,'14604f',v)
    c=cue(3);dash(X+20,Y,X+W*.72,Y,'b4c4cc',4,c);dash(X+W*.5,Y-hillf(.5,330),X+W*.72,Y-hillf(.5,330),'b4c4cc',4,c);arr(X+W*.69,Y,X+W*.69,Y-hillf(.5,330),coral,12,c)
    txt(X+W*.73,Y-170,'要攒的劲',50,coral,-1,b=1,a=cue(4));txt(X+W*.1,Y+50,'山脚',44,ice,b=1,a=v);txt(X+W*.5,Y-hillf(.5,330)-104,'山口',44,ice,b=1,a=v)
    tag(1330,300,'就是一座山',gold,380,cue(2),54);txt(1330,640,'重绘自图 12.8',32,g.sub)


def s11():
    k=.22*sin(5*g.T)*clamp(.4+cue(3));trio(540,260,1.3+k,1.3+k,1.15);a=max(.25,cue(5));trio(540,540,1.3,1.3,1.15,a,34*sin(5*g.T))
    for s_ in(-1,1):arr(540+s_*200,350,540+s_*(200+70*sin(5*g.T)),350,mint,10,cue(3))
    txt(930,260,'一起拉开',50,ice,b=1,a=cue(3));txt(930,540,'弯一弯',50,ice,b=1,a=a);tag(1300,260,'缩回来',mint,340,cue(4),60);tag(1300,540,'弹回来',mint,340,cue(6),60);txt(930,660,'重绘自图 12.9',32,g.sub)


def s12():
    m=during(3,6) if cue(3,.05)>.02 else 0;t=.5+.46*ease(clamp(m)) if m else .5+.012*sin(5*g.T);ab,bc=stretch(t);trio(420,300,ab,min(bc,3.6),1.25);arr(290,410,360,410,AQ,12,cue(3));arr(600,410,720,410,CQ,12,cue(4))
    txt(325,470,'近',54,AQ,b=1,a=cue(3));txt(660,470,'远',54,CQ,b=1,a=cue(4))
    dash(200,610,900,610,ALLOY,4);x=mix(260,860,clamp((min(bc,3.3)-.9)/2.4));box(260,590,x-260+.1,40,coral,6,a=cue(4)*.8);txt(560,675,'乙丙隔多远',42,ice,b=1,a=cue(4));tag(1310,290,'回不来',coral,360,cue(2),66);tag(1310,460,'断了',coral,360,cue(6),66)


def s13():
    X,Y,W=150,600,760;hill(X,Y,W,330);u=(g.T*.55)%1;t=.5+.44*ease(clamp((u-.3)/.7));ball(X+W*t,Y-hillf(t,330)-28+(2*sin(40*g.T) if u<.3 else 0),26,mint,'14604f',min(1,8*u,8*(1-u)))
    txt(X+W*.5,175,'待不住',54,coral,b=1,a=cue(1));watch(1060,330,120,.012*during(2,5),max(.3,cue(2)));tag(1330,560,'不到 10⁻¹² 秒',gold,430,cue(5),58);txt(1330,650,'约 1.6 × 10⁻¹³ 秒，25 °C',34,g.sub,a=cue(5))


def s14():
    X,Y,W=130,600,760;hill(X,Y,W,310);c=cue(3)
    for k in range(5):ball(X+W*.5+(k-2)*44,Y-hillf(.5+(k-2)*44/W,310)-26,19,mint,'14604f',max(.25,c)*(1 if k<4 else .9))
    for k in range(3):
        v=(g.T*.7+k/3)%1;t=.58+.36*v;ball(X+W*t,Y-hillf(t,310)-24,19,mint,'14604f',cue(4)*min(1,6*v,6*(1-v)))
    arr(X+W*.66,Y-320,X+W*.82,Y-130,gold,16,cue(4));txt(X+W*.3,Y-330,'多少个',52,mint,b=1,a=c);txt(X+W*.86,Y-290,'多快',52,gold,b=1,a=cue(4))
    for y,t,q,i in((250,'山口上有几个',mint,3),(410,'下得有多快',gold,4),(590,'反应有多快',ice,6)):tag(1270,y,t,q,420,cue(i),54)
    txt(1270,330,'×',60,ice,b=1,a=cue(5));txt(1270,500,'=',60,ice,b=1,a=cue(5))


def s15():
    for X,h,q in((110,200,ice),(560,380,gold)):
        W=420;hill(X,610,W,h,q,1,40);
        for k in range(2):v=(g.T*.9+k/2)%1;t=.5+.44*v;ball(X+W*t,610-hillf(t,h,40)-20,17,mint,'14604f',min(1,8*v,6*(1-v)))
    txt(300,690,'矮山',48,ice,b=1,a=cue(2));txt(750,690,'高山',48,gold,b=1,a=cue(2));txt(1290,270,'6 × 10¹²',88,gold,b=1,a=cue(6));txt(1290,370,'回 / 秒',50,ice,b=1,a=cue(6));tag(1290,530,'只看冷热',coral,380,cue(4),58);txt(1290,620,'25 °C',50,ice,b=1,a=cue(5))


def s16():
    Y=640
    for X,h,i,n,q in((110,270,1,10,ice),(560,270+46*ease(cue(2,.8)),4,1,gold)):
        W=420;hill(X,Y,W,h,q,1,40)
        if i==4:hill(X,Y,W,270,'7f95a0',.6,40,4)
        top=Y-hillf(.5,h,40)
        for k in range(n):
            r=k//4;c=k%4 if r<2 else k%4+1;ball(X+W*.5+(c-1.5)*34 if n>1 else X+W*.5,top-24-33*r if n>1 else top-24,15,mint,'14604f',cue(i,.6))
        txt(X+W*.5,175,str(n),80,mint,b=1,a=cue(i))
    tag(1300,290,'高一小截',gold,380,cue(2),58);txt(1300,380,'5.7 kJ/mol，25 °C',40,g.sub,a=cue(2));tag(1300,540,'只剩 1/10',coral,380,cue(4),66)


def gate(X,w,h,a,rate,q):
    """A ridge seen from the front with a pass of width w."""
    if a<.02:return
    W=380;Y=430;c=X+W/2;e=min(60,W/2-w/2-58);P=[(X,Y),(X,Y-h-90),(X+e,Y-h-130)]+[(c-w/2-36,Y-h-60),(c-w/2,Y-h),(c+w/2,Y-h),(c+w/2+36,Y-h-60)]+[(X+W-e,Y-h-130),(X+W,Y-h-90),(X+W,Y)]
    poly(P,'2b4b5a',a=a);path(P[1:-1],q,8,a)
    n=max(1,int(w/36))
    for k in range(n):
        for j in range(2):v=(g.T*rate+j/2+.13*k)%1;ball(c+(k-(n-1)/2)*36,mix(Y-20,Y-h-70,v),13,mint,'14604f',a*min(1,6*v,6*(1-v)))


def s17():
    gate(110,36,110,1,.5,ice);gate(560,216,170,max(.25,cue(4)),.5,gold);txt(300,478,'窄',50,ice,b=1,a=cue(1));txt(750,478,'又高又宽',50,gold,b=1,a=cue(4))
    a=max(.2,cue(2));v=cue(5,1.);X,Y=430,610
    with layer(X,Y,1,opacity=a):
        for k in range(5):H=20+9*sin(9*g.T+2*k);poly([(-120+60*k-12,98),(-120+60*k,98-H),(-120+60*k+12,98)],'ff9d4d')
        line(190,0,380,-16,'4a565e',26);poly([(210*cos(t),62*sin(t)) for t in [2*pi*i/40 for i in range(40)]],'39454c');poly([(185*cos(t),48*sin(t)) for t in [2*pi*i/40 for i in range(40)]],'20282d')
        w=''.join(f'{int(mix(A,B,v)):02x}' for A,B in((196,252),(206,250),(190,244)));poly([(135*cos(t)*(1+.07*sin(5*t)),36*sin(t)) for t in [2*pi*i/40 for i in range(40)]],w,a=.45+.55*v);poly([(38*cos(t),-8+20*sin(t)) for t in [2*pi*i/30 for i in range(30)]],'ffb02e')
    txt(1290,270,'420 kJ/mol',66,coral,b=1,a=cue(3));txt(1290,350,'蛋白质变样要翻的山',36,g.sub,a=cue(3));tag(1290,480,'宽，走法多',gold,420,cue(4),56);tag(1290,620,'一下就熟',mint,420,cue(5),58)


def s18():
    c=cue(2,.8);P=sorted(spots(12,15,150,185,390,240,70),key=lambda p:hypot(p[0]-340,p[1]-300));Q=[(x+wob(k,4)[0],y+wob(k,4)[1]) for k,(x,y) in enumerate(P)]
    for k in range(1,len(Q)):
        m=min(range(k),key=lambda n:hypot(P[n][0]-P[k][0],P[n][1]-P[k][1]));line(*Q[m],*Q[k],'dfe7ea',9,1 if k<3 else clamp(c*16-k))
    for k,(x,y) in enumerate(Q):ball(x,y,24,(AQ,BQ,CQ)[k%3],(AD,BD,CD)[k%3],1 if k<3 else clamp(c*16-k))
    chart(640,430,250,1,max(.25,cue(1)),1-.65*cue(3));qmark(765,310,170,cue(3));txt(765,478,'说不准',46,coral,b=1,a=cue(3))
    a=max(.2,cue(4));X,Y,W=190,690,700;hill(X,Y,W,150,gold,a,20,8);v=during(4,5) if cue(4,.05)>.02 else 0;t=.1+.4*ease(min(1,v*2)) if v<.5 else .5-.38*ease(2*v-1);ball(X+W*t,Y-hillf(t,150,20)-22,19,mint,'14604f',a)
    tag(1290,300,'分子大，难画',ice,420,cue(2),54);tag(1290,590,'又退回来',coral,420,cue(5),56)


def s19():
    X,Y,s=560,400,400;chip(X,Y,s);a=cue(2,.05);c=cue(5,.05);t3=during(2,3)*3.4;t5=during(5,7)*1.9
    if c>.5:falling(t5,X,Y,s,26)
    elif cue(4,.05)>.5:pea(0,.05*cue(4),X,Y,s,26)
    else:pea(.5*ease(min(1,3*t3)) if t3<.33 else .5*cos(4.6*(t3-.33))*E(-.7*(t3-.33)),0,X,Y,s,26)
    txt(140,175,'高',54,'7fb2ff',b=1,a=cue(2));txt(985,175,'高',54,'7fb2ff',b=1,a=cue(2));txt(760,690,'低',54,coral,b=1,a=cue(4));txt(395,175,'低',54,coral,b=1,a=cue(4))
    tag(1310,260,'左右：回来',ice,400,cue(3),56);tag(1310,400,'前后：滚走',coral,400,cue(5),56);tag(1310,540,'朝前滑走',gold,400,cue(7),58)


NIT, NITD, MET, METD = '4d8dff', '1c3f8f', 'aeb9c0', '4a565e'


def mol(x,y,s=1.,t=0.,hot=0.,br=0.,a=1,j=0.):
    """Azomethane: two end pieces and a pair of nitrogens; br = 1 once the pair has gone and the ends have joined."""
    if a<.02:return
    k=j*sin(23*g.T+x);e=54-33*br;n=-96*br
    with layer(x,y,s,t,opacity=a):
        if hot>.02:line(-50,0,50,0,gold,76,.34*hot*(1-br));dot(0,0,1,gold)
        if br<.5:line(-e-k,0,-18,n,'dfe7ea',9,1-2*br);line(18,n,e+k,0,'dfe7ea',9,1-2*br)
        if br>.7:line(-e,0,e,0,'dfe7ea',9,(br-.7)/.3)
        for s_ in(-1,1):line(-18,n+6*s_,18,n+6*s_,'dfe7ea',5)
        for s_ in(-1,1):
            X=s_*(e+k)
            for v in(-1,0,1):dot(X+s_*17*cos(.9*v),17*sin(.9*v),8,'f3f6f8')
            dot(X,0,19,MET);dot(X,0,19,METD,4);dot(s_*18,n,19,NIT);dot(s_*18,n,19,NITD,4)


def tank(x,y,w,h,pts,done,s=.5,a=1,q=GLASS):
    """A tin of gas; done(k) says how far molecule k has fallen apart."""
    if a<.02:return
    box(x,y,w,h,'123a4d',16,a=.8*a);box(x,y,w,h,q,16,7,a=a)
    for k,(X,Y) in enumerate(pts):dx,dy=wob(k,7);mol(X+dx,Y+dy,s,.5*sin(k*2.1+.6*g.T),0,done(k),a)


def tins(v,a2,lab):
    A=spots(21,16,190,210,330,370,78);B=spots(4,5,690,220,310,350,120);n=11*v
    tank(130,150,450,480,A,lambda k:clamp(1.5*(n-k)),.5);tank(630,150,450,480,B,lambda k:clamp(1.5*(n-9.3)) if k==2 else 0,.5,max(.25,a2))
    return int(min(11,n+.3)),int(n>10)


def s20():
    v=during(3,6);tins(v,cue(5),0);txt(355,685,'装满',50,gold,b=1,a=cue(3));txt(855,685,'抽稀',50,ice,b=1,a=max(.25,cue(5)))
    tag(1290,250,'自己会散',gold,360,cue(4),58);tag(1290,390,'散得慢',ice,360,cue(6),60);qmark(1290,570,170,cue(8,.4))


def poster():
    g.T=1.
    chip(800,400,520);pea(0,.16,800,400,520,38)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
