import json,subprocess,numpy as np,soundfile as sf
R=44100;info=json.loads(subprocess.check_output(['node','render.cjs','info']));N=int(info['total']*R)+R;m=np.zeros(N);r=np.random.default_rng(1)
T=lambda d:np.arange(int(d*R))/R
def tone(f,d,k,a=1):t=T(d);return a*np.sin(2*np.pi*f*t)*np.exp(-t*k)*np.minimum(1,t*400)
def mix(*p):
    L=max(int(o*R)+len(x) for o,x in p);y=np.zeros(L)
    for o,x in p:y[int(o*R):int(o*R)+len(x)]+=x
    return y
def sweep(a,b,d,k):t=T(d);f=a*(b/a)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/R)*np.exp(-t*k)*np.minimum(1,t*300)
def whoosh():n=r.standard_normal(int(.45*R));n=np.convolve(n,np.ones(24)/24,'same');return n*np.sin(np.pi*np.linspace(0,1,len(n)))**2*2.2
S=dict(pop=lambda:sweep(320,820,.12,22),coin=lambda:mix((0,tone(1320,.35,13,.6)),(.07,tone(1760,.45,10,.6))),no=lambda:mix((0,tone(210,.18,12)),(.13,tone(165,.26,10))),whoosh=whoosh,
 win=lambda:mix(*[(i*.08,tone(f,.5,8,.55)) for i,f in enumerate([523,659,784,1047])]),sad=lambda:sweep(520,210,.7,3)*.7,thud=lambda:mix((0,sweep(150,50,.35,10)*1.5),(0,r.standard_normal(1500)*np.exp(-np.arange(1500)/250)*.3)))
for n,t in info['sfx']:
    x=S[n]()*.085;i=int(t*R);m[i:i+len(x)]+=x[:N-i]
v=[]
for i in range(1,10):
    a,sr=sf.read(f'v1/{i}.wav');assert sr==R;v.append(a)
v=np.concatenate(v);y=m[:len(v)]+v*.8;sf.write('v1.mix.wav',y/max(1,abs(y).max()),R);print(len(v)/R,info['total'])
