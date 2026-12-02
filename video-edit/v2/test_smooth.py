import subprocess, os
C="crop=1440:2560:220:1280"
GR="colortemperature=temperature=8300:mix=0.9,eq=contrast=1.03:saturation=0.80,curves=master='0/0.04 0.2/0.23 0.5/0.58 0.8/0.86 1/0.95',colorbalance=bs=0.04:gs=0.01:rh=0.02:gh=0.01:bh=-0.01"
for k,(S,O) in {1:("bilateral=sigmaS=6:sigmaR=0.06:planes=7",0.75),2:("bilateral=sigmaS=10:sigmaR=0.08:planes=7",0.85)}.items():
    fc=f"[0:v]{C},scale=1080:1920:flags=bicubic,hqdn3d=4:3:6:4,split[o][s];[s]{S}[sm];[o][sm]blend=all_mode=normal:all_opacity={O},{GR},split[a][b];[b]gblur=sigma=20[g];[a][g]blend=all_mode=screen:all_opacity=0.12,vignette=angle=PI/6"
    subprocess.run(["bin/ffmpeg","-hide_banner","-loglevel","error","-y","-ss","30","-i",os.path.expanduser("~/Downloads/IMG_1909.mov"),"-frames:v","1","-filter_complex",fc,f"v2/S{k}.png"],check=True)
from PIL import Image
ims=[Image.open(p).crop((240,150,840,750)) for p in ['v2/OLD.png','v2/S1.png','v2/S2.png']]
c=Image.new('RGB',(1800,600));[c.paste(im,(i*600,0)) for i,im in enumerate(ims)];c.save('v2/face_compare.png')
