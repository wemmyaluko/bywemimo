import subprocess, numpy as np, json, cv2, mediapipe as mp
FF="bin/ffmpeg"; W,H=540,960
rd=subprocess.Popen([FF,"-loglevel","error","-i","rough.mp4","-vf",f"scale={W}:{H}","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
wr=subprocess.Popen([FF,"-loglevel","error","-y","-f","rawvideo","-pix_fmt","gray","-s","1080x1920","-r","30","-i","-","-c:v","ffv1","mask.mkv"],stdin=subprocess.PIPE)
seg=mp.solutions.selfie_segmentation.SelfieSegmentation(model_selection=0)
prev=None; tops=[]
while True:
    b=rd.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3)
    m=seg.process(f).segmentation_mask.astype(np.float32)
    m=cv2.GaussianBlur(m,(0,0),1.5)
    m=m if prev is None else 0.55*m+0.45*prev; prev=m
    a=np.clip((m-0.4)/0.25,0,1)
    cols=a[:,150:390]; rows=np.where(cols.max(1)>0.5)[0]
    tops.append(int(rows[0]*2) if len(rows) else 1920)
    big=cv2.resize(a,(1080,1920),interpolation=cv2.INTER_LINEAR)
    big=cv2.GaussianBlur(big,(0,0),2)
    wr.stdin.write((big*255).astype(np.uint8).tobytes())
wr.stdin.close(); wr.wait()
json.dump(tops,open("headtops.json","w")); print(len(tops),"frames; head top range",min(tops),max(tops))
