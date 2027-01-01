import mido,math,subprocess,numpy as np,random
from film import ST,TOTAL
S=[None]+ST; ev=[]; ch={}
def inst(p,pan=64,vol=100):
    if p not in ch:
        k=len(ch); k=k+1 if k>=9 else k; ch[p]=k; ev.append((0,mido.Message("program_change",channel=k,program=p))); ev.append((0,mido.Message("control_change",channel=k,control=91,value=75))); ev.append((0,mido.Message("control_change",channel=k,control=10,value=pan)))
    return ch[p]
def N(p,t,d,n,v=70):
    k=inst(p); v=int(max(1,min(127,v))); ev.append((t,mido.Message("note_on",channel=k,note=int(n),velocity=v))); ev.append((t+d,mido.Message("note_off",channel=k,note=int(n),velocity=0)))
PI,VN,VC,CB,FL,HP,CL,MB,CH,TK,TP,PZ,AC,GT=0,48,42,43,73,46,71,10,52,116,47,45,21,24
# giai điệu chính, nhịp 3/4, Rê trưởng
M=[[(0,2,78),(2,1,81)],[(0,2,76),(2,1,73)],[(0,1,74),(1,1,76),(2,1,78)],[(0,3,69)],[(0,1,71),(1,1,74),(2,1,79)],[(0,2,78),(2,1,74)],[(0,1,76),(1,1,79),(2,1,73)],[(0,3,74)]]
C=[(50,57,62,66),(49,57,61,64),(47,54,59,62),(54,57,61,66),(43,55,59,62),(54,57,62,66),(52,55,59,64),(50,57,62,66)]
MIN={78:77,73:72,66:65,54:53,61:60,49:48,71:70,59:58,47:46,76:76}
def mi(n,on):  # đổi sang Rê thứ
    if not on: return n
    return n-1 if n%12 in(6,1,11) else n
def theme(t,bpm,lead=(PI,),acc="arp",bars=range(8),v=70,minor=False,tr=0,pad=None,oct=0,lv=8):
    b=60/bpm
    for i,k in enumerate(bars):
        T=t+i*3*b; c=[mi(x,minor)+tr for x in C[k%8]]
        for (o,d,n) in M[k%8]:
            for L in lead: N(L,T+o*b+random.uniform(0,.012),d*b*.98,mi(n,minor)+tr+oct,v+lv)
        if acc=="arp":
            for j,x in enumerate((c[0],c[1],c[2],c[3],c[2],c[1])): N(HP if HP in lead or lead[0]!=PI else PI,T+j*b/2,b*1.2,x,v-20+(6 if j==0 else 0))
        elif acc=="soft": N(PI,T,b*3,c[0],v-22); N(PI,T+b,b*2,c[2],v-28); N(PI,T+2*b,b,c[3],v-28)
        elif acc=="waltz": N(CB,T,b*.9,c[0]-(12 if c[0]>47 else 0)+0,v); [N(PZ,T+q*b,b*.5,x,v-8) for q in(1,2) for x in c[1:]]
        if pad: [N(pad,T,b*3.05,x,v-18) for x in c]
    return t+len(list(bars))*3*b
