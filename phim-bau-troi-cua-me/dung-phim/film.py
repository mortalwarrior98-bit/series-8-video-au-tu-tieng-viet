from eng import *
import sys
PI=math.pi
# ======== phụ kiện (toạ độ tranh gốc)
def scarEH(u=1,a=1):
    def f(c):
        line(c,[(576,432),(588,456),(602,480)],8,RED,cl(u*2),a=a); line(c,[(602,480),(617,456),(634,432)],9,RED,cl(u*2-1),a=a)
    return f
def scarEF(c): line(c,[(872,272),(880,284),(886,296)],4.5,RED); line(c,[(886,296),(893,283),(902,272)],4.5,RED)
def tuxEF(c):  # kính đen + cà vạt
    poly(c,[(862,243),(905,236),(908,262),(890,272),(866,266)],INK); poly(c,[(832,252),(852,247),(850,268),(836,268)],INK); line(c,[(850,252),(866,250)],4); line(c,[(905,242),(940,228)],4)
    line(c,[(886,246),(876,262)],2,WHITE)
    poly(c,[(868,338),(896,336),(890,352),(903,420),(886,440),(868,422),(876,352)],INK)
def hatEF(c):
    poly(c,[(845,128),(862,58),(905,68),(950,42),(985,98)],INK,4); line(c,[(815,148),(870,126),(960,98),(1030,92)],13); line(c,[(852,108),(915,90),(978,80)],9,0xFF8A8580)
def hatEH(c,a=1):
    poly(c,[(385,296),(405,150),(480,172),(560,138),(612,312)],INK,4,a=a); line(c,[(300,306),(430,290),(580,305),(735,352)],20,a=a); line(c,[(392,268),(490,258),(600,282)],16,0xFF8A8580,a=a)
def flower(c,x,y,s=1):
    for i in range(5): oval(c,x+13*s*math.cos(i*1.257),y+13*s*math.sin(i*1.257),10*s,10*s,RED,2)
    oval(c,x,y,6*s,6*s,WHITE,2)
def vanD(veil=False):
    def f(c):
        if veil:
            p=spl([(930,95),(1010,70),(1110,160),(1130,330),(1080,420),(1030,300),(980,160)],True); c.drawPath(p,paint(WHITE,1,True,.72)); c.drawPath(p,paint(INK,2)); 
            for k in range(3): line(c,[(960+k*25,100),(1030+k*25,200),(1060+k*20,360)],1.4)
        flower(c,945,108,1.25); line(c,[(898,236),(913,226)],3); line(c,[(902,244),(918,238)],3)
    return f
def bow(c,x,y,s=1,rot=0,col=RED):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);poly(c,[(0,0),(-34,-20),(-34,20)],col,3);poly(c,[(0,0),(34,-20),(34,20)],col,3);oval(c,0,0,8,9,col,3);c.restore()
def veilSB(c):
    p=spl([(300,948),(262,925),(205,950),(165,1040),(130,1180),(170,1200),(205,1100),(228,1000)],True); c.drawPath(p,paint(WHITE,1,True,.8)); c.drawPath(p,paint(INK,3)); line(c,[(240,945),(195,1040),(165,1170)],1.6); flower(c,272,938,1)
# ======== nền
def clouds(c,t,sp=1,a=1,y=0,low=True):
    """bầu trời ảnh 1, toạ độ màn hình"""
    for n,x,yy,s,v in(("C1",300,90,1.5,26),("C2",1500,150,1.7,44),("C3",900,255,1.6,34),("C5",150,330,1.7,40),("C6",1250,420,1.6,60)):
        X=(x-t*v*sp)%2700-400; D(c,n,(X,yy+y),s,a=a)
    if low:
        for i in range(3):
            w=1420; X=((i*w-t*95*sp)%(3*w))-w*.55; D(c,"CB",(X,985+y),2.0,a=a,flip=i%2==1)
def hills(c,x=0,y=0,a=1,t=0):
    for i,(n,px,py,s) in enumerate((("H3",250,760,2.1),("H2",900,735,2.1),("H3",1500,770,2.5),("H2",2000,760,2))): D(c,n,(px+x*(1+.1*i),py+y),s,a=a)
def ground(c,y,seed=1,a=1):
    line(c,[(-50,y+20),(400,y-12),(900,y+10),(1400,y-14),(1980,y+14)],5,a=a); hatch(c,0,y+40,1920,y+230,90,70,-18,2.4,seed,a*.55)
def peaks(c,pts,seed=1,fill=WHITE,a=1):
    for i,(x,y,w,h) in enumerate(pts):
        q=[(x-w,y),(x-w*.55,y-h*.45),(x-w*.3,y-h*.62),(x,y-h),(x+w*.22,y-h*.7),(x+w*.5,y-h*.5),(x+w,y)]
        poly(c,q,fill,0,a=a); line(c,q,5,jit=1.5,seed=i+seed,a=a); hatch(c,x+w*.08,y-h*.55,x+w*.5,y-h*.02,int(w/9),-w*.13,h*.16,2.6,seed+i,a*.8)
def rock(c,pts,seed=1,n=70):
    line(c,pts,7,fill=WHITE,closed=True,jit=1); xs=[p[0] for p in pts];ys=[p[1] for p in pts]; c.save(); c.clipPath(spl(pts,True),True); hatch(c,min(xs),min(ys),max(xs),max(ys),n,60,-44,2.6,seed,.7); c.restore()
def rabbit(c,x,y,s=1,fear=0,t=0):
    c.save();c.translate(x+fear*math.sin(t*60)*3,y);c.scale(s,s)
    oval(c,-16,-62+fear*16,10,34*(1-.3*fear),WHITE,4,rot=-8-fear*40);oval(c,16,-62+fear*16,10,34*(1-.3*fear),WHITE,4,rot=8+fear*40);oval(c,0,0,38,34,WHITE,4);oval(c,-13,-5,5+fear*3,6+fear*4,INK,0);oval(c,13,-5,5+fear*3,6+fear*4,INK,0);oval(c,-11,-8,2,2,WHITE,0);oval(c,15,-8,2,2,WHITE,0)
    line(c,[(-6,10),(0,13),(6,10)] if not fear else [(-7,16),(0,11),(7,16)],3); c.restore()
def snail(c,x,y,s=1,a=1):
    c.save();c.translate(x,y);c.scale(s,s);line(c,[(-60,30),(-50,8),(0,10),(50,6),(66,-18),(80,-14),(76,14),(50,32)],4,closed=True,fill=WHITE,a=a);oval(c,0,-16,38,36,WHITE,4,a=a);line(c,[(0,-16),(10,-22),(14,-8),(-4,0),(-18,-14),(-4,-34),(22,-28)],3,a=a);line(c,[(70,-16),(74,-38)],3,a=a);line(c,[(78,-14),(90,-34)],3,a=a);oval(c,74,-40,4,4,INK,0);oval(c,91,-36,4,4,INK,0);c.restore()
def streaks(c,t,n=26,ang=0,a=.7,w=4,seed=2):
    r=random.Random(seed+int(t*12)); c.save();c.translate(W/2,H/2);c.rotate(ang)
    for i in range(n): x=r.uniform(-1200,900);y=r.uniform(-800,800);l=r.uniform(150,600); c.drawLine(x,y,x+l,y+r.uniform(-4,4),paint(INK,r.uniform(1,w),a=a*r.uniform(.3,1)))
    c.restore()
def splat(c,x,y,s,u,seed=1,col=INK,n=46):
    n=int(n*2.2); r=random.Random(seed)
    for i in range(n):
        an=r.uniform(0,2*PI);d=r.uniform(.2,1)**.7*s*out(0,1,u);R=r.uniform(1.5,5.5)**1.45*(s/400)*(1-.4*u); px,py=x+d*math.cos(an),y+d*math.sin(an)+u*u*120; c.save();c.translate(px,py);c.rotate(math.degrees(an));c.drawOval(skia.Rect.MakeLTRB(-R*3.2,-R*.42,R*1.,R*.42),paint(col,1,True));c.restore()
