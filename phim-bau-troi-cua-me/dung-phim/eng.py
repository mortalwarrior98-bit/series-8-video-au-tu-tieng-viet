import skia,numpy as np,pickle,math,random,cv2
W,H,FPS=1920,1080,24
S={}
for n,(im,o,k) in pickle.load(open("sprites.pkl","rb")).items():
    rgba=cv2.cvtColor(im,cv2.COLOR_BGRA2RGBA); img=skia.Image.fromarray(np.ascontiguousarray(rgba),colorType=skia.kRGBA_8888_ColorType,alphaType=skia.AlphaType.kUnpremul_AlphaType,copy=True).withDefaultMipmaps()
    S[n]=(img,o,k,im.shape[1]/k,im.shape[0]/k)
SMP=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def sm(a,b,x): 
    x=cl((x-a)/(b-a)); return x*x*(3-2*x)
def io(a,b,x): 
    x=cl((x-a)/(b-a)); return x*x*x*(x*(6*x-15)+10)
def out(a,b,x): x=cl((x-a)/(b-a)); return 1-(1-x)**3
def lp(a,b,u): return a+(b-a)*u
def lps(a,b,u): return tuple(lp(x,y,u) for x,y in zip(a,b))
def key(t,*ks):
    for (a,va),(b,vb) in zip(ks,ks[1:]):
        if t<b: return lps(va,vb,sm(a,b,t)) if isinstance(va,tuple) else lp(va,vb,sm(a,b,t))
    return ks[-1][1]
T=[0.]  # thời gian toàn cục cho độ rung nét
INK=0xFF12100F; RED=0xFFC4201C; WHITE=0xFFFFFFFF
def cm(mul=None,chalk=False,add=0):
    if chalk: return skia.ColorFilters.Matrix([0,0,0,0,.97, 0,0,0,0,.94, 0,0,0,0,.86, -1,0,0,1,0])
    r,g,b=mul; return skia.ColorFilters.Matrix([r,0,0,0,add,0,g,0,0,add,0,0,b,0,add,0,0,0,1,0])
def D(c,n,at=None,s=1.,rot=0.,flip=False,piv=None,warp=None,a=1.,mul=None,chalk=False,deco=None,under=None,boil=.7,g=14,sx=1.,sy=1.):
    """at: vị trí mà điểm piv (toạ độ tranh gốc) được đặt tới. None = giữ nguyên toạ độ gốc."""
    if a<=0: return
    img,(ox,oy),k,w,h=S[n]
    if piv is None: piv=(ox+w/2,oy+h/2)
    c.save()
    if at is None: at=piv
    c.translate(*at); c.rotate(rot); c.scale(-s*sx if flip else s*sx,s*sy); c.translate(-piv[0],-piv[1])
    if under: under(c)
    gx=np.linspace(0,w,g+1); gy=np.linspace(0,h,g+1); X,Y=np.meshgrid(gx,gy); X=X.ravel();Y=Y.ravel()
    tx=np.column_stack([X*k,Y*k]); P=np.column_stack([X+ox,Y+oy]).astype(float)
    if warp: P=warp(P)
    b=int(T[0]*7); r=np.random.RandomState(b*131+len(n)*7); ph=r.rand(4)*6.28; am=boil/max(s,.35)*.8
    P=P+am*np.column_stack([np.sin(P[:,1]*.045+ph[0])+.6*np.sin(P[:,0]*.08+ph[1]),np.sin(P[:,0]*.045+ph[2])+.6*np.sin(P[:,1]*.08+ph[3])])
    p=skia.Paint(AntiAlias=True,Shader=img.makeShader(skia.TileMode.kDecal,skia.TileMode.kDecal,SMP),Alphaf=a)
    if mul is not None or chalk: p.setColorFilter(cm(mul,chalk))
    N=g+1; I=np.arange(N*N).reshape(N,N); q=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).ravel().tolist()
    v=skia.Vertices(skia.Vertices.kTriangles_VertexMode,[skia.Point(*z) for z in P.tolist()],[skia.Point(*z) for z in tx.tolist()],None,q)
    c.drawVertices(v,p,skia.BlendMode.kDstIn if False else skia.BlendMode.kSrcOver) if False else c.drawVertices(v,p)
    if deco: deco(c)
    c.restore()
