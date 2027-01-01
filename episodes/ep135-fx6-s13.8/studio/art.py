"""第 135 集（§13.8 固体表面的吸附）原创动画。请从本集目录运行，每镜只用镜内时间。"""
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

CARB, CARBD, SMOKE, SMOKED, BLU, BLUD, HY, AMM = '30383e', '59656d', 'c3a9e8', '6a4f96', '58b7ec', '1b5b80', 'f2f6f8', '8fa8ff'
coral = 'ff7f63'
SPOTS = {}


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


def puff(x,y,r=15,a=1,done=0.):
    """One smoke molecule; `done` turns it into product."""
    if a<.02:return
    dot(x,y,r,SMOKE,a=a*(1-done));dot(x+r*.9,y-r*.5,r*.62,SMOKED,a=a*(1-done))
    if done>0:dot(x,y,r*.8,mint,a=a*done);dot(x-r*.25,y-r*.25,r*.2,'ffffff',a=.7*a*done)


def seats(x,y,nx,ny,c,n,q=SMOKE,a=1,order=7):
    """Board of adsorption sites, `n` of them taken in a scattered order."""
    with layer(opacity=a):
        box(x-14,y-14,nx*c+28,ny*c+28,'23414f',16);box(x-14,y-14,nx*c+28,ny*c+28,ALLOY,16,5)
        N=nx*ny;perm=list(range(N));Random(order).shuffle(perm)
        for k,p in enumerate(perm):
            X,Y=x+c*(p%nx+.5),y+c*(p//nx+.5)
            dot(X,Y,c*.38,'0c2430');dot(X,Y,c*.38,'5d7f8d',3)
            v=clamp(n-k)
            if v>0:
                col_=q(k) if callable(q) else q
                dot(X,Y-26*(1-ease(v)),c*.3,col_,a=ease(v))


def n2(x,y,r=14,a=1,turn=0.,q=BLU,e=BLUD):
    """A nitrogen molecule."""
    u,v=r*.55*cos(turn),r*.55*sin(turn)
    for j in(-1,1):dot(x+j*u,y+j*v,r*.72,q,a=a);dot(x+j*u,y+j*v,r*.72,e,2.5,a=a)


def pouch(x,y,s=1,a=1,tilt=0.):
    with layer(x,y,s,tilt,opacity=a):
        box(-120,-130,240,280,'e9dfc8',26);box(-120,-130,240,280,'a8946a',26,5)
        box(-100,-118,200,34,'c8b68d',10);line(-92,-101,92,-101,'8b7547',5)
        box(-74,-40,148,96,'fffdf6',12);txt(0,8,'活性炭',44,'3b4349',b=1)
        for k in range(18):dot(-88+11*(k*7%17),88+12*(k%4),8,CARB,a=.5)


def heap(x,y,v=1.,a=1):
    R=Random(8)
    for k in range(46):
        r=R.random();u=(R.random()-.5)*2;h=R.random()*(1-abs(u))
        p=clamp(v*1.6-.6*r);X,Y=x+105*u,y-66*h
        if p>0:
            Y-=150*(1-ease(p))
            with layer(X,Y,1,6*r,opacity=a*min(1,4*p)):poly([(-12,-5),(-2,-12),(11,-6),(9,8),(-5,11)],'20272c');line(-4,-7,5,-5,'7f8c94',2.5)


def scales(x,y,v,a=1):
    with layer(opacity=a):
        box(x-170,y,340,18,'b7c5cc',8);box(x-26,y+18,52,26,'7f929c');box(x-150,y+44,300,92,'51656f',16)
        box(x-92,y+58,184,64,'0b1f29',10);txt(x,y+91,f'{v:.2f} g',46,mint,b=1)


def court(x,y,w,h,f=1.,a=1):
    """A basketball court, painted from the left up to `f`."""
    if f<=.005:return
    with layer(opacity=a):
        box(x,y,w*f,h,'4fd6bb',4)
        if f>.98:
            line(x+w/2,y,x+w/2,y+h,'ffffff',3);dot(x+w/2,y+h/2,h*.13,'ffffff',3)
            for j in(0,1):
                X=x+j*w;s=1-2*j;path([(X,y+h*.34),(X+s*w*.2,y+h*.34),(X+s*w*.2,y+h*.66),(X,y+h*.66)],'ffffff',3)
        box(x,y,w,h,'ffffff',4,4)


def courts(x,y,w,f,a=1):
    """2.3 courts side by side, grown with `f`; `w` is one court."""
    h=w*15/28
    for k in range(3):
        v=clamp(f*2.32-k)
        if k==2:
            if v>.005:box(x+2*(w+14),y,w*.32*min(1,v/.32),h,'4fd6bb',4,a=a);dashed_box(x+2*(w+14),y,w,h,ice,3,.5*a,4)
        else:court(x+k*(w+14),y,w,h,v,a)


TUNNEL = (110,930,270,450,640,706,650)   # x0, x1, top, bottom, narrow x0, x1, end


def tunnel(x=0,y=0):
    x0,x1,t,b,a0,a1,e=TUNNEL
    box(x+80,y+170,880,520,CARB,26)
    for k in range(60):
        u,v=scatter(k,x+95,y+185,850,490);dot(u,v,5+4*(k%3),CARBD,a=.28)
    box(x+x0-31,y+t,x1-x0+62,b-t,'0b2c3c',0);box(x+a0,y+b-4,a1-a0,e-b+4,'0b2c3c',16)
    line(x+x0-31,y+t,x+x1+31,y+t,CARBD,5)
    path([(x+x0-31,y+b),(x+a0,y+b),(x+a0,y+e-12),(x+a0+12,y+e),(x+a1-12,y+e),(x+a1,y+e-12),(x+a1,y+b),(x+x1+31,y+b)],CARBD,5)


def wall(r,fits=True,up=0):
    """Places along the pore wall for spheres of radius r in layer `up`."""
    x0,x1,t,b,a0,a1,e=TUNNEL;d=r*(1+2*up);p=[]
    run=lambda X,Y,U,V:[(X+(U-X)*i/n_,Y+(V-Y)*i/n_) for n_ in [max(1,int(hypot(U-X,V-Y)/(2*r)))] for i in range(n_+1)]
    p+=run(x0+4,t+d,x1-4,t+d)
    if fits and not up:
        p+=run(x1-4,b-d,a1+r*.9,b-d)+run(a1-d,b+r*1.2,a1-d,e-r*1.3)+run(a0+d,e-r*1.3,a0+d,b+r*1.2)+run(a0-r*.9,b-d,x0+4,b-d)
    else:p+=run(x1-4,b-d,a1+r*.9,b-d)+run(a0-r*.9,b-d,x0+4,b-d)
    return p


def lay(P,v,r,q=BLU,e=BLUD,a=1):
    n_=len(P)
    for k,(x,y) in enumerate(P):
        s=clamp(v*(n_+5)/5-k/5)
        if s>0:n2(x,y+(360-y)*(1-ease(s))*.8,r,a*min(1,3*s),.35*sin(2*g.T+k),q,e)


def ground(x,y,w,h,f=0.,q_=1.):
    box(x,y,w,h,'17384b',10)
    if q_>.01:dashed_box(x,y,w,h,ice,4,q_,10);qmark(x+w/2,y+h/2,150,q_)


def s01():
    a=cue(2,1.2)
    pouch(mix(330,300,a),mix(430,340,a),mix(1.3,.95,a),1,-.9*during(2,2)*(1-cue(3,.5)))
    scales(640,560,during(2,2) if cue(2)>.02 else 0,cue(2,.5));heap(640,552,during(2,2) if cue(2)>.02 else 0)
    with layer(opacity=cue(4,.6)):ground(920,300,540,290)
    tag(640,724,'一小撮',ice,400,cue(3),44);tag(1190,650,'摊平了有多大',gold,600,cue(5),52)


def s02():
    s=12.6
    for x,m2,t,i,q in((230,.72,'书桌',1,ice),(560,20,'屋子',2,gold),(1120,976,'两个多篮球场',4,mint)):
        a=cue(i,.5);w=sqrt(m2)*s*1.05
        with layer(opacity=a):
            box(x-w/2,590-w,w,w,q,3 if w<99 else 10,a=.55);box(x-w/2,590-w,w,w,q,3 if w<99 else 10,4)
        tag(x,650,t,q,560,a,54)
        if w>99:qmark(x,590-w/2,170,cue(5,.4))
    line(120,590,1480,590,ALLOY,4);txt(395,250,'按同一比例画',38,g.sub)
    arr(230,500,230,566,ice,7,cue(1))


def s03():
    def right():
        poly([(880,520),(930,430),(1120,400),(1330,430),(1390,520),(1330,600),(1080,622),(920,596)],'2c3338')
        for k in range(5):dot(960+90*k,500+24*(k%2),22-3*(k%3),'12171a')
        line(930,430,1120,400,'67747c',4);line(1120,400,1330,430,'67747c',4)
        for k in range(12):
            s=ease(clamp(cue(2,1.8)*1.8-.07*k));X=930+36*k;Y=426-34*sin(pi*(k+.6)/12.5)-14
            dx,dy=wob(k,9*(1-s));x0,y0=spots(3,12,860,190,560,130,90)[k]
            dot(mix(x0,X,s)+dx,mix(y0,Y,s)+dy,15,'3c9bc9')
        tag(1130,680,'木炭，两千多年前就用',g.ink,700,cue(5),44)
    signpost('§13.8','固体表面的吸附','第六版下册　第 379–398 页','',right)


def s04():
    z=cue(3,1.)
    with layer(opacity=1-z):
        poly([(330,250),(560,180),(760,260),(800,440),(700,610),(440,640),(280,500)],CARB)
        R=Random(4);f=cue(2,.9)
        for k,(x,y) in enumerate(spots(5,30,370,260,350,310,46)):dot(x,y,(7+13*R.random())*f+.1,'0b2c3c')
        path([(330,250),(560,180),(760,260),(800,440),(700,610),(440,640),(280,500),(330,250)],CARBD,7)
    with layer(opacity=z):
        tunnel();P=wall(22)[::3];v=cue(4,2.2)
        for k,(x,y) in enumerate(P):
            s=clamp(v*2-k/len(P));puff(mix(-60,x,ease(s)),mix(360,y,ease(s)*ease(s)),17,min(1,4*s))
    tag(1250,300,'全是孔',ice,500,cue(2),58);tag(1250,410,'孔里有孔',gold,500,cue(3),58);tag(1250,520,'粘在孔壁上',SMOKE,560,cue(5),58)


def s05():
    X=lambda i:220+130*i
    Y=lambda j:360+120*j
    hot=cue(3);top=cue(5)
    for j in range(3):
        for i in range(6):
            if i<5:line(X(i),Y(j),X(i+1),Y(j),ALLOY,8)
            if j<2:line(X(i),Y(j),X(i),Y(j+1),ALLOY,8)
    for i in range(6):
        dash(X(i),Y(0)-44,X(i),Y(0)-88-8*sin(4*g.T+i),gold,8,top)
    for j in range(3):
        for i in range(6):dot(X(i),Y(j),38,'6d7c85');dot(X(i),Y(j),38,'2b3338',4)
    if hot>0:
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):arr(X(2)+44*dx,Y(1)+44*dy,X(2)+92*dx,Y(1)+92*dy,mint,8,hot*(1-.6*cue(4)))
    for k,i in enumerate((1,3,4)):
        s=ease(clamp(cue(6,1.4)*1.7-.35*k));dx,dy=wob(k,10*(1-s));n2(mix(X(i)+190,X(i),s)+dx,mix(190,Y(0)-112,s)+dy,30,cue(4),.3*sin(g.T+k))
    tag(1260,480,'里头，四面有人拉',mint,620,hot,50);tag(1260,310,'面上，空着一边',gold,620,cue(4),50)