def flash(c,u,col=(255,255,255)): dark(c,u,col)
# ======== CẢNH
def s01(c,t,d):  # bầu trời -> bố cục ảnh 1
    clouds(c,t,1.1,sm(0,2.5,t))
    e=io(8.0,10.8,t)
    bx=key(t,(0.5,-150),(3.2,760),(5.5,1180),(8.5,1100),(11,1420),(14,1500)); by=key(t,(.5,720),(2.2,330),(3.6,600),(5,300),(6.6,520),(9,540),(12,560))
    lo=sm(3.6,5.4,t); an=-26*math.sin(t*1.5)*(1-e)+360*io(4.3,5.6,t); sc=lp(1.3,1.55,e)
    fear=sm(10.8,11.4,t); bx+=fear*6*math.sin(t*50); bx+=900*sm(13.2,15,t)
    if 8<t: # bóng
        pass
    D(c,"BF",(bx,by),sc,-an*.999 if False else an,warp=flapB(t*(15+14*fear)))
    if t>12: streaks(c,t,10,0,.5*sm(12,13,t))
    ex=lp(-1400,0,e)+70*sm(12.8,15,t); 
    def eye(cc): pass
    D(c,"EH",(ex+560,620),1.95,1.5*math.sin(t*2)*e,piv=(450,430))
def s02(c,t,d):  # quắp - ảnh 1 dưới
    k=1+.05*t; sh=10*(1-sm(0,1,t))+4
    x0=lp(150,330,sm(.6,3.4,t)); w=lp(1100,820,sm(.6,3.4,t)); y=lp(710,820,sm(.6,3.4,t))
    with view(c,(x0,y,w),1.5*math.sin(t*9),sh):
        r=(860,1170)
        def W_(P):
            Q=P.copy(); m=ss(1-np.hypot(P[:,0]-905,P[:,1]-1150)/260); Q[:,0]+=m*7*math.sin(t*31); Q[:,1]+=m*8*math.sin(t*23); m=ss((820-P[:,0])/200)*ss((960-P[:,1])/100); Q[:,1]+=m*6*math.sin(t*12); Q[:,0]+=m*5*math.sin(t*9); return Q
        D(c,"EG",warp=W_,g=18)
    streaks(c,t,8,-30,.35)
    if t<.18: flash(c,1-t/.18,(0,0,0))
def s03(c,t,d):  # mổ -> sẹo
    sh=22*(1-sm(.25,1.2,t))*(t>.25)+2; rec=out(.25,.6,t)-.6*sm(.8,2,t)
    with view(c,(330,255,560),-7*rec,sh):
        D(c,"EH",(450-26*rec,430),1,0,piv=(450,430),deco=scarEH(out(.25,.5,t)) if t>.25 else None)
        if t<1.2: D(c,"BF",(key(t,(0,860),(.25,690),(.45,720),(1.2,930)),key(t,(0,500),(.25,478),(1.2,620))),.75,20,flip=True,warp=flapB(t*30))
        if t>.3: 
            if t<2.2: splat(c,615,480,150,sm(.28,2,t),3,RED,14)
        if t>.3: line(c,[(545,392),(600,408),(640,398)],10)  # nhắm mắt vì đau
    if .25<t<.37: flash(c,.9)
def s04(c,t,d):  # mất cánh - ảnh 2
    z=lp(1.,1.0,t); u=out(0,d,t)
    with view(c,lps((60,70,1080),(-20,40,1330),u),lp(-2,1,u),14*(1-sm(0,.7,t))):
        D(c,"EFB",(820+18*u,345-14*u),1,2*u,warp=flapE(1.2+t*1.4,.13))
        D(c,"BH",(340-45*u,530+18*u),1,-7*u)
        for i,(x,y,s) in enumerate(((560,300,.34),(640,430,.26),(480,240,.3),(700,560,.3),(590,640,.24))): feather(c,x-60*u+12*math.sin(t*2+i),y+120*u*(.6+i*.12),s,40*i+70*t*(1 if i%2 else -1))
        if t<2.4: splat(c,480,430,520,sm(0,2.4,t),5,INK,40)
    if t<.35: flash(c,1-t/.35)
    if t>d-.5: flash(c,sm(d-.5,d,t))
def s05(c,t,d):  # rơi - ảnh 3
    u=io(2.6,d,t); rx=lp(30,80,u); ry=lp(372,470,u)
    f=(t/2.8)**1.7 if t<2.8 else 1+(t-2.8)*.9
    with view(c,(rx,ry,lp(1262,1150,u)),0):
        for n in("CL","CR"): D(c,n,warp=None,at=None)
        for n in("H1","H2","H3"): D(c,n)
        y=440+f*330; D(c,"BD",(272,y-110*min(1,f)),1,2*math.sin(t*3),sy=.6+.4*min(1,f),piv=(272,740)); 
        D(c,"EL",(1100+4*math.sin(t*1.3),850),1,lp(5,0,sm(0,2.4,t)),piv=(1100,850))
        if 3<t: pass
    parts(c,t,4,"feather",3,sm(1,2,t),90,-20)
def s06(c,t,d):  # vệt sáng - ảnh 4 ô 1
    u=sm(0,d,t)
    with view(c,lps((60,150,590),(150,205,440),u)):
        D(c,"P1",boil=.35)
        light(c,145,230,120+6*math.sin(t*2),.5)
        feather(c,lp(210,390,u)+16*math.sin(t*2),lp(240,420,u),.16,40+40*math.sin(t*2))
def s07(c,t,d):  # chim nằm - ảnh 4 ô 2
    u=sm(0,d,t)
    with view(c,lps((705,178,575),(760,205,520),u),lp(-4,3,u)):
        D(c,"P2B",boil=.4); D(c,"BL",warp=lambda P:np.column_stack([P[:,0]+(P[:,0]-1000)*.012*math.sin(t*1.8)*ss(1-np.abs(P[:,1]-370)/130),P[:,1]]))
    parts(c,t,4,"leaf",4,.9*(1-sm(3,5,t)),110,40,1.5); parts(c,t,46,"snow",1,sm(1.6,4.5,t),80,20)
def eyes(c,x,y,s,a): 
    for k in(-1,1): poly(c,[(x+k*8*s,y+3*s),(x+k*30*s,y-9*s),(x+k*26*s,y+7*s),(x+k*14*s,y+9*s)],WHITE,a=a)
def s08(c,t,d):  # sói đến - ảnh 4 dưới
    w=io(2.4,6.2,t); z=sm(6.8,9.4,t)
    with view(c,lps((80,700,1180),(385,765,560),z)):
        ph=t*5*(w<1)*(w>0)
        s=lp(.45,1,w)
        rs=math.sin(t*22)*4*(1-sm(1.2,2.4,t))
        D(c,"BG4")
        D(c,"PR",warp=lambda P:np.column_stack([P[:,0]+(2*np.sin(t*1.7+P[:,1]*.01))*ss((1000-P[:,1])/250),P[:,1]]))
        if w>0:
            D(c,"WSH",a=sm(.75,1,w))
            D(c,"WF",(lp(770,640,w),lp(930,1092,w)),s,1.2*math.sin(ph),piv=(640,1092),warp=walkW(ph*1.2,26))
        if w<.5: 
            a=1-sm(.15,.5,w); poly(c,[(560,640),(980,640),(960,930),(600,920)],INK,a=.0)
            c.drawCircle(780,800,230,skia.Paint(Shader=skia.GradientShader.MakeRadial((780,800),230,[skia.ColorSetARGB(int(245*a*sm(.6,1.6,t)),18,16,15),skia.ColorSetARGB(int(225*a*sm(.6,1.6,t)),18,16,15),0x00121010],[0,.45,1]))); eyes(c,780,805,1.6,a*(1 if not 2<t<2.12 else 0)*sm(1,1.6,t))
        D(c,"PL",warp=lambda P:np.column_stack([P[:,0]+(rs+2*np.sin(t*1.5+P[:,1]*.01))*ss((930-P[:,1])/200),P[:,1]]))
        D(c,"B4")
    parts(c,t+5,60,"snow",1,1,80,20)
