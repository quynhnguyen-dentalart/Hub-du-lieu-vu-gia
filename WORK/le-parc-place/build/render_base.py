# Base picture renderer: EDL -> 1080x1920 30fps graded video with DNA transitions.
import json, subprocess, numpy as np, cv2, math, sys
W, H, FPS = 1080, 1920, 30
SRC = "source/"
CAL = 1.00  # Haar proxy->output calibration (re-measured on base v1)
TOTAL = json.load(open("build/timeline_audio.json"))["total"]
A = json.load(open("analysis_src.json"))

# ---------- EDL (output seconds) ----------
# kind: A (talking, full-res crop), B (b-roll full frame), BG (blurred dark mograph background)
EDL = [
 # S1 hook: push-in 5.9%/s
 dict(t0=0.00,  t1=4.78,  kind="A", src="DJI_0100", s=1.09, f0=0.135, f1=0.162),
 # S2 VO
 dict(t0=4.78,  t1=7.25,  kind="B", src="DJI_0148", s=0.30),
 dict(t0=7.25,  t1=8.10,  kind="B", src="DJI_0147", s=8.50),
 dict(t0=8.10,  t1=9.10,  kind="B", src="DJI_0147", s=4.30),
 dict(t0=9.10,  t1=13.61, kind="B", src="DJI_0149", s=0.20),
 # S3 A-roll, jump punch +8% at the pause after "ParkCity,"
 dict(t0=13.61, t1=15.45, kind="A", src="DJI_0127", s=0.90, f0=0.140, f1=0.140),
 dict(t0=15.45, t1=20.04, kind="A", src="DJI_0127", s=0.90+(15.45-13.61), f0=0.152, f1=0.152),
 # S4 VO mograph bg
 dict(t0=20.04, t1=26.47, kind="BG", src="DJI_0148", s=0.00, rate=0.45),
 # S5 A-roll with pause removed (src 2.28-2.45) -> jump punch +7%
 dict(t0=26.47, t1=27.07, kind="A", src="DJI_0106", s=1.68, f0=0.140, f1=0.140),
 dict(t0=27.07, t1=30.73, kind="A", src="DJI_0106", s=2.45, f0=0.150, f1=0.150),
 # S6 VO
 dict(t0=30.73, t1=34.18, kind="B", src="DJI_0147", s=17.20),
 dict(t0=34.18, t1=37.60, kind="B", src="DJI_0148", s=5.20),
 dict(t0=37.60, t1=39.95, kind="B", src="DJI_0151", s=5.30),
 dict(t0=39.95, t1=43.58, kind="B", src="DJI_0147", s=29.60),
 # S7 VO
 dict(t0=43.58, t1=52.00, kind="BG", src="DJI_0149", s=4.70, rate=0.32),
 dict(t0=52.00, t1=55.50, kind="B", src="DJI_0148", s=26.20),
 dict(t0=55.50, t1=58.00, kind="B", src="DJI_0147", s=0.00),
 dict(t0=58.00, t1=66.45, kind="BG", src="DJI_0148", s=8.62, rate=0.27),
 # S8 VO
 dict(t0=66.45, t1=73.33, kind="BG", src="DJI_0149", s=0.00, rate=1.0),
 dict(t0=73.33, t1=77.90, kind="B", src="DJI_0148", s=17.20),
 dict(t0=77.90, t1=80.45, kind="B", src="DJI_0151", s=7.70),
 # S9 CTA
 dict(t0=80.45, t1=83.40, kind="B", src="DJI_0151", s=10.30),
 dict(t0=83.40, t1=86.52, kind="B", src="DJI_0147", s=20.70),
 dict(t0=86.52, t1=TOTAL, kind="BG", src="DJI_0147", s=29.60, rate=0.6),
]
TRANS = [  # (type, cut time, duration)
 ("peel", 4.78, 0.27), ("spin", 43.58, 0.17), ("leak", 66.45, 0.43), ("blurflash", 80.45, 0.37)]