def s06():
    box(150,540,760,80,CARB,8);line(150,540,910,540,CARBD,6)
    v=during(3,6);n=int(15*min(1,v*1.15)+.001);P=spots(6,15,190,0,690,1,0)
    for k in range(15):
        s=clamp(15*min(1,v*1.15)-k)
        if s>0:n2(178+50*((k*4)%15),mix(440,518,ease(s)),17,s,.2*sin(2*g.T+k))
    for k in range(10):
        u=(g.T*.45+k/10)%1;x=190+72*((k*3)%10)
        n2(x+30*u,mix(190,490,u),18,.75*min(1,6*u,6*(1-u))*(1 if k<7 else 0))
        if k<1+6*v:n2(x+45+30*u,mix(480,190,u),18,.75*min(1,6*u,6*(1-u)),1)
    arr(1110,250,1110,540,mint,16);arr(1290,540,1290,540-60-230*v,coral,16,cue(2))
    tag(1110,610,'来',mint,160,1,62);tag(1290,610,'走',coral,160,cue(2),62)
    tag(1200,690,'一样多，就不变了',gold,640,cue(6),50);tag(530,690,f'粘住 {n} 个',ice,420,cue(3),50)


def s07():
    v=during(1,7)**2;p=14*v;th=m.one_layer(.9,p) if p else 0
    seats(150,230,8,6,66,48*th*1.0,BLU,order=3)
    X,Y,W,H=830,600,560,360
    arr(X,Y,X+W+60,Y,ALLOY,5);arr(X,Y,X,Y-H-60,ALLOY,5);txt(X+W+50,Y+46,'气压',42,g.sub,1);txt(X+18,Y-H-62,'粘住多少',42,g.sub,-1)
    path([(X+W*v*i/90,Y-H*m.one_layer(.9,14*v*i/90)) for i in range(91)],mint,9);dot(X+W*v,Y-H*th,15,'ffffff')
    dash(X,Y-H,X+W+20,Y-H,gold,4,cue(7));tag(X+W*.55,Y-H-36,'一层',gold,300,cue(7),48)
    tag(1180,490,'粘得快' if cue(5)<.05 else '慢下来',mint if cue(5)<.05 else coral,360,cue(4),54)
    txt(1110,690,'图 13.35',34,g.sub)