def jaws(c,o,tr=0):
    """nhìn từ trong miệng sói ra; o=độ mở 0..1"""
    g=lp(-40,560,o)+tr
    for sgn in(1,-1):
        c.save(); 
        if sgn<0: c.translate(W,H); c.scale(-1,-1)
        base=H/2-g; pts=[(-60,-700),(W+60,-700),(W+60,base-60)]; p=skia.Path(); p.moveTo(-60,-900);p.lineTo(W+60,-900);p.lineTo(W+60,base+40);p.quadTo(W/2,base-190,-60,base+40);p.close(); c.drawPath(p,paint(0xFF141115,1,True))
        for i,x in enumerate(np.linspace(40,W-40,13)):
            e=abs(x-W/2)/(W/2); y=base-75+115*e*e-10; h=(250 if i in(3,9) else 120+30*(i%2)); q=[(x-62,y-20),(x-30,y+h*.55),(x+4,y+h),(x+34,y+h*.5),(x+62,y-20)]; line(c,q,6,fill=WHITE,jit=1,seed=i); line(c,[(x+20,y),(x+22,y+h*.45)],3,seed=i+20)
        c.restore()
def birdview(c,t,z=0):
    with view(c,lps((760,200,480),(800,230,420),z)):
        D(c,"P2B",boil=.4,a=.8); D(c,"BL",warp=lambda P:np.column_stack([P[:,0]+(P[:,0]-1000)*.012*math.sin(t*1.8)*ss(1-np.abs(P[:,1]-370)/130),P[:,1]]))
    parts(c,t,46,"snow",1,1,80,20)
def s09(c,t,d):  # hàm sói -> đen
    birdview(c,t,sm(0,2,t)); jaws(c,key(t,(0,1.25),(.9,.72),(1.7,.66),(2.25,.05)),4*math.sin(t*40)*sm(.9,1.7,t))
    if t>2.1: dark(c,1,(12,10,13))
def s10(c,t,d):  # tỉnh - ảnh 5
    if t<5.2:
        u=sm(0,5,t)
        with view(c,lps((108,150,530),(112,195,505),u),1.5*math.sin(t*.8)):
            D(c,"BWB");D(c,"BWC"); blink=lambda P:P
            D(c,"BW",warp=lambda P:np.column_stack([P[:,0],P[:,1]+2.5*math.sin(t*2)*ss((500-P[:,1])/300)]))
            if (1.9<t<2.1) or 3.3<t<3.45: poly(c,[(300,305),(385,300),(392,350),(310,362)],WHITE); line(c,[(305,338),(345,343),(385,318)],6)
        o=key(t,(0,0.),(.8,0.),(1.5,.35),(1.8,.05),(2.0,.05),(2.8,1.3)); h=H*.62*o
        for s in(-1,1):
            p=skia.Path();p.moveTo(-10,H/2+s*(h*.25));p.quadTo(W/2,H/2+s*(h*1.35),W+10,H/2+s*(h*.25));p.lineTo(W+10,H/2+s*2000);p.lineTo(-10,H/2+s*2000);p.close(); c.drawPath(p,paint(0xFF0C0A0D,1,True))
    else:
        t-=5.2; u=sm(0,4,t)
        with view(c,lps((680,150,600),(730,150,540),u)):
            eff=max(0,math.sin(t*5.5))*(1-sm(2.1,2.5,t))
            def arm(P):
                w=ss((905-P[:,0])/60)*ss((P[:,1]-310)/50); Q=rotw(P,(915,370),-.13*eff,w); h=ss((340-P[:,1])/120); Q[:,1]+=h*9*sm(2.4,3.4,t); Q[:,0]-=h*6*sm(2.4,3.4,t); return Q
            D(c,"BS",warp=arm)
            if t>2.7: 
                k=(t-2.7)/1.3; oval(c,945-k*10,285+k*k*90,5,8,WHITE,2.5)
def caveset(c,t,drift=1):
    poly(c,[(1030,800),(1110,770),(1122,1195),(1050,1195)],INK); D(c,"CG",boil=.5)
def birdcave(c,x,t,look=0,deco=None,s=1): D(c,"SB",(x,1250),s,piv=(240,1250),warp=headSB(look,2*math.sin(t*2)),deco=deco)
def wolfcave(c,t,look=0,lean=0,deco=None,tail=0): D(c,"WS",warp=headWS(look,2.5*math.sin(t*1.6),lean,tail),deco=deco)
def berry(c,x,y,r=15,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);oval(c,0,0,r,r,RED,4);line(c,[(0,-r),(4,-r-12)],4);oval(c,-5,-5,3,3,WHITE,0);c.restore()
def s11(c,t,d):  # trong hang - ảnh 5
    u=sm(0,d,t)
    with view(c,lps((110,640,1100),(95,720,960),u)):
        caveset(c,t); fl=sm(.3,1,t)*(1-sm(2.5,4,t)); nod=.05*math.sin(t*4)*sm(3,3.5,t)*(1-sm(4.5,5,t))
        wolfcave(c,t,nod,0,tail=10*math.sin(t*6)*sm(7.5,8,t)+8)
        bu=out(4,6.4,t); birdcave(c,240-25*fl,t,-.16*fl+.10*sm(6.6,7,t)*(1-sm(8,8.5,t))+.0)
        if t>3.6: berry(c,lp(640,385,bu),1208+(8 if bu<1 else 6),15,-720*bu)
        if t>8.2: heart(c,300,900-30*(t-8.2),.9,sm(8.2,8.6,t)*(1-sm(9.6,10,t)))
def s12(c,t,d):  # bốn mùa
    bx=key(t,(0,265),(3,265),(4.2,400),(7.2,400),(8.4,520),(30,520))
    with view(c,lps((95,720,960),(180,745,960),sm(2,10,t))):
        caveset(c,t); wed=sm(8.6,9.2,t)*(1-sm(13,13.4,t)); 
        wl=lambda c:(line(c,[(790,930),(800,915),(815,930)],1,a=0), bow(c,838,905,.9*wed,-12)) if wed>0 else None
        wolfcave(c,t,.05*math.sin(t*1.5)+.04,26*sm(8,9,t),deco=wl,tail=9*math.sin(t*5)+8)
        birdcave(c,bx,t,.05*math.sin(t*1.7),deco=(veilSB if wed>.5 else None))
        if 9.4<t<13: 
            for i in range(4): k=((t-9.4)*.5+i*.25)%1; heart(c,620+30*math.sin(k*7+i),900-k*150,.6+.5*k,(1-k)*sm(9.4,9.9,t))
        if t>14.6: # em bé
            pop=out(14.6,15.1,t); by=1268-26*abs(math.sin(t*5))*(t>15.6); D(c,"SON",(640,by),.34*pop,3*math.sin(t*5),piv=(470,770),warp=flapS(t*16,.5*sm(15.3,15.8,t),-.5*(1-sm(15.1,15.8,t))),sy=1+.12*math.sin((t-14.6)*9)*(1-sm(14.6,16,t)),boil=.5)
            if t>16: heart(c,590,905-25*(t-16),1,sm(16,16.4,t)*(1-sm(17.4,18,t)))
    parts(c,t,30,"petal",1,1-sm(3.2,4,t),80,60,1.1)
    if 3.2<t<8: parts(c,t,26,"leaf",2,sm(3.2,4,t)*(1-sm(7.2,8,t)),110,50,1.1)
    if 7.6<t<13.6: parts(c,t,34,"petal",7,sm(8.4,9.2,t)*(1-sm(12.8,13.6,t)),120,20,1.2)
    parts(c,t,60,"snow",4,sm(13,14,t),80,-30,.9)
def s13(c,t,d):  # vẽ trên vách
    c.drawPaint(paint(0xFF2A2528,1,True)); light(c,1500,900,1300,.34+.04*math.sin(t*13)+.03*math.sin(t*23),(190,150,110))
    r=random.Random(4)
    for i in range(150): x,y=r.uniform(0,W),r.uniform(0,H); c.drawLine(x,y,x+r.uniform(-50,50),y+r.uniform(10,60),paint(0xFF0F0C0E,2.5,a=.55))
    z=sm(5,9,t); c.save(); c.translate(W/2,H/2); c.scale(1+.25*z,1+.25*z); c.translate(-W/2-60*z,-H/2+60*z)
    u=io(.4,3.4,t); c.save(); c.clipRect(skia.Rect.MakeLTRB(0,0,300+u*1150,H)); D(c,"EH",(830,400),1.55,piv=(470,430),chalk=True,boil=.9); c.restore()
    c.save(); c.translate(830,400); c.scale(1.55,1.55); c.translate(-470,-430)
    if t>4.4: scarEH(sm(4.4,5.6,t))(c)
    c.restore()
    c.restore()
    # mẹ vẽ, con xem
    hx=300+u*1150; D(c,"SB",(lp(330,560,sm(.4,3.4,t)),1120),1.25,piv=(240,1250),warp=headSB(-.05+.1*math.sin(t*3),3*math.sin(t*2)),mul=(.8,.7,.62))
    hop=12*abs(math.sin(t*6))*(t<1.5); D(c,"SON" if t<5 else "SONA" if t>6.2 else "SONS",(1480,1120-hop),.62,0,piv=(470,770),warp=flapS(t*3,.12,.35),mul=(.84,.74,.64),flip=True)
