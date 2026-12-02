# Builds world-space (1080x1920 source frame) light map + framed portraits, then per-shot screen versions.
import numpy as np, json
from PIL import Image, ImageDraw, ImageFilter, ImageOps
W,H=1080,1920
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def radial(cx,cy,r): d=np.sqrt((xx-cx)**2+(yy-cy)**2)/r; return np.clip(1-d,0,1)**2
base=np.full((H,W,3),0.42,np.float32)
amber=np.array([1.0,0.62,0.30]); violet=np.array([0.55,0.32,0.85]); warm=np.array([1.0,0.78,0.55])
L=base+radial(120,620,900)[...,None]*amber*0.55+radial(1000,900,750)[...,None]*violet*0.45+radial(470,760,420)[...,None]*warm*0.30
L=L*np.clip(1-(yy-980)/900,0.72,1)[...,None]
L=np.clip(L,0,1.1)
np.save("room_light.npy",L.astype(np.float16))
# framed portraits RGBA in world space
P=Image.new("RGBA",(W,H),(0,0,0,0))
def framed(path,box,crop_top=0.0):
    x0,y0,x1,y1=box; fw,fh=x1-x0,y1-y0; border=10; mat=16
    im=Image.open(path).convert("RGB"); iw,ih=fw-2*(border+mat),fh-2*(border+mat)
    r=iw/ih; w,h=im.size
    cw,ch=(w,int(w/r)) if w/h<r else (int(h*r),h)
    zf,fx,fy=crop_top; cw,ch=int(cw/zf),int(ch/zf)
    left=int(min(max(fx*w-cw/2,0),w-cw)); top=int(min(max(fy*h-ch/2,0),h-ch))
    im=im.crop((left,top,left+cw,top+ch)).resize((iw,ih),Image.LANCZOS)
    fr=Image.new("RGB",(fw,fh),(28,22,18)); ImageDraw.Draw(fr).rectangle([border,border,fw-border-1,fh-border-1],fill=(232,224,206))
    fr.paste(im,(border+mat,border+mat))
    sh=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rectangle([x0+8,y0+14,x1+8,y1+14],fill=(0,0,0,150))
    sh=sh.filter(ImageFilter.GaussianBlur(14))
    return sh,fr
for path,box,ct in [("../205fde83-d1e5-405e-813a-26d372da61df.png",(80,770,272,1000),(1.7,0.40,0.33)),("../425311fc-de84-4782-8ece-7709a6fde4d7.png",(660,760,852,990),(1.6,0.50,0.34))]:
    sh,fr=framed(path,box,ct); P=Image.alpha_composite(P,sh); P.alpha_composite(fr.convert("RGBA"),(box[0],box[1]))
P.save("room_frames.png")
# preview on a source frame
src=np.asarray(Image.open("v2/world30.png").convert("RGB")).astype(np.float32)/255
pr=np.asarray(P).astype(np.float32)/255; a=pr[...,3:4]
out=src*L; out=out*(1-a)+pr[...,:3]*np.clip(L*1.15,0,1)*a
Image.fromarray((np.clip(out,0,1)*255).astype(np.uint8)).save("v2/room_preview.png")
