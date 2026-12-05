# Generates the HyperFrames project (hf/) for the text + motion-graphic layer, per locked-rules R10-R19, R24-R27.
import json, html
TOTAL = json.load(open("build/timeline_audio.json"))["total"]
FONT_FILES = [("300", "italic", "300-italic"), ("400", "normal", "400-normal"), ("700", "normal", "700-normal"), ("900", "italic", "900-italic")]
RANGES = {
 "latin": "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD",
 "latin-ext": "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF",
 "vietnamese": "U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB",
}
faces = "\n".join(
    f"@font-face{{font-family:'BVP';font-style:{st};font-weight:{w};font-display:block;src:url('assets/fonts/be-vietnam-pro-{sub}-{fn}.woff2') format('woff2');unicode-range:{rg};}}"
    for w, st, fn in FONT_FILES for sub, rg in RANGES.items())

# ---- groups: (id, start, end, band, [items]) ; item = (kind, text, at, style)
# kind: lbl (light label), main (heavy italic gradient, light-up), sub (white regular), list (heavy, word reveal),
#       pop (heavy number pop), num (huge number pop), chip (yellow callout), card (cyan glass card), addr (pin + text),
#       floors (podium schematic), note (tiny disclaimer)
G = [
 ("g1a", 0.03, 1.56, "top", [("main","MUA CĂN HỘ",0.03,"c"),("sub","tặng slot ô tô",0.70,"")]),
 ("g1b", 1.58, 3.13, "top", [("main","ĐỊNH DANH",1.60,"c"),("sub","trọn đời",2.26,"")]),
 ("g1c", 3.15, 4.77, "top", [("pop","TIN ĐƯỢC KHÔNG?",3.16,"c")]),
 ("g2a", 6.46, 9.05, "top", [("list","TẦNG ĐẸP?",6.50,"c"),("list","VIEW THOÁNG?",7.34,"c"),("list","TIỆN ÍCH?",8.18,"c")]),
 ("g2b", 11.72,13.60, "top", [("lbl","Mua nhà rồi",11.74,""),("main","XE ĐỖ ĐÂU?",12.40,"c")]),
 ("g3a", 13.78,16.86, "chest", [("lbl","Tại dự án",13.78,""),("main","LE PARC PLACE",13.92,"y"),("sub","ParkCity Hanoi",14.66,"")]),
 ("g3b", 16.90,18.33, "top", [("lbl","Slot ô tô",16.92,""),("main","ĐỊNH DANH",17.70,"c")]),
 ("g3c", 18.36,20.03, "top", [("lbl","Hợp đồng mua bán",18.38,""),("main","CHỖ ĐỂ XE RIÊNG",18.70,"c")]),
 ("g4a", 20.26,22.50, "top", [("main","ĐỊNH DANH",20.28,"c"),("sub","= chỗ đỗ cụ thể",20.96,"")]),
 ("g4b", 22.54,27.05, "top", [("lbl","Trên mẫu hợp đồng ghi rõ",22.54,""),("chip","CĂN HỘ",24.70,"0"),("chip","TẦNG ĐỂ XE",25.32,"1"),("chip","SỐ SLOT",26.02,"2")]),
 ("g5a", 27.88,30.72, "chest", [("lbl","Tên văn bản",27.90,""),("main","HỢP ĐỒNG MUA BÁN",28.88,"c"),("main","CHỖ ĐỂ XE",29.42,"c")]),
 ("g6a", 30.96,34.17, "top", [("lbl","Căn hộ hình thành trong tương lai",30.96,""),("main","RÕ RÀNG",32.74,"c"),("sub","rất đáng giá",33.02,"")]),
 ("g6b", 35.86,39.94, "top", [("lbl","Đối chiếu ngay khi chọn mua",35.86,""),("list","VỊ TRÍ · THỜI HẠN",36.20,"c|37.16"),("list","CHI PHÍ · ĐIỀU KIỆN",37.70,"c|38.40")]),
 ("g6c", 40.02,43.56, "top", [("lbl","Gia đình có 1 hay",40.02,""),("main","NHIỀU Ô TÔ?",40.72,"c"),("sub","tính phương án ngay từ đầu",41.60,"")]),
 ("g7a", 43.76,51.98, "map", [("lbl","Bên cạnh phương án đỗ xe",43.76,""),("lbl","Le Parc Place nằm trong",45.18,""),("main","PARKCITY HANOI",46.70,"y"),("num","77,4 HA",47.96,"y"),("addr","Lê Trọng Tấn · Dương Nội, Hà Nội",49.62,"")]),
 ("g7c", 52.02,55.48, "top", [("lbl","Căn hộ",52.80,""),("main","2–4 PN",53.30,"y"),("main","+ BIỆT THỰ TRÊN KHÔNG",54.10,"c")]),
 ("g7d", 55.62,57.98, "top", [("lbl","Tầm nhìn",56.12,""),("main","CÔNG VIÊN · HỒ",56.64,"c"),("sub","trung tâm",57.40,"")]),
 ("g7e", 58.06,66.43, "map", [("lbl","Ngay trong khu đô thị",58.06,""),("card","TRƯỜNG QUỐC TẾ|ParkCity Hanoi",58.98,"0"),("card","PARKCITY CLUB|Thể thao · thư giãn",60.60,"1"),("card","TTTM THE LINC|Mua sắm",61.44,"2"),("list","HỌC TẬP · SỨC KHỎE · MUA SẮM",63.40,"w|64.50|65.36")]),
 ("g8a", 66.62,73.31, "map", [("lbl","Trở lại câu chuyện đỗ xe · bố trí",66.62,""),("main","<b class='y4'>4</b> TẦNG ĐỖ XE NỔI",68.84,"c"),("floors","",69.9,"70.36|70.55|70.75|70.98"),("sub","Ánh sáng · gió tự nhiên",71.62,"low"),("note","Hình minh họa",69.9,"")]),
 ("g8b", 75.56,77.88, "top", [("main","VỊ TRÍ ĐỖ XE",75.58,"c"),("sub","→ lối đi thang máy",76.56,"")]),
 ("g8c", 78.26,80.43, "top", [("main","THUẬN TIỆN",78.28,"c"),("sub","mỗi ngày",79.94,"")]),
 ("g9a", 82.58,86.50, "top", [("lbl","Để lại số điện thoại",82.60,""),("main","NHẬN MẶT BẰNG",83.86,"c"),("sub","& mẫu hợp đồng chỗ để xe",84.76,"")]),
 ("g9b", 86.52,TOTAL, "end", [("lbl","NHẮN TIN NHẬN",86.60,""),("main","MẶT BẰNG",86.75,"c"),("main","& MẪU HỢP ĐỒNG",86.92,"c"),("name","NGUYỄN NAM",87.40,""),("phone","0986 254 566",87.62,"y")]),
]