def s08():
    tunnel();P=wall(15);v=during(4,6) if cue(4)>.02 else 0
    a=cue(3)*(1-cue(4,.4))
    with layer(673,395+14*sin(5*g.T),1,opacity=a):box(-190,-24,380,50,'e6c76a',6);[line(-180+24*k,-24,-180+24*k,-4 if k%2 else 4,'6b5416',3) for k in range(16)]
    lay(P,v,15)
    tag(1260,290,'氮气',BLU,420,cue(4),64);n_=int(len(P)*min(1,v));tag(1260,420,'数一数',ice,420,cue(6),50)
    txt(1260,520,str(n_),110,gold,b=1,a=cue(4))


def s09():
    tunnel();lay(wall(15),9,15);v=during(1,2)
    lay(wall(15,up=1),clamp(2*v)*1.0,15,a=.95);lay(wall(15,up=2),clamp(2*v-1)*1.0,15,a=.9)
    tag(1260,240,'77 K，很冷',ice,520,cue(1),54)
    for k,(h,q,t) in enumerate(((1,gold,'第一层'),(clamp(2*v),BLU,'第二层'),(clamp(2*v-1),BLU,'第三层'))):
        y=560-76*k;box(1100,y,320*h+.1,60,q,8);txt(1260,y+30,t,42,'0c2430',b=1,a=h)
    tag(1260,670,'总数算大了',coral,520,cue(4),54)