def house(c): D(c,"HO")
def s14(c,t,d):  # con biết bay - ảnh 6
    u=io(0,3.6,t); u2=io(8,d,t)
    with view(c,lps(lps((640,420,640),(20,190,1290),u),(-300,-100,1500),u2)):
        house(c); wave=lambda P:np.column_stack([P[:,0]+ss((640-P[:,1])/30)*0+np.where((P[:,0]<925)&(P[:,1]<650),7*math.sin(t*9)*ss((645-P[:,1])/40),0),P[:,1]])
        D(c,"GP",warp=wave)
        if t<3: x,y,s,a=key(t,(0,870.),(1.1,850.),(1.9,760.),(3,560.)),key(t,(0,800.),(1.1,790.),(1.5,735.),(2.2,1010.),(3,640.)),lp(.16,.5,sm(1.2,3,t)),key(t,(0,0.),(1.4,-10.),(2.1,40.),(3,-10.))
        else: x,y,s,a=key(t,(3,560.),(5,490.),(8,490.),(9.5,600.),(d,-900.)),key(t,(3,640.),(5,510.),(8,500.),(9.5,560.),(d,-200.)),key(t,(3,.5),(5,1.),(8,1.),(d,.8)),key(t,(3,-10.),(5,0.),(8,0.),(9.5,12.),(d,-22.))
        D(c,"SON",(x,y+12*math.sin(t*7+1)),s,a+2*math.sin(t*2),piv=(440,540),warp=flapS(t*7,.38,0))
    if t>2: parts(c,t,5,"petal",2,.8,60,80)
def beastbg(c,t,k=.0): hatch(c,0,0,W,420,110,160,-20,3,int(t*8),.5)
def s15(c,t,d):  # huyền thoại
    if t<4.6: # bầy sói đen
        dark(c,.16); peaks(c,[(300,760,500,420),(1500,770,620,520)],3); ground(c,800); parts(c,t,70,"snow",2,1,160,-400)
        ko=sm(2.2,2.6,t)
        for i,(x,s) in enumerate(((520,.95),(1000,1.15),(1500,.95))):
            kx=(x-800)*1.4*out(2.2,3.2,t); D(c,"WF",(x+kx,1010+20*math.sin(t*9+i)-260*math.sin(PI*sm(2.2,3.2,t))),s,(-1 if i==0 else 1)*200*out(2.2,3.4,t),piv=(680,1090),mul=(.24,.23,.26),warp=walkW(t*12+i,30),flip=i==2)
            if t<2.2:
                c.save();c.translate(x,1010+20*math.sin(t*9+i));c.scale(s*(-1 if i==2 else 1),s); eyes(c,-40,-240,1.25,1); c.restore()
        D(c,"SONA",(900,lp(-300,420,out(1.3,2.2,t))+14*math.sin(t*8)),1.15,key(t,(1.3,-20.),(2.2,14.),(3,0.)),piv=(440,540),warp=flapS(t*9,.4))
        if 2.15<t<2.3: flash(c,.95)
    elif t<9.4: # trăn
        t-=4.6; c.save(); c.translate(0,0); D(c,"PL",(260,260),1.6,flip=False); D(c,"PR",(1700,420),1.5); parts(c,t,90,"rain",3,1,1500,-250)
        fall=sm(2.9,4.2,t); pts=[]
        for i in range(26):
            q=i/25; x=lp(1750,720,q)+120*math.sin(q*7+t*2.3); y=lp(1020,300,q**1.5)+120*math.sin(q*9-t*3)*(1-q*.4)+fall*900*q; pts.append((x,y))
        line(c,pts,150,INK,jit=0); line(c,pts,136,WHITE,jit=0)
        for (x,y),(x2,y2) in zip(pts[1:-1:1],pts[2:]):
            a=math.atan2(y2-y,x2-x); nx,ny=-math.sin(a),math.cos(a); line(c,[(x+nx*62,y+ny*62),(x+nx*10+25*math.cos(a),y+ny*10+25*math.sin(a)),(x-nx*62,y-ny*62)],7,jit=1)
        hx,hy=pts[-1]; lung=90*max(0,math.sin(t*4)); c.save();c.translate(hx-lung,hy);c.rotate(-10+25*fall)
        line(c,[(70,-72),(-50,-88),(-190,-40),(-215,-4),(-90,-6),(-60,10),(-180,62),(-170,86),(-30,90),(70,72)],8,fill=WHITE,closed=False); poly(c,[(-205,-4),(-90,-6),(-60,10),(-170,62)],INK)
        poly(c,[(-175,-6),(-162,40),(-150,-6)],WHITE,3); oval(c,-70,-44,20,15,RED if False else WHITE,5); oval(c,-74,-44,5,13,INK,0); line(c,[(-100,-66),(-40,-58)],9); line(c,[(-100,28),(-200,30+10*math.sin(t*20)),(-240,14)],5,RED); c.restore()
        sx,sy=key(t,(0,2200.),(1,1330.),(2.2,1380.),(2.9,800.),(3.5,980.),(4.8,960.)),key(t,(0,100.),(1,330.),(2.2,260.),(2.9,300.),(3.5,420.),(4.8,430.))
        D(c,"SONA",(sx,sy),1.05,10*math.sin(t*3),piv=(440,540),warp=flapS(t*10,.42))
        if 2.85<t<3.0: flash(c,.95)
        c.restore()
    elif t<13.6: # quái thú bóng tối
        t-=9.4; c.drawPaint(paint(0xFF3A363A,1,True)); light(c,960,300,900,.75)
        r=2.0<t; rise=out(0,1.4,t); f=sm(2.1,3.4,t); c.save(); c.translate(0,lp(900,0,rise)+1000*f); pts=[]
        for i in range(41): 
            a=PI+PI*i/40; R=560+(46 if i%2 else -10)+12*math.sin(t*5+i*2); pts.append((960+R*1.25*math.cos(a),900+R*1.25*math.sin(a)))
        p=skia.Path(); p.addPoly([skia.Point(*q) for q in pts+[(1800,1500),(100,1500)]],True); c.drawPath(p,paint(0xFF0E0C0F,1,True))
        for s in(-1,1): poly(c,[(960+s*300,300),(960+s*560,40),(960+s*520,260),(960+s*420,420)],0xFF0E0C0F); eyes(c,960,440,6.5,.5 if s<0 else 1)
        for i in range(9): x=960+(i-4)*74; e=abs(i-4); poly(c,[(x-34,640-e*9),(x+34,640-e*9),(x,760-e*16)],WHITE)
        c.restore()
        D(c,"SONA",(lp(960,960,0),key(t,(0,1400.),(1.2,820.),(1.9,860.),(2.2,420.),(3,560.),(4.2,540.))),key(t,(0,.7),(1.2,.8),(2.2,1.1),(4.2,1.25)),6*math.sin(t*3),piv=(440,540),warp=flapS(t*10,.42))
        if 2.05<t<2.25: flash(c,1)
    else: # thỏ sợ bóng nó
        t-=13.6; hills(c,0,-120); ground(c,760); u=io(.8,3,t); flower(c,500,830,1.6); flower(c,1480,870,1.4)
        fear=sm(1.6,2.2,t)
        hide=sm(2.8,3.6,t)
        for i,(x,s) in enumerate(((800,1.5),(960,1.9),(1130,1.3))): rabbit(c,x,880+hide*230,s,fear,t+i)
        c.saveLayerAlpha(None,int(255*(.62))); D(c,"SON",(960,lp(1700,820,u)),2.1,0,piv=(440,540),mul=(0,0,0),warp=flapS(t*3,.2),sy=.55); c.restore()
        rock(c,[(-60,1150),(200,1010),(560,985),(1000,1010),(1500,980),(1990,1040),(1990,1150)],3,60)