def item_html(gid, k, it):
    kind, text, at, st = it; iid = f"{gid}-{k}"
    t = text if "<b" in text else html.escape(text)
    if kind == "main":
        cls = "y" if st == "y" else "c"
        return f'<div class="mainwrap" id="{iid}"><div class="main dark">{t}</div><div class="main lit {cls}" data-layout-allow-occlusion>{t}</div></div>'
    if kind == "pop":  return f'<div class="mainwrap" id="{iid}"><div class="main lit c" style="position:relative">{t}</div></div>'
    if kind == "num":  return f'<div class="numwrap" id="{iid}"><div class="num y">{t}</div></div>'
    if kind == "lbl":  return f'<div class="lbl" id="{iid}">{t}</div>'
    if kind == "sub":  return f'<div class="sub{" low" if st=="low" else ""}" id="{iid}">{t}</div>'
    if kind == "list":
        words = text.split(" · "); parts = "".join(f'<span class="w" id="{iid}-w{j}">{html.escape(w)}</span>' + ('<span class="dot">·</span>' if j < len(words)-1 else "") for j, w in enumerate(words))
        return f'<div class="list {"small" if st.startswith("w") else ""}" id="{iid}">{parts}</div>'
    if kind == "chip": return f'<div class="chip" id="{iid}" style="top:{660+int(st)*135}px"><span class="ln"></span><span class="tx">{t}</span></div>'
    if kind == "card":
        a, b = text.split("|"); icon = ["🎓","◎","◆"][int(st)]
        return f'<div class="card" id="{iid}" style="top:{700+int(st)*175}px"><div class="ic">{["A","C","L"][int(st)]}</div><div><div class="ct">{html.escape(a)}</div><div class="cs">{html.escape(b)}</div></div></div>'
    if kind == "addr": return f'<div class="addr" id="{iid}"><svg viewBox="0 0 24 32" width="34" height="46"><path d="M12 1C6 1 1.5 5.6 1.5 11.5 1.5 19.5 12 31 12 31s10.5-11.5 10.5-19.5C22.5 5.6 18 1 12 1z" fill="#F6D21A"/><circle cx="12" cy="11.5" r="4.2" fill="#0b1118"/></svg><span>{t}</span></div>'
    if kind == "floors":
        fl = "".join(f'<div class="fl" id="{iid}-f{j}"><span>T{4-j}</span></div>' for j in range(4))
        return f'<div class="bld" id="{iid}"><div class="tower"></div><div class="podium">{fl}</div></div>'
    if kind == "note": return f'<div class="note" id="{iid}">{t}</div>'
    if kind == "name": return f'<div class="name" id="{iid}">{t}</div>'
    if kind == "phone": return f'<div class="numwrap phone" id="{iid}"><div class="num y">{t}</div></div>'

