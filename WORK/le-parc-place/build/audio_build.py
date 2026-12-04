# Build the dialogue track: trims, pause compression (R7/R8), scene timeline.
import subprocess, numpy as np, json, re
SR=48000; G=0.14  # gap between scene audio clips (s)
S="source/"
def load(path, a=None, b=None):
    cmd=["ffmpeg","-loglevel","error"]+(["-ss",str(a)] if a is not None else [])+["-i",path]+(["-t",str(b-a)] if b is not None else [])+["-map","0:a:0","-ac","1","-ar",str(SR),"-f","f32le","-"]
    return np.frombuffer(subprocess.run(cmd,capture_output=True,check=True).stdout,dtype=np.float32).copy()
def lufs_gain(x, target):
    p=subprocess.run(["ffmpeg","-hide_banner","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af","ebur128","-f","null","-"],input=x.tobytes(),capture_output=True).stderr.decode()
    I=float(re.findall(r"I:\s+(-?[\d.]+) LUFS",p)[-1]); return x*10**((target-I)/20), I
def silences(x, thr=-40, dmin=0.1):
    hop=int(SR*0.01); e=np.array([np.sqrt(np.mean(x[i:i+hop]**2)+1e-12) for i in range(0,len(x)-hop,hop)]); q=20*np.log10(e)<thr
    out=[];st=None
    for i,v in enumerate(q):
        if v and st is None: st=i
        if not v and st is not None:
            if (i-st)*0.01>=dmin: out.append((st*0.01,i*0.01))
            st=None
    if st is not None: out.append((st*0.01,len(q)*0.01))
    return out
def compress(x, maxp=0.40, keep=0.30):
    """Shorten internal pauses > maxp to keep. Returns new audio and list of (t_old_start,removed) for time remap."""
    sil=silences(x); cuts=[]
    for a,b in sil:
        if a<0.05 or b>len(x)/SR-0.05: continue
        if b-a>maxp:
            m=(a+b)/2; r=(b-a)-keep; cuts.append((m-r/2,m+r/2))
    keepmask=np.ones(len(x),bool)
    for a,b in cuts: keepmask[int(a*SR):int(b*SR)]=False
    return x[keepmask], cuts
scenes=[
 dict(id="s1",kind="A",src="DJI_0100",a=1.16,b=5.87),
 dict(id="s2",kind="VO",src="VOICE_CANH_2"),
 dict(id="s3",kind="A",src="DJI_0127",a=0.97,b=7.26),
 dict(id="s4",kind="VO",src="VOICE_CANH_4"),
 dict(id="s5",kind="A",src="DJI_0106",a=1.75,b=6.04),
 dict(id="s6",kind="VO",src="VOICE_CANH_6"),
 dict(id="s7",kind="VO",src="VOICE_CANH_7"),
 dict(id="s8",kind="VO",src="VOICE_CANH_8"),
 dict(id="s9",kind="VO",src="VOICE_CANH_9"),
]
track=[];t=0.0;TAIL=1.8
for sc in scenes:
    if sc["kind"]=="A":
        x=load(S+sc["src"]+".MP4",sc["a"],sc["b"]); x,_=lufs_gain(x,-16.0)
        x,cuts=compress(x)
    else:
        raw=load(S+sc["src"]+".wav"); sil=silences(raw)
        a=max(0,sil[0][1]-0.06) if sil and sil[0][0]<0.02 else 0.0
        lastend=sil[-1][0] if sil and sil[-1][1]>=len(raw)/SR-0.02 else len(raw)/SR
        b=min(len(raw)/SR,lastend+0.08); sc["a"],sc["b"]=round(a,3),round(b,3)
        x=raw[int(a*SR):int(b*SR)]; x,_=lufs_gain(x,-16.0); x,cuts=compress(x)
    fade=int(0.005*SR); x[:fade]*=np.linspace(0,1,fade); x[-fade:]*=np.linspace(1,0,fade)
    sc["cuts_rel"]=[(round(c0,3),round(c1,3)) for c0,c1 in cuts]   # relative to clip in-point (before compression)
    sc["start"]=round(t,3); sc["dur"]=round(len(x)/SR,3); sc["end"]=round(t+sc["dur"],3)
    track.append((t,x)); t=sc["end"]+G
total=scenes[-1]["end"]+TAIL
out=np.zeros(int(total*SR)+SR,np.float32)
for st,x in track: out[int(st*SR):int(st*SR)+len(x)]+=x
out=out[:int(total*SR)]
out.astype(np.float32).tofile("build/dialog.f32")
json.dump({"total":round(total,3),"gap":G,"scenes":scenes},open("build/timeline_audio.json","w"),indent=1,ensure_ascii=False)
for s in scenes: print(s["id"],s["src"],"in",s.get("a"),"out",s.get("b"),"→",s["start"],"-",s["end"],"dur",s["dur"],"cuts",s["cuts_rel"])
print("TOTAL",round(total,2))