def s10():
    with layer(-20,20,.86):
        tunnel();f=cue(7,.8);h=cue(2,.6)
        lay(wall(15,up=1),9,15,a=1-.72*f);lay(wall(15,up=2),9,15,a=1-.72*f)
        lay(wall(15),9,15,gold if h>.5 else BLU,'7a5410' if h>.5 else BLUD)
    X,Y,W,H=960,590,480,340
    arr(X,Y,X+W+50,Y,ALLOY,5);arr(X,Y,X,Y-H-60,ALLOY,5);txt(X+W+40,Y+46,'比压',42,g.sub,1);txt(X+18,Y-H-62,'粘住多少',42,g.sub,-1)
    c=during(5,7) if cue(5)>.02 else 0
    F=lambda x:Y-H*m.many_layers(100,x)/2.6
    path([(X+W*.6*c*i/90/.6,F(.6*c*i/90)) for i in range(91)],mint,9)
    a=cue(7)
    dash(X,F(.1),X+W,F(.1),gold,4,a);dot(X+W*.1/.6,F(.1),15,gold,a=a);tag(X+W*.66,F(.1)+40,'刚好一层',gold,360,a,48)
    tag(430,712,'第一层粘着炭',gold,520,cue(2),48);txt(1200,690,'式 13.65　·　C = 100',34,g.sub)