class view:
    """Khung máy quay: (x,y,rộng) trong toạ độ tranh gốc."""
    def __init__(s,c,r,rot=0,shake=0): s.c=c;s.r=r;s.rot=rot;s.sh=shake
    def __enter__(s):
        x,y,w=s.r; k=W/w; s.c.save(); rr=random.Random(int(T[0]*24)) 
        s.c.translate(W/2+rr.uniform(-1,1)*s.sh,H/2+rr.uniform(-1,1)*s.sh); s.c.rotate(s.rot); s.c.scale(k,k); s.c.translate(-x-w/2,-y-w*9/32); return s.c
    def __exit__(s,*a): s.c.restore()
# ---- uốn
def rotw(P,piv,ang,w):
    d=P-np.array(piv); a=ang*w; c,s=np.cos(a),np.sin(a); Q=np.column_stack([d[:,0]*c-d[:,1]*s,d[:,0]*s+d[:,1]*c])+np.array(piv); return Q
def ss(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def flapS(ph,A=.45,base=0,bob=0):
    def f(P):
        x,y=P[:,0],P[:,1]
        d=(300-x)*.6+(400-y)*.8; w=ss((d+25)/90); r=np.hypot(x-390,y-360); Q=rotw(P,(390,360),-(base+A*np.sin(ph-r*.0045)),w)
        d=(x-500)*.5+(430-y)*.85; w2=ss((d-10)/120); r=np.hypot(x-492,y-395); Q2=rotw(P,(492,395),base+A*np.sin(ph-r*.0032),w2)*1.
        sel=(x>455)[:,None]; Q=np.where(sel,Q2,Q)
        leg=ss((y-630)/100); Q[:,0]+=leg*9*np.sin(ph-1.2)
        return Q
    return f
def flapE(ph,A=.4,base=0,head=0):
    def f(P):
        x,y=P[:,0],P[:,1]; w=ss((800-x)/170)*ss((430-y)/60); r=np.hypot(x-800,y-210)
        Q=rotw(P,(800,210),-(base+A*np.sin(ph-r*.0035)),w)
        w2=ss((x-1060)/110); r=np.hypot(x-1070,y-200); Q2=rotw(P,(1070,190),base+A*np.sin(ph-r*.004),w2); Q=np.where((x>1000)[:,None],Q2,Q)
        return Q
    return f
def flapB(ph,A=16):
    def f(P):
        x=P[:,0]; Q=P.copy(); Q[:,1]+=A*np.sin(ph)*((x-1015)/100)**2-A*.4*np.sin(ph); return Q
    return f
def headSB(a,br=0):
    def f(P):
        w=ss((1075-P[:,1])/70); Q=rotw(P,(250,1060),a,w); Q[:,1]+=br*ss((1250-P[:,1])/250); return Q
    return f
def headWS(a,br=0,lean=0,tail=0):
    def f(P):
        x,y=P[:,0],P[:,1]; w=ss((930-y)/120)*ss((1080-x)/60+.3); Q=rotw(P,(985,900),a,w); l=ss((1200-y)/450); Q[:,0]-=lean*l; Q[:,1]+=br*l
        tw=ss((x-1000)/120)*ss((y-1180)/40); Q=np.column_stack([Q[:,0],Q[:,1]-tail*tw]); return Q
    return f
def walkW(ph,A=14):
    def f(P):
        x,y=P[:,0],P[:,1]; Q=P.copy(); fl=ss((y-930)/120)
        l1=(x<690)&(y>1020-(x-600)*.2); 
        Q[:,1]-=fl*A*np.sin(ph)*np.where(x<700,1,-1)*ss(np.abs(x-700)/40); h=ss((950-y)/150)*ss((760-x)/120); Q[:,1]+=5*np.sin(ph*2)*h; Q[:,0]+=4*np.sin(ph)*h; return Q
    return f
def leanfn(py,amt):
    def f(P): Q=P.copy(); Q[:,0]+=amt*np.clip((py-P[:,1])/300,0,2)**1.3; return Q
    return f
# ---- nét vẽ
def paint(col=INK,w=4,fill=False,a=None):
    p=skia.Paint(AntiAlias=True,Color=col,StrokeWidth=w,Style=skia.Paint.kFill_Style if fill else skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
    if a is not None: p.setAlphaf(a)
    return p
def spl(pts,closed=False,jit=0,seed=0):
    r=random.Random(seed*977+int(T[0]*7)); q=[(x+r.uniform(-jit,jit),y+r.uniform(-jit,jit)) for x,y in pts]; n=len(q); p=skia.Path(); p.moveTo(*q[0])
    g=(lambda i:q[i%n]) if closed else (lambda i:q[max(0,min(n-1,i))])
    for i in range(n if closed else n-1):
        a,b,cc,d=g(i-1),g(i),g(i+1),g(i+2); p.cubicTo(b[0]+(cc[0]-a[0])/6,b[1]+(cc[1]-a[1])/6,cc[0]-(d[0]-b[0])/6,cc[1]-(d[1]-b[1])/6,*cc)
    if closed: p.close()
    return p
def part(path,u):
    if u>=1: return path
    m=skia.PathMeasure(path,False); q=skia.Path(); m.getSegment(0,m.getLength()*max(u,0.001),q,True); return q
def line(c,pts,w=4,col=INK,u=1,closed=False,fill=None,jit=.8,seed=0,a=None):
    p=spl(pts,closed,jit,seed)
    if fill is not None: c.drawPath(p,paint(fill,1,True,a))
    if w: c.drawPath(part(p,u),paint(col,w,a=a))
def poly(c,pts,fill=INK,w=0,col=INK,a=None):
    p=skia.Path(); p.addPoly([skia.Point(*q) for q in pts],True)
    if fill is not None: c.drawPath(p,paint(fill,1,True,a))
    if w: c.drawPath(p,paint(col,w,a=a))
def hatch(c,x0,y0,x1,y1,n,dx,dy,w=2,seed=1,a=.8,col=INK):
    r=random.Random(seed); b=random.Random(seed+int(T[0]*7)); p=skia.Path()
    for i in range(n):
        x=r.uniform(x0,x1);y=r.uniform(y0,y1);k=r.uniform(.5,1); p.moveTo(x+b.uniform(-1,1),y); p.lineTo(x+dx*k,y+dy*k+b.uniform(-1,1))
    c.drawPath(p,paint(col,w,a=a))
def oval(c,x,y,rx,ry,fill=WHITE,w=4,col=INK,rot=0,a=None):
    c.save(); c.translate(x,y); c.rotate(rot); R=skia.Rect.MakeLTRB(-rx,-ry,rx,ry)
    if fill is not None: c.drawOval(R,paint(fill,1,True,a))
    if w: c.drawOval(R,paint(col,w,a=a))
    c.restore()
def dark(c,a,col=(18,16,20)): 
    if a>0: c.drawPaint(skia.Paint(Color=skia.ColorSetARGB(int(cl(a)*255),*col)))
def light(c,x,y,r,a=1,col=(255,255,255)):
    p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x,y),r,[skia.ColorSetARGB(int(255*cl(a)),*col),skia.ColorSetARGB(0,*col)])); c.drawCircle(x,y,r,p)