def pad(t,d,ns,v=50,p=VN): [N(p,t,d,x,v) for x in ns]
def drum(t,v=100,p=TK,n=45): N(p,t,1.2,n,v)
random.seed(1)
# HỒI MỘT
theme(.4,150,(FL,),"arp",range(6),66); pad(7.6,4,(38,45,50),48); pad(10.6,4.4,(38,39,45,50,51),72); [N(TP,11+i*.14,.2,38,30+i*2.6) for i in range(28)]
t=S[2]; drum(t,120); drum(t,120,TP,38); pad(t,3.5,(38,50,56,57,62),95); [drum(t+.45*i,80+6*i) for i in range(1,8)]; drum(S[3]+.25,127); pad(S[3]+.25,1.8,(37,49,55,61,67),105); drum(S[4],127); drum(S[4],127,TP,33); N(PI,S[4],5,26,110)
pad(S[4]+1.5,3.6,(74,81),26,CH); [N(VN,S[5]+i*.55,.7,n,52-i*2) for i,n in enumerate((81,80,77,76,74,72,70,69,65,62))]; N(PI,S[6]+.8,5,50,60);N(PI,S[6]+2.3,4,69,50);N(PI,S[6]+3.8,4,65,46)
theme(S[7]+.5,84,(PI,),"none",[0,1],50,True); pad(S[7]+1,5,(50,57),30)
pad(S[8]+.8,9,(38,45),52,VC); [N(PZ,S[8]+3+i*.62,.3,(38,41)[i%2],60+i*4) for i in range(11)]; pad(S[8]+6,3.2,(50,51,56),60); pad(S[9],2.1,(38,50,51,56,57,62,63),88); [N(TP,S[9]+i*.09,.15,38,40+i*3) for i in range(23)]; drum(S[9]+2.15,110,TP,33)
N(PI,S[10]+1.4,3,69,48);N(PI,S[10]+2.9,3,74,48);N(PI,S[10]+4.2,2,72,46); N(VC,S[10]+5.2,1.9,57,58);N(VC,S[10]+7.1,2.3,53,56)
theme(S[11]+.6,92,(PI,),"soft",[0,1,2,3,4],60,pad=None); pad(S[11]+5,5.5,(50,57,62),34)
e=theme(S[12]+.2,106,(PI,),"arp",range(4),66); e=theme(e,106,(FL,PI),"arp",[4,5,6,7],70,pad=VN); theme(e,112,(MB,FL),"arp",[0,1,7],72,pad=VN)
theme(S[13]+.6,88,(MB,),"none",[0,1,2,3],66,True); pad(S[13]+1,8.6,(38,45,53),38); N(VC,S[13]+4.4,2.6,50,72); N(VC,S[13]+5,2,51,60)
e=theme(S[14]+.6,126,(VN,FL),"arp",range(8),84,pad=VN); N(HP,e,2,86,70)
# HỒI HAI
t=S[15]; b=.25
for i in range(int(13.4/b)):
    T=t+.3+i*b; N(VC,T,.16,(38,38,41,38,43,38,41,36)[i%8]+(0 if i<20 else 2 if i<38 else 3),88); 
    if i%4==0 or i%8==3: drum(T,105 if i%8==0 else 82)