# ---------- grading (R35) ----------
def grade_params(src, start, dur):
    """Measure a clip window and derive levels / WB / saturation corrections."""
    raw = subprocess.run(["ffmpeg","-loglevel","error","-ss",str(start),"-i",SRC+src+".MP4","-t",str(max(dur,0.5)),
        "-vf","fps=2,scale=270:480","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True,check=True).stdout
    fr = np.frombuffer(raw,np.uint8).reshape(-1,480,270,3).astype(np.float32)
    g = fr.mean(axis=3)
    p2, p98 = np.percentile(g,2), np.percentile(g,98)
    return dict(p2=float(p2), p98=float(p98))
def make_lut(p, dark=False):
    lo, hi = p["p2"], p["p98"]
    x = np.arange(256, dtype=np.float32)
    tgt_lo, tgt_hi = (32, 212) if not dark else (8, 95)
    y = (x - lo) / max(hi - lo, 1) * (tgt_hi - tgt_lo) + tgt_lo
    # soft shoulder for highlights (filmic roll-off)
    y = np.where(y > tgt_hi - 20, tgt_hi - 20 + (y - (tgt_hi - 20)) * 0.55, y)
    return np.clip(y, 0, 255).astype(np.uint8)
def apply_grade(img, lut, warm=True, sat=1.0):
    img = cv2.LUT(img, lut)
    f = img.astype(np.float32)
    if warm:   # BGR: warm WB, R-B target ~ +30
        b, g, r = f[..., 0], f[..., 1], f[..., 2]
        cur = (r - b).mean()
        sh = (30 - cur) / 2
        f[..., 2] = r + sh; f[..., 0] = b - sh
    if sat != 1.0:
        gray = f.mean(axis=2, keepdims=True); f = gray + (f - gray) * sat
    return np.clip(f, 0, 255).astype(np.uint8)
def sat_factor(src, start, dur, lut):
    raw = subprocess.run(["ffmpeg","-loglevel","error","-ss",str(start),"-i",SRC+src+".MP4","-t",str(max(dur,0.5)),
        "-vf","fps=2,scale=270:480","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True,check=True).stdout
    fr = np.frombuffer(raw,np.uint8).reshape(-1,480,270,3)
    s = np.mean([cv2.cvtColor(cv2.LUT(x,lut),cv2.COLOR_BGR2HSV)[...,1].mean() for x in fr])
    return float(np.clip(102.0 / max(s,1), 0.75, 1.35))   # target mean S ~40%

# ---------- face track for A-roll framing ----------
def face_track(src):
    rows = A[src]; pts = [(r["t"], (r["face"][0]+r["face"][2]/2)/540, (r["face"][1]+r["face"][3]/2)/960, r["face"][3]/960) for r in rows if "face" in r]
    pts = np.array(pts)
    med = np.median(pts[:,3]); pts = pts[np.abs(pts[:,3]-med) < 0.35*med]   # drop false detections
    return pts
def smooth_at(pts, t, win=1.5):
    m = np.abs(pts[:,0]-t) <= win/2
    sel = pts[m] if m.sum() >= 2 else pts[np.argsort(np.abs(pts[:,0]-t))[:3]]
    return sel[:,1].mean(), sel[:,2].mean(), sel[:,3].mean()

# ---------- readers ----------
class Reader:
    def __init__(self, seg):
        self.seg = seg; d = seg["t1"] - seg["t0"]
        rate = seg.get("rate", 1.0)
        full = seg["kind"] == "A"
        sw, sh = (1728, 3072) if full else (W, H)
        srcdur = d * rate + 0.2
        vf = f"fps={FPS/rate:.6f}" + ("" if full else f",scale={W}:{H}:flags=lanczos")
        if rate != 1.0: vf = f"setpts=PTS/{rate},fps={FPS}" + ("" if full else f",scale={W}:{H}:flags=lanczos")
        self.p = subprocess.Popen(["ffmpeg","-loglevel","error","-ss",str(seg["s"]),"-i",SRC+seg["src"]+".MP4","-t",f"{srcdur:.3f}",
            "-map","0:v:0","-vf",vf,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
        self.sw, self.sh = sw, sh; self.last = None
        p = grade_params(seg["src"], seg["s"], d*rate)
        self.lut = make_lut(p, dark=False)
        self.sat = sat_factor(seg["src"], seg["s"], d*rate, self.lut)
        if full: self.track = face_track(seg["src"])
    def read(self):
        b = self.p.stdout.read(self.sw*self.sh*3)
        if len(b) == self.sw*self.sh*3: self.last = np.frombuffer(b,np.uint8).reshape(self.sh,self.sw,3)
        return self.last
    def frame(self, t):
        seg = self.seg; img = self.read()
        if seg["kind"] == "A":
            u = (t - seg["t0"]) / (seg["t1"] - seg["t0"])
            e = u*u*(3-2*u)                           # ease-in-out push
            fx, fy, fh = smooth_at(self.track, seg["s"] + (t - seg["t0"]), 1.2)
            target = seg["f0"] + (seg["f1"] - seg["f0"]) * e
            z = float(np.clip(target / (fh * CAL), 1.0, 2.2))
            cw, ch = 1/z, 1/z
            left = np.clip(fx - 0.5*cw, 0, 1-cw); top = np.clip(fy - 0.37*ch, 0, 1-ch)
            x0, y0, x1 = left*self.sw, top*self.sh, (left+cw)*self.sw
            s = W / (x1 - x0)
            M = np.float32([[s,0,-x0*s],[0,s,-y0*s]])
            out = cv2.warpAffine(img, M, (W,H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)
            return apply_grade(out, self.lut, True, self.sat)
        if seg["kind"] == "B":
            return apply_grade(img, self.lut, True, self.sat)
        # BG: blurred, dark, desaturated, slow virtual-camera zoom (MAP grammar)
        u = (t - seg["t0"]) / (seg["t1"] - seg["t0"]); z = 1.0 + 0.08*u
        M = cv2.getRotationMatrix2D((W/2,H/2), 0, z)
        im = cv2.warpAffine(img, M, (W,H), borderMode=cv2.BORDER_REFLECT)
        small = cv2.resize(im, (W//6, H//6), interpolation=cv2.INTER_AREA)
        small = cv2.GaussianBlur(small, (0,0), 4)
        im = cv2.resize(small, (W,H), interpolation=cv2.INTER_CUBIC).astype(np.float32)
        gray = im.mean(axis=2, keepdims=True); im = gray + (im-gray)*0.55
        im = im*0.33 + np.array([6,4,0],np.float32)   # slight cool-dark base
        return np.clip(im,0,255).astype(np.uint8)

# ---------- transitions ----------
def smooth(x): x = np.clip(x,0,1); return x*x*(3-2*x)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
def peel(out_img, in_img, p):
    """Page curl from bottom-right corner to top-left; p in [0,1]."""
    if p <= 0: return out_img
    if p >= 1: return in_img
    n = np.array([1/W, 1/H], np.float32); n /= np.linalg.norm(n)
    # fold line: points with dot(n, (W-x, H-y)) = d
    dmax = (W*n[0] + H*n[1]); d = p * dmax * 1.02
    u = (W-XX)*n[0] + (H-YY)*n[1]                  # distance from BR corner along diagonal normal
    res = out_img.copy()
    peeled = u < d
    res[peeled] = in_img[peeled]
    # flap: reflect pixels across the fold line; region with d <= u <= 2d mirrors the peeled corner
    flap = (u >= d) & (u <= 2*d)
    # reflected point lies in frame?
    rx = XX + 2*(u-d)*n[0]; ry = YY + 2*(u-d)*n[1]
    inside = (rx >= 0) & (rx < W) & (ry >= 0) & (ry < H)
    m = flap & inside
    shade = np.clip(1 - (u - d) / max(d, 1) * 0.35, 0.6, 1.0)
    col = np.stack([shade*238, shade*240, shade*242], -1)
    res[m] = col[m].astype(np.uint8)
    # soft shadow on the page edge
    sh = (u >= 2*d) & (u < 2*d + 18) & inside
    res[sh] = (res[sh].astype(np.float32) * 0.72).astype(np.uint8)
    return res
def spin(img, k, sign):
    """k in [0,1] strength; rotate + zoom + mirror tiling + motion blur."""
    ang = sign * 90 * k; z = 1 + 0.6*k
    M = cv2.getRotationMatrix2D((W/2,H/2), ang, z)
    a = cv2.warpAffine(img, M, (W,H), borderMode=cv2.BORDER_REFLECT)
    if k > 0.05:
        ksz = int(2 + 40*k); ker = np.zeros((ksz,ksz),np.float32); ker[ksz//2,:] = 1/ksz
        a = cv2.filter2D(a, -1, ker)
    return a
def leak(img, k, after):
    f = img.astype(np.float32)
    white = smooth(k)
    f = f*(1-white) + 255*white
    if after:
        g = np.exp(-(((XX-W*0.15)/(W*0.9))**2 + ((YY-H*0.3)/(H*0.7))**2))
        col = np.stack([g*40, g*120, g*255], -1)  # BGR warm orange-red
        f = f + col*(0.9*(1-white))*min(1,k*3)
    return np.clip(f,0,255).astype(np.uint8)
def blurflash(img, k):
    ksz = int(1 + 90*k)
    if ksz > 2:
        ker = np.zeros((ksz,ksz),np.float32); ker[:,ksz//2] = 1/ksz; img = cv2.filter2D(img,-1,ker)
    w = smooth((k-0.35)/0.65)
    f = img.astype(np.float32)*(1-w) + np.array([214,236,255],np.float32)*w
    return np.clip(f,0,255).astype(np.uint8)

# ---------- main loop ----------
enc = subprocess.Popen(["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
    "-c:v","libx264","-preset","medium","-crf","15","-pix_fmt","yuv420p","-movflags","+faststart","build/base.mp4"],stdin=subprocess.PIPE)
nframes = int(round(TOTAL*FPS))
readers = {}
def seg_at(t):
    for i,s in enumerate(EDL):
        if s["t0"] <= t < s["t1"]: return i
    return len(EDL)-1
def get(i, t):
    if i not in readers:
        readers[i] = Reader(EDL[i])
        for j in list(readers):
            if j < i-1: readers[j].p.kill(); del readers[j]
    return readers[i].frame(t)
last_out = None
for fi in range(nframes):
    t = fi / FPS; i = seg_at(t)
    img = get(i, t)
    for typ, c, d in TRANS:
        if typ == "peel":
            if c <= t < c + d and last_out is not None:
                img = peel(last_out, img, (t - c) / d)
            continue
        if c - d/2 <= t < c + d/2:
            k = 1 - abs(((t - (c - d/2)) / d) * 2 - 1)   # 0 -> 1 at the cut -> 0
            if typ == "spin": img = spin(img, k, -1 if t < c else 1)
            elif typ == "leak": img = leak(img, k, t >= c)
            elif typ == "blurflash": img = blurflash(img, k)
    if any(typ == "peel" and t < c for typ, c, d in TRANS) and t >= 4.78 - 2/FPS: last_out = img.copy()
    enc.stdin.write(img.tobytes())
    if fi % 300 == 0: print(f"{t:6.2f}s / {TOTAL}", flush=True)
enc.stdin.close(); enc.wait()
json.dump({"EDL":EDL,"TRANS":TRANS,"total":TOTAL},open("build/timeline_video.json","w"),indent=1)
print("done")