def s16(c,t,d):  # trú mưa
    rn=1-sm(6,7.6,t); hills(c,0,-60,.8); dark(c,.20*rn)
    if rn>0: parts(c,t,130,"rain",2,rn,1500,-120)
    if rn<1: light(c,1750,330,500,.9*(1-rn)); [line(c,[(1750+150*math.cos(a),330+150*math.sin(a)),(1750+210*math.cos(a),330+210*math.sin(a))],4,a=1-rn) for a in np.linspace(.2,6.3,14)]; oval(c,1750,330,105,105,WHITE,6,a=1-rn)
    near=sm(3,4.6,t); um=sm(2.6,4.2,t)
    vx=lp(1330,1215,near); 
    D(c,"SONS" if t<5 else "SON",(660,lp(820,840,0)+4*math.sin(t*1.8)),1.12,lp(0,3,near),piv=(440,600),warp=flapS(t*1.5,.03,.55),flip=True)
    D(c,"EF",(vx,720+4*math.sin(t*1.6)),1.12,-3*near,piv=(900,360),warp=flapE(t*1.5,.03,lp(.95,-.30,um)),deco=vanD())
    if 4.4<t<6.8: k=sm(4.4,5.4,t); berry(c,lp(1130,800,k),800-90*math.sin(PI*k),22)
    rock(c,[(130,1180),(150,985),(420,930),(800,955),(1200,925),(1600,950),(1800,1010),(1850,1180)],7,80)
    if t>7.6: 
        for i in range(3): k=((t-7.6)*.4+i*.33)%1; heart(c,930+40*math.sin(k*6+i*2),620-k*220,1.5+k,(1-k)*sm(7.6,8.2,t))
def hench(c,x,y,s,t,flip=False,turn=0,i=0,a=1): D(c,"EF",(x,y+3*math.sin(t*1.4+i)),s,turn,piv=(900,606),warp=flapE(t,.0,1.0),mul=(.34,.32,.35),deco=tuxEF,flip=flip,a=a)
def s17(c,t,d):  # lãnh địa
    if t<8.6:
        c.drawPaint(paint(0xFF47414A,1,True)); z=io(0,8,t)
        p=skia.Path();p.moveTo(760,-20);p.lineTo(1160,-20);p.lineTo(1560,1100);p.lineTo(360,1100);p.close(); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,0),(0,1100)],[0xEEFFFFFF,0x66FFFFFF])))
        c.save(); k=1+.5*z; c.translate(960,560); c.scale(k,k); c.translate(-960,-560)
        hatch(c,0,0,500,1080,150,40,120,4,2,.8); hatch(c,1420,0,1920,1080,150,-40,120,4,3,.8)
        rock(c,[(700,780),(760,560),(830,400),(960,330),(1090,400),(1160,560),(1220,780)],4,80)
        # ông trùm
        D(c,"EF",(960,720),.72,piv=(900,606),warp=flapE(t,.01,.95),deco=lambda cc:(hatEF(cc)),flip=True); dark_=.0
        for q in range(5): kk=(t*.22+q*.2)%1; oval(c,1075+40*math.sin(kk*8)+kk*60,500-kk*260,14+40*kk,10+26*kk,None,3,a=(1-kk)*.8)
        rw=sm(5.6,6.2,t)*10
        for i in range(4):
            s=.55+.2*i; y=720+i*130; hench(c,960-(250+i*135),y,s,t,True,rw,i); hench(c,960+(250+i*135),y,s,t,False,-rw,i+3)
        c.restore(); k=sm(5.2,7.4,t); c.saveLayerAlpha(None,int(190*k)); D(c,"SON",(960,1090),lp(.8,1.25,k),0,piv=(440,620),mul=(0,0,0),warp=flapS(t*2,.05,-.05),sy=.62); c.restore(); nightlight(c,960,430,1250,.8)
    else: # cận cảnh ông trùm, sẹo khuất
        t-=8.6; c.drawPaint(paint(0xFF57505A,1,True)); light(c,1700,500,1000,.55)
        u=sm(0,7,t); X=lp(560,610,u); D(c,"EH",(X,600),2.05,0,piv=(480,430),mul=(.17,.16,.18)); c.save(); p=skia.Path(); p.addPoly([skia.Point(*q) for q in((X+390,500),(2000,300),(2000,900),(X+230,900))],True); c.clipPath(p,True); D(c,"EH",(X,600),2.05,0,piv=(480,430)); c.restore()
        c.save(); c.translate(X,600); c.scale(2.05,2.05); c.translate(-480,-430); hatEH(c); hatch(c,640,395,668,500,26,16,-10,2.5,3,.8)
        poly(c,[(566,398),(618,403),(612,414),(585,416)],WHITE,a=1 if not 3<t<3.15 else 0); oval(c,600,407,4,4,INK,0)
        cig=skia.Path(); line(c,[(735,462),(840,478)],15); line(c,[(737,462),(838,478)],9,WHITE); oval(c,842,478,6,7,RED if math.sin(t*3)>-.3 else 0xFF8A2A20,2); c.restore()
        for q in range(7): kk=(t*.25+q/7)%1; oval(c,1520+70*math.sin(kk*7)+kk*80,640-kk*560,16+70*kk,12+44*kk,None,4,a=(1-kk)*.9)
        if t>4: dark(c,0)
def s18(c,t,d):  # quyết đấu
    dark(c,.22); clouds(c,t,5,.9); parts(c,t,110,"rain",3,1,1700,-500)
    hit=[1.5,3.0,4.3,5.4]; sh=sum(max(0,1-(t-h)*3)*(t>=h) for h in hit)*26; r=random.Random(int(t*24)); c.save(); c.translate(r.uniform(-sh,sh),r.uniform(-sh,sh))
    spin=t*1.15; g=key(t,(0,1250.),(1.5,330.),(2.2,720.),(3,320.),(3.6,760.),(4.3,310.),(4.9,700.),(5.4,300.),(9,300.)); cx,cy=960,key(t,(0,520.),(5.4,520.),(d,1500.)); an=0 if t<1.5 else .42*math.sin((t-1.5)*1.7)
    sx,sy=cx-g*math.cos(an),cy-g*math.sin(an); ex,ey=cx+g*math.cos(an),cy+g*math.sin(an)
    rr=key(t,(0,0.),(5.4,0.),(d,60.))
    D(c,"EF",(ex,ey),1.1,-10*math.sin(t*5)+rr,piv=(900,330),warp=flapE(t*11,.5),deco=lambda cc:hatEF(cc),mul=(.8,.78,.8))
    D(c,"SONA",(sx,sy),1.1,12*math.sin(t*5)+rr,piv=(440,540),warp=flapS(t*12,.5),flip=False)
    for i,h in enumerate(hit):
        if 0<=t-h<.9: splat(c,cx,cy,520,(t-h)/.9,i+9,INK,34)
    c.restore(); streaks(c,t,22,math.degrees(an)+20,.6,7)
    for h in hit:
        if 0<=t-h<.09: flash(c,1)
    if 3.55<t<3.7 or 0.5<t<.6: flash(c,.8)
    parts(c,t,7,"feather",5,sm(1.5,2,t),300,-60,1)
def s19(c,t,d):  # lộ sẹo chữ V
    if t<5.2 or t>6.8:
        sk=sm(0,.5,t); c.drawPaint(paint(0xFFB9B2B4,1,True)); light(c,1200,200,1500,lp(.1,1,sm(1.4,2.6,t)))
        u=sm(0,5,t)
        with view(c,lps((230,230,720),(380,290,460),u),-9,8*(1-sm(0,.6,t))):
            ho=out(.6,2.2,t); 
            rock(c,[(100,590),(300,560),(600,548),(900,575),(1100,560),(1100,800),(100,800)],4,70)
            D(c,"EH",(450,430),1,piv=(450,430),warp=lambda P:np.column_stack([P[:,0],P[:,1]+1.6*math.sin(t*5)*ss((P[:,0]-200)/200)]),deco=scarEH())
            if t<2.4:
                D(c,"EH",(450,430),1,piv=(450,430),mul=(.17,.16,.18),a=1-sm(.7,1.7,t))
                c.save(); c.translate(-700*ho,-500*ho); c.rotate(-50*ho); hatEH(c); c.restore()
        if t>6.8: dark(c,.0)
    else: # khớp hình trên vách
        k=t-5.2; c.drawPaint(paint(0xFF2A2528,1,True)); light(c,1500,900,1300,.34,(190,150,110))
        with view(c,(390,294,450),-9): D(c,"EH",chalk=True); scarEH()(c)
        if k<.12: flash(c,1-k/.12)
