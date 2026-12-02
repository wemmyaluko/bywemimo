import json,re
words=[dict(w=w["w"].strip(),s=w["s"],e=w["e"]) for seg in json.load(open("rough_transcript.json")) for w in seg["words"]]
FIX={"cloud":"claude","buywemimoo":"bywemimo",".com,":".com,","ebook":"e-book","ebook.":"e-book.","ebook,":"e-book,","websites?":"website?"}
for w in words:
    w["w"]=FIX.get(w["w"].lower(),w["w"]).lower()
# merge ".com" into previous word, fix 'with'->'i put' (audio: "...sections. I put my own prompt")
out=[]
for w in words:
    if w["w"].startswith(".") and out: out[-1]["w"]+=w["w"]; out[-1]["e"]=w["e"]; continue
    if w["w"] in ("wemimo","wemimo.com","wemimo.com,") and out and out[-1]["w"]=="by": out[-1]["w"]="by"+w["w"]; out[-1]["e"]=w["e"]; continue
    if w["w"]=="with" and out and out[-1]["w"].startswith("sections"): out[-1]["w"]="sections."; w["w"]="i put"
    if w["w"]=="created" and out and out[-1]["w"]=="i" and out[-1]["s"]==0: w["w"]="just created"
    out.append(w)
words=out
# chunk
chunks=[];cur=[]
for i,w in enumerate(words):
    cur.append(w); txt=" ".join(x["w"] for x in cur)
    nxt=words[i+1] if i+1<len(words) else None
    brk = re.search(r"[.,?!]$",w["w"]) or len(cur)>=4 or len(txt)>=15 or (nxt and nxt["s"]-w["e"]>0.25)
    if nxt and len(txt+" "+nxt["w"])>18: brk=True
    if brk or not nxt: chunks.append(cur);cur=[]
def ts(t): h=int(t//3600);m=int(t%3600//60);s=t%60; return f"{h}:{m:02d}:{s:05.2f}"
END=46.00
lines=[]
for i,c in enumerate(chunks):
    s=c[0]["s"]; e=chunks[i+1][0]["s"] if i+1<len(chunks) else END
    if e-c[-1]["e"]>0.6: e=c[-1]["e"]+0.35
    t=" ".join(x["w"] for x in c).rstrip(".,")
    lines.append(f"Dialogue: 0,{ts(s)},{ts(e)},Sub,,0,0,0,,{{\\blur5}}{t}")
KW=[] and [(0.52,1.72,"e-book"),(1.76,4.25,"claude code"),(5.72,7.30,"bywemimo.com"),(21.74,23.50,"portfolio"),
    (34.95,36.60,"copy & paste"),(37.95,39.60,"colors"),(40.90,43.22,"link in bio")]
for s,e,t in KW:
    size=min(190,int(820/(len(t)*0.62)))
    anim=r"{\blur8\fad(140,120)\fscx104\fscy104\t(0,280,\fscx100\fscy100)}"
    lines.append(f"Dialogue: 1,{ts(s)},{ts(e)},Title,,0,0,0,,{{\\fs{size}}}{anim}{t}")
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Courier New,66,&H00FFFFFF,&H00FFFFFF,&H70000000,&HA0000000,1,0,0,0,100,100,0,0,1,3,0,2,60,180,470,1
Style: Title,Georgia,200,&H00A0EBF5,&H00A0EBF5,&H80000000,&H00000000,1,1,0,0,100,100,-4,0,1,4,0,2,60,180,725,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
lines=[l for l in lines if not l.endswith("thank you")]
open("subs_v3.ass","w").write(hdr+"\n".join(lines)+"\n")
print(len(chunks),"subtitle chunks"); [print(l) for l in lines[:6]]
