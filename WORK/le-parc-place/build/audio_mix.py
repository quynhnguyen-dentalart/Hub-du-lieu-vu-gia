# Original BGM (78 BPM, bass-heavy ambient), SFX, ducking and loudness mastering (R31-R34).
import numpy as np, json, subprocess, re
SR = 48000
TL = json.load(open("build/timeline_audio.json")); TOTAL = TL["total"]
N = int(TOTAL * SR)
rng = np.random.default_rng(7)
t = np.arange(N) / SR
BPM = 78; beat = 60 / BPM; bar = 4 * beat

def midi(m): return 440 * 2 ** ((m - 69) / 12)
def env_adsr(n, a, d, s, r, sus_len):
    e = np.concatenate([np.linspace(0, 1, max(1,int(a*SR))), np.linspace(1, s, max(1,int(d*SR))),
                        np.full(max(1,int(sus_len*SR)), s), np.linspace(s, 0, max(1,int(r*SR)))])
    return e[:n] if len(e) >= n else np.pad(e, (0, n-len(e)))
def lowpass(x, fc):
    a = np.exp(-2*np.pi*fc/SR); y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc = (1-a)*x[i] + a*acc; y[i] = acc
    return y
def lp_fast(x, fc):   # one-pole via cumulative filter using scipy if present
    from scipy.signal import lfilter
    a = np.exp(-2*np.pi*fc/SR); return lfilter([1-a], [1, -a], x)
def hp_fast(x, fc): return x - lp_fast(x, fc)

