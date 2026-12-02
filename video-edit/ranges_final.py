import json, wave, numpy as np
from scipy.ndimage import maximum_filter1d
wf=wave.open("audio16k.wav"); a=np.frombuffer(wf.readframes(wf.getnframes()),dtype=np.int16).astype(np.float32)/32768
W=160;n=len(a)//W;env=20*np.log10(np.sqrt((a[:n*W].reshape(n,W)**2).mean(1))+1e-9)
sdb=maximum_filter1d(env,7)  # ±30ms
THR=-40; MINP=0.30; KEEP=0.12
base=[[21.40,26.04],[26.74,34.34],[38.59,47.90],[65.75,72.45],[74.90,81.97],[84.60,86.14],[88.55,96.47],[101.91,103.02],[104.30,107.47],[111.84,114.66],[115.24,116.05]]
out=[]
for s,e in base:
    i0,i1=int(s*100),int(e*100); q=sdb[i0:i1]<THR
    cur=s; j=0
    while j<len(q):
        if q[j]:
            k=j
            while k<len(q) and q[k]: k+=1
            if (k-j)/100>=MINP and j>0 and k<len(q):
                ps,pe=(i0+j)/100,(i0+k)/100
                out.append([round(cur,2),round(ps+KEEP/2,2)]); cur=round(pe-KEEP/2,2)
            j=k
        else: j+=1
    out.append([round(cur,2),round(e,2)])
json.dump(out,open("ranges.json","w"))
print(len(out),"pieces, total",round(sum(e-s for s,e in out),2))
