import numpy as np, wave
from scipy.signal import butter, sosfilt
SR=48000; DUR=46.6; rng=np.random.default_rng(7)
track=np.zeros(int(SR*DUR),np.float32)
def whoosh(t,length=0.55,level_db=-20,lo=250,hi=3200):
    n=int(length*SR); x=rng.standard_normal(n).astype(np.float32)
    out=np.zeros(n,np.float32); blk=480
    for k in range(0,n,blk):  # rising-then-falling bandpass sweep
        p=k/n; fc=lo+(hi-lo)*np.sin(np.pi*p)
        sos=butter(2,[max(80,fc*0.5),min(20000,fc*1.6)],btype="band",fs=SR,output="sos")
        out[k:k+blk]=sosfilt(sos,x[k:k+blk])
    env=np.sin(np.pi*np.linspace(0,1,n))**1.6
    out*=env; out/=np.abs(out).max()+1e-9; add(t-length*0.55,out*10**(level_db/20))
def pop(t,level_db=-22,f0=950,f1=260,length=0.09):
    n=int(length*SR); tt=np.arange(n)/SR; f=f1+(f0-f1)*np.exp(-tt*45)
    ph=2*np.pi*np.cumsum(f)/SR; s=np.sin(ph)*np.exp(-tt*38)
    s[:24]+=rng.standard_normal(24)*0.35*np.linspace(1,0,24)
    s/=np.abs(s).max(); add(t,s*10**(level_db/20))
def add(t,s):
    i=int(max(t,0)*SR); j=min(len(track),i+len(s)); track[i:j]+=s[:j-i]
whoosh(1.05,0.7,-19)            # artboard zoom
whoosh(5.0,0.5,-21); whoosh(7.55,0.45,-24,lo=200,hi=2200)   # website in/out
whoosh(21.7,0.8,-22,lo=300,hi=2600)                          # orbit
whoosh(31.75,0.5,-21)                                       # folder in
for i in range(4): pop(31.75+0.47+0.18*i,-21-i*0.5)         # cards
whoosh(34.95,0.45,-24,lo=200,hi=2200)                       # folder out
whoosh(42.82,0.5,-21); pop(43.0,-22,f0=1300,f1=500)          # e-book
def tick(t,level_db=-24):
    n=int(0.035*SR); x=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*140)
    sos=butter(2,2500,btype="high",fs=SR,output="sos"); x=sosfilt(sos,x); x/=np.abs(x).max(); add(t,x*10**(level_db/20))
pop(0.05,-21); pop(0.22,-22,f0=800,f1=220); whoosh(0.8,0.4,-26,lo=600,hi=4000); pop(0.95,-23,f0=1200,f1=500)
pop(15.55,-22); pop(18.35,-23,f0=1100,f1=450)
tick(35.12,-20); tick(36.07,-20)
for i in range(5): pop(38.08+0.09*i,-25-i*0.4,f0=1000+120*i,f1=400)
pop(39.8,-22); tick(40.1,-19)
st=np.clip(track,-1,1); w=wave.open("sfx.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close(); print("sfx ok")
