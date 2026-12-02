import subprocess, sys
out=sys.argv[1]; preset=sys.argv[2] if len(sys.argv)>2 else "slow"
fc=("[0:v]format=yuv420p,subtitles=bg.ass:fontsdir=fonts[t];"
    "[2:v]format=gray,lut=y='clip((val-60)*1.35\\,0\\,255)'[m];[1:v]format=yuva420p[pa];[pa][m]alphamerge[p];"
    "[t][p]overlay=format=auto,subtitles=subs_v3.ass:fontsdir=fonts,format=yuv420p[v]")
af="highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=-29.91:measured_TP=0.00:measured_LRA=4.60:measured_thresh=-39.98:offset=1.06,aresample=48000"
subprocess.run(["bin/ffmpeg","-hide_banner","-loglevel","error","-y","-i","bgvideo.mp4","-i","rough.mp4","-i","mask.mkv","-i","parts/audio.wav",
  "-filter_complex",fc,"-map","[v]","-map","3:a","-af",af,"-c:v","libx264","-preset",preset,"-crf","19","-pix_fmt","yuv420p",
  "-c:a","aac","-b:a","256k","-ac","2","-movflags","+faststart","-shortest",out],check=True)