def s20(c,t,d):  # giơ móng — bố cục cảnh 1 lặp lại
    sh=3*sm(2,4,t); u=sm(0,d,t)
    with view(c,lps((150,300,560),(255,385,270),u),3*u,sh):
        hatch(c,0,200,1000,900,120,-60,200,3,int(t*8),.35)
        D(c,"SONA",warp=flapS(2,.0,lp(.1,.5,u)))
        k=sm(d-1.6,d-.4,t)
        if k>0: oval(c,372,500,5,9*k,RED,0,a=0); line(c,[(355,505),(352,505+26*k)],3,a=k); oval(c,352,505+30*k,5,8,WHITE,2.5,a=k)
def claw(c,t,y,a=1,rot=0):
    """bàn chân vuốt của sói con, mực đậm"""
    c.save();c.translate(960,y);c.rotate(rot)
    line(c,[(-210,-900),(-190,-420),(-260,-180),(-250,-40),(-130,10),(0,24),(130,8),(250,-40),(262,-180),(190,-420),(215,-900)],9,fill=WHITE); 
    for i in range(4): x=-195+i*130; line(c,[(x-52,-70),(x-58,10),(x,52),(x+58,10),(x+52,-70)],9,fill=WHITE); line(c,[(x-26,36),(x-14,110),(x+8,178),(x+24,110),(x+30,34)],8,fill=INK); line(c,[(x-4,70),(x+4,130)],4,WHITE)
    hatch(c,-170,-880,170,-200,110,18,70,4,4,.8); c.restore()
def s21(c,t,d):  # móng dừng giữa không trung
    u=sm(0,1.2,t); c.drawPaint(paint(0xFFDAD5D2,1,True)); light(c,960,200,1400,.9)
    with view(c,(290,225,640),-9): 
        rock(c,[(100,590),(300,560),(600,548),(900,575),(1100,560),(1100,800),(100,800)],4,70); D(c,"EH",deco=scarEH()); 
        if t>1.4: poly(c,[(560,393),(645,396),(630,425),(570,425)],WHITE); line(c,[(548,396),(600,412),(640,402)],8)
    claw(c,t,key(t,(0,-250.),(1,150.),(1.5,20.),(1.9,330.),(2.1,305.),(9,308.))+5*math.sin(t*38)*sm(1.9,2.2,t),rot=-6)
    if t>d-1: dark(c,sm(d-1,d,t),(12,10,13))
def s22(c,t,d):  # hôm đó: hàm khép lại mà không cắn -> che tuyết
    if t<6:
        birdview(c,t,.3); o=key(t,(0,0.02),(1.2,.66),(2.0,.50),(2.9,.34),(3.9,.36),(5.6,1.5)); jaws(c,o,7*math.sin(t*34)*sm(1.6,2.4,t)*(1-sm(3.6,4.2,t)))
        if t<.6: dark(c,1-sm(0,.6,t),(12,10,13))
    elif t<11: # mặt sói hiền
        k=t-6; u=sm(0,5,k)
        with view(c,lps((385,760,560),(340,720,680),u)):
            D(c,"BG4",a=.7); D(c,"WSH"); D(c,"WFK",piv=(640,1092),warp=lambda P:np.column_stack([P[:,0]-6*math.sin(k*1.2)*ss((950-P[:,1])/200),P[:,1]+(14*sm(1.5,3,k)+2*math.sin(k*2))*ss((1000-P[:,1])/200)]))
            if 1.2<k<1.34: [line(c,[(x-16,850+4),(x,858),(x+14,850)],4) for x in(615,672)]
            D(c,"B4")
        parts(c,t,70,"snow",1,1,90,20)
    else: # ngồi che tuyết suốt đêm
        k=t-11; c.drawPaint(paint(0xFFB6B2BE,1,True)); light(c,860,640,1100,.75)
        with view(c,lps((290,690,1040),(330,735,970),sm(0,6,k))):
            hatch(c,300,1230,1400,1330,60,90,-6,2,3,.5)
            D(c,"WS",warp=headWS(-.20,2*math.sin(k*1.4),78),deco=None)
            sn=sm(.5,5,k)*26
            D(c,"BL",(668,1236),.44,-80,piv=(1000,400))
            [oval(c,x,1300+6*(i%2),150,10+sn*(.8+.3*(i%3)),WHITE,3) for i,x in enumerate(range(300,1400,190))]
        parts(c,t,110,"snow",1,1,110,-60,1.1); nightlight(c,900,620,1500,.55,(30,28,48))
def s23(c,t,d):  # "nhờ vậy mới có con": chuỗi ký ức
    a=t/d
    with view(c,lps((95,720,960),(230,770,900),io(0,d,t))):
        caveset(c,t); w=sm(1.8,2.6,t)*(1-sm(4,4.6,t)); wolfcave(c,t,.05,26*sm(1,2,t),deco=(lambda c:bow(c,838,905,.9*w,-12)) if w>0 else None,tail=9*math.sin(t*5)+8)
        birdcave(c,key(t,(0,265.),(2,520.)),t,.04*math.sin(t*2),deco=veilSB if w>.5 else None)
        if t>4.4: D(c,"SON",(640,1245-20*abs(math.sin(t*4))),.34*out(4.4,4.9,t),0,piv=(470,770),warp=flapS(t*14,.45),boil=.5)
    parts(c,t,34,"petal",7,.9*(1-sm(3.5,4.5,t)),90,30,1.1); light(c,960,540,1300,.35*(1-.5*a),(255,250,235))
def s24(c,t,d):  # hạ móng
    if t<4:
        c.drawPaint(paint(0xFFEFEBE6,1,True))
        with view(c,lps((290,225,640),(290,240,690),sm(0,4,t)),-9): 
            rock(c,[(100,590),(300,560),(600,548),(900,575),(1100,560),(1100,800),(100,800)],4,70); D(c,"EH",deco=scarEH())
            if t<2.6: poly(c,[(560,393),(645,396),(630,425),(570,425)],WHITE); line(c,[(548,396),(600,412),(640,402)],8)
            else: poly(c,[(545,380),(645,392),(632,432),(565,425)],WHITE); oval(c,602,408,22,19,WHITE,6); oval(c,606,408,7,8,INK,0); line(c,[(560,380),(600,368),(640,382)],6)
        claw(c,t,key(t,(0,308.),(.6,308.),(2.6,-260.),(9,-300.)),rot=-6+8*sm(.6,2.4,t))
    else:
        t-=4; clouds(c,t,.6); peaks(c,[(1450,1120,700,620),(500,1120,420,330)],5)
        u=io(.4,5,t); D(c,"EF",(1440,560),.62,4,piv=(900,606),warp=flapE(t,.02,.9),mul=(.8,.78,.8),deco=scarEF)
        D(c,"EF",(1700,760),.42,-4,piv=(900,606),warp=flapE(t,.02,.9),deco=vanD())
        D(c,"SONS",(lp(980,200,u),lp(470,230,u)+10*math.sin(t*5)),lp(.95,.3,u),-8,piv=(440,540),warp=flapS(t*5,.38))