def s11():
    v=during(4,6) if cue(4)>.02 else 0
    for k in range(int(602*min(1,v*1.05))):
        i,j=k%43,k//43;dot(140+21*i+5*sin(k*12.9),200+31*j+6*sin(k*7.3),7,BLU)
    w_=cue(1)*(1-cue(4,.4))
    if w_>.01:scales(590,470,1.,w_);heap(590,462,1.,w_)
    txt(590,690,'1 点 = 10¹⁹ 个',38,g.sub,a=cue(5))
    tag(1290,290,'0.0100 mol',ice,520,cue(3),64);tag(1290,420,'＝',ice,200,cue(6),60);tag(1290,540,'6.02 × 10²¹ 个',gold,560,cue(6),62)


def s12():
    a=cue(1)
    box(150,220,210,210,'17384b',8,a=a);box(150,220,210,210,gold,8,5,a=a);n2(255,325,82,a,.4)
    tag(255,480,'0.162 nm²',gold,420,cue(2),54)
    txt(470,325,'×',80,ice,b=1,a=cue(3));txt(470,400,'6.02 × 10²¹',44,ice,b=1,a=0);tag(255,560,'× 6.02 × 10²¹ 个',ice,520,cue(3),48)
    arr(560,330,660,330,ALLOY,10,cue(3))
    courts(690,240,285,during(3,5) if cue(3)>.02 else 0)
    tag(1120,500,f'{976*min(1,(during(3,5) if cue(3)>.02 else 0)):.0f} m²',mint,600,cue(4),96)
    tag(1120,610,'一个球场 420 m²',ice,600,cue(5),48);txt(800,696,'示例参数　·　1.00 g 干炭',34,g.sub)


def s13():
    tunnel();b=cue(1,.5);r=39;P=wall(r,False);v=during(1,2)
    lay(wall(15),9,15,a=(1-b));lay(P,v*1.0,r,'f2a65a','8a4d12',b)
    if cue(2)>.02:
        x,y=673,402+5*sin(9*g.T);n2(x,y,r+4,cue(2),0,coral,'8c2d1d')
        for j in(-1,1):line(673-26,560-26*j,673+26,560+26*j,coral,10,cue(2,.5,-.4))
    txt(1260,230,'量到的面',48,ice,b=1,a=cue(3))
    for y,w,q,t,c in((310,1,BLU,'氮气',1),(450,.72,'f2a65a','胖分子',3)):
        box(1060,y,400,52,'1c4355',8,a=cue(c));box(1060,y,400*w*cue(c,.9)+.1,52,q,8);txt(1060,y+86,t,44,q,-1,1,a=cue(c))
    tag(1260,650,'说清拿谁量的',gold,560,cue(4),54)