for T,ns in((t+.3,(62,65,69)),(t+2.3,(62,67,70)),(t+4.6,(64,67,71)),(t+7.4,(64,69,72)),(t+9.4,(65,68,74)),(t+11.5,(69,74,77))): pad(T,2.0,ns,92); N(61,T,1.6,ns[0]-12,88)
pad(t+13.9,4,(50,53,57),36); N(FL,t+14.2,1.2,81,56); N(FL,t+15.3,.8,77,50); pad(t+15,3,(38,39),62,VC)
theme(S[16]+.8,92,(CL,),"none",range(0,5),62,pad=None); [N(GT,S[16]+.8+i*60/92/2,1,C[(i//6)%8][(0,1,2,3,2,1)[i%6]],58) for i in range(34)]; pad(S[16]+6.5,5,(50,57,62,66),34)
# van xơ mafia, Son thứ
b=.5; G=[(43,58,62),(43,58,62),(48,60,63),(43,58,62),(50,57,60),(43,58,62),(46,58,62),(50,57,60)]; ME=[(0,2,70),(2,1,69),(3,1.5,67),(4.5,.5,66),(5,1,67),(6,2,72),(8,1,75),(9,3,70),(12,1,69),(13,1,67),(14,1,66),(15,3,67),(18,1,74),(19,1,73),(20,1,74),(21,3,69)]
for i in range(9):
    T=S[17]+.8+i*3*b; g=G[i%8]; N(CB,T,.5,g[0]-12+12*(g[0]<44),84); [N(GT,T+q*b,.3,x,58) for q in(1,2) for x in g[1:]]
for o,d,n in ME: N(AC,S[17]+.8+o*b,d*b,n,74); N(CL,S[17]+.8+o*b,d*b,n-12,54)
pad(S[17]+13,2,(43,50,51),70)
t=S[18]
for i in range(44):
    T=t+.15+i*.15; N(VC,T,.12,(38,39,38,44,38,43,41,39)[i%8],100); N(VN,T,.12,(62,63,62,68)[i%4],70)
    if i%3==0: drum(T,100)
for h in(1.5,3,4.3,5.4): drum(t+h,127); drum(t+h,127,TP,36); pad(t+h,1,(50,56,61,67),110); N(61,t+h,.8,50,112)
pad(S[19]+.2,1.8,(38,),50,VC); drum(S[19]+2.1,110,TP,38); pad(S[19]+2.1,3,(74,75),34,VN); pad(S[19]+5.2,1.7,(50,56,62,69,77),88,CH); drum(S[19]+5.2,120); pad(S[20]+.2,5,(38,45,50,51),74); [N(TP,S[20]+1+i*.12,.15,38,30+i*2.4) for i in range(35)]; pad(S[21],1.9,(38,50,56,57,63,69),104); drum(S[21]+1.9,120,TP,36)
# hôm đó
t=S[22]; e=theme(t+4.2,72,(PI,),"none",[0,1],44); e=theme(e,72,(PI,),"soft",[2,3],48); pad(t+10.5,7.5,(50,57,62),30); 
e=theme(S[23]-.9,92,(VN,PI),"arp",[4,5,6,7],74,pad=VN); N(MB,S[23]+4.4,1,86,70); N(MB,S[23]+4.8,1,90,66)
N(PI,S[24]+2.6,3,62,50);N(PI,S[24]+3.2,3,69,48); theme(S[24]+4.4,84,(CL,),"none",[0,1,3],52,True); pad(S[24]+4.4,5.2,(50,57,65),38)
# HỒI BA
t=S[25]; theme(t+.5,80,(VC,),"none",[0,1,2],76,True,oct=-12); pad(t+.5,6.6,(38,45),42); [drum(t+.5+i*.785,42,TP,38) for i in range(9)]
theme(t+7.6,70,(PI,),"none",[3,2],46,True); pad(t+8,4.6,(50,57,62),32); theme(t+13.2,84,(PI,VN),"soft",[4,5],58,pad=VN)
t=S[26]; pad(t+.3,4.6,(38,39,45,51,57),84); [drum(t+.5+i*.4,70+5*i) for i in range(11)]; [N(TP,t+2.6+i*.1,.1,38,40+i*3) for i in range(23)]; drum(t+5,115)
N(PZ,t+5.5,.3,62,90);N(PZ,t+5.8,.3,66,90);N(PZ,t+6.1,.3,69,96); e=theme(t+6.5,232,(AC,FL),"waltz",[0,1,2,3],84)
e=theme(S[27]-.05,232,(AC,FL),"waltz",list(range(8)),90); e=theme(e,232,(AC,FL,MB),"waltz",[4,5,6,7],92)
N(PI,S[28]+1.2,3,69,54);N(PI,S[28]+2.4,3,74,52);N(PI,S[28]+3.8,3,78,54);pad(S[28]+4.2,3.4,(50,57,62),38);[N(HP,S[28]+6.2+i*.09,1,n,50+i*3) for i,n in enumerate((50,54,57,62,66,69,74,78,81,86))]
e=theme(S[29]-.1,112,(VN,FL,PI),"arp",range(8),92,pad=VN); pad(S[29]+.2,12,(74,81),40,CH)
e=theme(S[30]+.3,200,(AC,),"waltz",[4,5,6],72); t=S[30]+4.3; e=theme(t,76,(PI,),"soft",[6,7],56); pad(t+4.8,4.5,(50,57,62,66,74),34); N(MB,t+5.2,3,86,58); N(MB,t+5.8,3,90,54)
ev.sort(key=lambda e:(round(e[0]*960),e[1].type!="note_off" and e[1].type!="program_change",)); mf=mido.MidiFile(ticks_per_beat=480); tk=mido.MidiTrack(); mf.tracks.append(tk); last=0
for T,m in ev: k=int(max(0,T)*960); tk.append(m.copy(time=max(0,k-last))); last=max(last,k)
mf.save("m.mid"); subprocess.run("fluidsynth -ni -q -g 0.7 -r 48000 -F m.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 m.mid",shell=True,check=True)
# ======== tiếng động
SR=48000; n=int((TOTAL+1)*SR); X=np.zeros(n); rg=np.random.RandomState(4)
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],"band",fs=SR,output="sos"),x)
def nz(d): return rg.randn(int(d*SR))
def env(d,a=.01,r=.1): m=int(d*SR); t=np.arange(m)/SR; return np.clip(t/a,0,1)*np.clip((d-t)/r,0,1)
def put(t,x,g=1.): i=int(t*SR); x=x[:max(0,n-i)]; X[i:i+len(x)]+=x*g
def osc(f): return np.sin(2*np.pi*np.cumsum(f)/SR)
def chirp(t,g=.12,k=3,base=3600):
    for i in range(k): d=.07+.03*rg.rand(); m=int(d*SR); u=np.linspace(0,1,m); put(t+i*.13,osc(base+900*np.sin(u*np.pi*(1+i%2))+300*rg.rand())*np.sin(u*np.pi)**1.5,g)
def screech(t,g=.3,d=1.,p=1.):
    m=int(d*SR);u=np.linspace(0,1,m); f=p*(2500+700*np.sin(np.minimum(u*6,1)*np.pi/2)-1300*u**1.4)+50*np.sin(2*np.pi*38*u*d); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(ph*k)/k for k in(1,2,3))*(.75+.25*np.sin(2*np.pi*62*u*d))+.25*bp(nz(d)[:m],1800,5500); put(t,x*np.clip(u/.04,0,1)*(1-u)**.8,g*.5)
