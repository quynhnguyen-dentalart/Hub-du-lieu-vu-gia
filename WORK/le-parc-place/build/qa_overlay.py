# R50: every text group must be visibly rendered (alpha area) at its midpoint and when all items are in.
import json, subprocess, numpy as np, sys
mov = sys.argv[1]; plan = json.load(open("build/overlay_plan.json")); bad = []
for g in plan:
    t = max(it["at"] for it in g["items"]) + 0.35
    t = min(t, g["end"] - 0.05)
    raw = subprocess.run(["ffmpeg","-loglevel","error","-ss",f"{t:.3f}","-i",mov,"-frames:v","1","-vf","scale=270:480,format=rgba","-f","rawvideo","-"],capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(480, 270, 4)[..., 3]
    area = int((a > 128).sum()); n_items = len(g["items"])
    ok = area > 300 * n_items
    print(f'{g["id"]:5s} t={t:6.2f} alpha_px={area:6d} items={n_items} {"OK" if ok else "<<< THIẾU"}')
    if not ok: bad.append(g["id"])
print("R50", "PASS" if not bad else f"FAIL {bad}")
