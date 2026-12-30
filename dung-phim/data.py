import json,re,subprocess,sys
v=sys.argv[1];src=open(f'{v}.py').read();ns={}
exec(src[src.index('S=['):src.index('assert ')],ns);out=[];t=0
n=lambda s:re.sub(r'[^\w]','',s.lower())
for i,(name,_,x) in enumerate(ns['S'],1):
    w=json.load(open(f'{v}/{i}.json'));tok=x.split()
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{v}/{i}.wav']))
    a=[n(q[2]) for q in w];b=[n(q) for q in tok]
    assert a==b,(i,[z for z in zip(a,b) if z[0]!=z[1]][:3])
    out.append(dict(name=name,start=round(t,3),dur=d,words=[[q[0],q[1],k] for q,k in zip(w,tok)]));t+=d
json.dump(out,open(f'{v}.data.json','w'),ensure_ascii=False);print(len(out),t)