def howl(t,g=.2,d=2.6,p=1.):
    m=int(d*SR);u=np.linspace(0,1,m); f=p*(300+260*np.sin(np.clip(u*2.2,0,1)*np.pi/2)-170*np.clip((u-.6)/.4,0,1)**1.5)+5*np.sin(2*np.pi*5*u*d); ph=2*np.pi*np.cumsum(f)/SR; x=np.sin(ph)+.45*np.sin(2*ph)+.15*np.sin(3*ph)+.05*nz(d)[:m]; put(t,x*np.clip(u/.15,0,1)*np.clip((1-u)/.3,0,1),g*.6)
def growl(t,g=.3,d=1.5,f0=62):
    m=int(d*SR);u=np.linspace(0,1,m); ph=2*np.pi*np.cumsum(f0+14*np.sin(u*7)+6*rg.randn(m).cumsum()/np.sqrt(m))/SR; x=np.sign(np.sin(ph))*.5+.7*nz(d)[:m]*(np.sin(ph)>.2); x=bp(x,90,900)+.6*bp(x,500,1500); put(t,x*np.sin(u*np.pi)**.7*(.7+.3*np.sin(2*np.pi*24*u*d)),g)
def yip(t,g=.2): 
    for i in range(2): m=int(.1*SR);u=np.linspace(0,1,m); ph=2*np.pi*np.cumsum(700+600*np.sin(u*np.pi))/SR; put(t+i*.17,(np.sin(ph)+.4*np.sin(2*ph))*np.sin(u*np.pi),g)