groups_html = []; anims = []
for gi, (gid, s, e, band, items) in enumerate(G):
    inner = "\n".join(item_html(gid, k, it) for k, it in enumerate(items))
    groups_html.append(f'<div id="{gid}" class="clip grp {band}" data-start="{s:.3f}" data-duration="{e-s:.3f}" data-track-index="{1 + gi % 2}">\n<div class="stack">{inner}</div>\n</div>')
    for k, (kind, text, at, st) in enumerate(items):
        iid = f"{gid}-{k}"
        if kind == "main":
            anims.append(f'A.light("#{iid}", {at:.3f});')
        elif kind in ("pop", "num", "phone"):
            anims.append(f'A.pop("#{iid}", {at:.3f});')
        elif kind == "list":
            times = [at] + [float(x) for x in st.split("|")[1:]]
            n = len(text.split(" · "))
            if len(times) < n: times += [times[-1] + 0.3*(j) for j in range(1, n - len(times) + 1)]
            for j in range(n): anims.append(f'A.word("#{iid}-w{j}", {times[j]:.3f});')
        elif kind == "floors":
            anims.append(f'A.fade("#{iid}", {at:.3f}, 0.3);')
            for j, tt in enumerate(st.split("|")): anims.append(f'A.floor("#{iid}-f{3-j}", {float(tt):.3f});')
        elif kind in ("chip", "card"):
            anims.append(f'A.slide("#{iid}", {at:.3f});')
        else:
            anims.append(f'A.fade("#{iid}", {at:.3f}, 0.18);')

