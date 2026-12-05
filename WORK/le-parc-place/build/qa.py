# Self-QA of v1.mp4 against locked-rules.md (measured, not assumed).
import json, subprocess, re, numpy as np, cv2, sys
V = sys.argv[1]; OUT = {}
def sh(c): return subprocess.run(c, capture_output=True, text=True).stdout + subprocess.run(c, capture_output=True, text=True).stderr
# R1
p = json.loads(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration,bit_rate:stream=codec_name,width,height,r_frame_rate,sample_rate,channels,bit_rate","-of","json",V],capture_output=True,text=True).stdout)
OUT["R1"] = p
# R31
e = subprocess.run(["ffmpeg","-hide_banner","-i",V,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
OUT["R31"] = dict(I=float(re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1]), LRA=float(re.findall(r"LRA:\s+(-?[\d.]+) LU",e)[-1]), TP=float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS",e)[-1]))
# R7 pauses in dialogue stem
s = subprocess.run(["ffmpeg","-hide_banner","-i","build/stem_dialog.wav","-af","silencedetect=n=-40dB:d=0.15","-f","null","-"],capture_output=True,text=True).stderr
sil = [(float(a), float(b)) for a, b in re.findall(r"silence_start: ([\d.]+).*?silence_end: ([\d.]+)", s.replace("\n"," "))]
dur = float(p["format"]["duration"])
inner = [(a, b) for a, b in sil if a > 0.2 and b < json.load(open("build/timeline_audio.json"))["scenes"][-1]["end"] - 0.01]
OUT["R7"] = dict(n_pauses=len(inner), max_ms=round(max((b-a) for a, b in inner)*1000) if inner else 0, over400=[(round(a,2),round(b-a,3)) for a,b in inner if b-a>0.40])
# R32 voice vs bgm
def I(f):
    e = subprocess.run(["ffmpeg","-hide_banner","-i",f,"-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1])
OUT["R32"] = dict(dialog=I("build/stem_dialog.wav"), bgm=I("build/stem_bgm.wav"))
OUT["R32"]["diff_LU"] = round(OUT["R32"]["dialog"] - OUT["R32"]["bgm"], 1)
# R19 sync: overlay item times vs keyword word starts
W = json.load(open("build/words_out.json")); plan = json.load(open("build/overlay_plan.json"))
d = []
for g in plan:
    for it in g["items"]:
        if it["kind"] in ("main","pop","num","list","chip","phone"):
            near = min(W, key=lambda w: abs(w[0]-it["at"])); d.append(round((it["at"]-near[0])*1000))
OUT["R19"] = dict(n=len(d), median_ms=float(np.median(d)), min_ms=min(d), max_ms=max(d))
# R28 cut stats
tv = json.load(open("build/timeline_video.json")); nb = len(tv["EDL"]) - 1; ns = len(tv["TRANS"])
OUT["R28"] = dict(boundaries=nb, stylized=ns, hard_pct=round((nb-ns)/nb*100,1))
# R6 A-roll shot lengths
alen = [s["t1"]-s["t0"] for s in tv["EDL"] if s["kind"]=="A"]; blen = [s["t1"]-s["t0"] for s in tv["EDL"] if s["kind"]!="A"]
OUT["R6"] = dict(A_shots=len(alen), A_mean=round(np.mean(alen),2), A_min=round(min(alen),2), A_max=round(max(alen),2), all_shots=len(tv["EDL"]), all_mean=round(dur/len(tv["EDL"]),2))
OUT["R21_R23"] = dict(A_pct=round(sum(alen)/dur*100,1), B_footage_pct=round(sum(s["t1"]-s["t0"] for s in tv["EDL"] if s["kind"]=="B")/dur*100,1), mograph_pct=round(sum(s["t1"]-s["t0"] for s in tv["EDL"] if s["kind"]=="BG")/dur*100,1))
# Per-frame: faces vs text, text bands, color
fc = cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
cap = cv2.VideoCapture(V); fps = 30; i = 0; overl = []; bands = []; faces = []; col = {"A":[], "B":[]}
segk = lambda t: next((s["kind"] for s in tv["EDL"] if s["t0"] <= t < s["t1"]), "BG")
while True:
    ok, f = cap.read()
    if not ok: break
    t = i / fps
    if i % 6 == 0:
        k = segk(t); hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); Hh, S, Vv = hsv[...,0], hsv[...,1], hsv[...,2]
        txt = (((Hh>=85)&(Hh<=108)&(S>=150)&(Vv>=200)) | ((Hh>=18)&(Hh<=35)&(S>=140)&(Vv>=225)))
        txt = cv2.morphologyEx(txt.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3,3),np.uint8))
        if k == "A":
            g = cv2.cvtColor(cv2.resize(f,(540,960)), cv2.COLOR_BGR2GRAY)
            fs = fc.detectMultiScale(g, 1.1, 5, minSize=(30,30))
            fs = [q for q in fs if (q[1] + q[3]/2) < 960*0.5]   # real MC face lives in the upper half (R20); drop false hits on text/shirt
            if len(fs):
                x,y,w,h = [v*2 for v in max(fs, key=lambda q:q[2])]
                faces.append((round(t,2), round(h/19.2,1), round((y+h/2)/19.2,1), round((x+w/2)/10.8,1)))
                # face box expanded 15% up for hair
                y0 = max(0, int(y - 0.25*h)); inter = txt[y0:y+h, x:x+w].sum()
                if inter > 150: overl.append((round(t,2), int(inter)))
            if txt.sum() > 2000:
                ys, xs = np.nonzero(txt); bands.append((round(t,2), round(np.percentile(ys,1)/19.2,1), round(np.percentile(ys,99)/19.2,1), round(np.percentile(xs,1)/10.8,1), round(np.percentile(xs,99)/10.8,1)))
        if k in ("A","B"):
            gg = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); b,g_,r = [f[...,c].mean() for c in range(3)]
            col[k].append((gg.mean(), gg.std(), S.mean()/255*100, r-b, np.percentile(gg,2), np.percentile(gg,98), (gg>250).mean()*100))
    i += 1
fa = np.array([x[1] for x in faces]); OUT["R20"] = dict(face_H_pct_median=float(np.median(fa)), p10=float(np.percentile(fa,10)), p90=float(np.percentile(fa,90)), faceY_median=float(np.median([x[2] for x in faces])), faceX_median=float(np.median([x[3] for x in faces])))
OUT["R16_face_text_overlap_frames"] = overl
bt = np.array([b[1:] for b in bands]) if bands else np.zeros((0,4))
OUT["R16_text_bands_Aroll"] = dict(n=len(bands), top_min=float(bt[:,0].min()) if len(bt) else None, bottom_max=float(bt[:,1].max()) if len(bt) else None, left_min=float(bt[:,2].min()) if len(bt) else None, right_max=float(bt[:,3].max()) if len(bt) else None)
for k, v in col.items():
    v = np.array(v); OUT[f"R35_{k}"] = dict(luma=round(v[:,0].mean(),1), std=round(v[:,1].mean(),1), sat_pct=round(v[:,2].mean(),1), R_minus_B=round(v[:,3].mean(),1), p2=round(v[:,4].mean(),1), p98=round(v[:,5].mean(),1), clip_pct=round(v[:,6].mean(),2))
# R4: hook (first scene) must carry 3-4 consecutive text groups of 1.5-2.7 s
hook_end = json.load(open("build/timeline_audio.json"))["scenes"][0]["end"]
hg = [g for g in plan if g["start"] < hook_end]
OUT["R4"] = dict(groups=len(hg), durations=[round(g["end"]-g["start"],2) for g in hg], ok=3 <= len(hg) <= 4 and all(1.5 <= g["end"]-g["start"] <= 2.7 for g in hg))
OUT["R6_ok"] = min(alen) >= 0.8
json.dump(OUT, open(sys.argv[2] if len(sys.argv) > 2 else "QA_report_v1.json","w"), ensure_ascii=False, indent=1, default=float)
print(json.dumps(OUT, ensure_ascii=False, indent=1, default=float)[:6000])