def s25(c,t,d):  # đi bộ tạ lỗi
    if t<6.6: 
        clouds(c,t,.3,.7,0,False); peaks(c,[(1650,900,600,560)],3)
        p=[(-60,1120),(300,1000),(800,860),(1300,690),(1980,420),(1980,1200),(-60,1200)]; line(c,p,7,fill=WHITE,closed=False); hatch(c,0,1010,1920,1180,120,90,-34,3,2,.6)
        def gy(x): return float(np.interp(x,[-60,300,800,1300,1980],[1120,1000,860,690,420]))
        for i in range(6):
            x=lp(300,900,t/6.6)-i*215+(250 if i==0 else 120); st=abs(math.sin(t*4+i*1.3)); y=gy(x)+12-10*st
            if x>-150: 
                for q in range(10): 
                    fx=x-40-q*26
                    if i==0 and fx>-20 : c.drawLine(fx,gy(fx)+10,fx+9,gy(fx)+6,paint(INK,4,a=.7))
                D(c,"EF",(x,y),.62 if i==0 else .46,-16+5*math.sin(t*4+i*1.3),piv=(900,606),warp=flapE(t,0,1.0),mul=None if i==0 else (.34,.32,.35),deco=scarEF if i==0 else tuxEF,flip=True)
        parts(c,t,90,"snow",3,1,140,-220,1.1)
    else:
        t-=6.6; z=sm(0,3,t); z2=sm(6.4,8.6,t)
        with view(c,lps(lps((420,330,900),(520,440,620),z),(590,535,510),z2)):
            D(c,"HO",a=1)
            tch=sm(7.4,8.6,t); roll=sm(6.2,7.6,t); D(c,"GP",(955-60*roll,690),1,0,piv=(955,690),warp=lambda P:np.column_stack([P[:,0]-10*tch*ss((955-P[:,0])/30)*ss((P[:,1]-670)/15)*ss((740-P[:,1])/15),P[:,1]]))
            bw=io(1.2,2.8,t); ex=725+5*math.sin(t*20)*sm(8.6,9.2,t)*.4; D(c,"EF",(ex,815+6),.40,lp(0,34,bw),piv=(900,606),warp=flapE(t,.02,1.0),deco=scarEF,flip=True)
            line(c,[(470,830),(640,822),(800,826),(860,840)],2.5); hatch(c,480,835,830,850,24,26,-4,1.6,2,.6)
            fu=io(3.4,5.0,t)
            if t>3.2: feather(c,lp(700,828,fu),lp(690,812,fu)-60*math.sin(PI*fu),.20,lp(30,92,fu))
            if t>8.8: k=(t-8.8)%1.1; oval(c,783-k*4,735+k*70,2.6,4,WHITE,1.5)
            if t>9.4: heart(c,845,650-20*(t-9.4),.6,sm(9.4,9.9,t))
        parts(c,t,46,"snow",3,1-sm(6,9,t),80,-50,.9)
def gift(c,x,y,s=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);poly(c,[(-50,-34),(50,-34),(50,40),(-50,40)],RED,5);line(c,[(0,-34),(0,40)],9,WHITE);line(c,[(-50,0),(50,0)],9,WHITE);poly(c,[(0,-34),(-36,-66),(-40,-40)],RED,4);poly(c,[(0,-34),(36,-66),(40,-40)],RED,4);c.restore()
def s26(c,t,d):  # đoàn rước
    if t<5: 
        dark(c,.2*sm(0,2,t)); hills(c,0,120); r=random.Random(6)
        for i in range(26):
            z=r.uniform(.14,.55); x=r.uniform(-100,2020); y=lp(-500,r.uniform(80,720),out(0,3.6,t-r.uniform(0,1)))
            D(c,"EF",(x+60*math.sin(t+i),y),z*(1+.25*t/5),5*math.sin(t*2+i),piv=(900,330),warp=flapE(t*9+i,.45),mul=(.2,.19,.22),g=9,deco=tuxEF if z>.33 else None)
        k=sm(2.4,3.2,t); D(c,"GP",(960+4*math.sin(t*50)*k,1075),2.3,piv=(955,830))
    else:
        t-=5; hills(c,0,0); ground(c,880)
        for i,x in enumerate((260,560,1360,1660)):
            fy=out(0,.8,t-.1*i); hench(c,x,lp(300,960,fy),.95,t,x<960,6*math.sin(t*3+i)*(t>1),i)
            g=out(1.1,1.5,t-.15*i)
            if g>0: gift(c,x+(150 if x<960 else -150),930-40*math.sin(PI*g),1.25*g,4*math.sin(t*5+i))
        D(c,"GP",(960,1040-30*abs(math.sin(t*6))*(1.9<t<3.2)),1.9,piv=(955,830),warp=lambda P:np.column_stack([P[:,0]+np.where((P[:,0]<925)&(P[:,1]<650),6*math.sin(t*11)*(t>2)*ss((645-P[:,1])/40),0),P[:,1]]))
        if t>1.5: parts(c,t,40,"petal",3,sm(1.5,2,t),170,20,1.3)
def lantern(c,x,y,s=1,t=0,i=0):
    c.save();c.translate(x,y);c.rotate(5*math.sin(t*1.8+i));c.scale(s,s);line(c,[(0,-40),(0,0)],3);oval(c,0,34,34,32,RED,4);line(c,[(-14,4),(-20,34),(-14,64)],2);line(c,[(14,4),(20,34),(14,64)],2);line(c,[(0,66),(0,96)],4,RED);c.restore()
def valley(c,t,a=1):
    peaks(c,[(260,720,520,470),(1680,720,560,520),(960,700,420,260)],3); hills(c,0,40); ground(c,800)
    for k in range(2):
        y0=120+k*70; pts=[(x,y0+70*math.sin(PI*((x/960)%1))) for x in range(-20,1981,80)]; line(c,pts,3.5)
        for i,x in enumerate(range(120+k*120,1920,240)): lantern(c,x,y0+70*math.sin(PI*((x/960)%1))+38,.9,t,i+k)
def guestwolf(c,x,y,s,t,i,flip=False,mul=None): D(c,"WS",(x,y-16*abs(math.sin(t*4+i))),s,0,piv=(850,1275),warp=headWS(.06*math.sin(t*4+i),0,0,14*math.sin(t*6)),flip=flip,mul=mul,deco=lambda cc:bow(cc,838,905,.8,-12))
def couple(c,t,x=960,y=900,s=.85,near=1):
    D(c,"EF",(x+lp(520,215,near),y+6*math.sin(t*3)),s,-4,piv=(900,606),warp=flapE(t*3,.05,.85),deco=vanD(True))
    D(c,"SON",(x-lp(520,190,near),y+6*math.sin(t*3+1)),s,4,piv=(470,770),warp=flapS(t*3,.05,.35),deco=lambda cc:bow(cc,402,588,.95),flip=True)
def s27(c,t,d):  # đám cưới
    u=sm(0,d,t); c.save(); k=lp(1,1.12,u); c.translate(960,600);c.scale(k,k);c.translate(-960,-600)
    valley(c,t)
    guestwolf(c,210,1000,.62,t,0,True); guestwolf(c,430,1050,.5,t,1,True,(.72,.7,.72)); hench(c,1500,1000+10*math.sin(t*4),.62,t,False,6*math.sin(t*4),1); hench(c,1740,1040+10*math.sin(t*4+1),.72,t,False,6*math.sin(t*4+1),2)
    couple(c,t,960,930,.92,io(.6,3,t))
    if t>3.4:
        for i in range(5): q=((t-3.4)*.4+i*.2)%1; heart(c,960+70*math.sin(q*6+i*2),560-q*300,1.6+q,(1-q)*sm(3.4,4,t))
    for i,x in enumerate((90,1850)): rabbit(c,x,1010-14*abs(math.sin(t*5+i)),1.2)
    c.restore(); parts(c,t,70,"petal",2,1,140,20,1.3)
def s28(c,t,d):  # cái móng mở ra
    c.drawPaint(paint(WHITE,1,True)); peaks(c,[(260,560,520,420),(1680,560,560,460)],3,a=.5); ground(c,930)
    near=io(3.2,5.2,t); ris=sm(6.2,8,t)
    D(c,"EF",(1290,1000-500*ris),1.25,lp(22,0,ris),piv=(900,606),warp=flapE(t*lp(1,7,ris),lp(.02,.35,ris),1.0*(1-ris)),deco=lambda cc:(scarEF(cc),bow(cc,880,365,.8)))
    bx=lp(560,1010,near); 
    sc=1.0; look=.05*math.sin(t*2)-.25*sm(1,1.8,t)*(1-sm(2.4,3,t))
    D(c,"SB",(bx,lp(905,1000-40*abs(math.sin(t*6))*(0<near<1),sm(0,.35,near))-500*ris),.9,piv=(240,1250),warp=headSB(look,2*math.sin(t*2)),deco=lambda cc:flower(cc,262,935,1.1))
    # xe lăn bỏ lại phía sau: hai bánh
    for x in(470,650): oval(c,x,960,62,62,None,7); oval(c,x,960,8,8,INK,0); [line(c,[(x,960),(x+58*math.cos(a),960+58*math.sin(a))],2.5) for a in np.linspace(0,5.2,6)]
    line(c,[(400,740),(415,900),(690,900)],8); line(c,[(400,740),(355,728)],8)
    parts(c,t,30,"petal",2,1,100,20,1.5)