css = r"""
#root{position:absolute;inset:0;font-family:'BVP',sans-serif}
.grp{position:absolute;left:0;top:0;width:1080px;height:1920px}
.stack{position:absolute;left:0;width:1080px;display:flex;flex-direction:column;align-items:center;gap:2px}
.top .stack{top:280px}
.map .stack{top:300px}
.chest .stack{top:1010px}
.end .stack{top:300px}
.mainwrap{position:relative;display:block;text-align:center}
.main{font-weight:900;font-style:italic;font-size:112px;line-height:1.08;letter-spacing:-1px;white-space:nowrap;padding:0.34em 18px 0.14em;margin:-0.20em 0 -0.12em;
  -webkit-background-clip:text;background-clip:text;color:transparent}
.main.dark{background-image:linear-gradient(180deg,#2C6FE0 0%,#1A47B8 100%);filter:drop-shadow(4px 6px 8px rgba(0,0,0,.55))}
.main.lit{position:absolute;left:0;top:0;width:100%}
.c{background-image:linear-gradient(180deg,#10EBFF 0%,#02E0FE 45%,#00ACF6 100%);filter:drop-shadow(4px 6px 8px rgba(0,0,0,.55))}
.y{background-image:linear-gradient(180deg,#FFFF57 0%,#F6FC12 45%,#DAA900 100%);filter:drop-shadow(4px 6px 8px rgba(0,0,0,.55))}
.y4{padding-top:0.34em;background-image:linear-gradient(180deg,#FFFF57 0%,#F6FC12 45%,#DAA900 100%);-webkit-background-clip:text;background-clip:text;color:transparent;font-weight:900}
.lbl{font-weight:300;font-style:italic;font-size:52px;color:#fff;line-height:1.05;margin-bottom:0px;filter:drop-shadow(3px 4px 6px rgba(0,0,0,.6));white-space:nowrap}
.sub{font-weight:400;font-size:50px;color:#fff;line-height:1.1;margin-top:-4px;filter:drop-shadow(3px 4px 6px rgba(0,0,0,.6));white-space:nowrap}
.sub.low{position:absolute;top:1000px;left:0;width:1080px;text-align:center}
.list{display:flex;gap:18px;align-items:baseline;font-weight:900;font-style:italic;font-size:96px;line-height:1.1;white-space:nowrap}
.list.small{position:absolute;top:1228px;left:0;width:1080px;justify-content:center;font-size:58px}
.list .w{padding:0.34em 6px 0.10em;margin:-0.34em 0 -0.10em;background-image:linear-gradient(180deg,#10EBFF 0%,#02E0FE 45%,#00ACF6 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(4px 6px 8px rgba(0,0,0,.55));}
.list.small .w{background-image:none;color:#fff}
.list .dot{color:#fff;font-weight:300;font-style:normal;opacity:.8}
.numwrap{position:absolute;top:640px;left:0;width:1080px;text-align:center}
.num{display:inline-block;font-weight:900;font-style:italic;font-size:230px;line-height:1;padding-top:0.3em;margin-top:-0.3em;letter-spacing:-4px;-webkit-background-clip:text;background-clip:text;color:transparent;padding:0 24px}
.addr{position:absolute;top:930px;left:0;width:1080px;display:flex;justify-content:center;align-items:center;gap:16px;font-size:46px;color:#fff;font-weight:400;filter:drop-shadow(0 0 10px rgba(0,0,0,.7))}
.chip{position:absolute;left:230px;height:112px;display:flex;align-items:center}
.chip .ln{display:block;width:120px;height:4px;background:#F6D21A;box-shadow:0 0 12px #F6D21A}
.chip .tx{display:block;border:4px solid #F6D21A;border-radius:14px;padding:14px 34px;font-weight:700;font-size:56px;color:#fff;background:rgba(10,14,20,.55);box-shadow:0 0 22px rgba(246,210,26,.55),inset 0 0 14px rgba(246,210,26,.25)}
.card{position:absolute;left:150px;width:780px;height:150px;display:flex;align-items:center;gap:30px;padding:0 34px;border:3px solid #02E0FE;border-radius:22px;background:rgba(6,18,28,.62);box-shadow:0 0 26px rgba(2,224,254,.5),inset 0 0 18px rgba(2,224,254,.18)}
.card .ic{width:86px;height:86px;border-radius:50%;border:3px solid #F6D21A;display:flex;align-items:center;justify-content:center;color:#F6D21A;font-weight:900;font-style:italic;font-size:46px;box-shadow:0 0 14px rgba(246,210,26,.5)}
.card .ct{font-weight:900;font-style:italic;font-size:58px;line-height:1.05;padding:0.34em 0 0.16em;margin:-0.34em 0 -0.16em;background-image:linear-gradient(180deg,#10EBFF,#00ACF6);-webkit-background-clip:text;background-clip:text;color:transparent}
.card .cs{font-weight:400;font-size:38px;color:#e8f6ff}
.bld{position:absolute;top:600px;left:340px;width:400px;height:380px}
.tower{position:absolute;left:90px;top:0;width:220px;height:150px;border:3px solid rgba(255,255,255,.75);border-bottom:none;background:repeating-linear-gradient(180deg,transparent 0 24px,rgba(255,255,255,.25) 24px 26px)}
.podium{position:absolute;left:0;top:150px;width:400px;height:230px;display:flex;flex-direction:column;border:3px solid rgba(255,255,255,.8)}
.fl{flex:1;border-bottom:2px solid rgba(255,255,255,.5);display:flex;align-items:center;justify-content:flex-start;padding-left:18px;background:rgba(2,224,254,0)}
.fl span{font-weight:700;font-size:34px;color:#fff}
.note{position:absolute;top:944px;left:752px;font-size:30px;color:rgba(255,255,255,.6);font-weight:300;font-style:italic}
.name{position:absolute;top:975px;left:0;width:1080px;text-align:center;font-weight:700;font-size:62px;color:#fff;letter-spacing:2px;filter:drop-shadow(3px 4px 6px rgba(0,0,0,.6))}
.phone{top:1090px}
.phone .num{font-size:120px;letter-spacing:-1px}
"""
js = r"""
const tl = gsap.timeline({ paused: true });
const A = {
  light(sel, t){ const w=document.querySelector(sel); const lit=w.querySelector('.lit');
    tl.fromTo(w,{opacity:0,y:46},{opacity:1,y:0,duration:0.26,ease:'power3.out'},t);
    tl.fromTo(lit,{opacity:0},{opacity:1,duration:0.28,ease:'power1.in'},t+0.02); },
  pop(sel, t){ tl.fromTo(sel,{opacity:0,scale:1.28},{opacity:1,scale:1,duration:0.10,ease:'back.out(2)'},t); },
  word(sel, t){ tl.fromTo(sel,{opacity:0,filter:'blur(10px)',y:18},{opacity:1,filter:'blur(0px)',y:0,duration:0.12,ease:'power2.out'},t); },
  fade(sel, t, d){ tl.fromTo(sel,{opacity:0,y:14},{opacity:1,y:0,duration:d,ease:'power2.out'},t); },
  slide(sel, t){ tl.fromTo(sel,{opacity:0,x:-60,scale:0.92},{opacity:1,x:0,scale:1,duration:0.18,ease:'back.out(1.6)'},t); },
  floor(sel, t){ tl.fromTo(sel,{backgroundColor:'rgba(2,224,254,0)',boxShadow:'0 0 0 rgba(2,224,254,0)'},{backgroundColor:'rgba(2,224,254,0.55)',boxShadow:'0 0 24px rgba(2,224,254,0.9)',duration:0.15,ease:'power2.out'},t); },
};
function fit(){ document.querySelectorAll('.mainwrap').forEach(w=>{ const ms=w.querySelectorAll('.main');
    let fs=112; ms.forEach(m=>m.style.fontSize=fs+'px');
    while(w.scrollWidth>740 && fs>70){ fs-=2; ms.forEach(m=>m.style.fontSize=fs+'px'); } });
  document.querySelectorAll('.list:not(.small)').forEach(l=>{ let fs=96; while(l.scrollWidth>760 && fs>60){fs-=2;l.style.fontSize=fs+'px';} }); }
document.fonts.ready.then(()=>{ fit();
__ANIMS__
  window.__timelines["ov"] = tl;
});
"""
ov = f"""<template>
<style>
{faces}
{css}
</style>
<div id="root" data-composition-id="ov" data-width="1080" data-height="1920" data-layout-allow-overlap>
{chr(10).join(groups_html)}
</div>
<script>
{js.replace("__ANIMS__", chr(10).join("  " + a for a in anims))}
</script>
</template>
"""
open("hf/compositions/ov.html", "w").write(ov)
index = f"""<!doctype html>
<html lang="vi">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:1080px; height:1920px; overflow:hidden; background:#000; }}
#base {{ position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; z-index:1; }}
#ov {{ z-index:2; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.3f}" data-width="1080" data-height="1920" data-fps="30">
  <video id="base" class="clip" src="assets/base.mp4" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="0" muted playsinline></video>
  <div id="ov" data-composition-id="ov" data-composition-src="compositions/ov.html" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
</div>
<script>
  window.__timelines["main"] = gsap.timeline({{ paused: true }});
</script>
</body>
</html>
"""
open("hf/index.html", "w").write(index)
json.dump([dict(id=g[0], start=g[1], end=g[2], band=g[3], items=[dict(kind=i[0], text=i[1], at=i[2], style=i[3]) for i in g[4]]) for g in G], open("build/overlay_plan.json", "w"), ensure_ascii=False, indent=1)
print(len(G), "groups,", len(anims), "animations")
