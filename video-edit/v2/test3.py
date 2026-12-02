import subprocess, os
C="crop=1440:2560:220:1280"
V1="colortemperature=temperature=8300:mix=0.9,eq=contrast=1.05:saturation=0.78,curves=master='0/0.035 0.2/0.21 0.5/0.55 0.8/0.85 1/0.97',colorbalance=bs=0.04:gs=0.01:rh=0.025:gh=0.01:bh=-0.01,vignette=angle=PI/6"
SM="hqdn3d=3:2:5:3,split[o][s];[s]bilateral=sigmaS=5:sigmaR=0.05:planes=7[sm];[o][sm]blend=all_mode=normal:all_opacity=0.55"
for name,fc in [("v1",f"[0:v]{C},scale=1080:1920:flags=lanczos,{V1},noise=alls=5:allf=t"),("v3",f"[0:v]{C},scale=1080:1920:flags=bicubic,{SM},{V1}")]:
    subprocess.run(["bin/ffmpeg","-hide_banner","-loglevel","error","-y","-ss","30","-i",os.path.expanduser("~/Downloads/IMG_1909.mov"),"-frames:v","1","-filter_complex",fc,f"v2/{name}.png"],check=True)
from PIL import Image
ims=[Image.open(f"v2/{n}.png").crop((240,150,840,750)) for n in ["v1","v3"]]
c=Image.new("RGB",(1200,600));[c.paste(im,(i*600,0)) for i,im in enumerate(ims)];c.save("v2/face_v1_v3.png")
