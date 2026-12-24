"""쇼츠 시안(shorts_sian.py) → HyperFrames 프로젝트(쇼츠마다 hfN) → 렌더 → 배경음악·효과음 섞고 -14 LUFS
움직임: 창 카드 안 장면은 롱폼과 같은 규칙(hf_build.scene_comp), 바깥 틀(후킹·상단바·자막)은 AI 7가지 쇼츠처럼
끝: 무료사용 엔딩 5.6초(end_short_yt.mp4, 「모두 무료로 이용!」) → 맨 마지막 이지 로고 모션 3초 + 로고음(0.25초 뒤)
  python -X utf8 쇼츠/hf_shorts.py           → hf1, hf2 … 만들기
  python -X utf8 쇼츠/hf_shorts.py snap      → + 확인용 정지 캡처(쇼츠/snap/)
  python -X utf8 쇼츠/hf_shorts.py render    → + 렌더 → ../쇼츠/쇼츠N_이름.mp4 (편마다 약 2분)
장면을 고쳤으면 쇼츠/hfN/renders/*_raw.mp4 를 지우고 다시 render (있으면 렌더를 건너뛰고 소리만 다시 섞음)
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK = HERE.parent
sys.path.insert(0, str(WORK))
import ezkit  # noqa: E402
import hf_build  # noqa: E402
import shorts_sian as ss  # noqa: E402

OUT = WORK.parent / "쇼츠"
BGM_VOL = 0.5   # 롱폼과 같은 배경음악(audio/ 첫 파일), 같은 크기
END, LOGO = 5.6, 3.0
END_VIDEO = WORK / "assets" / "video" / "end_short_yt.mp4"
NPX = ["npx", "--yes", "hyperframes@0.9.26"]

FRAME_CSS = """
@font-face{font-family:EMO;src:local("Segoe UI Emoji"),local("Apple Color Emoji"),local("Noto Color Emoji")}
#root{background:#F3F6FC}
.em{font-family:EMO;font-weight:400}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(31,95,224,.07) 2px,transparent 2px),linear-gradient(90deg,rgba(31,95,224,.07) 2px,transparent 2px);background-size:80px 80px}
.gbar{position:absolute;left:0;right:0;bottom:0;height:20px;background:linear-gradient(90deg,#3CC251,#1F5FE0)}
.hook{position:absolute;top:226px;left:0;width:1080px;text-align:center;font-size:90px;line-height:108px;font-weight:900;letter-spacing:-.03em;color:#0F172A}
.hook.h3{font-size:72px;line-height:88px}
.hook span{display:block;white-space:nowrap;margin:0 auto;width:max-content}
.hook .y{color:#1F5FE0;background:linear-gradient(transparent 64%,rgba(60,194,81,.38) 64%);padding:0 10px}
.wcard{position:absolute;left:40px;top:470px;width:1000px;height:1160px;background:#fff;border-radius:40px;overflow:hidden;box-shadow:0 30px 70px rgba(15,23,42,.13)}
.whead{position:absolute;left:0;top:0;width:1000px;height:100px;background:#101A3C;display:flex;align-items:center;gap:16px;padding:0 36px;color:#fff;font-size:46px;font-weight:800;white-space:nowrap;letter-spacing:-.03em}
.whead i{width:24px;height:24px;border-radius:50%;flex:none}
.cv{position:absolute;left:30px;top:120px;width:1080px;height:1100px;transform:scale(.87);transform-origin:0 0}
.inner{position:absolute;inset:0;background:#fff}.inner .bgdot{display:none}
.scap{position:absolute;top:1652px;left:0;width:1080px;text-align:center}
.scap b{display:inline-block;background:rgba(15,23,42,.86);color:#fff;font-size:46px;padding:12px 30px;font-weight:800;border-radius:14px;line-height:1.3;white-space:nowrap;letter-spacing:-.03em}
.blogo{position:absolute;top:1772px;left:0;width:1080px;display:flex;justify-content:center}.blogo img{height:92px}
"""


def measure(pg, html):
    """시안과 같은 글자 맞춤(후킹·상단바·자막이 넘치면 줄임) 결과 글자 크기를 브라우저에서 재 둠"""
    f = HERE / "scenes" / "_m.html"
    f.parent.mkdir(exist_ok=True)
    f.write_text(html, encoding="utf-8")
    pg.goto(f.as_uri())
    pg.wait_for_function("document.body.dataset.ok==1", timeout=15000)
    return pg.evaluate("""()=>({hook:[...document.querySelectorAll('.hook span')].map(s=>s.style.fontSize||''),
        head:(document.querySelector('.whead span')||{style:{}}).style.fontSize||'',
        cap:(document.querySelector('.scap b')||{style:{}}).style.fontSize||''})""")


def scene_frame(cid, hook, head, content, cap, dur, fit, first):
    """장면 하나 = 바깥 틀 + 롱폼 움직임이 붙은 장면(창 카드 안)"""
    page = (f'<!doctype html><html><head><meta charset="utf-8"><style>{ezkit.CSS}</style></head><body>'
            + content.replace("../../assets/", "../assets/") + "</body></html>")
    comp, sfx = hf_build.scene_comp(cid, page, dur)
    m = re.search(r'(<div id="root"[^>]*>)\n(.*)\n</div>\n<script>', comp, re.S)
    inner = m.group(2)
    h3 = len(hook) > 2
    spans = "".join(f'<span class="{"y" if i == len(hook) - 1 else "w"}" style="{("font-size:" + fit["hook"][i]) if fit["hook"][i] else ""}">{t}</span>'
                    for i, t in enumerate(hook))
    hs = f' style="font-size:{fit["head"]}"' if fit["head"] else ""
    cs = f' style="font-size:{fit["cap"]}"' if fit["cap"] else ""
    frame = (f'<div class="grid"></div><div class="gbar"></div>'
             f'<div id="{cid}-hk" class="hook{" h3" if h3 else ""}">{spans}</div>'
             f'<div id="{cid}-wc" class="wcard" style="{"top:500px;height:1130px" if h3 else ""}"><div class="whead"><i style="background:#3CC251"></i><i style="background:#1F5FE0"></i><i style="background:#8A93A6"></i>'
             f'<span id="{cid}-hd" style="margin-left:14px"><span{hs}>{head}</span></span></div><div class="cv"><div class="inner">{inner}</div></div></div>'
             + (f'<div id="{cid}-cp" class="scap"><b{cs}>{cap}</b></div>' if cap else "")
             + '<div class="blogo"><img src="assets/img/logo_orig.png"></div>')
    js = [f'tl.from("#{cid}-hd",{{opacity:0,x:-30,duration:.35,ease:"power3.out"}},.05);']
    if first:  # 첫 장면만 후킹이 튀어나오고 카드가 올라옴 (AI 7가지 쇼츠와 같음)
        js += [f'tl.fromTo("#{cid}-hk",{{scale:1.25,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"back.out(2)"}},0);',
               f'tl.from("#{cid}-wc",{{y:80,opacity:0,duration:.5,ease:"power3.out"}},.1);']
    if cap:  # 자막은 토스트처럼
        js.append(f'tl.from("#{cid}-cp",{{opacity:0,y:30,duration:.4,ease:"back.out(1.6)"}},.5);')
    comp = (comp[:m.start()] + m.group(1).replace('data-width="1920" data-height="1080"', 'data-width="1080" data-height="1920"')
            + "\n" + frame + "\n</div>\n<script>" + comp[m.end():])
    comp = comp.replace("const tl=gsap.timeline({paused:true});", "const tl=gsap.timeline({paused:true});\n" + "\n".join(js), 1)
    comp = comp.replace("</style>", FRAME_CSS + "</style>", 1)
    return comp, sfx


def ending_comp(cid):
    """무료사용 엔딩 = 「매물접수부터 계약서 작성까지 모두 무료로 이용!」 영상(12/23~ 이지 쇼츠 고정, 옛 「개공 3개월」 금지)"""
    return f"""<template>
<style>#root{{position:absolute;inset:0;background:#EEF2FB}}</style>
<div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920">
<video id="{cid}-m" class="clip" src="assets/video/end_short_yt.mp4" data-start="0" data-duration="{END:.3f}" data-track-index="1" muted playsinline style="position:absolute;left:0;top:0;width:1080px;height:1920px"></video>
</div>
<script>
const tl=gsap.timeline({{paused:true}});
tl.set({{}},{{}},{END:.3f});
window.__timelines["{cid}"]=tl;
</script>
</template>
""", [("b8.wav", 1.05)]


def logo_comp(cid):
    """이지 영상 공통 마무리(맨 끝): 이지 로고 모션 3초 + 로고음 10번(0.25초 뒤)"""
    return f"""<template>
<style>#root{{position:absolute;inset:0;background:#fff}}</style>
<div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920">
<video id="{cid}-m" class="clip" src="assets/video/ez_motion3.mp4" data-start="0" data-duration="{LOGO:.3f}" data-track-index="1" muted playsinline style="position:absolute;left:0;top:656px;width:1080px;height:608px"></video>
</div>
<script>
const tl=gsap.timeline({{paused:true}});
tl.set({{}},{{}},{LOGO:.3f});
window.__timelines["{cid}"]=tl;
</script>
</template>
""", [("logo10.wav", .25)]


def build(n, key, hook, pre, fn, pg):
    hf = HERE / f"hf{n}"
    for d in ("compositions", "assets/sfx", "assets/video", "assets/fonts", "assets/img"):
        (hf / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(WORK / "assets" / "fonts", hf / "assets" / "fonts", dirs_exist_ok=True)
    shutil.copytree(WORK / "assets" / "img", hf / "assets" / "img", dirs_exist_ok=True)
    shutil.copy(END_VIDEO, hf / "assets" / "video" / "end_short_yt.mp4")
    for f in hf_build.VOL:
        shutil.copy(WORK / "assets" / "sfx" / f, hf / "assets" / "sfx" / f)
    shutil.copy(WORK / "assets" / "video" / "ez_motion3.mp4", hf / "assets" / "video" / "ez_motion3.mp4")
    for f in ("package.json", "hyperframes.json"):
        shutil.copy(WORK / "hf" / f, hf / f)
    parts = []
    for i, (name, content, cap, dur) in enumerate(fn(), 1):
        cid = f"c{n}_{i:02d}"
        fit = measure(pg, ss.short_page(hook, f"{pre} · {name}", content, cap))
        parts.append((cid, dur) + scene_frame(cid, hook, f"{pre} · {name}", content, cap, dur, fit, i == 1))
    parts.append((f"c{n}_end", END) + ending_comp(f"c{n}_end"))
    parts.append((f"c{n}_logo", LOGO) + logo_comp(f"c{n}_logo"))
    hosts, audio, t, k = "", "", 0.0, 0
    for cid, dur, comp, sfx in parts:
        (hf / "compositions" / f"{cid}.html").write_text(comp, encoding="utf-8")
        hosts += (f'<div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{t:.3f}" '
                  f'data-duration="{dur:.3f}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920"></div>\n')
        for f, x in sfx:
            k += 1
            ln = hf_build.wav_len(hf / "assets" / "sfx" / f)
            audio += (f'<audio id="fx{k:03d}" class="clip" src="assets/sfx/{f}" data-start="{t + x:.3f}" data-duration="{ln:.3f}" '
                      f'data-track-index="{2 + k % 3}" data-volume="{hf_build.VOL[f]}"></audio>\n')
        t += dur
    (hf / "index.html").write_text(f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#F3F6FC}}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{t:.3f}" data-width="1080" data-height="1920">
{hosts}{audio}</div>
<script>
const tl=gsap.timeline({{paused:true}});
tl.set({{}},{{}},{t:.3f});
window.__timelines["main"]=tl;
</script>
</body>
</html>
""", encoding="utf-8")
    print(f"{key}: {t:.1f}초, 장면 {len(parts)}개, 효과음 {k}개")
    return hf, t


def mix(raw, total, out):
    """렌더(효과음) + 배경음악(끝 2초 페이드) → 2패스 loudnorm -14 LUFS"""
    bgms = sorted(p for p in (WORK / "audio").glob("*") if p.suffix.lower() in (".wav", ".mp3"))
    if not bgms:
        raise SystemExit("작업/audio/ 에 배경음악이 없습니다(롱폼과 같은 곡).")
    BGM = bgms[0]
    fc = (f"[1:a]atrim=0:{total:.3f},afade=t=in:d=0.4,afade=t=out:st={total - 2.2:.3f}:d=2.2,volume={BGM_VOL}[b];"
          f"[0:a][b]amix=inputs=2:normalize=0:duration=longest,atrim=0:{total:.3f}")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-stream_loop", "-1", "-i", str(BGM), "-filter_complex", fc + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="ignore")
    m = json.loads(re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr)[-1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-stream_loop", "-1", "-i", str(BGM), "-filter_complex", fc + f",{ln}[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(out)], check=True)


def main():
    from playwright.sync_api import sync_playwright
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": 1080, "height": 1920})
        built = [(n, key) + build(n, key, hook, pre, fn, pg) for n, (key, hook, pre, fn) in enumerate(ss.SHORTS, 1)]
        br.close()
    for n, key, hf, total in built:
        if mode == "snap":
            at = ",".join(f"{x:.1f}" for x in (1.0, 4.2, 8.7, 13.2, 31.0, total - 4.5, total - 1.0))
            subprocess.run(" ".join(NPX + ["snapshot", "--at", at, "--no-end", "-o", f'"{HERE / "snap" / key}"', "--timeout", "120000"]),
                           cwd=hf, shell=True, check=True, capture_output=True)
        if mode == "render":
            raw = hf / "renders" / f"{key}_raw.mp4"
            if not raw.exists():  # 소리 섞기만 다시 할 때는 렌더 건너뜀 (장면을 고쳤으면 renders/ 의 raw를 지우고 돌릴 것)
                subprocess.run(" ".join(NPX + ["render", "-q", "delivery", "--sdr", "-o", f'"{raw}"']), cwd=hf, shell=True, check=True)
            out = OUT / f"{key}.mp4"
            mix(raw, total, out)
            print("완성", out)


if __name__ == "__main__":
    main()