def s14():
    hot=cue(6,1.3);T=mix(mix(300,250,cue(4,.8)),425,hot)
    box(150,590,620,70,CARB,8);line(150,590,770,590,CARBD,6)
    for k in range(33):
        i,j=k%11,k//11;s=ease(clamp(hot*1.8-.02*((k*7)%33)-.1)) if k not in(4,15) else 0;q=clamp(cue(4,1.)*2-.5*j-.03*i) if j else 1
        u=(g.T*.5+k*.13)%1;dx,dy=wob(k,6)
        X0,Y0=180+56*i+14*(j%2),566-48*j;X1,Y1=spots(7,33,170,180,580,370,55)[k]
        dot(mix(X0,X1,s)+dx*s*2,mix(Y0,Y1,s)+dy*s*2,23,AMM,a=q);dot(mix(X0,X1,s)+dx*s*2,mix(Y0,Y1,s)+dy*s*2,23,'34457f',3,a=q)
    tag(460,704,'氨在炭上',ice,420,cue(3),46)
    X,Y,W,H=930,590,460,360
    arr(X,Y,X+W+50,Y,ALLOY,5);arr(X,Y,X,Y-H-60,ALLOY,5);txt(X+W+40,Y+46,'气压 / kPa',40,g.sub,1);txt(X+18,Y-H-62,'粘住多少',40,g.sub,-1)
    a=cue(4,1.2);path([(X+W*a*i/80,Y-H*.98*(100*a*i/80)/(100*a*i/80+6)) for i in range(81)],ice,9)
    b=cue(6,1.2);path([(X+W*b*i/80,Y-H*.05*b*i/80) for i in range(81)],coral,9)
    tag(X+W*.6,Y-H*.9+48,'−23 ℃',ice,300,cue(4),52);tag(X+W*.6,Y-60,'152 ℃',coral,300,cue(6),52)
    txt(1160,690,'图 13.31',34,g.sub)


def s15():
    for x in(130,870):box(x,570,600,64,'7d8f99',8);line(x,570,x+600,570,'aebcc4',6)
    a=cue(3);f=cue(6,1.2)
    for k in range(24):
        i,j=k%8,k//8;q=clamp(a*1.2-.0*j) if not j else clamp(cue(5,1.)*2-.6*(j-1))
        out=f*(j>0 and (k*5)%3!=0);dx,dy=wob(k,7)
        dot(170+74*i+14*(j%2)+dx+260*out*(1 if i>3 else -1)*.5,536-58*j+dy*.6-170*out,26,[BLU,SMOKE,'f2a65a'][k%3],a=q*(1-.7*out))
    b=cue(7)
    for i in range(7):
        x=920+84*i
        if b>.02:line(x,540,x,574,gold,13,b);dot(x,510,30,BLU,a=b);dot(x,510,30,BLUD,4,a=b)
    r=cue(8,.5)
    if r>.02:
        u=(g.T*.55)%1;y=mix(210,420,sin(pi*u));dot(1160+120*(u-.5),y,26,SMOKE,a=r);line(1120,440,1200,440,coral,0,0)
    tag(430,170,'沾着',ice,400,a,66);tag(1170,690,'连上了',gold,400,b,60)
    tag(430,690,'谁都行，叠几层',ice,560,cue(4),50);tag(1170,190,'挑着来',coral,300,cue(8),50);txt(800,690,'表 13.5',34,g.sub)


HN=[(60,10.6),(75,5.4),(92,3.7),(112,4.4),(140,6.9),(173,7.9),(213,7.9),(260,7.7),(320,7.1),(378,6.5)]


def dip(T):
    for k in range(len(HN)-1):
        if T<=HN[k+1][0]:
            (a,p),(b,q)=HN[k],HN[k+1];sl=lambda i:(HN[min(i+1,len(HN)-1)][1]-HN[max(i-1,0)][1])/(HN[min(i+1,len(HN)-1)][0]-HN[max(i-1,0)][0])
            s=clamp((T-a)/(b-a));h=b-a
            return p*(1+2*s)*(1-s)**2+sl(k)*h*s*(1-s)**2+q*s*s*(3-2*s)+sl(k+1)*h*s*s*(s-1)
    return HN[-1][1]


