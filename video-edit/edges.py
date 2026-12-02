import json, wave, numpy as np
wf=wave.open("audio16k.wav"); a=np.frombuffer(wf.readframes(wf.getnframes()),dtype=np.int16).astype(np.float32)/32768
W=160; n=len(a)//W; env=20*np.log10(np.sqrt((a[:n*W].reshape(n,W)**2).mean(1))+1e-9)
p95=np.percentile(env,95); thr=min(-30,p95-20)
words=[w for s in json.load(open("transcript.json")) for w in s["words"]]
# segments as (first word start time, last word end time) — source seconds from transcript
SEG=json.load(open("segments.json"))
def loud(t0,t1): i0,i1=int(t0*100),int(t1*100); return np.where(env[i0:i1]>=thr)[0]+i0
out=[]
for s,e,label in SEG:
    prev=max([w["e"] for w in words if w["e"]<=s+0.02] or [s-0.5]); nxt=min([w["s"] for w in words if w["s"]>=e-0.02] or [e+0.5])
    # start: onset of speech in [s-0.25, s+0.25], but not before prev word end region
    lo=max(prev-0.05, s-0.35); L=loud(lo, s+0.3)
    # first loud run after the quietest point in [lo, s]
    i0,i1=int(lo*100),int((s+0.05)*100); q=i0+int(np.argmin(env[i0:max(i1,i0+1)]))
    L2=[i for i in L if i>=q]; on=(L2[0] if L2 else int(s*100))/100
    st=max(q/100, on-0.06)
    j0,j1=int((e-0.05)*100),int(min(nxt+0.05,e+0.4)*100); q2=j0+int(np.argmin(env[j0:max(j1,j0+1)]))
    Le=[i for i in loud(e-0.4, q2/100) ]; off=((Le[-1]+1) if Le else int(e*100))/100
    en=min(q2/100, off+0.08)
    out.append([round(st,3),round(en,3),label])
    print(f"{st:7.2f}-{en:7.2f} ({en-st:4.2f}s) thr={thr:.0f}  {label}")
json.dump(out,open("ranges.json","w"),indent=1)
print("total",round(sum(e-s for s,e,_ in out),2))