def s29(c,t,d):  # bầu trời của mẹ
    sky=sm(0,2.5,t); clouds(c,t,1.1*.9,1,lp(-500,0,sky)); light(c,1500,260,700,.5)
    x,y=lp(820,1010,sm(1,8,t)),lp(900,455,out(0,3,t))+22*math.sin(t*1.7)
    # bóng trên mây: chim nhỏ đủ hai cánh
    sh=sm(4.5,6.5,t); c.saveLayerAlpha(None,int(255*(.5*sh))); D(c,"BF",(x+90,930+10*math.sin(t*1.7)),3.2,0,mul=(0,0,0),warp=flapB(t*5,14),sy=.8); c.restore()
    for (n,xx,yy,ph,de,fl) in(("SON",lp(-500,330,out(2.2,5,t)),330,1,lambda cc:bow(cc,402,588,.95),True),("EF",lp(2500,1640,out(2.6,5.4,t)),330,2,vanD(True),False)):
        D(c,n,(xx,yy+18*math.sin(t*1.9+ph)),.62,4*math.sin(t+ph),piv=(440,540) if n=="SON" else (900,330),warp=(flapS if n=="SON" else flapE)(t*6+ph,.36),deco=de,flip=fl)
    bank=4*math.sin(t*1.1)
    c.save(); c.translate(x,y); c.rotate(bank); c.translate(-x,-y)
    D(c,"SB",(x+20,y-38),.68,8,piv=(240,1250),warp=headSB(-.18*sm(5,6,t),3*math.sin(t*5)),deco=lambda cc:flower(cc,262,935,1.1))
    D(c,"EF",(x,y),1.05,0,piv=(900,180),warp=flapE(t*5,.34),deco=lambda cc:(scarEF(cc),bow(cc,880,365,.8)))
    c.restore()
    parts(c,t,16,"petal",2,1-sm(3,6,t),-40,-160,1.1); parts(c,t,3,"feather",9,sm(6,8,t),40,-120,.9)
def group(c,t,still=0):
    valley(c,0 if still else t); q=0 if still else 1
    for i,x in enumerate((170,420,1500,1760)): hench(c,x,790,.6,t*q,x<960,0,i)
    guestwolf(c,250,1010,.72,0,0,True); guestwolf(c,1690,1010,.72,0,0,False,(.75,.73,.75))
    D(c,"EF",(1190,800),.86,2,piv=(900,606),warp=flapE(0,0,.95),deco=lambda cc:(hatEF(cc),scarEF(cc),bow(cc,880,365,.8)),mul=(.86,.84,.86))
    D(c,"EF",(1330,1000),.72,-6,piv=(900,606),warp=flapE(0,0,.95),deco=vanD(True))
    D(c,"SON",(560,990),.86,4,piv=(470,770),warp=flapS(0,0,.45),deco=lambda cc:bow(cc,402,588,.95),flip=True)
    D(c,"GP",(960,1030),1.75,piv=(955,830),deco=lambda cc:flower(cc,945,690,.35))
    rabbit(c,760,1030,.9); rabbit(c,1130,1030,.8)
def s30(c,t,d):  # tấm ảnh
    if t<3.6:
        group(c,t); parts(c,t,24,"petal",2,1,110,20,1.2); snail(c,lp(1560,1440,t/3.6),1045,1.1)
        if t>3.4: flash(c,sm(3.4,3.5,t))
    else:
        t-=3.6; c.drawPaint(paint(0xFF4A3F38,1,True)); hatch(c,0,0,W,H,150,300,4,2,5,.25)
        k=lp(.86,.77,out(0,5,t)); c.save(); c.translate(960,540); c.rotate(-3.2); c.scale(k,k); c.translate(-960,-540)
        c.drawRect(skia.Rect.MakeLTRB(-70+16,-70+20,W+70+16,H+150+20),skia.Paint(Color=0x66000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,24)))
        c.drawRect(skia.Rect.MakeLTRB(-70,-70,W+70,H+150),paint(0xFFF6F0E2,1,True)); c.save(); c.clipRect(skia.Rect.MakeWH(W,H)); c.drawPaint(paint(0xFFF3E2C0,1,True))
        group(c,0,1); c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(16,2),Alphaf=.8)); snail(c,1420,1045,1.1); c.restore()
        c.drawPaint(skia.Paint(Color=0xFFEBCB96,BlendMode=skia.BlendMode.kMultiply))
        c.drawCircle(1950,60,1000,skia.Paint(Shader=skia.GradientShader.MakeRadial((1950,60),1000,[0xCCFF8A3C,0x55FFB45A,0x00FFC878],[0,.45,1]),BlendMode=skia.BlendMode.kScreen))
        r=random.Random(3)
        for i in range(900): c.drawCircle(r.uniform(0,W),r.uniform(0,H),r.uniform(.6,1.8),paint(INK if i%2 else WHITE,1,True,.28))
        for i in range(5): x=r.uniform(0,W); c.drawLine(x,0,x+r.uniform(-10,10),H,paint(WHITE,1.3,a=.35))
        c.restore(); c.restore()
        if t<.9: flash(c,1-sm(0,.9,t))
        dark(c,sm(d-3.6-1.6,d-3.6-.2,t),(0,0,0))
# (hàm, độ dài, kiểu chuyển VÀO cảnh, thời gian gối)
SC=[(s01,15.,"cut",0),(s02,3.6,"cut",0),(s03,2.4,"cut",0),(s04,4.6,"cut",0),(s05,6.2,"fade",.8),(s06,5.,"ink",1.2),(s07,6.,"fade",1.2),(s08,10.2,"ink",1.2),(s09,4.,"cut",0),(s10,9.4,"cut",0),(s11,11.,"fade",1.2),(s12,19.,"fade",1.2),(s13,10.,"ink",1.3),(s14,13.,"ink",1.3),(s15,18.,"ink",1.),(s16,12.,"fade",1.2),(s17,15.,"ink",1.4),(s18,7.,"ink",.6),(s19,8.6,"fade",.5),(s20,5.2,"cut",0),(s21,5.4,"cut",0),(s22,18.,"cut",0),(s23,8.,"fade",1.5),(s24,9.6,"fade",1.2),(s25,18.,"fade",1.2),(s26,10.,"ink",1.2),(s27,10.,"fade",1.),(s28,8.,"fade",1.),(s29,13.,"fade",1.2),(s30,13.,"fade",1.2)]
ST=[];_t=0
for f,d,tr,o in SC: _t-=o; ST.append(_t); _t+=d
TOTAL=_t
def one(i,g):
    T[0]=g; s=skia.Surface(W,H); c=s.getCanvas(); c.clear(WHITE); SC[i][0](c,g-ST[i],SC[i][1]); return s.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]
def frame(g):
    act=[i for i in range(len(SC)) if ST[i]<=g<ST[i]+SC[i][1]] or [len(SC)-1]; a=one(act[0],g)
    if len(act)>1:
        b=one(act[1],g); u=(g-ST[act[1]])/SC[act[1]][3]
        if SC[act[1]][2]=="ink":
            m=np.clip((u*1.16-.08-NZ)/.035+.5,0,1)[...,None]; e=np.clip(1-np.abs(u*1.16-.08-NZ)/.05,0,1)[...,None]*min(1,4*u*(1-u)+.0)
            a=a*(1-m)+b*m; a=a*(1-e*.9)+16*e*.9
        else: u=u*u*(3-2*u); a=a*(1-u)+b*u
    r=np.asarray(a,np.float32)*PAPER/255.
    return np.clip(r,0,255).astype(np.uint8)
if __name__=="__main__":
    if sys.argv[1]=="sheet":
        ims=[]
        for a in sys.argv[3:]:
            i,t=a.split(":"); im=cv2.resize(frame(ST[int(i)-1]+float(t)),(640,360),interpolation=cv2.INTER_AREA); im=np.ascontiguousarray(im); cv2.putText(im,a,(8,24),0,.7,(220,0,0),2); ims.append(im)
        while len(ims)%3: ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[j:j+3]) for j in range(0,len(ims),3)])[...,::-1])
    elif sys.argv[1]=="info": print(TOTAL,[round(x,2) for x in ST])
    else:
        import subprocess; a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -threads 1 {o}".split(),stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(frame(n/FPS).tobytes())
        p.stdin.close(); p.wait()
