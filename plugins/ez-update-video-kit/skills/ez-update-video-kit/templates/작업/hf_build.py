"""sian.py 장면 → HyperFrames 프로젝트(hf/) — 움직임·효과음을 자동으로 붙인다. ★ 고치지 않는다(장면 길이만 DUR에서).
움직임 규칙(영상 UI·UX 가이드 16항, 우디디자인랩 「UI 미니 사전」 짝):
  카드=모달 팝업, 목록·표 줄=순차 등장, 제목=마스크 리빌+형광펜, 버튼·칩=뱃지 팝, 클릭=커서 이동+빨간 테두리+탭 물결,
  진행=진행 막대 채우기, 숫자=카운트 업, 체크=체크박스, 자막=토스트, 챕터=슬라이드+진행 막대, 장면 끝=살짝 위로 빠지며 사라짐
효과음(이것만 쓴다): 챕터 화면 turn_E · 하나씩 팝업 B8(뽀글) · 클릭 B10(딸깍) · 체크 B15(보글 띠링) · 맨 끝 이지 로고 logo10(도-미-솔)
끝: 마지막 시트 뒤에 이지 로고 모션 3초 + 로고음(0.25초 뒤)을 자동으로 붙인다 — 엔딩(무료사용) 뒤, 영상의 맨 마지막.

  python -X utf8 hf_build.py                 → hf/index.html + hf/compositions/*.html (장면 시각표 출력)
  cd hf && npx --yes hyperframes@0.9.26 render -q delivery --sdr -o renders/raw.mp4    (2분 50초 영상 약 4~6분)
  python -X utf8 mix.py                      → 배경음악 섞고 -14 LUFS 완성본
"""
import re
import shutil
import subprocess
import wave
from pathlib import Path

from bs4 import BeautifulSoup

import sian

HERE = Path(__file__).resolve().parent
HF = HERE / "hf"
SFX_DIR = HERE / "assets" / "sfx"
VOL = {"turn_E.wav": .45, "b8.wav": .3, "b10.wav": .5, "b15.wav": .35, "logo10.wav": .5}


def logo_comp(cid, dur=3.0):
    """이지 영상 공통 마무리: 영상 맨 끝에 이지 로고 모션 3초 + 로고음 10번"""
    return f"""<template>
<style>#root{{position:absolute;inset:0;background:#fff}}</style>
<div id="root" data-composition-id="{cid}" data-width="1920" data-height="1080">
<video id="{cid}-m" class="clip" src="assets/video/ez_motion3.mp4" data-start="0" data-duration="{dur:.3f}" data-track-index="1" muted playsinline style="position:absolute;left:0;top:0;width:1920px;height:1080px"></video>
</div>
<script>
const tl=gsap.timeline({{paused:true}});
tl.set({{}},{{}},{dur:.3f});
window.__timelines["{cid}"]=tl;
</script>
</template>
""", [("logo10.wav", .25)]


def video_comp(cid, dur):
    """미리 만든 영상 장면(엔딩 등)을 그대로"""
    return f"""<template>
<style>#root{{position:absolute;inset:0;background:#fff}}</style>
<div id="root" data-composition-id="{cid}" data-width="1920" data-height="1080">
<video id="{cid}-v" class="clip" src="assets/video/{cid}.mp4" data-start="0" data-duration="{dur:.3f}" data-track-index="1" muted playsinline style="position:absolute;left:0;top:0;width:1920px;height:1080px"></video>
</div>
<script>
const tl=gsap.timeline({{paused:true}});
tl.set({{}},{{}},{dur:.3f});
window.__timelines["{cid}"]=tl;
</script>
</template>
""", []


def vid_len(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True)
    return float(r.stdout)


# 장면 길이(초) — sian.py 장면에 초를 안 적었을 때 이름으로 찾음. 없으면 DEFAULT. 소리(말)가 없으니 읽을 시간 기준:
# 제목만 4초, 카드·단계 7~7.5초, 점검처럼 움직임이 긴 장면 8초, 실제 화면(클릭 2번) 6.5~7초.
DUR = {"후킹 1": 4.0, "후킹 2": 3.5, "오프닝": 5.5, "기능 타이틀": 4.0}
DEFAULT = 6.0

OUT_EASE = "power3.out"