def nightlight(c,x,y,r,a=.85,col=(16,14,20)):
    """tối toàn khung trừ vùng sáng quanh (x,y)"""
    p=skia.Paint(Shader=skia.GradientShader.MakeRadial((x,y),r,[skia.ColorSetARGB(0,*col),skia.ColorSetARGB(int(a*120),*col),skia.ColorSetARGB(int(a*255),*col)],[0.25,.6,1.])); c.drawPaint(p)
# ---- hạt
def parts(c,t,n,kind,seed=0,a=1.,vy=90,vx=30,size=1.,box=(0,0,W,H)):
    r=random.Random(seed+5); x0,y0,x1,y1=box
    for i in range(n):
        z=r.uniform(.5,1.4); px=r.uniform(0,1);py=r.uniform(0,1);ph=r.uniform(0,6.28)
        y=y0-60+((py*(y1-y0+120)+t*vy*z)%(y1-y0+120)); x=x0-60+((px*(x1-x0+120)+t*vx*z+40*math.sin(t*1.1+ph)*(kind!="rain"))%(x1-x0+120)); s=z*size
        if kind=="snow": c.drawCircle(x,y,9*s,paint(WHITE,1,True,a)); c.drawCircle(x,y,9*s,paint(INK,1.8,a=a*.75))
        elif kind=="rain":
            p=skia.Path();p.moveTo(x,y);p.lineTo(x-vx*.03*z,y-vy*.03*z);c.drawPath(p,paint(INK,2.2,a=a*.6))
        else:
            c.save();c.translate(x,y);c.rotate(math.degrees(ph+t*z*1.3));c.scale(s,s*(.35+.65*abs(math.sin(t*1.5+ph))))
            p=skia.Path()
            if kind=="petal": p.moveTo(0,-13);p.cubicTo(13,-9,10,10,0,13);p.cubicTo(-10,10,-13,-9,0,-13); c.drawPath(p,paint(RED if i%3 else WHITE,1,True,a)); c.drawPath(p,paint(INK,2,a=a))
            elif kind=="leaf": p.moveTo(0,-22);p.cubicTo(15,-8,12,12,0,20);p.cubicTo(-12,12,-15,-8,0,-22);p.moveTo(0,-22);p.lineTo(0,28); c.drawPath(p,paint(WHITE,1,True,a)); c.drawPath(p,paint(INK,2.4,a=a))
            elif kind=="feather": feather(c,0,0,.5,0,a)
            c.restore()
