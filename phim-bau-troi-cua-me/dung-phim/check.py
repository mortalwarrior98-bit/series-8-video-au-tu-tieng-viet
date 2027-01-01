import subprocess,numpy as np,cv2
from film import SC,ST,TOTAL
p=subprocess.run("ffmpeg -loglevel error -i film.mp4 -vf scale=160:90 -f rawvideo -pix_fmt gray -".split(),capture_output=True).stdout
v=np.frombuffer(p,np.uint8).reshape(-1,90,160).astype(np.int16); d=np.abs(np.diff(v,axis=0)).mean((1,2)); print("khung",len(v),"giây",len(v)/24)
# khung lạc: khác cả trước lẫn sau, trong khi trước ~ sau
for i in range(1,len(v)-1):
    s=np.abs(v[i+1]-v[i-1]).mean()
    if d[i-1]>9 and d[i]>9 and s<.45*min(d[i-1],d[i]): print("nháy",round(i/24,2))
print("cắt:",[ (round((i+1)/24,2),int(d[i])) for i in np.where(d>14)[0]])
fr=v.reshape(len(v),-1); print("đứng hình dài nhất (khung):",max(len(x) for x in "".join("1" if q<.02 else "0" for q in d).split("0")))