def scene_comp(cid, html, dur):
    soup = BeautifulSoup(html, "html.parser")
    root = soup.find(id="root")
    js, sfx, movers = [], [], []
    n = [0]

    def nid(el, tag="e"):
        if not el.get("id"):
            n[0] += 1
            el["id"] = f"{cid}-{tag}{n[0]}"
        return "#" + el["id"]

    def inner(el, t0):
        """카드 안: 진행 막대 → 순차 등장 → 뱃지 팝 → 숫자 카운트 (끝난 시각 돌려줌)"""
        t = t0
        for f in el.find_all(class_="fill"):
            js.append(f'tl.from("{nid(f)}",{{scaleX:0,transformOrigin:"0% 50%",duration:.9,ease:"power2.inOut"}},{t:.2f});')
        done = set()
        for j, f in enumerate(el.find_all(class_="fly")):
            tf = t + .5 + j * .45
            js.append(f'tl.from("{nid(f)}",{{opacity:0,x:-520,duration:.6,ease:"{OUT_EASE}"}},{tf:.2f});')
            for p in f.find_all(class_="pop"):
                done.add(id(p))
                js.append(f'tl.from("{nid(p)}",{{opacity:0,scale:.3,duration:.4,ease:"back.out(2.2)"}},{tf + .45:.2f});')
                sfx.append(("b15.wav", tf + .45))
        sts = el.find_all(class_="st")
        for j, s in enumerate(sts):
            js.append(f'tl.from("{nid(s)}",{{opacity:0,x:-34,duration:.4,ease:"{OUT_EASE}"}},{t + j * .13:.2f});')
        if sts:
            t += len(sts) * .13 + .1
        for j, p in enumerate([q for q in el.find_all(class_="pop") if id(q) not in done]):
            tp = t + j * .12
            if "chk" in p.get("class", []) and sts:  # 정리 체크는 그 줄이 들어올 때 찍힘 + 띠링
                tp = t0 + j * .13 + .25
                sfx.append(("b15.wav", tp))
            js.append(f'tl.from("{nid(p)}",{{opacity:0,scale:.3,duration:.45,ease:"back.out(2.2)"}},{tp:.2f});')
        for c in el.find_all(class_="cnt"):
            i = nid(c)
            js.append(f'(()=>{{const o={{v:0}},e=document.querySelector("{i}");tl.to(o,{{v:{c["data-to"]},duration:1.1,ease:"power2.out",'
                      f'onUpdate:()=>{{e.textContent=Math.round(o.v)}}}},{t0:.2f});}})();')
        return t

    t, last_rb, last_zm = .2, None, None
    cur, crips = root.find(class_="cur"), root.find_all(class_="crip")
    for el in [c for c in root.children if getattr(c, "name", None)]:
        cls = set(el.get("class", []))
        if cls & {"cur", "crip"} or el.get("data-at"):
            continue
        if "bgdot" in cls or el.get("id") in ("lg", "tag") or "inset:0" in el.get("style", ""):
            continue
        sel = nid(el)
        if "cap" in cls:  # 토스트
            js.append(f'tl.from("{sel}",{{opacity:0,y:50,scale:.96,duration:.5,ease:"back.out(1.4)"}},.9);')
            movers.append(sel)
            continue
        movers.append(sel)
        if "num" in cls:  # 챕터 번호: 옆에서 밀려 들어옴
            js.append(f'tl.from("{sel}",{{opacity:0,x:-180,duration:.8,ease:"{OUT_EASE}"}},.1);')
            sfx.append(("turn_E.wav", .05))
            continue
        if "hl" in cls or "ttl" in cls:  # 마스크 리빌 + 형광펜
            js.append(f'tl.fromTo("{sel}",{{clipPath:"inset(0% 0% 100% 0%)",y:46}},{{clipPath:"inset(0% 0% -20% 0%)",y:0,duration:.65,ease:"{OUT_EASE}"}},{t:.2f});')
            for em in el.find_all("em"):
                js.append(f'tl.from("{nid(em)}",{{backgroundSize:"0% 100%",duration:.55,ease:"power2.out"}},{t + .6:.2f});')
            t += .4
            continue
        if "frame" in cls:  # 실제 화면: 확대 전환으로 들어오고 → 코치마크(빨간 테두리)
            js.append(f'tl.from("{sel}",{{opacity:0,scale:.94,duration:.6,ease:"{OUT_EASE}"}},{t:.2f});')
            rbs = el.find_all(class_="rb")
            if cur is not None and rbs:  # 12/21: 커서가 차례로 옮겨 가 누름 → 빨간 테두리 + 탭 물결 + 딸깍
                ci = nid(cur)
                movers.append(ci)
                js.append(f'tl.set("{ci}",{{x:1500,y:930}},0);')
                js.append(f'tl.to("{ci}",{{opacity:1,duration:.3}},{t + .5:.2f});')
                for j, rb in enumerate(rbs):
                    tj = t + 1.5 + j * 1.5
                    js.append(f'tl.to("{ci}",{{x:{int(rb["data-cx"]) - 9},y:{int(rb["data-cy"]) - 5},duration:.7,ease:"power2.inOut"}},{tj - .75:.2f});')
                    js.append(f'tl.to("{ci}",{{scale:.82,duration:.09,yoyo:true,repeat:1,transformOrigin:"10% 10%"}},{tj:.2f});')
                    js.append(f'tl.from("{nid(rb)}",{{opacity:0,scale:1.25,duration:.4,ease:"back.out(1.6)"}},{tj:.2f});')
                    if j < len(crips):
                        cp = nid(crips[j])
                        js.append(f'tl.fromTo("{cp}",{{opacity:.95,scale:.3}},{{opacity:0,scale:2.2,duration:.7,ease:"power2.out",immediateRender:false}},{tj:.2f});')
                    sfx.append(("b10.wav", tj))
                    last_rb = tj
            else:
                for j, rb in enumerate(rbs):
                    last_rb = t + .9 + j * .4
                    js.append(f'tl.from("{nid(rb)}",{{opacity:0,scale:1.25,duration:.4,ease:"back.out(1.6)"}},{last_rb:.2f});')
            t += .3
            continue
        if "zm" in cls:  # 버튼만 크게 튀어나옴
            last_zm = max(t, (last_rb or t) + .55)
            js.append(f'tl.from("{sel}",{{opacity:0,scale:.55,duration:.5,ease:"back.out(1.8)"}},{last_zm:.2f});')
            continue
        if "rip" in cls:  # 탭 물결 + 딸깍
            tr = (last_zm + .45) if last_zm is not None else t + .3
            js.append(f'tl.fromTo("{sel}",{{opacity:.95,scale:.3}},{{opacity:0,scale:2.3,duration:.7,ease:"power2.out",immediateRender:false}},{tr:.2f});')
            js.append(f'tl.fromTo("{sel}",{{opacity:.8,scale:.3}},{{opacity:0,scale:2.3,duration:.7,ease:"power2.out",immediateRender:false}},{tr + .9:.2f});')
            sfx.append(("b10.wav", tr))
            movers.remove(sel)
            continue
        if "strike" in cls:  # 취소선 긋기
            js.append(f'tl.from("{sel}",{{scaleX:0,transformOrigin:"0% 50%",duration:.35,ease:"power2.out"}},{t + .2:.2f});')
            t += .2
            continue
        if "pp" in cls:  # 하나씩 팝업 + 뽀글
            js.append(f'tl.from("{sel}",{{opacity:0,scale:.6,y:40,duration:.55,ease:"back.out(1.9)"}},{t:.2f});')
            sfx.append(("b8.wav", t + .05))
            t = inner(el, t + .3) + .3
            last_zm = t - .3  # 큰 버튼 뒤 물결이 이어지게
            continue
        if "card" in cls:  # 모달 팝업
            js.append(f'tl.from("{sel}",{{opacity:0,scale:.9,y:30,duration:.55,ease:"back.out(1.5)"}},{t:.2f});')
            t = max(t + .18, inner(el, t + .3))
            continue
        js.append(f'tl.from("{sel}",{{opacity:0,y:28,duration:.5,ease:"{OUT_EASE}"}},{t:.2f});')
        t = max(t + .16, inner(el, t + .25))
    for el in root.find_all(attrs={"data-at": True}):  # 정해진 시각에 움직이는 요소(후킹 장면)
        at, fx, i = float(el["data-at"]), el.get("data-fx", "pop"), nid(el)
        if fx == "pop":
            js.append(f'tl.from("{i}",{{opacity:0,scale:.4,duration:.45,ease:"back.out(2.2)"}},{at:.2f});')
            sfx.append(("b8.wav", at))
        elif fx == "strike":
            js.append(f'tl.from("{i}",{{scaleX:0,transformOrigin:"0% 50%",duration:.4,ease:"power2.out"}},{at:.2f});')
        elif fx == "type":
            txt = el["data-text"]
            js.append(f'(()=>{{const o={{n:0}},e=document.querySelector("{i}");e.textContent="";tl.to(o,{{n:{len(txt)},duration:{len(txt) * .12:.2f},ease:"none",'
                      f'onUpdate:()=>{{e.textContent={txt!r}.slice(0,Math.round(o.n))}}}},{at:.2f});}})();')
        elif fx == "scroll":
            js.append(f'tl.to("{i}",{{y:{el["data-dy"]},duration:{el["data-d"]},ease:"power1.in"}},{at:.2f});')
    scan = root.find(class_="scan")
    if scan is not None:  # AI 점검: 스캔 줄이 위→아래, 진행 막대가 차고, 끝나면 걸린 칸 표시가 하나씩 톡
        t0 = 1.6
        sid = nid(scan)
        js.append(f'tl.set("{sid}",{{opacity:1}},{t0:.2f});')
        js.append(f'tl.fromTo("{sid}",{{y:0}},{{y:470,duration:2.2,ease:"power1.inOut"}},{t0:.2f});')
        js.append(f'tl.to("{sid}",{{opacity:0,duration:.3}},{t0 + 2.2:.2f});')
        for f2 in root.find_all(class_="fill2"):
            js.append(f'tl.fromTo("{nid(f2)}",{{width:"0%"}},{{width:"100%",duration:2.2,ease:"power1.inOut"}},{t0:.2f});')
        for j, fl in enumerate(root.find_all(class_="flag")):
            tfl = t0 + 2.4 + j * .45
            js.append(f'tl.from("{nid(fl)}",{{opacity:0,scale:.4,duration:.45,ease:"back.out(2.2)"}},{tfl:.2f});')
            sfx.append(("b8.wav", tfl))
    if movers:  # 장면 끝: 살짝 위로 빠지며 사라짐
        js.append(f'tl.to({movers!r},{{opacity:0,y:-16,duration:.3,ease:"power2.in"}},{dur - .35:.2f});')
    body = "".join(str(c) for c in root.children).replace("../assets/", "assets/")
    css = soup.find("style").string.replace('url("../assets/', 'url("assets/')
    css = re.sub(r"body\{[^}]*\}", "", css)
    comp = f"""<template>
<style>{css}</style>
<div id="root" data-composition-id="{cid}" data-width="1920" data-height="1080" data-layout-allow-overlap data-layout-allow-overflow>
{body}
</div>
<script>
const tl=gsap.timeline({{paused:true}});
{chr(10).join(js)}
tl.set({{}},{{}},{dur:.3f});
window.__timelines["{cid}"]=tl;
</script>
</template>
"""
    return comp, [(f, x) for f, x in sfx if x < dur - .3]


