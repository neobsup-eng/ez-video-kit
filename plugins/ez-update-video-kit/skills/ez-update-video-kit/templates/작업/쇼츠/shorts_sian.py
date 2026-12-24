"""이지 업데이트 롱폼 → 기능별 쇼츠(1080×1920) 시안 — 기능 1개 = 쇼츠 1편
틀(고정): 네오비TV 「나를 7명으로 복제한다면? AI 7가지」 쇼츠 디자인
  연한 격자 바탕 + 위 후킹(윗줄 남색 / 마지막 줄 파랑 + 초록 형광펜) + 가운데 흰 창 카드(남색 상단바 ●●● 「기능 · 장면 이름」)
  + 카드 아래 남색 자막 칩 + 컬러 이지 로고 + 맨 아래 초록→파랑 띠. 화면은 가로 정중앙.
장면: 롱폼 장면(sian.py)을 세로로 다시 배치해 창 카드 안에 넣는다(새 디자인 X). 장면 7개 안팎 × 4.5초.
썸네일 없음, 첫 기능 타이틀 장면(파란 「01」 카드) 없음 — 첫 장면부터 본문.
끝: 무료사용 엔딩 5.6초(end_short_yt.mp4, 「모두 무료로 이용!」) → 맨 마지막 이지 로고 모션 3초.
  python -X utf8 쇼츠/shorts_sian.py   → 쇼츠/scenes, 쇼츠/shots + ../쇼츠/시안/시안_쇼츠N_*.png
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import ezkit  # noqa: E402
import sian  # noqa: E402
from ezkit import a, icon, tile, arrow, ripple  # noqa: E402

OUT = HERE.parent.parent / "쇼츠" / "시안"
TITLE = f"{sian.WEEK} 이지 업데이트"

# ═════════════════════════ 바꿀 곳 ═════════════════════════
# (파일 이름, 후킹 줄들, 창 카드 상단바 앞머리, 장면 함수)
# 후킹 = 기능 효과를 바로 말하는 문구. 「또 ○○ 하세요?」 같은 질문만 있는 문구는 쓰지 않는다. 2줄 권장, 3줄이면 글씨가 줄고 카드가 30px 내려감.
#   좋은 예: 「버튼 하나로 / 재광고 가능」, 「100매 넘는 등기, / 이제 발급됩니다!」, 「광고 보내기 전, / AI가 틀린 칸 찾아 줍니다」
def _shorts():
    return [(f"쇼츠1_{sian.FEATS[0].replace(' ', '')}", ("광고 보내기 전,", "AI가 틀린 칸 찾아 줍니다"), sian.FEATS[0], SH1),
            (f"쇼츠2_{sian.FEATS[1].replace(' ', '')}", ("엑셀 고객 명단,", "한 번에 올라갑니다"), sian.FEATS[1], SH2)]
# ═══════════════════════════════════════════════════════════

# 롱폼 CSS 재사용(장면 안) + AI 7가지 쇼츠 틀(바깥)
CSS = ezkit.CSS.replace("../assets/", "../../assets/") + """
@font-face{font-family:EMO;src:local("Segoe UI Emoji"),local("Apple Color Emoji"),local("Noto Color Emoji")}
body{width:1080px;height:1920px;overflow:hidden;background:#F3F6FC}
.em{font-family:EMO;font-weight:400}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(31,95,224,.07) 2px,transparent 2px),linear-gradient(90deg,rgba(31,95,224,.07) 2px,transparent 2px);background-size:80px 80px}
.gbar{position:absolute;left:0;right:0;bottom:0;height:20px;background:linear-gradient(90deg,#3CC251,#1F5FE0)}
.hook{position:absolute;top:226px;left:0;width:1080px;text-align:center;font-family:"PT";font-size:90px;line-height:108px;font-weight:900;letter-spacing:-.03em;color:#0F172A}
.hook.h3{font-size:72px;line-height:88px}
.hook span{display:block;white-space:nowrap;margin:0 auto;width:max-content}
.hook .y{color:#1F5FE0;background:linear-gradient(transparent 64%,rgba(60,194,81,.38) 64%);padding:0 10px}
.wcard{position:absolute;left:40px;top:470px;width:1000px;height:1160px;background:#fff;border-radius:40px;overflow:hidden;box-shadow:0 30px 70px rgba(15,23,42,.13)}
.whead{position:absolute;left:0;top:0;width:1000px;height:100px;background:#101A3C;display:flex;align-items:center;gap:16px;padding:0 36px;color:#fff;font-family:"PT";font-size:46px;font-weight:800;white-space:nowrap;letter-spacing:-.03em}
.whead i{width:24px;height:24px;border-radius:50%;flex:none}
.cv{position:absolute;left:30px;top:120px;width:1080px;height:1100px;transform:scale(.87);transform-origin:0 0}
.cv #root{background:#fff}.cv .bgdot{display:none}
.scap{position:absolute;top:1652px;left:0;width:1080px;text-align:center}
.scap b{display:inline-block;background:rgba(15,23,42,.86);color:#fff;font-family:"PT";font-size:46px;padding:12px 30px;font-weight:800;border-radius:14px;line-height:1.3;white-space:nowrap;letter-spacing:-.03em}
.blogo{position:absolute;top:1772px;left:0;width:1080px;display:flex;justify-content:center}.blogo img{height:92px}
"""
FIT = """<script>document.fonts.ready.then(()=>{
const fit=(sel,max)=>document.querySelectorAll(sel).forEach(s=>{const f=parseFloat(getComputedStyle(s).fontSize);if(s.offsetWidth>max)s.style.fontSize=(f*max/s.offsetWidth)+'px'});
fit('.hook span',1000);fit('.scap b',1000);fit('.whead span',820);
document.body.dataset.ok=1})</script>"""


def hv(y, html, size=80):
    """세로용 제목(마스크 리빌·형광펜은 롱폼 .hl 그대로)"""
    return f'<div class="hl" style="top:{y}px;left:70px;font-size:{size}px;line-height:1.22">{html}</div>'


def scene(body, bg=True):
    """창 카드 안 장면(1080×1100 칸). 내용은 x 60~1020, y 90~1080 안에"""
    return ('<div id="root">' + ('<div class="bgdot"></div>' if bg else "") + body + "</div>")


def short_page(hook, head, content, cap=""):
    """AI 7가지 쇼츠 틀: 후킹(마지막 줄 파랑 형광펜) → 창 카드(상단바 제목 + 장면) → 자막 → 로고. 후킹 3줄이면 카드를 조금 내림"""
    h3 = len(hook) > 2
    spans = "".join(f'<span class="{"y" if i == len(hook) - 1 else "w"}">{t}</span>' for i, t in enumerate(hook))
    card_pos = "top:500px;height:1130px" if h3 else ""
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="grid"></div><div class="gbar"></div>'
            f'<div class="hook{" h3" if h3 else ""}">{spans}</div>'
            f'<div class="wcard" style="{card_pos}"><div class="whead"><i style="background:#3CC251"></i><i style="background:#1F5FE0"></i><i style="background:#8A93A6"></i>'
            f'<span style="margin-left:14px">{head}</span></div><div class="cv">{content}</div></div>'
            + (f'<div class="scap"><b>{cap}</b></div>' if cap else "")
            + f'<div class="blogo"><img src="../../assets/img/logo_orig.png"></div>{FIT}</body></html>')


def shotv(img, iw, ih, crop=None, boxes=(), zoom=None, maxk=2.2, dim=True, box=(40, 250, 1000, 780)):
    """롱폼 shot()의 세로판: 장면 안 box(x, y, 폭, 높이) 영역에 실제 화면을 맞추고 빨간 테두리 + 확대.
    boxes·crop·zoom 좌표는 롱폼과 같이 원본 그림 픽셀 기준(zoom의 화면X·Y만 장면 칸 1080×1100 기준)"""
    L, T, W, H = box
    cx, cy, cw, ch = crop or (0, 0, iw, ih)
    k = min(W / cw, H / ch, maxk)
    w, h = cw * k, ch * k
    ox, oy = (W - w) / 2, 0
    html = (f'<div class="frame" style="left:{L}px;top:{T}px;width:{W}px;height:{h:.0f}px">'
            f'<div class="a" style="left:{ox:.0f}px;top:{oy:.0f}px;width:{w:.0f}px;height:{h:.0f}px;overflow:hidden">'
            f'<img src="../../assets/img/{img}" style="position:absolute;left:{-cx * k:.0f}px;top:{-cy * k:.0f}px;width:{iw * k:.0f}px;height:{ih * k:.0f}px"></div>')
    for i, (x, y, bw, bh) in enumerate(boxes):
        X, Y = ox + (x - cx) * k, oy + (y - cy) * k
        shadow = "box-shadow:0 0 0 3000px rgba(15,23,42,.42);" if dim and i == 0 else ""
        html += f'<div class="a rb" style="left:{X - 8:.0f}px;top:{Y - 8:.0f}px;width:{bw * k + 16:.0f}px;height:{bh * k + 16:.0f}px;border:6px solid #EF4444;border-radius:12px;{shadow}"></div>'
    html += "</div>"
    return html + (zoomv(img, iw, ih, zoom) if zoom else "")


def zoomv(img, iw, ih, zoom):
    """버튼·칸만 크게 띄우기 (x,y,w,h, 배율, 장면 안 X, Y) + 탭 물결"""
    zx, zy, zw, zh, zk, px, py = zoom
    return (f'<div class="a zm" style="left:{px}px;top:{py}px;width:{zw * zk:.0f}px;height:{zh * zk:.0f}px;overflow:hidden;'
            f'border:7px solid #EF4444;border-radius:16px;background:#fff;box-shadow:0 18px 40px rgba(0,0,0,.3);box-sizing:content-box">'
            f'<img src="../../assets/img/{img}" style="position:absolute;left:{-zx * zk:.0f}px;top:{-zy * zk:.0f}px;width:{iw * zk:.0f}px;height:{ih * zk:.0f}px"></div>'
            + ripple(px + zw * zk / 2, py + zh * zk / 2))


def stepbtn(t, c="#475569", bg="#fff", bd="#E3E8F0", k="st", fs=36, h=88):
    return f'<div class="btn {k}" style="height:{h}px;padding:0 26px;background:{bg};border:3px solid {bd};color:{c};font-size:{fs}px">{t}</div>'


def vsteps(items, hi=None, y0=320, gap=182):
    """세로 STEP 카드(4개까지)"""
    return "".join(a(60, y0 + i * gap, f'<div style="font-size:30px;font-weight:800;color:#94A3B8;width:150px">STEP {i + 1}</div>'
                     f'<div style="font-size:44px;font-weight:900;white-space:nowrap">{t}</div>'
                     + (f'<div style="margin-left:auto;font-size:30px;color:#1F5FE0;font-weight:700;white-space:nowrap">{d}</div>' if d else ""),
                     "width:960px;height:160px;padding:0 44px;display:flex;align-items:center" + (";border:4px solid #1F5FE0" if i == hi else ""), "card")
                   for i, (t, d) in enumerate(items))


def vcards4(items, y0=320):
    """2×2 카드"""
    return "".join(a(60 + (i % 2) * 495, y0 + (i // 2) * 385, f'{tile(ic, 110, c)}<div style="margin-top:30px;font-size:42px;font-weight:900;white-space:nowrap">{t}</div>'
                     f'<div style="margin-top:14px;font-size:30px;font-weight:600;color:#475569">{d}</div>',
                     "width:465px;height:360px;padding:40px 20px;display:flex;flex-direction:column;align-items:center;text-align:center", "card")
                   for i, (ic, t, d, c) in enumerate(items))


# ═════════════ 쇼츠 장면 (예시 — 롱폼 장면을 세로로 다시 배치) ═════════════
# 장면 하나 = (이름, scene(...), 자막(17자 안팎), 초). 이름은 카드 상단바에 「기능 · 이름」으로 나온다.
def SH1():
    sc = []
    ar = icon("arrow-right", 34, "#CBD5E1", 2.4)
    sc.append(("버튼 위치", scene(hv(90, '매물 전송 화면<br><em>맨 아래</em> 버튼 하나', 80)
                                + a(60, 360, f'{stepbtn("매물", fs=32)}{ar}{stepbtn("N광고관리", fs=32)}{ar}{stepbtn("매물 전송 화면", fs=32)}', "width:960px;display:flex;align-items:center;justify-content:center;gap:14px")
                                + a(110, 560, f'<div class="btn" style="width:860px;height:210px;background:#1F5FE0;color:#fff;font-size:80px;gap:24px;box-shadow:0 24px 50px rgba(31,95,224,.35)">{icon("sparkles", 80, "#fff", 2)}{sian.FEATS[0]}</div>', "", "a pp")
                                + ripple(540, 665, 90)),
               "보내기 전에 한 번 누르기", 4.5))
    sc.append(("메뉴 위치", scene(hv(90, '고객 관리 화면<br><em>오른쪽 위</em> 버튼', 80)
                                + shotv("예시_고객관리화면.png", 1568, 580, crop=(700, 0, 868, 300), boxes=[(1184, 108, 158, 47)], dim=True,
                                        box=(40, 340, 1000, 520), zoom=(1184, 108, 158, 47, 2.0, 380, 760))),
               "[고객 일괄 등록]을 누릅니다", 4.5))
    sc.append(("보는 4가지", scene(hv(90, 'AI가 보는<br><em>4가지</em>', 80)
                                 + vcards4([("list-check", "표시의무 누락", "꼭 적어야 할 항목", ""), ("file-search", "대장과 다른 내용", "건축물·토지대장 비교", ""),
                                            ("alert-triangle", "허위·과장 광고", "부풀린 표현", "r"), ("eraser", "삭제 문구", "네이버가 지우는 문구", "y")])),
               "층·면적 등은 대장과 직접 대조", 4.5))
    sc.append(("다시 점검", scene(hv(90, '고치고 다시 누르면<br><em>해결됐는지</em> 확인', 80)
                                + vsteps([("점검 버튼", "버튼 한 번"), ("지적 받은 칸 고치기", ""), ("다시 점검", "같은 버튼"), ("해결됐는지 확인", "")], hi=3)),
               "지적이 남아도 전송은 됩니다", 4.5))
    return sc


def SH2():
    sc = []
    sc.append(("3가지 파일", scene(hv(90, '이 <em>3가지</em> 파일로<br>한 번에 올립니다', 80)
                                 + "".join(a(60, 340 + i * 230, f'{tile(ic, 110, c)}<div><div style="font-size:46px;font-weight:900;white-space:nowrap">{t}</div>'
                                             f'<div style="margin-top:10px;font-size:32px;font-weight:600;color:#475569">{d}</div></div>',
                                             "width:960px;height:200px;padding:0 44px;display:flex;align-items:center;gap:34px", "card")
                                           for i, (ic, t, d, c) in enumerate([("brand-google", "구글 연락처 CSV", "내보낸 파일 그대로", "y"),
                                                                               ("file-spreadsheet", "MS 엑셀", "양식 받아 입력", "g"),
                                                                               ("file-spreadsheet", "한컴오피스 엑셀", "PC 한컴 파일도", "")]))),
               "하나씩 다시 입력하지 않아도 됩니다", 4.5))
    sc.append(("처음엔 몇 명만", scene(hv(90, '처음엔 <em>몇 명만</em><br>먼저 올려 보세요', 80)
                                     + vsteps([("몇 명만 올려 보기", "연습"), ("들어간 모양 확인", ""), ("전체 등록", "")], hi=2)),
               "확인한 뒤 전체 등록", 4.5))
    return sc


# ═════════════ 공통 엔딩(무료사용 5.6초) + 이지 로고 모션(3초, 맨 끝) ═════════════
def ending():
    """무료사용 엔딩 = 「매물접수부터 계약서 작성까지 모두 무료로 이용!」 영상의 마지막 화면(시안용 정지 장면)"""
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body style="background:#EEF2FB">'
            '<video src="../../assets/video/end_short_yt.mp4" muted style="position:absolute;left:0;top:0;width:1080px;height:1920px"></video>'
            '<script>const v=document.querySelector("video");v.addEventListener("loadeddata",()=>{v.currentTime=5.4});v.addEventListener("seeked",()=>{document.body.dataset.ok=1})</script></body></html>')


def logo_end():
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body style="background:#fff">'
            '<video src="../../assets/video/ez_motion3.mp4" muted style="position:absolute;left:0;top:656px;width:1080px;height:608px"></video>'
            '<script>const v=document.querySelector("video");v.addEventListener("loadeddata",()=>{v.currentTime=2.5});v.addEventListener("seeked",()=>{document.body.dataset.ok=1})</script></body></html>')


SHORTS = _shorts()


def main():
    from playwright.sync_api import sync_playwright
    from PIL import Image, ImageDraw, ImageFont
    for d in ("scenes", "shots"):
        (HERE / d).mkdir(exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    fb = ImageFont.truetype(str(HERE.parent / "assets/fonts/Pretendard-Bold.otf"), 26)
    fh = ImageFont.truetype(str(HERE.parent / "assets/fonts/Pretendard-ExtraBold.otf"), 46)
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": 1080, "height": 1920})

        def snap(name, html):
            f = HERE / "scenes" / f"{name}.html"
            f.write_text(html, encoding="utf-8")
            pg.goto(f.as_uri())
            pg.wait_for_function("document.body.dataset.ok==1", timeout=15000)
            pg.wait_for_timeout(200)
            png = HERE / "shots" / f"{name}.png"
            pg.screenshot(path=str(png))
            return png

        for n, (key, hook, pre, fn) in enumerate(SHORTS, 1):
            items, total = [], 0
            for i, (name, content, cap, dur) in enumerate(fn(), 1):
                items.append((name, f"{dur:g}초", snap(f"{n}_{i:02d}", short_page(hook, f"{pre} · {name}", content, cap))))
                total += dur
            items.append(("엔딩 · 무료사용", "5.6초", snap(f"{n}_end", ending())))
            items.append(("이지 로고 모션(맨 끝)", "3초", snap(f"{n}_logo", logo_end())))
            total += 8.6
            cols, tw, tht, lab, pad = 4, 360, 640, 70, 18
            rows = -(-len(items) // cols)
            W = cols * tw + (cols + 1) * pad
            H = 110 + rows * (tht + lab + pad)
            sheet = Image.new("RGB", (W, H), "#E9EDF3")
            d = ImageDraw.Draw(sheet)
            d.text((pad + 6, 30), f"{TITLE} {key.replace('_', ' ')} 시안 (약 {total:.0f}초)", font=fh, fill="#0F172A")
            for i, (name, dur, png) in enumerate(items):
                x = pad + (i % cols) * (tw + pad)
                y = 110 + (i // cols) * (tht + lab + pad)
                sheet.paste(Image.open(png).convert("RGB").resize((tw, tht), Image.LANCZOS), (x, y))
                d.rectangle([x, y + tht, x + tw, y + tht + lab], fill="#fff")
                d.text((x + 12, y + tht + 8), f"{i + 1:02d} {name}", font=fb, fill="#0F172A")
                d.text((x + 12, y + tht + 38), dur, font=fb, fill="#64748B")
            out = OUT / f"시안_{key}.png"
            sheet.save(out)
            print(out, f"{total:.1f}s")
        br.close()


if __name__ == "__main__":
    main()