def feather(c,x,y,s=1,rot=0,a=1.):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    p=spl([(0,-120),(26,-70),(30,0),(18,70),(0,95),(-16,70),(-28,0),(-22,-70)],True); c.drawPath(p,paint(WHITE,1,True,a)); c.drawPath(p,paint(INK,4,a=a))
    q=skia.Path();q.moveTo(0,-118);q.quadTo(6,0,0,150)
    for i in range(-5,5): q.moveTo(2,i*16+20);q.lineTo(22,i*16-4);q.moveTo(2,i*16+20);q.lineTo(-20,i*16)
    c.drawPath(q,paint(INK,2.5,a=a)); c.restore()
def heart(c,x,y,s,a=1):
    c.save();c.translate(x,y);c.scale(s,s);p=skia.Path();p.moveTo(0,14);p.cubicTo(-30,-8,-14,-28,0,-12);p.cubicTo(14,-28,30,-8,0,14);c.drawPath(p,paint(RED,1,True,a));c.drawPath(p,paint(INK,2.5,a=a));c.restore()
# ---- giấy
def mkpaper():
    r=np.random.RandomState(3); n=cv2.GaussianBlur(r.randn(H,W).astype(np.float32),(0,0),1.3); n2=cv2.GaussianBlur(r.randn(H,W).astype(np.float32),(0,0),60)
    e=(n-np.roll(n,(1,1),(0,1))); e/=e.std(); n2/=n2.std()
    yy,xx=np.mgrid[0:H,0:W]; v=1-.17*(((xx/W-.5)*2)**2+((yy/H-.5)*2)**2)**1.3*.6
    L=(1+e*.018+n2*.012)*v; return np.clip(L[...,None]*np.array([229,222,203.]),0,255).astype(np.uint8)
PAPER=mkpaper()
def noise():
    r=np.random.RandomState(8); a=sum(cv2.GaussianBlur(r.randn(H//2,W//2).astype(np.float32),(0,0),s)*s*w for s,w in((70,1.),(22,.5),(6,.22),(1.5,.1)))
    a=a.ravel(); o=np.argsort(np.argsort(a)); return cv2.resize((o/len(a)).reshape(H//2,W//2).astype(np.float32),(W,H))
NZ=noise()
