import subprocess as sp,numpy as np,sys
# one-frame outliers: frame differs from both neighbours while the neighbours agree
for f in sys.argv[1:]:
    w,h=240,135;b=sp.run(['ffmpeg','-v','error','-i',f,'-vf',f'scale={w}:{h}','-fps_mode','passthrough','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(b,np.uint8).reshape(-1,h,w).astype(np.int16);p=abs(a[1:-1]-a[:-2]).mean((1,2));n=abs(a[1:-1]-a[2:]).mean((1,2));o=abs(a[2:]-a[:-2]).mean((1,2))
    i=np.where((np.minimum(p,n)>1.0)&(o<.6*np.minimum(p,n)))[0]+1;print(f,len(a),'outliers',len(i),(i/30).round(2)[:15].tolist())
