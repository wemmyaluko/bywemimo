import numpy as np, json, subprocess, cv2
from PIL import Image
FF="bin/ffmpeg"; W,H=1080,1920
L=np.load("room_light.npy").astype(np.float32); P=np.asarray(Image.open("room_frames.png")).astype(np.float32)/255
edl=json.load(open("edl.json")); SH={"wide":(1.2,470,1120),"med":(1.36,470,1214)}
def to_screen(img,z,cx,cy):
    w,h=1080/z,1920/z; x0=cx-w/2; y0=min(cy-h/2,1920-h)
    M=np.float32([[z,0,-x0*z],[0,z,-y0*z]])
    return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
cache={}
for k,v in SH.items():
    Ls=to_screen(L,*v); Ps=to_screen(P,*v); a=Ps[...,3:4]
    cache[k]=(Ls*(1-a), Ps[...,:3]*np.clip(Ls*1.15,0,1)*a)   # out = F*mul + add
rd=subprocess.Popen([FF,"-loglevel","error","-i","rough.mp4","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
wr=subprocess.Popen([FF,"-loglevel","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-c:v","libx264","-crf","12","-preset","fast","-pix_fmt","yuv420p","bgvideo.mp4"],stdin=subprocess.PIPE)
i=0
while True:
    b=rd.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    t=i/30; shot=[p for p in edl if p["out_start"]<=t+1e-6][-1]["shot"]; mul,add=cache[shot]
    f=np.frombuffer(b,np.uint8).reshape(H,W,3).astype(np.float32)/255
    wr.stdin.write((np.clip(f*mul+add,0,1)*255).astype(np.uint8).tobytes()); i+=1
wr.stdin.close(); wr.wait(); print(i,"frames")