def s16():
    u=cue(3,.4)*clamp((g.T-g.playing[2][0])/max(.1,g.playing[3][1]-g.playing[2][0]));w=cue(5,.4)*clamp((g.T-g.playing[4][0])/max(.1,g.playing[7][1]-g.playing[4][0]))
    T=60+34*u+284*w
    X,Y,W,H=150,600,720,400;fx=lambda t:X+W*(t-50)/340;fy=lambda q:Y-H*q/11
    arr(X,Y,X+W+60,Y,ALLOY,5);arr(X,Y,X,Y-H-50,ALLOY,5);txt(X+W+50,Y+78,'温度 / K',40,g.sub,1);txt(X+18,Y-H-40,'粘住多少',40,g.sub,-1)
    for t in(73,173,273,373):txt(fx(t),Y+38,str(t),36,ice);line(fx(t),Y-6,fx(t),Y+6,ALLOY,4)
    n_=max(2,int((T-60)*.6));path([(fx(60+(T-60)*i/n_),fy(dip(60+(T-60)*i/n_))) for i in range(n_+1)],mint,9);dot(fx(T),fy(dip(T)),16,'ffffff')
    for k in range(5):dot(1040+96*k,560,52,'8fa3ad');dot(1040+96*k,560,52,'56707c',4);txt(1040+96*k,560,'Ni',36,'17384b',b=1)
    sp=cue(6,.9);lo=4-round(2.4*u)
    for k in range(4):
        x=1088+96*k;dx,dy=wob(k,6*(1-sp));a=1 if k<lo else max(0,1-2*clamp(2*u-.3*k)) ;a=max(a,sp)
        y=mix(430-150*(1-a),488,sp)
        for j in(-1,1):dot(x+j*mix(17,48,sp)*.98+dx,y+dy,22,HY,a=a);dot(x+j*mix(17,48,sp)*.98+dx,y+dy,22,'8ba0ab',3,a=a)
    tag(1232,290,'沾着，越热越少' if sp<.05 else '拆开，连上了',ice if sp<.05 else gold,620,cue(4),54)
    txt(1232,690,'图 13.38　·　8.0 kPa',34,g.sub)


def s17():
    S=lambda z:1/(1+exp(-z))
    F=[lambda x:.86*x/(x+.05),lambda x:.36*x/(x+.03)+.22*x+.36*x**7,lambda x:.95*x**2.3,lambda x:.34*x/(x+.03)+.46*S((x-.55)/.07)+.08*x-.46*S(-.55/.07),lambda x:.86*S((x-.5)/.08)+.06*x-.86*S(-.5/.08)]
    for k,f in enumerate(F):
        x,y=100+292*k,500;v=clamp(during(3,5)*2.6-.4*k) if cue(3)>.02 else 0;a=.3+.7*min(1,4*v)
        with layer(opacity=a):
            box(x-20,210,270,350,'0c3042',18);line(x+10,y,x+225,y,ALLOY,5);line(x+10,y,x+10,y-240,ALLOY,5)
        if v>.02:path([(x+10+205*v*i/60,y-235*f(v*i/60)) for i in range(61)],[mint,gold,BLU,coral,SMOKE][k],8)
        txt(x+120,530,['Ⅰ','Ⅱ','Ⅲ','Ⅳ','Ⅴ'][k],40,ice,b=1,a=a)
        tag(x+115,620,['孔很窄','孔较宽','抓得松','中等的孔','松，孔有限'][k],[mint,gold,BLU,coral,SMOKE][k],290,clamp(cue(6,1.)*2-.2*k),44)
    txt(800,698,'图 13.34　·　粘住多少，随比压',34,g.sub);pass