def flap(t,g=.25): d=.2;u=np.linspace(0,1,int(d*SR)); put(t,bp(nz(d),120,900)*np.sin(u*np.pi)**2,g)
def flaps(t,d,r=2.2,g=.16): [flap(t+i/r,g) for i in range(int(d*r))]
def whoosh(t,d=.5,g=.4): u=np.linspace(0,1,int(d*SR)); put(t,bp(nz(d),300,2600)*u**2*(1-u)**.3*3,g)
def thud(t,g=.8): d=.6;u=np.arange(int(d*SR))/SR; put(t,np.sin(2*np.pi*(48*u+18*(1-np.exp(-u*18))/18*3))*np.exp(-u*8)+.5*bp(nz(d),80,700)*np.exp(-u*16),g)
def beat(t,g=.6): 
    for o,k in((0,1),(.2,.7)): d=.25;u=np.arange(int(d*SR))/SR; put(t+o,np.sin(2*np.pi*50*u)*np.exp(-u*16)*k,g)
def wind(t,d,g=.1,lo=180,hi=700): m=int(d*SR);u=np.arange(m)/SR; put(t,bp(nz(d)[:m],lo,hi)*(.6+.4*np.sin(u*1.3+t))*env(d,1.,1.)[:m],g)
def rain(t,d,g=.06): put(t,bp(nz(d),1500,9000)*env(d,.8,1.5),g)
def fire(t,d,g=.25):
    put(t,bp(nz(d),100,500)*env(d,1,1),g*.15)
    for _ in range(int(d*9)): k=.012;u=np.linspace(0,1,int(k*SR)); put(t+rg.rand()*(d-.1),bp(nz(.05),1500,7000)*np.exp(-np.linspace(0,9,int(.05*SR))),g*rg.rand())
