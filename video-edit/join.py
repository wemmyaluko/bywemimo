import subprocess,glob,sys
FF="bin/ffmpeg"; P=sorted(glob.glob("parts/p*.mp4")); n=len(P)
ins=sum([["-i",p] for p in P],[]); fc="".join(f"[{i}:a]" for i in range(n))+f"concat=n={n}:v=0:a=1[a]"
r=lambda a: subprocess.run([FF,"-hide_banner","-loglevel","error","-y"]+a,check=True)
r(ins+["-filter_complex",fc,"-map","[a]","-c:a","pcm_s16le","parts/audio.wav"])
r(["-f","concat","-safe","0","-i","parts/list.txt","-map","0:v","-c","copy","parts/video.mp4"])
r(["-i","parts/video.mp4","-i","parts/audio.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","256k","rough.mp4"])
r(["-i","parts/audio.wav","-ac","1","-ar","16000","rough16k.wav"])
