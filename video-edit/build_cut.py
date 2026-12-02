import json, subprocess, os
FF="bin/ffmpeg"; SRC=os.path.expanduser("~/Downloads/IMG_1909.mov")
SPEED=1.07
G_OLD="colortemperature=temperature=8300:mix=0.9,eq=contrast=1.05:saturation=0.78,curves=master='0/0.035 0.2/0.21 0.5/0.55 0.8/0.85 1/0.97',colorbalance=bs=0.04:gs=0.01:rh=0.025:gh=0.01:bh=-0.01,vignette=angle=PI/6,noise=alls=5:allf=t"
G="hqdn3d=3:2:5:3,split[o][s];[s]bilateral=sigmaS=5:sigmaR=0.05:planes=7[sm];[o][sm]blend=all_mode=normal:all_opacity=0.65,colortemperature=temperature=8300:mix=0.9,eq=contrast=1.05:saturation=0.78,curves=master='0/0.035 0.2/0.21 0.5/0.55 0.8/0.83 1/0.95',colorbalance=bs=0.04:gs=0.01:rh=0.025:gh=0.01:bh=-0.01,vignette=angle=PI/6"
# shots in 1080x1920 frame coords: (z, cx, cy)
SHOTS={"wide":(1.2,470,1120),"med":(1.36,470,1214)}
CYCLE=["wide","med"]
R=json.load(open("ranges.json")); os.makedirs("parts",exist_ok=True)
lst=open("parts/list.txt","w"); edl=[]; t=0
for i,(s,e) in enumerate(R):
    shot=CYCLE[i%2]; z,cx,cy=SHOTS[shot]
    w=int(2160/z)//2*2; h=int(3840/z)//2*2; x=int(cx*2-w/2); y=min(int(cy*2-h/2),3840-h)
    d=e-s; od=d/SPEED
    vf=f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=bicubic,{G},setpts=(PTS-STARTPTS)/{SPEED},fps=30,format=yuv420p"
    fi=0.008 if i==0 else 0.03
    af=f"atempo={SPEED},afade=t=in:d={fi},afade=t=out:st={od-0.03:.3f}:d=0.03"
    out=f"parts/p{i:02d}.mp4"
    subprocess.run([FF,"-hide_banner","-loglevel","error","-y","-ss",f"{s}","-t",f"{d}","-i",SRC,"-vf",vf,"-af",af,
        "-c:v","libx264","-preset","medium","-crf","17","-c:a","aac","-b:a","256k","-ar","48000","-t",f"{od:.3f}",out],check=True)
    lst.write(f"file 'p{i:02d}.mp4'\n"); edl.append({"src_start":s,"src_end":e,"out_start":round(t,3),"out_dur":round(od,3),"shot":shot}); t+=od
    print(i,shot,round(od,2),flush=True)
lst.close(); json.dump(edl,open("edl.json","w"),indent=1)
subprocess.run([FF,"-hide_banner","-loglevel","error","-y","-f","concat","-safe","0","-i","parts/list.txt","-c","copy","rough.mp4"],check=True)
print("total",round(t,2))
