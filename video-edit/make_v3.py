import json, sys, statistics
COLOR=sys.argv[1] if len(sys.argv)>1 else "&H00332A1F"
edl=json.load(open("edl.json")); tops=json.load(open("headtops.json")); FPS=30
ZS={"wide":1.2,"med":1.36}
SECT=[(4.38,11.04,"website"),(11.10,14.40,"your own"),(14.48,19.40,"learning"),(19.48,24.80,"portfolio"),
      (24.98,31.10,"step by step"),(31.20,36.50,"copy & paste"),(36.70,39.70,"colors"),(39.80,43.24,"link in bio"),(43.26,45.80,"check it out")]
def ts(t): return f"0:{int(t//60):02d}:{t%60:05.2f}"
lines=[]
for s,e,word in SECT:
    SPLIT={"step by step":"step by\\Nstep","copy & paste":"copy &\\Npaste","link in bio":"link in\\Nbio","check it out":"check it\\Nout"}
    shown=SPLIT.get(word,word); nl=shown.count("\\N")+1; longest=max(len(x) for x in shown.split("\\N"))
    base=min(235,int(930/(longest*0.62)))
    pieces=[p for p in edl if p["out_start"]<e and p["out_start"]+p["out_dur"]>s]
    for k,p in enumerate(pieces):
        a=max(s,p["out_start"]); b=min(e,p["out_start"]+p["out_dur"])
        if b-a<0.05: continue
        z=ZS[p["shot"]]; fs=int(base*z/1.2)
        if 960 < longest*0.62*fs: fs=int(960/(longest*0.62))
        ht=statistics.median(tops[int(a*FPS):max(int(b*FPS),int(a*FPS)+1)])
        txt=shown
        if nl>1:   # tight shot: no room for two lines above the head
            txt=word; fs=min(fs,int(960/(len(word)*0.62)))
        nk=txt.count("\\N")
        y=int(ht+0.42*fs); y=max(y,int(235+nk*0.82*fs+0.9*fs))
        fad=r"\fad(200,0)" if k==0 else ""
        fout=r"\fad(0,150)" if k==len(pieces)-1 else ""
        fx=r"\fad(200,150)" if (fad and fout) else (fad or fout)
        lines.append(f"Dialogue: 0,{ts(a)},{ts(b)},BG,,0,0,0,,{{\\b900\\blur6\\an2\\pos(500,{y})\\fs{fs}{fx}}}{txt}")
hdr=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: BG,Superclarendon,170,{COLOR},{COLOR},&HA0000000,&H00000000,1,0,0,0,100,100,0,0,1,3,0,2,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
open("bg.ass","w").write(hdr+"\n".join(lines)+"\n"); print(len(lines),"bg lines")