def wav_len(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()




def main():
    (HF / "compositions").mkdir(parents=True, exist_ok=True)
    (HF / "assets" / "sfx").mkdir(parents=True, exist_ok=True)
    (HF / "assets" / "video").mkdir(parents=True, exist_ok=True)
    for d in ("fonts", "img"):
        shutil.copytree(HERE / "assets" / d, HF / "assets" / d, dirs_exist_ok=True)
    for f in VOL:
        shutil.copy(SFX_DIR / f, HF / "assets" / "sfx" / f)
    shutil.copy(HERE / "assets" / "video" / "ez_motion3.mp4", HF / "assets" / "video" / "ez_motion3.mp4")
    hosts, audio, start, rows, k = "", "", 0.0, [], 0
    for key, _, fn in sian.SHEETS:
        scenes = list(fn())
        if key == sian.SHEETS[-1][0]:  # 영상 맨 마지막(무료사용 안내 뒤)에 이지 로고 모션 — 대표님 고정 규칙
            scenes.append(("이지 로고 모션", None))
        for i, sc in enumerate(scenes, 1):
            name, html = sc[0], sc[1]
            cid = f"s{key[0]}_{i:02d}"
            if html is not None and html.startswith("VIDEO:"):
                src = HERE / html[6:]
                shutil.copy(src, HF / "assets" / "video" / f"{cid}.mp4")
                dur = round(vid_len(src), 3)
                comp, sfx = video_comp(cid, dur)
            else:
                dur = 3.0 if html is None else (sc[2] if len(sc) > 2 else DUR.get(name, DEFAULT))
                comp, sfx = logo_comp(cid, dur) if html is None else scene_comp(cid, html, dur)
            (HF / "compositions" / f"{cid}.html").write_text(comp, encoding="utf-8")
            hosts += (f'<div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{start:.3f}" '
                      f'data-duration="{dur:.3f}" data-track-index="1" data-track-kind="graphics" data-width="1920" data-height="1080"></div>\n')
            for f, x in sfx:
                k += 1
                ln = wav_len(HF / "assets" / "sfx" / f)
                audio += (f'<audio id="fx{k:03d}" class="clip" src="assets/sfx/{f}" data-start="{start + x:.3f}" data-duration="{ln:.3f}" '
                          f'data-track-index="{2 + k % 3}" data-volume="{VOL[f]}"></audio>\n')
            rows.append(f"{start:6.1f}s  {cid}  {name}  ({dur:g}초, 효과음 {len(sfx)})")
            start += dur
    (HF / "index.html").write_text(f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{margin:0;width:1920px;height:1080px;overflow:hidden;background:#F5F7FB}}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{start:.3f}" data-width="1920" data-height="1080">
{hosts}{audio}</div>
<script>
const tl=gsap.timeline({{paused:true}});
tl.set({{}},{{}},{start:.3f});
window.__timelines["main"]=tl;
</script>
</body>
</html>
""", encoding="utf-8")
    print("\n".join(rows))
    print(f"총 {start:.1f}초 ({int(start // 60)}분 {start % 60:.0f}초), 효과음 {k}개")
    if rows and "이지 로고 모션" not in rows[-1]:
        raise SystemExit("마지막 장면이 이지 로고 모션이 아닙니다 — 확인 필요")


if __name__ == "__main__":
    main()
