"""第 144 集（§14.8 乳状液）原创动画。请从本集目录运行，每镜只用镜内时间。"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE/'pipeline').is_dir() else HERE.parent)/'pipeline'))
from lesson import *
import model as m

PAPER_SHOTS = {3}
OIL, OILD, WATER, SAUCE = 'f2b84b', 'c98a22', '2f88b4', 'f6e7b0'


def glass(x,y,w,h,liquid,fill=.82,a=.6):
    """Straight glass. Origin is the centre of its base."""
    with layer(x,y):
        top=-h*fill
        with layer(opacity=a):box(-w/2+8,top,w-16,-top-6,liquid,14)
        line(-w/2+10,top,w/2-10,top,ice,5,.8)
        path([(-w/2,-h),(-w/2,-10),(-w/2+14,0),(w/2-14,0),(w/2,-10),(w/2,-h)],ALLOY,8)


def drop(x,y,r,a=1,q=None,film=0.,edge=None):
    with layer(opacity=a):
        dot(x,y,r,q or OIL)
        dot(x,y,r,edge or OILD,3)
        dot(x-r*.32,y-r*.34,r*.16,'fff3cf',a=.8)
        if film>0:
            n=max(8,int(r*.55))
            for k in range(n):
                if k/n>film:break
                t=2*pi*k/n-pi/2
                line(x+r*.86*cos(t),y+r*.86*sin(t),x+(r+5)*cos(t),y+(r+5)*sin(t),GRAPE,3)
                dot(x+(r+9)*cos(t),y+(r+9)*sin(t),5.5,GRAPE)


def lattice(w,h,s):
    """Crowded drops, slightly unequal. Coordinates from the top left."""
    out=[];j=0;y=s*.5
    while y<h:
        x=s*(.5 if j%2 else 0)+s*.25
        while x<w:
            k=len(out);out.append((x,y,s*(.455+.03*sin(k*2.4)),k));x+=s
        y+=s*.872;j+=1
    return out


def clip_box(x,y,w,h):
    g.c.rectangle(x,y,w,h);g.c.clip()


def crowd(x,y,w,h,s,outer,inner,edge,film=0.,a=1,spread=0.,border=ALLOY):
    """A magnified window. Drops of `inner` in a connected `outer` liquid."""
    with layer(opacity=a):
        g.c.save();clip_box(x,y,w,h)
        box(x,y,w,h,outer)
        for (X,Y,r,k) in lattice(w+s,h+s,s):
            X+=2.5*sin(g.T*.9+k);Y+=2.5*cos(g.T*.8+1.7*k)
            if spread:
                X=w/2+(X-w/2)*(1+spread);Y=h/2+(Y-h/2)*(1+spread)
            drop(x+X,y+Y,r,1,inner,film,edge)
        g.c.restore()
        box(x,y,w,h,border,10,6)


def smear(x,y,s=1.,a=1,sag=0.):
    """A spoonful of mayonnaise."""
    with layer(x,y,s,opacity=a):
        pts=[]
        for k in range(60):
            t=2*pi*k/60
            R=62+7*sin(3*t+.6)+5*sin(5*t+1.4)
            pts.append((R*1.18*cos(t),R*(.74-.1*sag)*sin(t)))
        poly(pts,SAUCE);path(pts+pts[:1],'d8bd68',4)
        path([(-40+4*k,-14+9*sin(k*.5)) for k in range(18)],'fffbe6',7,.8)


def cloud(x,y,w,h,t,n=70):
    """Sauce spreading through water. `t` runs from a lump to an even white."""
    with layer(opacity=.72*ease(clamp(1.5*t-.45))):box(x-w/2+10,y-h,w-20,h-8,'eef4ea',14)
    for k in range(n):
        X,Y=scatter(k,x-w/2+26,y-h+22,w-52,h-46)
        X0,Y0=x+46*cos(k*2.4)*((k%9)/9),y-h*.35+30*sin(k*2.4)*((k%7)/7)
        u=ease(clamp(1.35*t-.35*(k%10)/10))
        sw=34*sin(pi*u)*sin(5*u+k)
        dot(mix(X0,X,u)+sw,mix(Y0,Y,u),7,SAUCE,a=min(1,8*t))


def spoon(x,y,a=1):
    w=26*sin(g.T*7)
    with layer(x+w,y,opacity=a):
        line(0,-250,0,0,'c9d6da',11);box(-20,-16,40,66,'c9d6da',18)


def cups(answer=0.,t=1.,stir=0.,hide=1.):
    for j,(x,name,q) in enumerate([(430,'水',WATER),(1170,'油',OIL)]):
        glass(x,610,430,370,q,.82,.5 if not j else .42)
        tag(x,658,name,ice,300,1,52)
    u=clamp(t)
    if u<.98:smear(430,530,1-.75*u,1-u)
    if u>.02:cloud(430,610,430,304,u)
    smear(1170,545+4*sin(g.T*1.3),1.,1)
    if stir>.02:
        spoon(430,500,stir);spoon(1170,470,stir)
    if answer<1:
        with layer(opacity=hide*(1-answer)):
            box(1170-204,312,408,290,'17384b',14);qmark(1170,456,130)


def s01():
    head('同样一抹蛋黄酱　·　油占七成',ice,48,160)
    fall=cue(4,.7)
    st=clamp(4*cue(4,2.2,-.6))*(1-cue(-2,.5,.2))
    if fall<.05:
        for x in (430,1170):
            glass(x,610,430,370,WATER if x<800 else OIL,.82,.5 if x<800 else .42);smear(x,256,1)
            tag(x,658,'水' if x<800 else '油',ice,300,1,52)
    else:
        cups(0,cue(4,2.6,-.5),st,cue(-2,.5,.2))
    base('都搅十下',g.sub,42,718,cue(5))


def s02():
    a=cue(4,.5);b=cue(5,.5)
    for x,kind,al,name in ((430,0,a,'化开'),(1170,1,b,'抱成一团')):
        with layer(opacity=.3+.7*al):
            glass(x,600,430,370,OIL,.82,.42)
            if kind:smear(x,545,1)
            else:
                for k in range(46):
                    X,Y=scatter(k,x-180,322,360,250);dot(X+4*sin(g.T+k),Y,8,SAUCE)
            tag(x,656,name,ice,420,1,54)
    head('放进油里',gold,52,160)
    qmark(800,440,120,cue(-1,.4))
    base('七成是油的酱，跟谁更亲？',gold,48,716,cue(1))


def s03():
    def right():
        g.c.save();g.c.arc(1130,410,190,0,2*pi);g.c.clip()
        box(930,210,400,400,'cfe5ea')
        for k in range(26):
            X,Y=scatter(k,945,225,370,370);a=clamp(cue(2,1.6)*26-k)
            dot(X+5*sin(g.T+k),Y+4*cos(g.T*.9+k),12+7*((k*7)%5)/5,'d99a2b',a=a)
        g.c.restore();dot(1130,410,190,g.sub,5)
    signpost('§14.8','乳状液','第六版下册　第 472–476 页','谁在外面？',right)


def s04():
    crowd(130,200,1340,420,150,WATER,OIL,OILD)
    a=during(5,6)
    # The path follows the water channel between two rows of drops.
    s=150;row=200+s*.5+s*.872*1.5
    pts=[]
    for k in range(121):
        x=130+1340*k/120
        pts.append((x,row+21*sin(2*pi*(x-130-s*.12)/s)))
    n=int(a*120)
    if n>1:path(pts[:n+1],'b6f0ff',13);dot(*pts[n],16,'ffffff')
    head('放大看　·　油滴七成，水三成',ice,48,154)
    tag(470,674,'油滴　内相',gold,500,cue(2),50);tag(1130,674,'水　外相',blue,500,cue(4),50)
    base('水包油　O/W',mint,48,730,cue(-1))


def s05():
    sp=during(1,3)
    crowd(120,200,640,400,118,WATER,OIL,OILD,spread=1.0*sp)
    tag(440,164,'放进水里',blue,500,1,50)
    tag(440,654,'油滴散开了',mint,620,cue(3),54)
    b=cue(4)
    with layer(opacity=.25+.75*b):
        box(840,200,640,400,OIL,10);box(840,200,640,400,ALLOY,10,6)
        g.c.save();g.c.arc(1160,400,172,0,2*pi);g.c.clip()
        box(960,200,400,400,WATER)
        for (X,Y,r,k) in lattice(460,460,106):
            drop(930+X+2*sin(g.T+k),182+Y+2*cos(g.T+k),r)
        g.c.restore()
        dot(1160,400,172,WATER,20)
        tag(1160,164,'放进油里',gold,500,1,50)
    c=cue(6)
    if c>.05:
        for k in range(8):
            t=k*pi/4+.2;q=196+34*(.5+.5*sin(g.T*3+k))
            arr(1160+(q+46)*cos(t),400+(q+46)*sin(t)*.8,1160+q*cos(t),400+q*sin(t)*.8,OILD,7)
    tag(1160,654,'外面隔着水，抱成一团',red,640,cue(-1),50)


def s06():
    crowd(120,200,700,420,140,OIL,WATER,'1e5f80')
    tag(470,164,'黄油，放大看',gold,600,1,50)
    tag(470,672,'油包水　W/O',mint,600,cue(3),54)
    a=cue(4)
    with layer(opacity=.3+.7*a):
        glass(1180,620,460,400,WATER,.74)
        bob=7*sin(g.T*1.6)
        y=mix(210,312,cue(4,.8))+bob*a
        poly([(1090,y),(1235,y-22),(1282,y+6),(1138,y+30)],'ffe9a0')
        poly([(1090,y),(1138,y+30),(1138,y+92),(1090,y+60)],'e2b648')
        poly([(1138,y+30),(1282,y+6),(1282,y+68),(1138,y+92)],'f3cd62')
    tag(1180,672,'不肯散',red,460,cue(-1),54)


def s07():
    X=(420,860,1290);S=(1,4,7)
    for j,name in enumerate(('水包油','油包水')):tag(150,330+236*j,name,ice,220,1,46)
    for i,(x,n_) in enumerate(zip(X,('加水','加红染料','通电'))):
        a=cue((3,5,8)[i],.5)
        tag(x+10,172,n_,gold,360,.3+.7*a,52)
        for j in range(2):
            y=330+236*j;L,T=x-170,y-96
            out,inn,ed=(WATER,OIL,OILD) if not j else (OIL,WATER,'1e5f80')
            with layer(opacity=.25+.75*a):
                if i==0:
                    crowd(L,T,360,192,72,out,inn,ed,spread=(1.3*a if not j else 0))
                    if j:
                        box(L+230,T,130,192,WATER,8);line(L+230,T+4,L+230,T+188,ice,5)
                elif i==1:
                    b=cue(6,1.)
                    hot='d8432f'
                    crowd(L,T,360,192,72,out if not(j and b>.5) else hot,inn if not(not j and b>.5) else hot,ed if j else '8f2a1c')
                else:
                    crowd(L,T,360,192,72,out,inn,ed)
                    for X2 in (L+14,L+334):box(X2,T+18,12,156,'dfe7ea',3)
                    on=a*(not j)
                    if on>.2:glow(x+10,T-2,70,gold,.5*on)
                    dot(x+10,T-4,20,gold if on>.3 else '52656e');dot(x+10,T-4,20,ice,3)
                    path([(L+20,T+18),(L+20,T-4),(x-10,T-4)],ice,4);path([(L+340,T+18),(L+340,T-4),(x+30,T-4)],ice,4)
    base('外面是水，就能散开，能导电',mint,48,712,cue(9))


def s08():
    t=during(4,4);m_=cue(5,1.3)
    with layer(opacity=.4):box(140,200,1320,300,WATER,20)
    R=98
    if m_<.02:
        gap=mix(330,R+4,t)
        drop(800-gap,350,R);drop(800+gap,350,R)
    else:
        big=R*2**(1/3)
        # Outline blends from two touching circles to one sphere of the same volume.
        pts=[]
        for k in range(97):
            th=2*pi*k/96
            c_=abs(cos(th));two=(2*R*c_ if c_>.0 else 0)
            two=max(two,R*.55)
            r=mix(two,big,m_)
            pts.append((800+r*cos(th),350+r*sin(th)))
        poly(pts,OIL);path(pts,OILD,4)
    head('没有膜的油滴',ice,48,158)
    tag(300,596,'油的体积',g.sub,300,1,46);bar(480,568,800,56,1,OIL);tag(1370,596,'没变',OIL,180,cue(7),50)
    f=mix(1,m.merge_ratio(),m_)
    tag(300,680,'外皮面积',g.sub,300,1,46);bar(480,652,800,56,f,blue);tag(1390,680,f'{100*f:.0f}%',blue,180,1,52)


def s09():
    film=cue(2,1.8)
    b=cue(4)
    hit=abs(sin((g.T)*1.9)) if b>.3 else 1
    gap=mix(300,mix(128,190,hit),b)
    with layer(opacity=.4):box(140,200,1320,400,WATER,20)
    drop(800-gap,400,108,1,film=film);drop(800+gap,400,108,1,film=film)
    for k in range(18):
        X,Y=scatter(k,170,220,1260,360)
        if hypot(X-800+300,Y-400)<140 or hypot(X-800-300,Y-400)<140:continue
        a=1-cue(2,1.6)
        if a>.03:
            line(X,Y,X,Y+26,GRAPE,4,a);dot(X,Y,8,GRAPE,a=a)
    head('蛋黄里的磷脂、蛋白质',GRAPE,50,158,cue(1))
    tag(800,660,'贴在外皮上，这就是乳化剂',ice,1100,cue(3),50)
    base('碰上了，也不容易并',mint,50,726,cue(-1))


def s10():
    
    drop(300,330,120*(1-.55*cue(2)),1)
    for k in range(40):
        t=2*pi*k*.381966;r=64+19*sqrt(k)
        if cue(2)>.05:drop(300+r*cos(t)*cue(2),330+r*sin(t)*cue(2),12,cue(2))
    tag(300,566,'100 g 油',gold,420,1,54);tag(300,634,'油滴半径 5 μm',g.sub,460,cue(2),44)
    # One tile is one square metre: 67 tiles.
    area=m.area_m2(100,5)
    show=cue(2,1.6)*area
    fast=cue(6,1.)
    for k in range(67):
        i,j=k%12,k//12
        X,Y=650+68*i,196+68*j
        if k<show:
            box(X,Y,62,62,OIL,5,a=.85)
            cov=clamp(cue(4,1.8)*67*1.02-k) if k<40 else clamp(cue(4,1.8)*67*1.02-k)*(1-fast)
            if cov>0:box(X+5,Y+5,52,52,GRAPE,5,a=.85*cov)
    tag(1055,640,'67 m²',gold,420,cue(3),76)
    tag(1330,640,'一格 1 m²',g.sub,300,cue(2),40)
    tag(820,640,'外皮摊开',ice,260,cue(2),44)
    base('倒得太急，有的地方没铺上',red,48,720,cue(-2))


def wedge(x,y,th,head_r,tails,L=86,a=1,spread=13):
    """One molecule. Head at (x, y), tails point along angle `th`."""
    with layer(x,y,1,th,opacity=a):
        n=tails
        for k in range(n):
            d=(k-(n-1)/2)*spread
            path([(0,d*.3)]+[(L*u/8,d*(.5+1.1*u/8)+3.2*sin(u*1.6+g.T*1.5+k)) for u in range(1,9)],'f6d27a',6)
        dot(0,0,head_r,GRAPE);dot(0,0,head_r,'e6d6ff',2.5)


def s11():
    u=during(6,8)
    n=15;L=86
    # A row bends into an arc; the small ends end up inside.
    sweep=mix(.0001,2*pi*(n-1)/n,u);W=1120
    R=max(W/ sweep,1)
    R=mix(R,182,u) if u>.02 else R
    for k in range(n):
        f=(k-(n-1)/2)/(n-1)
        th=f*sweep
        if u<.02:x,y,t=800+f*W,330,pi/2
        else:
            cy=R+mix(330,228,u)
            x,y,t=800+R*sin(th),cy-R*cos(th),th+pi/2
        wedge(x,y,t,25,1,L)
    head('一头大，一头小，像楔子',ice,50,158,cue(3))
    tag(1290,330,'大头朝外',GRAPE,330,cue(7)*ease(clamp(2*u-1)),52)
    if u>.8:tag(800,410,'小头朝里',gold,180,ease(5*u-4),40)
    base('课本的楔子说　·　示意',g.sub,42,716)


def ring(x,y,r,outward,tails,head_r,n,L,turn=0.,a=1):
    for k in range(n):
        t=2*pi*k/n+turn
        if outward:wedge(x+r*cos(t),y+r*sin(t),t+pi,head_r,tails,L,a)
        else:wedge(x+r*cos(t),y+r*sin(t),t,head_r,tails,L,a,20)


def one(x,y,tails,hr,name,note_,a=1,b=1):
    wedge(x-60,y,0,hr,tails,140,a,26)
    tag(x,y+104,name,ice,420,a,56);tag(x,y+172,note_,g.sub,460,b,44)


def s12():
    one(330,330,1,36,'钠皂','头大　·　一条尾巴',1,cue(3))
    a=cue(4,.8)
    with layer(opacity=.15+.85*a):
        box(680,180,760,480,WATER,16)
        dot(1060,420,146,OIL)
        ring(1060,420,186,True,1,24,24,72)
        tag(1060,420,'油',navy,160,1,64);tag(780,236,'水',ice,130,1,60)
    base('图 14.26(a)　·　水包油',mint,48,718,cue(-1))


def s13():
    one(330,330,2,26,'钙皂','一个钙，两条尾巴',1,cue(2))
    a=cue(4,.8)
    with layer(opacity=.15+.85*a):
        box(680,180,760,480,OIL,16)
        dot(1060,420,112,WATER)
        ring(1060,420,120,False,2,15,20,74)
        tag(1060,420,'水',ice,160,1,64);tag(780,236,'油',navy,130,1,60)
    base('图 14.26(b)　·　油包水　·　也有例外',mint,48,718,cue(-1))


def s14():
    x0,x1,y=230,1390,420
    X=lambda v:x0+(x1-x0)*log10(v)/log10(200)
    line(x0,y,x1,y,ice,6)
    for v in (1,10,100):line(X(v),y-14,X(v),y+14,ice,4);tag(X(v),y+52,str(v),g.sub,140,1,42)
    for v,kind in m.PARTITION:
        q=blue if kind=='O/W' else gold
        on=cue(4) if v==100 else cue(6) if v==4 else .55+.25*cue(4)
        dot(X(v),y,20,q,a=on)
        if v in (100,4):
            line(X(v),y-26,X(v),y-92,q,5,on)
            tag(X(v),y-206,f'{v} : 1',q,300,on,60);tag(X(v),y-130,'水包油' if v==100 else '油包水',q,300,on,50)
    tag(810,540,'溶在水里 ： 溶在油里',ice,900,cue(2),48)
    tag(810,662,'越爱水，水越在外面',mint,900,cue(3),50)
    base('表 14.8　·　辛烷和水',g.sub,40,724)


def s15():
    full=m.PACKING
    crowd_f=cue(3,1.2)
    s=122
    with layer():
        g.c.save();clip_box(140,200,600,400);box(140,200,600,400,WATER)
        over=cue(5,1.4)
        for (X,Y,r,k) in lattice(740,520,s):
            rr=mix(s*.40,s*.497,crowd_f)
            if over<.03:drop(140+X-10,200+Y-14,rr)
            else:
                # Squeezed drops: circle to rounded hexagon.
                pts=[]
                for q in range(48):
                    t=2*pi*q/48
                    hexr=s*.485/cos((t+pi/6)%(pi/3)-pi/6)
                    R=mix(rr,min(hexr,s*.535),over);pts.append((140+X-10+R*cos(t),200+Y-14+R*sin(t)))
                poly(pts,OIL);path(pts+pts[:1],OILD,3)
        g.c.restore();box(140,200,600,400,ALLOY,10,6)
    tag(440,654,'一样大的圆珠' if cue(-3)<.5 else '能挤扁，就能多装',ice,620,1,50)
    x,y0,h=1010,620,400
    box(x-50,y0-h,100,h,WATER,8)
    v=mix(mix(.62,full,crowd_f),.80,over)
    box(x-50,y0-h*v,100,h*v,OIL,8);box(x-50,y0-h,100,h,ALLOY,8,6)
    Y=y0-h*full
    a=cue(4)
    dash(x-84,Y,x+110,Y,red,6,a);tag(1290,Y,'74%',red,300,a,84)
    tag(1290,Y+84,'圆珠挤到最紧',ice,420,a,44)
    tag(1290,Y-90,'再加，容易对调',red,460,cue(6),48)
    tag(x,666,'油占多少',g.sub,300,1,42)


def s16():
    t=cue(5,1.5)
    a,b=1-t,t
    crowd(140,200,760,420,140,WATER,OIL,OILD,film=1,a=1)
    if t>.01:
        g.c.save();g.c.arc(520,410,620*t,0,2*pi);g.c.clip()
        crowd(140,200,760,420,140,OIL,WATER,'1e5f80',film=1);g.c.restore()
    salt=cue(4,1.)
    for k in range(16):
        u=clamp(salt*1.5-.5*k/16);X,_=scatter(k,190,0,660,1)
        if 0<u<1:box(X,170+380*u,15,15,'ffffff',2)
    tag(1190,250,'苯　＋　水',ice,500,1,54);tag(1190,326,'硬脂酸钠 0.33%',g.sub,500,cue(2),44)
    tag(1190,430,'NaCl 0.5 mol/L',gold,540,cue(4),54)
    tag(1190,550,'水包油' if t<.5 else '油包水',blue if t<.5 else gold,500,cue(3),76)
    tag(520,668,'变型',mint,500,cue(-1),56)
    base('表 14.9',g.sub,40,728)


def s17():
    x,w,top,bot=440,440,210,650
    t=during(1,2);back=cue(-1,1.4)
    lev=t*(1-back)
    with layer(opacity=.55):box(x-w/2+8,top,w-16,bot-top-6,WATER,14)
    path([(x-w/2,top-50),(x-w/2,bot),(x+w/2,bot),(x+w/2,top-50)],ALLOY,9)
    N=86
    # 35% : 8% by volume with a layer of a quarter of the height.
    for k in range(N):
        X,Y=scatter(k,x-w/2+34,top+26,w-68,bot-top-60)
        up=(k*37%100)<58
        Yt=top+22+(Y-top-26)*.30 if up else Y
        drop(X+3*sin(g.T+k),mix(Y,Yt,lev)+2*cos(g.T*.8+k),14)
    yb=top+(bot-top)*.33
    if lev>.5:dash(x-w/2-20,yb,x+w/2+30,yb,ice,4,lev)
    a,b=cue(4),cue(5)
    tag(1080,290,'上层　油 35%',gold,640,a,62);tag(1080,490,'下层　油 8%',blue,640,b,62)
    bar(860,336,440,36,.35,gold) if a>.4 else None
    bar(860,536,440,36,.08,blue) if b>.4 else None
    tag(1080,612,'油滴还是油滴',mint,640,cue(6),50)
    base('分层　·　摇一摇又匀了',mint,50,720,cue(-1))


def s18():
    x,w,top,bot=800,1200,214,610
    f,j,sep=cue(3,1.),cue(4,1.),cue(5,1.2)
    with layer(opacity=.5):box(x-w/2+8,top,w-16,bot-top-6,WATER,12)
    if sep>0:
        with layer(opacity=sep):box(x-w/2+8,top,w-16,(bot-top)*.36,OIL,10)
    path([(x-w/2,top-40),(x-w/2,bot),(x+w/2,bot),(x+w/2,top-40)],ALLOY,9)
    for k in range(36):
        cl=k%6
        X,Y=scatter(k,x-w/2+50,top+40,w-100,bot-top-90)
        cx,cy=scatter(cl+2,x-w/2+150,top+90,w-300,bot-top-180)
        an=2*pi*(k//6)/5;rr=0 if k//6==5 else 52
        Xc,Yc=cx+rr*cos(an),cy+rr*sin(an)
        X,Y=mix(X,Xc,f),mix(Y,Yc,f)
        X,Y=mix(X,cx,j),mix(Y,cy,j)
        r=24
        if k//6==5:r=mix(24,24*6**(1/3)*1.35,j);Y=mix(Y,top+50,sep)
        elif j>.96:continue
        if sep<.97:drop(X,Y,r,1-sep*.98 if k//6==5 else 1-.7*j,film=.0 if cue(1)>.5 else 1)
    for i,(n_,a) in enumerate([('抱团',f),('并成大滴',j),('分成两层',sep)]):
        tag(400+400*i,664,n_,ice,340,.2+.8*a,54)
        if i:arr(400+400*i-240,664,400+400*i-170,664,g.sub,6)
    base('破乳',red,50,730,cue(-1))


def s19():
    cups(1,1,0)
    head('同样一抹　·　同样搅十下　·　室温',g.sub,44,160)
    tag(430,246,'化开了',mint,460,cue(-2),56);tag(1170,246,'冲不开',red,460,cue(-1),56)
    # A lens shows who is outside.
    a=cue(3)
    with layer(opacity=a):
        g.c.save();g.c.arc(800,440,132,0,2*pi);g.c.clip();box(660,300,280,280,WATER)
        for (X,Y,r,k) in lattice(340,340,92):drop(640+X,282+Y,r,1,film=1)
        g.c.restore();dot(800,440,132,ice,7)
    base('外面连着的是水',mint,54,722,cue(4))


def s20():
    t=cue(3,1.2)
    with layer(opacity=1-.999*t):
        for (X,Y,r,k) in lattice(760,420,120):
            if X<740 and Y<400:drop(110+X+4*sin(g.T+k),200+Y,r*.86)
    with layer(opacity=.02+.98*t):
        P=[(200+190*i+(50 if j%2 else 0),250+120*j) for j in range(4) for i in range(4)]
        for a_ in range(16):
            i,j=a_%4,a_//4
            for b_ in ([a_+1] if i<3 else [])+([a_+4] if j<3 else []):
                (x0,y0),(x1,y1)=P[a_],P[b_]
                path([(mix(x0,x1,u/12)+7*sin(u*1.3+a_+g.T)*sin(pi*u/12),mix(y0,y1,u/12)+12*sin(u*.9+b_+g.T)*sin(pi*u/12)) for u in range(13)],SAUCE,7)
        for p in P:dot(*p,13,red)
    tag(440,676,'各管各的' if t<.5 else '连成一张网',gold if t<.5 else red,640,1,54)
    a=cue(4)
    with layer(1180,420,1,0,opacity=a):
        box(-130,-10,260,150,OIL,8);path([(-140,-120),(-140,146),(140,146),(140,-120)],ALLOY,8)
    tag(1180,640,'果冻　·　化了再放冷',ice,560,a,48)
    base('下一集　·　凝胶',mint,50,724,cue(-1))


def poster():
    for x,q in ((980,WATER),(1370,OIL)):
        glass(x,640,330,360,q,.82,.5)
    cloud(980,640,330,296,1);smear(1370,575,.9)


FN = [s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11,s12,s13,s14,s15,s16,s17,s18,s19,s20]


def frame(row,t,burn=True):
    i=int(row['id'])
    return g.compose(row,t,TITLES[i-1],FN[i-1],paper=i in PAPER_SHOTS,burn=burn)


if __name__=='__main__':
    g.main(TITLES,frame)