def rustle(t,d=.8,g=.2): u=np.linspace(0,1,int(d*SR)); put(t,bp(nz(d),2500,8000)*np.abs(np.sin(u*23))**3*np.sin(u*np.pi),g)
def steps(t,k,dt=.5,g=.15): [put(t+i*dt,bp(nz(.13),400,3500)*np.exp(-np.linspace(0,6,int(.13*SR))),g) for i in range(k)]
def thunder(t,g=.5): d=2.6;u=np.linspace(0,1,int(d*SR)); put(t,bp(nz(d),35,260)*np.exp(-u*4)*3,g)
for i in(.8,2.3,3.5,4.6,5.6,6.6,7.5,9): chirp(i,.11,2+int(i)%3)
wind(0,S[6]+1,.13); flaps(.5,10,3,.05); chirp(11.,.16,5,4200); screech(11.6,.22); flaps(12,3,5,.14); whoosh(14.5,.5,.6); thud(S[2],1); chirp(S[2]+.5,.14,4,4300);chirp(S[2]+1.7,.14,5,4400); growl(S[2]+.6,.18,2); flaps(S[2],3.4,3.5,.25)
chirp(S[3]+.15,.2,2,4500); thud(S[3]+.25,.8); screech(S[3]+.35,.5,1.5,1.05); whoosh(S[4]-.3,.35,.7); thud(S[4],1.2)
wind(S[5],6,.2,300,1200); thud(S[5]+2.9,.18); wind(S[6],12,.06); wind(S[8],14,.09); rustle(S[8]+.8);rustle(S[8]+1.6,.9,.28);growl(S[8]+1.2,.3,1.6); steps(S[8]+2.6,7,.5); growl(S[8]+6.5,.34,2.6); [beat(S[8]+4+i*.95,.5) for i in range(6)]; growl(S[9]+.3,.55,2,54); [beat(S[9]+i*.6,.8) for i in range(4)]; whoosh(S[9]+1.9,.25,.6)
fire(S[10]+.3,8.5); chirp(S[10]+5.6,.07,1,2800); [flap(S[10]+5.3+i*1.14,.12) for i in range(3)]; fire(S[11],10,.13); growl(S[11]+3.2,.07,.7,90); chirp(S[11]+6.8,.1,2,3300); chirp(S[11]+8.4,.1,3); growl(S[11]+9.2,.06,.6,110)
for o in(1,2.6,5,9.6,11.4): chirp(S[12]+o,.07,2)
howl(S[12]+9.8,.09,2,1.2); yip(S[12]+14.9,.13); yip(S[12]+16.2,.13); flaps(S[12]+15.3,2.5,5,.07); wind(S[12]+13.5,5,.05); fire(S[13],10,.3); [put(S[13]+.6+i*.32,bp(nz(.22),2500,6000)*env(.22,.03,.08),.035) for i in range(9)]; [put(S[13]+4.5+i*.55,bp(nz(.4),2500,6000)*env(.4,.03,.1),.06) for i in range(2)]; yip(S[13]+2,.08); growl(S[13]+6.4,.1,.9,130)
yip(S[14]+1,.14); whoosh(S[14]+1.6,.5,.3); flaps(S[14]+2,10,1.12*1,.22); howl(S[14]+4.6,.14,2.4,1.5); chirp(S[14]+6.6,.1,4); howl(S[14]+7.6,.08,2,.85)
t=S[15]; wind(t,5,.14); [growl(t+.4+i*.5,.34,1.3,58+i*9) for i in range(3)]; whoosh(t+1.8,.4,.7); thud(t+2.2,1); howl(t+3,.2,1.6,1.3); rain(t+4.6,5,.07); thunder(t+4.7); u=nz(1.8); put(t+5.6,bp(u,4000,9000)*env(1.8,.2,.5),.12); whoosh(t+7.1,.35,.7); thud(t+7.45,1); thunder(t+7.5,.4); growl(t+9.5,.8,2.4,38); whoosh(t+11.1,.4,.7); thud(t+11.5,1.2); howl(t+12,.25,1.9,1.3); chirp(t+14.1,.07,3); [beat(t+15+i*.6,.45) for i in range(4)]; wind(t+13.8,4,.06)
rain(S[16],7.6,.085); thunder(S[16]+.4,.2); screech(S[16]+3.1,.05,.5,1.2); yip(S[16]+5.5,.07); [chirp(S[16]+o,.06,2) for o in(7.8,9.1,10.5)]
wind(S[17],9,.06); [growl(S[17]+5.6+i*.05,.05,.5,100) for i in range(2)]; flaps(S[17]+5.5,.5,5,.15); steps(S[17]+6.2,4,.45,.14); growl(S[17]+11.2,.16,1.5,50)
t=S[18]; rain(t,7,.08); [thunder(t+o,.5) for o in(.5,3.55)]; screech(t+.4,.4,1); growl(t+.9,.4,.9,80); flaps(t,7,4,.2); [(whoosh(t+h-.35,.35,.6),thud(t+h,1.1)) for h in(1.5,3,4.3,5.4)]; screech(t+3.1,.35,.9); howl(t+4.4,.2,1.2,1.3); whoosh(t+5.6,1.2,.5)
thud(S[19]+.1,1.2); whoosh(S[19]+.7,.9,.22); wind(S[19],9,.07); [beat(S[19]+2.6+i*.85,.7) for i in range(3)]; thud(S[19]+5.2,.6); fire(S[19]+5.2,1.6,.2); [beat(S[20]+i*(.62),.5+.05*i) for i in range(8)]; growl(S[20]+1,.3,3,70); whoosh(S[21]+1.45,.45,.9); [beat(S[21]+2+i*1.05,.9) for i in range(3)]; wind(S[21]+1.9,5,.05)
t=S[22]; growl(t+.9,.35,1.8,54); [beat(t+1.1+i*(.75+.06*i),.75-.06*i) for i in range(6)]; wind(t,18,.07); chirp(t+4.5,.05,1,2900); growl(t+7.2,.05,.8,100); put(t+9,bp(nz(1.4),200,900)*env(1.4,.5,.7),.05)
chirp(S[23]+2.6,.05,2); yip(S[23]+4.7,.07); wind(S[24],10,.08); whoosh(S[24]+1,.9,.2); flaps(S[24]+4.2,5,.8,.2); howl(S[24]+6.2,.09,2.4,1.2); screech(S[24]+7.6,.05,1,.9)
t=S[25]; wind(t,18,.1); steps(t+.3,14,.45,.16); flap(t+10.,.2); screech(t+14.8,.05,.8,.75); chirp(t+14.2,.08,2,3200); chirp(t+15.8,.08,3,3300)
t=S[26]; flaps(t,4.8,8,.16); [screech(t+o,.22,1,p) for o,p in((.6,1),(1.7,1.15),(2.7,.9),(3.6,1.1))]; growl(t+3,.16,1,90); [thud(t+5.1+.1*i,.4) for i in range(4)]; [put(t+6.1+.15*i,bp(nz(.1),800,5000)*env(.1,.005,.08),.25) for i in range(4)]; howl(t+7.6,.12,1.4,1.1); chirp(t+7.2,.1,4)
for o in(.8,2.2,3.9,5.4,7.1,8.4): chirp(S[27]+o,.05,3)
howl(S[27]+3.5,.1,2,1.1); howl(S[27]+3.9,.07,2,1.4); screech(S[27]+4.2,.07,1,1); chirp(S[28]+1.2,.08,2); chirp(S[28]+5.2,.09,2); flaps(S[28]+6,2,1.5,.3)
t=S[29]; wind(t-.4,13.5,.15); flaps(t,12,.8,.24); chirp(t+4.6,.1,3); chirp(t+6.6,.12,5); howl(t+8,.1,2.6,1.3); screech(t+9.6,.06,1.2); chirp(t+10.6,.1,4)
t=S[30]; [put(t+1+i*.5,osc(np.full(2400,1900.))*env(.05,.002,.03),.06) for i in range(5)]; [put(t+3.42+o,bp(nz(.03),1500,9000)*env(.03,.001,.02),.9) for o in(0,.055)]; u=np.arange(int(1.2*SR))/SR; put(t+3.5,np.sin(2*np.pi*(3000*u+1500*u*u))*np.exp(-u*3),.02); yip(t+1.6,.05)
# vang nhẹ
ir=nz(1.1)*np.exp(-np.linspace(0,7,int(1.1*SR))); ir=bp(ir,200,5000); ir/=np.sqrt((ir**2).sum()); wet=fftconvolve(X,ir)[:n]
ir2=np.roll(ir,311)[::1]; L=X+.22*wet; Rr=X+.22*fftconvolve(X,ir2)[:n]; fx=np.column_stack([L,Rr])
_,m=wavfile.read("m.wav"); m=m.astype(float)/32768; m=m[:n]; m=np.vstack([m,np.zeros((n-len(m),2))]); m/=np.abs(m).max()
o=m*.95+fx*.62; en=np.ones(n); k=int(1.6*SR); e0=int(TOTAL*SR); en[e0-k:e0]=np.linspace(1,0,k); en[e0:]=0; o*=en[:,None]; o=np.tanh(o*1.25)/np.tanh(1.25); o=o[:e0]
wavfile.write("mix.wav",SR,(o/np.abs(o).max()*.93*32767).astype(np.int16)); print("rms theo cảnh",[round(float(np.sqrt((o[int(ST[i]*SR):int((ST[i]+film_d)*SR)]**2).mean())),3) for i,film_d in enumerate([5]*30)])
# nâng đoạn khẽ, giữ tương phản
q=np.sqrt(np.convolve((o**2).mean(1)[::480],np.ones(150)/150,"same")+1e-7); g=np.clip((.13/q)**.45,.75,2.6); g=np.interp(np.arange(len(o)),np.arange(len(g))*480,g); o=o*g[:,None]; o[-int(1.6*SR):]*=np.linspace(1,0,int(1.6*SR))[:,None]
o=np.tanh(o*1.1); wavfile.write("mix.wav",SR,(o/np.abs(o).max()*.93*32767).astype(np.int16)); print("sau",[round(float(np.sqrt((o[int(a*SR):int((a+5)*SR)]**2).mean())),3) for a in ST])