def s18():
    X=560;path([(X-120,180),(X-120,560),(X-40,620),(X-40,660)],GLASS,8);path([(X+120,180),(X+120,560),(X+40,620),(X+40,660)],GLASS,8)
    box(X-114,200,228,110,'d99a2b',0,a=.9);v=cue(4,2.)
    for k,(x,y) in enumerate(spots(12,70,X-104,325,208,225,23)):
        dot(x,y,12,'242b30');dot(x-3,y-3,3,'7f8c94')
        if (k*7)%70<34*v:dot(x+10,y+6,7,'e2a233')
    for k in range(6):
        u=(g.T*.5+k/6)%1;a=cue(3)*min(1,5*u,5*(1-u));dot(X-70+28*k,mix(300,560,u),8,'e2a233',a=a*(1-u))
        if k<3:q=(g.T*.7+k/3)%1;droplet(X,660+46*q,10) if cue(3)>.5 else None
    for x,q,t,i in((230,'d99a2b','糖浆，发黄',2),(900,'bfe6f2','流出来，透亮',5)):
        with layer(opacity=cue(i)):path([(x-90,360),(x-90,560),(x+90,560),(x+90,360)],GLASS,7);box(x-84,410,168,146,q,4,a=.85)
        tag(x,620,t,gold if i==2 else mint,420,cue(i),48)
    with layer(1290,0,opacity=cue(5)):
        for k in range(28):
            i=k%7;j=k//7;box(-130+38*i+6*j,520-34*j,33,30,'ffffff',4);box(-130+38*i+6*j,520-34*j,33,30,'b9cbd3',4,2)
        txt(0,620,'白糖',50,'ffffff',b=1)
    tag(740,330,'炭',ice,120,cue(3),54)


def s19():
    pouch(300,340,.95);scales(640,560,1.);heap(640,552)
    o=cue(4,.5);
    with layer(opacity=1-o):ground(920,300,540,290)
    if o>.01:
        f=during(4,6)
        w=250;h=w*15/28
        for k in range(3):
            x,y=900+(k%2)*(w+20),280+(k//2)*(h+20);v=clamp(f*2.5-k)
            if k==2:dashed_box(x,y,w,h,ice,3,.5*o,4);box(x,y,w*.32*min(1,v/.32)+.1,h,'4fd6bb',4)
            else:court(x,y,w,h,v)
        tag(1330,500,'976 m²',mint,300,cue(6),60)
    tag(640,724,'1.00 g',ice,300,0,40);tag(1180,640,'用氮气量，示例',gold,560,cue(5),48)


def s20():
    a=1-cue(3,.35)
    if a>.01:
        with layer(opacity=a):pouch(560,420,1.35);[puff(880+34*k+8*sin(2*g.T+k),300+44*((k*3)%7),15,cue(1)) for k in range(7)];qmark(1240,420,190,cue(2,.4))
    b=cue(3,.55,-.2)
    if b>.01:
        R=Random(5);d=cue(7,.7)
        with layer(opacity=b):
            for k in range(64):
                if k>=32 and d<.02:continue
                q=1 if k<32 else d;u=(g.T*.16+R.random())%1;y=230+370*R.random();x=90+1120*u
                puff(x,y+9*sin(3*g.T+k),14,q*min(1,8*u,8*(1-u)),1. if x>690 else 0.)
            for k in range(9):box(640,196+50*k,100,24,'8ea4ae',6);box(662,196+50*k,56,24,'5d7784',4)
            box(640,186,100,454,ALLOY,10,5)
        tag(360,690,'烟 × 2' if d>.02 else '炒菜的烟',gold if d>.02 else ice,420,b,54);tag(690,690,'催化板',ice,300,cue(4),50)
        tag(1000,690,'干净了',mint,300,cue(6),54);qmark(1400,410,190,cue(8,.4))


def poster():
    g.T=1.3
    tunnel();lay(wall(15),9,15);txt(1250,400,'976 m²',100,mint,b=1)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