L = np.zeros(N); R = np.zeros(N)
# progression: Dmaj9 | Bm9 | Gmaj9 | Asus4->A   (2 bars each)
prog = [(50, [62, 66, 69, 73, 76]), (47, [62, 66, 69, 71, 74]), (43, [62, 66, 67, 71, 74]), (45, [62, 64, 69, 71, 73])]
nbars = int(np.ceil(TOTAL / bar)) + 1
for b in range(0, nbars, 2):
    root, chord = prog[(b // 2) % 4]
    st = int(b * bar * SR); ln = int(2 * bar * SR)
    if st >= N: break
    seg = np.arange(min(ln + int(1.5*SR), N - st)) / SR
    # pad: detuned sines, slow attack, stereo spread
    e = env_adsr(len(seg), 0.9, 0.5, 0.8, 1.4, 2*bar - 1.4)
    for k, m in enumerate(chord):
        f = midi(m)
        for det, pan in ((-0.12, 0.25), (0.12, 0.75)):
            ph = rng.uniform(0, 2*np.pi)
            v = (np.sin(2*np.pi*(f+det)*seg + ph) + 0.25*np.sin(2*np.pi*2*(f+det)*seg + ph)) * e * 0.035
            L[st:st+len(seg)] += v * (1-pan); R[st:st+len(seg)] += v * pan
    # sub bass sustained (60-110 Hz) with gentle pulse on beats 1 and "2-and"
    fb = midi(root - 12) if midi(root-12) > 55 else midi(root)
    for hit in (0, 1.5, 4, 5.5):
        hs = st + int(hit * beat * SR)
        if hs >= N: continue
        n = min(int(1.6*beat*SR), N - hs); x = np.arange(n)/SR
        v = np.sin(2*np.pi*fb*x) * np.exp(-x*1.6) * 0.22 + np.sin(2*np.pi*2*fb*x) * np.exp(-x*3) * 0.04
        L[hs:hs+n] += v; R[hs:hs+n] += v
# soft kick on beats 1 & 3, light shaker on off-beats
nbeats = int(TOTAL / beat) + 1
for k in range(nbeats):
    s0 = int(k * beat * SR)
    if s0 >= N: break
    if k % 2 == 0:
        n = min(int(0.35*SR), N - s0); x = np.arange(n)/SR
        f = 48 + 70*np.exp(-x*30); v = np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-x*9) * 0.30
        L[s0:s0+n] += v; R[s0:s0+n] += v
    so = s0 + int(beat/2*SR)
    if so < N:
        n = min(int(0.06*SR), N - so); nz = hp_fast(rng.standard_normal(n), 6000) * np.exp(-np.arange(n)/SR*70) * 0.025
        L[so:so+n] += nz*0.8; R[so:so+n] += nz
# sparse bell arpeggio (eighths, every other bar) for luxury sparkle
for b in range(1, nbars, 2):
    root, chord = prog[(b // 2) % 4]
    for j, m in enumerate([chord[2]+12, chord[3]+12, chord[4], chord[3]+12]):
        s0 = int((b*bar + j*beat) * SR)
        if s0 >= N: break
        n = min(int(1.2*SR), N - s0); x = np.arange(n)/SR
        v = (np.sin(2*np.pi*midi(m)*x) + 0.3*np.sin(2*np.pi*midi(m)*2.01*x)) * np.exp(-x*4) * 0.03
        pan = 0.3 + 0.4*(j % 2); L[s0:s0+n] += v*(1-pan); R[s0:s0+n] += v*pan
bgm = np.stack([L, R], 1)
# ending: let the last chord ring, fade last 1.2 s
fo = int(1.2*SR); bgm[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.5

# ---------- SFX ----------
sfx = np.zeros((N, 2))
def place(x, at, gain=1.0, pan=0.5):
    s0 = int(at * SR); n = min(len(x), N - s0)
    if n <= 0 or s0 < 0: return
    sfx[s0:s0+n, 0] += x[:n] * gain * (1-pan) * 2; sfx[s0:s0+n, 1] += x[:n] * gain * pan * 2
def whoosh(dur, f0, f1, peak=0.5):
    n = int(dur*SR); x = np.arange(n)/SR; nz = rng.standard_normal(n)
    from scipy.signal import lfilter
    out = np.zeros(n); fc = f0 * (f1/f0) ** (x/dur)
    # time-varying band via chunked filtering
    for i in range(0, n, 1024):
        c = fc[i]; seg = nz[i:i+1024]
        out[i:i+1024] = hp_fast(lp_fast(seg, c*1.6), c*0.5)
    e = np.sin(np.pi * np.clip(x/dur, 0, 1)) ** 1.5
    e = np.where(x/dur < peak, np.sin(np.pi/2 * x/(dur*peak)), np.cos(np.pi/2 * (x-dur*peak)/(dur*(1-peak)))) ** 2
    return out * e / (np.abs(out).max() + 1e-9)
def pop(f=900):
    n = int(0.09*SR); x = np.arange(n)/SR; fr = f*np.exp(-x*18) + 250
    return np.sin(2*np.pi*np.cumsum(fr)/SR) * np.exp(-x*45) + 0.3*rng.standard_normal(n)*np.exp(-x*300)
def boom():
    n = int(0.9*SR); x = np.arange(n)/SR; f = 40 + 60*np.exp(-x*12)
    return np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-x*4.5)
def sting():
    n = int(1.6*SR); x = np.arange(n)/SR; v = np.zeros(n)
    for m in (74, 78, 81, 86): v += np.sin(2*np.pi*midi(m)*x) * np.exp(-x*2.2)
    return v / 4
EV = []
def add(name, x, at, g, pan=0.5): place(x, at, g, pan); EV.append((name, round(at, 2)))
add("paper swish (page peel)", whoosh(0.34, 5000, 1200, 0.35), 4.74, 0.35, 0.6)
add("whoosh (spin)", whoosh(0.45, 400, 4000, 0.5), 43.58 - 0.24, 0.40, 0.4)
add("riser whoosh (light leak)", whoosh(0.32, 600, 6000, 0.85), 66.45 - 0.29, 0.38)
add("impact (light leak)", boom(), 66.45, 0.55)
add("whoosh (blur flash)", whoosh(0.40, 3000, 500, 0.4), 80.45 - 0.2, 0.36, 0.55)
add("pop (77,4 HA)", pop(950), 47.96, 0.30)
add("pop (cards)", pop(820), 58.98, 0.26, 0.45)
add("pop (4 tầng)", pop(1000), 68.84, 0.30)
add("end sting", sting(), TOTAL - 1.55, 0.22)

# ---------- dialogue + ducking ----------
dia = np.fromfile("build/dialog.f32", dtype=np.float32).astype(np.float64)[:N]
dia = np.pad(dia, (0, N - len(dia)))
from scipy.signal import lfilter
env = np.sqrt(lp_fast(dia**2, 8))
speech = env > 10**(-45/20)
# hold speech flag across short gaps (<0.45 s) so the music doesn't pump between words
k = int(0.45*SR); idx = np.where(speech)[0]
held = np.zeros(N, bool)
if len(idx):
    gaps = np.diff(idx); starts = np.r_[idx[0], idx[1:][gaps > k]]; ends = np.r_[idx[:-1][gaps > k], idx[-1]]
    for a, b in zip(starts, ends): held[a:b] = True
duck_db = np.where(held, 0.0, 4.0)                  # +4 dB lift when nobody speaks (R32)
g = 10 ** (lfilter([1-np.exp(-1/(0.25*SR))], [1, -np.exp(-1/(0.25*SR))], duck_db) / 20)

def lufs(x):
    p = subprocess.run(["ffmpeg","-hide_banner","-f","f64le","-ar",str(SR),"-ac",str(x.shape[1] if x.ndim>1 else 1),"-i","-","-af","ebur128","-f","null","-"],
                       input=np.ascontiguousarray(x).tobytes(), capture_output=True).stderr.decode()
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", p)[-1])
dI = lufs(dia[held]) if held.any() else lufs(dia)
bI = lufs(bgm)
target_bgm = dI + 3.0 - 10.0                         # dialog is dual-mono (+3 LU as stereo); 10 LU under voice (R32)
bgm *= 10 ** ((target_bgm - bI) / 20)
bgm *= g[:, None]
mix = np.stack([dia, dia], 1) + bgm + sfx
np.save("build/stems_info.npy", np.array([dI, bI, target_bgm]))
# write pre-master and stems
def wr(x, path):
    subprocess.run(["ffmpeg","-loglevel","error","-y","-f","f64le","-ar",str(SR),"-ac","2","-i","-","-c:a","pcm_s24le",path],
                   input=np.ascontiguousarray(x).tobytes(), check=True)
wr(np.stack([dia, dia], 1), "build/stem_dialog.wav"); wr(bgm, "build/stem_bgm.wav"); wr(sfx, "build/stem_sfx.wav"); wr(mix, "build/premix.wav")
json.dump({"sfx": EV, "dialog_LUFS_speech": dI, "bgm_target_LUFS": target_bgm}, open("build/audio_report.json","w"), ensure_ascii=False, indent=1)
print("dialog(speech) LUFS", round(dI,1), "bgm set to", round(target_bgm,1), "SFX", len(EV))
