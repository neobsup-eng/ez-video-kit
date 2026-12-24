"""부동산이지 업데이트 영상 디자인 부품 (가로 1920×1080 롱폼)
네오비TV 「N월 N주차 부동산이지 업데이트」 영상과 같은 디자인을 만드는 부품 모음이다.
★ 이 파일은 고치지 않는다. 매주 바꾸는 내용은 sian.py 맨 위 「바꿀 곳」에만 적는다.
  (색·글자 크기·로고 자리·자막 상자를 바꾸면 대표님 쪽 영상과 디자인이 달라진다)

모든 경로는 이 파일이 있는 「작업」 폴더 기준 상대 경로다. 다른 PC로 옮겨도 그대로 돈다.
  assets/fonts  Pretendard 5굵기   assets/img   로고 + 화면 캡처   assets/icons  Tabler 아이콘(SVG)
  assets/sfx    효과음             assets/video 엔딩 영상 + 이지 로고 모션
"""
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ICONS = HERE / "assets" / "icons"

# 화면 캡처 상자 자리(롱폼): 왼쪽 50, 위 146, 폭 1820, 높이 876 — 위 146은 로고·오른쪽 위 태그와 겹치지 않게 비운 띠
LEFT, TOP, VW, AH = 50, 146, 1820, 876

# 무료사용 주소: 영상 안에서는 맨 끝 엔딩 영상에만 나온다(오른쪽 위 태그는 「설명글 링크👇」). 유튜브 설명란에 쓴다.
URL = "https://bdseasy.com/sign-up?utm_source=youtube&utm_campaign"
END_LONG = "assets/video/end_long_yt.mp4"    # 롱폼 엔딩 「매물접수부터 계약서 작성까지 모두 무료로 이용!」 6초
END_SHORT = "assets/video/end_short_yt.mp4"  # 쇼츠 엔딩 같은 디자인 세로판 5.6초
LOGO_MOTION = "assets/video/ez_motion3.mp4"  # 영상 맨 마지막 이지 로고 모션 3초(소리 없음 → 로고음 logo10.wav를 따로 얹음)

# ── 색 ── (디자인가이드.html 표와 같음)
NAVY_TEXT = "#0F172A"   # 본문 글자
BLUE = "#1F5FE0"        # 강조 파랑(형광펜 낱말, 버튼)
GREEN = "#3CC251"       # 형광펜 밑줄·진행 막대·태그 테두리
RED = "#EF4444"         # 클릭 빨간 테두리
BG = "#F5F7FB"          # 바탕

CSS = """
@font-face{font-family:"PT";src:url("../assets/fonts/Pretendard-Regular.otf");font-weight:400}
@font-face{font-family:"PT";src:url("../assets/fonts/Pretendard-SemiBold.otf");font-weight:600}
@font-face{font-family:"PT";src:url("../assets/fonts/Pretendard-Bold.otf");font-weight:700}
@font-face{font-family:"PT";src:url("../assets/fonts/Pretendard-ExtraBold.otf");font-weight:800}
@font-face{font-family:"PT";src:url("../assets/fonts/Pretendard-Black.otf");font-weight:900}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1920px;height:1080px;overflow:hidden}
#root{position:absolute;inset:0;overflow:hidden;font-family:"PT",sans-serif;font-weight:700;color:#0F172A;letter-spacing:-.025em;word-break:keep-all;background:#F5F7FB}
.a{position:absolute}
.bgdot{position:absolute;inset:0;background-image:radial-gradient(#D5DDEA 2px,transparent 2px);background-size:34px 34px;opacity:.55}
.hl{position:absolute;left:110px;font-size:74px;font-weight:800;line-height:1.18;white-space:nowrap}
.hl em{font-style:normal;color:#1F5FE0;background:linear-gradient(transparent 68%,rgba(60,194,81,.45) 68%) no-repeat;background-size:100% 100%}
.rip{position:absolute;border-radius:50%;border:7px solid #EF4444;opacity:0}
.inl{display:inline-block}
.sub{position:absolute;left:112px;font-size:34px;font-weight:600;color:#475569;white-space:nowrap}
.card{position:absolute;background:#fff;border:2px solid #E3E8F0;border-radius:28px;box-shadow:0 22px 50px rgba(15,23,42,.09)}
.tile{display:flex;align-items:center;justify-content:center;border-radius:24px;background:#EAF1FF;color:#1F5FE0;flex:none}
.tile.g{background:#E5F7E8;color:#22A73A}.tile.r{background:#FDECEC;color:#E5484D}.tile.d{background:#0F172A;color:#fff}.tile.y{background:#FFF4D6;color:#C98A00}.tile.gr{background:#EEF2F7;color:#64748B}
.mut{color:#64748B;font-weight:600}
.blue{color:#1F5FE0}.green{color:#22A73A}.red{color:#E5484D}
.btn{display:inline-flex;align-items:center;justify-content:center;border-radius:16px;font-weight:800;white-space:nowrap}
.chip{display:inline-flex;align-items:center;gap:8px;border-radius:999px;padding:6px 18px;font-size:26px;font-weight:700;white-space:nowrap}
#lg{position:absolute;left:40px;top:28px;width:180px}
#tag{position:absolute;right:36px;top:24px;display:flex;flex-direction:column;align-items:center;background:rgba(15,23,42,.9);border:3px solid #3CC251;border-radius:26px;padding:8px 24px 10px;font-size:23px;letter-spacing:-.01em;line-height:1.25;color:#fff;box-shadow:0 6px 22px rgba(0,0,0,.25);white-space:nowrap}
#tag b{color:#7CE38B;font-weight:800;font-size:28px}
.cap{position:absolute;left:0;right:0;bottom:44px;text-align:center}
.cap span{display:inline-block;background:rgba(0,0,0,.74);color:#fff;font-size:48px;font-weight:600;padding:10px 30px;border-radius:12px;line-height:1.35;max-width:1400px;word-break:keep-all;letter-spacing:-.02em}
.frame{position:absolute;overflow:hidden;border-radius:18px;background:#fff;box-shadow:0 14px 40px rgba(15,23,42,.14)}
"""


# ═════════════ 작은 부품 ═════════════
def icon(name, px=56, color="currentColor", sw=1.8):
    """Tabler 아이콘(assets/icons/이름.svg). 이름은 https://tabler.io/icons 에서 찾는다. 없으면 point 아이콘"""
    p = ICONS / f"{name}.svg"
    if not p.exists():
        p = ICONS / "point.svg"
    s = re.sub(r'class="[^"]*"', "", p.read_text(encoding="utf-8"))
    s = s.replace('width="24"', f'width="{px}"').replace('height="24"', f'height="{px}"')
    s = s.replace('stroke="currentColor"', f'stroke="{color}"').replace('stroke-width="2"', f'stroke-width="{sw}"')
    return re.sub(r"\s+", " ", s).strip()


def tile(name, px=96, cls=""):
    """둥근 사각 아이콘 타일. cls: ""=파랑, "g"=초록, "r"=빨강, "y"=노랑, "gr"=회색, "d"=검정"""
    return f'<div class="tile {cls}" style="width:{px}px;height:{px}px;border-radius:{px * .26:.0f}px">{icon(name, int(px * .56))}</div>'


def a(x, y, inner, style="", cls="a"):
    """절대 위치 상자. cls="card"면 흰 카드(팝업 움직임), "card pp"면 하나씩 팝업 + 뽀글(B8)"""
    return f'<div class="{cls}" style="left:{x}px;top:{y}px;{style}">{inner}</div>'


def hl(y, html, size=74):
    """장면 제목(왼쪽 110). <em>낱말</em> = 파랑 글자 + 초록 형광펜(한 제목에 한 곳만)"""
    return f'<div class="hl" style="top:{y}px;font-size:{size}px">{html}</div>'


def sub(y, txt):
    return f'<div class="sub" style="top:{y}px">{txt}</div>'


def cap(txt):
    """아래 자막 상자(검정 반투명 + 흰 글씨, 가로 가운데). 한 줄 30자 안. 제목과 같은 말을 또 쓰지 않는다"""
    return f'<div class="cap"><span>{txt}</span></div>'


def page(body, brand="color", bg=True):
    """장면 한 장. 왼쪽 위 이지 로고(배경판 없음) + 오른쪽 위 「이지 무료사용 / 설명글 링크👇」 태그가 자동으로 붙는다.
    brand: "color"(흰 바탕용) / "white"(파란 챕터 카드용) / "none"(로고·태그 없음)"""
    head = '<div class="bgdot"></div>' if bg else ""
    lg = {"color": '<img id="lg" src="../assets/img/logo_orig.png">',
          "white": '<img id="lg" src="../assets/img/logo_orig_white.png">', "none": ""}[brand]
    tag = "" if brand == "none" else '<div id="tag"><b>이지 무료사용</b><span style="font-size:27px;font-weight:700">설명글 링크👇</span></div>'
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div id="root">{head}{body}{lg}{tag}</div></body></html>')


def ripple(cx, cy, r=70):
    """누른 자리 빨간 물결(딸깍 B10과 같이 나옴)"""
    return f'<div class="rip" style="left:{cx - r:.0f}px;top:{cy - r:.0f}px;width:{2 * r}px;height:{2 * r}px"></div>'


def arrow(x, y, px=70, color="#94A3B8"):
    return a(x, y, icon("arrow-right", px, color, 2.4))


# ═════════════ 실제 화면 캡처 ═════════════
CURSOR = ('<svg width="54" height="54" viewBox="0 0 24 24"><path d="M4 2l16 9.5-7 1.6-3.4 6.9z" fill="#0F172A" stroke="#fff" '
          'stroke-width="1.6" stroke-linejoin="round"/></svg>')


def shot(img, iw, ih, boxes=(), zoom=None, crop=None, maxk=2.2, dim=True, click=True):
    """실제 화면 캡처를 화면 상자(LEFT,TOP,VW,AH)에 맞춰 넣고, 누를 곳에 빨간 테두리를 그린다.
    img   : assets/img/ 안의 파일 이름 (PNG). 실제 부동산이지 화면을 직접 캡처해서 쓴다(그래픽으로 때우지 않기).
    iw, ih: 그림 원본 크기(px). tools/grid.py 그림.png 로 크기와 좌표 눈금을 확인한다.
    crop  : (x, y, 폭, 높이) 원본에서 보여 줄 부분. 없으면 전체. 크롬 탭·주소창은 잘라 낸다.
    boxes : [(x, y, 폭, 높이), ...] 누를 버튼 자리(원본 그림 좌표). 커서가 차례로 가서 누르고 → 빨간 테두리 + 물결 + 딸깍.
    zoom  : (x, y, 폭, 높이, 배율, 화면X, 화면Y) 그 버튼만 크게 띄운 상자(빨간 테두리). 배율은 2.2 이하.
    maxk  : 최대 확대 배율(2.2 이하 — 글자가 깨지지 않게). dim: 첫 테두리 밖을 어둡게. click: 커서 클릭 움직임
    고객 이름·전화번호·주소가 보이면 쓰지 않는다(연습 계정·예시 데이터 화면으로 다시 찍는다)."""
    cx, cy, cw, ch = crop or (0, 0, iw, ih)
    k = min(VW / cw, AH / ch, maxk)
    w, h = cw * k, ch * k
    ox, oy = (VW - w) / 2, (AH - h) / 2
    html = (f'<div class="frame" style="left:{LEFT}px;top:{TOP}px;width:{VW}px;height:{AH}px">'
            f'<div class="a" style="left:{ox:.0f}px;top:{oy:.0f}px;width:{w:.0f}px;height:{h:.0f}px;overflow:hidden">'
            f'<img src="../assets/img/{img}" style="position:absolute;left:{-cx * k:.0f}px;top:{-cy * k:.0f}px;width:{iw * k:.0f}px;height:{ih * k:.0f}px"></div>')
    taps = ""
    for i, (x, y, bw, bh) in enumerate(boxes):
        X, Y = ox + (x - cx) * k, oy + (y - cy) * k
        shadow = "box-shadow:0 0 0 3000px rgba(15,23,42,.42);" if dim and i == 0 else ""
        mx, my = LEFT + X + bw * k / 2, TOP + Y + bh * k / 2
        html += (f'<div class="a rb" data-cx="{mx:.0f}" data-cy="{my:.0f}" style="left:{X - 8:.0f}px;top:{Y - 8:.0f}px;width:{bw * k + 16:.0f}px;'
                 f'height:{bh * k + 16:.0f}px;border:6px solid #EF4444;border-radius:12px;{shadow}"></div>')
        taps += f'<div class="crip" style="position:absolute;border-radius:50%;border:6px solid #EF4444;opacity:0;left:{mx - 50:.0f}px;top:{my - 50:.0f}px;width:100px;height:100px"></div>'
    html += "</div>"
    if zoom:
        zx, zy, zw, zh, zk, px, py = zoom
        html += (f'<div class="a zm" style="left:{px}px;top:{py}px;width:{zw * zk:.0f}px;height:{zh * zk:.0f}px;overflow:hidden;'
                 f'border:7px solid #EF4444;border-radius:16px;background:#fff;box-shadow:0 18px 40px rgba(0,0,0,.3);box-sizing:content-box">'
                 f'<img src="../assets/img/{img}" style="position:absolute;left:{-zx * zk:.0f}px;top:{-zy * zk:.0f}px;width:{iw * zk:.0f}px;height:{ih * zk:.0f}px"></div>')
        if not (click and boxes):
            html += ripple(px + zw * zk / 2, py + zh * zk / 2)
    if click and boxes:
        html += taps + f'<div class="cur" style="position:absolute;left:0;top:0;opacity:0;filter:drop-shadow(0 4px 8px rgba(0,0,0,.3))">{CURSOR}</div>'
    return html


def red_note(txt, y=188):
    """캡처 위 빨간 큰 강조 문구(가로 가운데) — 꼭 지켜야 할 한 가지에만"""
    return a(0, y, txt, "width:1920px;text-align:center;font-size:68px;font-weight:900;color:#E5484D;letter-spacing:-.03em", "a pp")


# ═════════════ 장면 틀 ═════════════
def title_card(n, name, subtxt, week, feats):
    """파란 기능 챕터 화면: 큰 외곽선 번호(왼쪽에서 밀려 들어옴 + 전환음 turn_E) + 「N월 N주차 업데이트 0n」 + 기능 이름 + 한 줄
    아래 진행 막대 = 이번 주 기능 목록(지금 기능은 초록). 챕터 화면엔 아래 자막을 넣지 않는다."""
    segs = ""
    for i, t in enumerate(feats, 1):
        on = i == n
        segs += (f'<div style="width:380px"><div class="{"fill" if on else ""}" style="height:10px;border-radius:5px;background:{"#3CC251" if on else ("rgba(255,255,255,.85)" if i < n else "rgba(255,255,255,.22)")}"></div>'
                 f'<div style="margin-top:14px;font-size:28px;font-weight:{800 if on else 600};color:{"#fff" if on or i < n else "rgba(255,255,255,.5)"}">{i:02d} {t}</div></div>')
    body = ('<div class="a" style="inset:0;background:linear-gradient(135deg,#2366F0 0%,#1747B8 70%,#12379A 100%)"></div>'
            f'<div class="a num" style="left:70px;top:190px;font-size:480px;font-weight:900;line-height:1;color:transparent;-webkit-text-stroke:5px rgba(255,255,255,.35);letter-spacing:-.04em">{n:02d}</div>'
            f'<div class="a" style="left:860px;top:330px;font-size:40px;font-weight:800;color:#7CE38B">{week} 업데이트 {n:02d}</div>'
            f'<div class="a ttl" style="left:856px;top:392px;font-size:{112 if len(name) < 10 else 84}px;font-weight:900;color:#fff;white-space:nowrap;letter-spacing:-.04em">{name}</div>'
            f'<div class="a" style="left:862px;top:560px;font-size:40px;font-weight:600;color:rgba(255,255,255,.85);white-space:nowrap">{subtxt}</div>'
            f'<div class="a" style="left:110px;top:900px;display:flex;gap:40px">{segs}</div>')
    return page(body, "white", bg=False)


def opening(week, items):
    """오프닝: 「N월 N주차 부동산이지 업데이트」 + 기능 카드가 하나씩 팝업(B8). 날짜(「12월 11일 반영」 등) 줄은 넣지 않는다.
    items = [(아이콘, 기능 이름, 한 줄), ...] 2~3개"""
    n = len(items)
    w, gap, fs = (830, 870, 54) if n <= 2 else (540, 580, 44)
    cards = ""
    for i, (ic, t1, t2) in enumerate(items):
        cards += a(110 + i * gap, 470,
                   f'<div style="font-size:30px;color:#94A3B8;font-weight:800">{i + 1:02d}</div>'
                   f'<div style="display:flex;align-items:center;gap:30px;margin-top:18px">{tile(ic, 110 if n <= 2 else 90, ("", "g", "y")[i % 3])}'
                   f'<div><div style="font-size:{fs}px;font-weight:900;white-space:nowrap">{t1}</div><div style="font-size:{34 if n <= 2 else 28}px;font-weight:600;color:#475569;margin-top:8px">{t2}</div></div></div>',
                   f"width:{w}px;height:330px;padding:50px 56px", "card pp")
    return page(hl(220, f'{week} <em>부동산이지</em> 업데이트', 92) + cards)


def summary(name, items):
    """기능 정리: 줄마다 초록 체크가 톡(띠링 B15). 3줄 권장"""
    rows = "".join(
        f'<div class="st" style="display:flex;align-items:center;gap:28px;height:150px;padding:0 50px;border-bottom:{"2px solid #EEF2F7" if i < len(items) - 1 else "none"}">'
        f'<div class="tile g pop chk" style="width:72px;height:72px;border-radius:50%">{icon("check", 44, "#22A73A", 3)}</div>'
        f'<div style="font-size:50px;font-weight:800;white-space:nowrap">{t}</div></div>' for i, t in enumerate(items))
    return page(hl(170, f'<em>{name}</em> 한 번에 정리') + a(110, 320, rows, "width:1700px;padding:10px 0", "card"))


def cards3(y, items, h=440, w=540, gap=580):
    """아이콘 + 제목 + 설명 카드. 3장(기본) 또는 2장(w=830, gap=870). items = [(아이콘, 제목, 설명, 타일색), ...]"""
    return "".join(a(110 + i * gap, y, f'{tile(ic, 96, c)}<div style="margin-top:34px;font-size:44px;font-weight:900;white-space:nowrap">{t}</div>'
                     f'<div style="margin-top:22px;font-size:30px;font-weight:600;color:#475569;line-height:1.5">{d}</div>', f"width:{w}px;height:{h}px;padding:50px", "card")
                   for i, (ic, t, d, c) in enumerate(items))


def cards4(y, items):
    """가운데 정렬 카드 4장(예: 「AI가 보는 4가지」)"""
    return "".join(a(110 + i * 435, y, f'{tile(ic, 110, c)}<div style="margin-top:36px;font-size:40px;font-weight:900;white-space:nowrap">{t}</div>'
                     f'<div style="margin-top:20px;font-size:30px;font-weight:600;color:#475569;line-height:1.45">{d}</div>',
                     "width:400px;height:470px;padding:50px 30px;text-align:center;display:flex;flex-direction:column;align-items:center", "card")
                   for i, (ic, t, d, c) in enumerate(items))


def steps(y, items, w=390, gap=437, hi=None):
    """STEP 카드 줄(4개까지). items = [(제목, 파란 보조글 또는 ""), ...], hi = 파란 테두리로 강조할 번호(0부터)"""
    h = ""
    for i, (t, d) in enumerate(items):
        h += a(110 + i * gap, y, f'<div style="font-size:30px;font-weight:800;color:#94A3B8">STEP {i + 1}</div><div style="margin-top:16px;font-size:40px;font-weight:900;line-height:1.3">{t}</div>'
               + (f'<div style="margin-top:14px;font-size:28px;color:#1F5FE0;font-weight:700;line-height:1.4">{d}</div>' if d else ""),
               f"width:{w}px;height:300px;padding:44px" + (";border:4px solid #1F5FE0" if i == hi else ""), "card")
    return h


def menu_path(y, parts):
    """메뉴 경로 버튼 줄(「매물 › N광고관리 › 매물 전송 화면」)"""
    step = lambda t: f'<div class="btn st" style="height:92px;padding:0 34px;background:#fff;border:3px solid #E3E8F0;color:#475569;font-size:38px">{t}</div>'
    ar = icon("arrow-right", 40, "#CBD5E1", 2.4)
    return a(110, y, ar.join(step(p) for p in parts), "display:flex;align-items:center;gap:20px")


def big_button(label, ic="sparkles", y=500):
    """새로 생긴 버튼을 크게 보여 주고 물결 + 딸깍(B10). 실제 캡처가 있으면 shot()을 먼저 쓴다"""
    return (a(560, y, f'<div class="btn" style="width:800px;height:200px;background:#1F5FE0;color:#fff;font-size:{92 if len(label) < 9 else 72}px;gap:26px;box-shadow:0 24px 50px rgba(31,95,224,.35)">{icon(ic, 84, "#fff", 2)}{label}</div>', "", "a pp")
            + ripple(960, y + 100, 90))


def before_after(before_txt, after_txt, before_ic="history", after_ic="file-check"):
    """전에는 → 이제는 두 카드(오른쪽 파란 테두리)"""
    before = (f'<div style="display:flex;align-items:center;gap:20px">{tile(before_ic, 80, "gr")}<div style="font-size:44px;font-weight:800;color:#64748B">전에는</div></div>'
              f'<div style="margin-top:40px;font-size:42px;font-weight:700;line-height:1.45">{before_txt}</div>')
    after = (f'<div style="display:flex;align-items:center;gap:20px">{tile(after_ic, 80, "g")}<div style="font-size:44px;font-weight:800;color:#1F5FE0">이제는</div></div>'
             f'<div style="margin-top:40px;font-size:42px;font-weight:700;line-height:1.45">{after_txt}</div>')
    return (a(110, 330, before, "width:760px;height:440px;padding:56px;background:#F8FAFC", "card")
            + arrow(905, 515, 110) + a(1050, 330, after, "width:760px;height:440px;padding:56px;border:4px solid #1F5FE0", "card"))


def scan_form(head, fields, side_title="AI가 점검 중", side_text=""):
    """점검·검사 움직임: 스캔 줄이 위→아래로 지나가며 오른쪽 진행 막대가 차고, 끝나면 걸린 칸 표시가 하나씩 톡(B8).
    fields = [(칸 이름, 값, 표시 글(없으면 ""), 글색, 바탕색), ...] 4줄 권장. 실제 화면이 아니면 head에 「(예시)」를 붙인다"""
    fr = "".join(f'<div style="position:relative;display:flex;align-items:center;height:118px;padding:0 50px;border-top:2px solid #EEF2F7">'
                 f'<div style="width:230px;font-size:36px;font-weight:800;color:#475569">{k_}</div>'
                 f'<div style="flex:1;height:72px;border:2px solid #E3E8F0;border-radius:14px;display:flex;align-items:center;padding:0 24px;font-size:34px;font-weight:600;white-space:nowrap">{v}</div>'
                 + (f'<div class="flag chip" style="position:absolute;right:70px;background:{bg};color:{c};font-size:28px;border:2px solid {c}">{icon("alert-circle", 28, c, 2.2)}{f}</div>' if f else "")
                 + '</div>' for k_, v, f, c, bg in fields)
    form = (f'<div style="height:96px;padding:0 50px;display:flex;align-items:center;font-size:32px;color:#64748B;background:#F8FAFC;border-radius:28px 28px 0 0">{head}</div>'
            + fr + '<div class="scan" style="position:absolute;left:0;right:0;top:96px;height:6px;background:#1F5FE0;box-shadow:0 0 28px 10px rgba(31,95,224,.35);opacity:0"></div>')
    prog = (f'<div style="display:flex;align-items:center;gap:22px">{tile("sparkles", 80)}<div style="font-size:40px;font-weight:900">{side_title}</div></div>'
            '<div style="margin-top:36px;height:22px;border-radius:11px;background:#EEF2F7;overflow:hidden"><div class="fill2" style="height:22px;border-radius:11px;background:#1F5FE0"></div></div>'
            f'<div style="margin-top:30px;font-size:30px;font-weight:600;color:#475569;line-height:1.5">{side_text}</div>')
    return a(110, 290, form, "width:1160px;overflow:hidden", "card") + a(1310, 290, prog, "width:500px;height:400px;padding:50px", "card")


# ═════════════ 공감형 후킹(영상 맨 앞 2장면) ═════════════
# 규칙: 맨 앞에 「이런 적 있으시죠?」 공감 장면 2개 → 연결 문구 없이 바로 오프닝 카드.
# data-at="초" data-fx="pop|strike|type|scroll" 을 붙인 요소는 hf_build.py가 그 시각에 움직인다.
def hook_form(title_html, head, rows):
    """후킹 ①: 폼 카드에서 칩이 톡 튀어나오고(pop) 문구에 줄이 그어짐(strike)
    rows = [(칸 이름, 값 html, 오른쪽 칩 html), ...]  예시는 sian.py 참고"""
    fr = "".join(f'<div style="position:relative;display:flex;align-items:center;height:130px;padding:0 50px;border-top:2px solid #EEF2F7">'
                 f'<div style="width:230px;font-size:38px;font-weight:800;color:#475569">{k_}</div>'
                 f'<div style="flex:1;height:78px;border:2px solid #E3E8F0;border-radius:14px;display:flex;align-items:center;padding:0 26px;font-size:36px;font-weight:600;white-space:nowrap">{v}</div>{f}</div>'
                 for k_, v, f in rows)
    card = f'<div style="height:90px;padding:0 50px;display:flex;align-items:center;font-size:32px;color:#64748B;background:#F8FAFC;border-radius:28px 28px 0 0">{head}</div>' + fr
    return page(hl(170, title_html, 84) + a(260, 360, card, "width:1400px;overflow:hidden", "card"))


def chip_pop(txt, at, color="#E5484D", bg="#FDECEC"):
    """후킹용: at초에 톡 튀어나오는 칩(오른쪽 끝)"""
    return f'<span class="chip" data-at="{at}" data-fx="pop" style="position:absolute;right:60px;background:{bg};color:{color};border:2px solid {color};font-size:30px">{txt}</span>'


def strike(txt, at):
    """후킹용: at초에 빨간 줄이 그어지는 글"""
    return (f'<span style="position:relative">{txt}<span data-at="{at}" data-fx="strike" style="position:absolute;left:-6px;right:-6px;top:50%;height:5px;'
            f'margin-top:-2px;border-radius:3px;background:#E5484D"></span></span>')


def hook_sheet(title_html, filename, cols, rows, typed=3, scroll_at=1.9):
    """후킹 ②: 엑셀 같은 표 — 첫 줄들이 한 글자씩 쳐지다가(type) 목록이 끝없이 아래로 넘어감(scroll)
    cols = [(제목, 폭px), ...] 3칸, rows = [[칸1, 칸2, 칸3], ...] 10줄 이상. 실제 고객 정보 대신 김○○·010-○○○○-○○○○"""
    body = ""
    for i, r in enumerate(rows):
        c0 = f'<span data-at="{.5 + i * .45:.2f}" data-fx="type" data-text="{r[0]}"></span>' if i < typed else r[0]
        cells = [c0] + list(r[1:])
        body += (f'<div style="display:flex;height:84px;align-items:center;border-top:2px solid #EEF2F7;font-size:34px;font-weight:600">'
                 f'<div style="width:90px;padding-left:24px;color:#94A3B8;font-size:28px">{i + 2}</div>'
                 + "".join(f'<div style="width:{w}px;{"color:#64748B" if j else ""}">{c}</div>' for j, ((_, w), c) in enumerate(zip(cols, cells))) + '</div>')
    head = ('<div style="display:flex;height:70px;align-items:center;background:#E5F7E8;font-size:30px;font-weight:800"><div style="width:90px;padding-left:24px">1</div>'
            + "".join(f'<div style="width:{w}px">{t}</div>' for t, w in cols) + '</div>')
    sheet = (f'<div style="display:flex;align-items:center;gap:20px;height:100px;padding:0 40px">{tile("file-spreadsheet", 64, "g")}<div style="font-size:38px;font-weight:800">{filename}</div></div>'
             + head + f'<div style="height:420px;overflow:hidden"><div data-at="{scroll_at}" data-fx="scroll" data-dy="-760" data-d="1.5">{body}</div></div>')
    return page(hl(170, title_html, 84) + a(360, 340, sheet, "width:1200px;overflow:hidden", "card"))


# ═════════════ 시안 시트(정지 장면 한눈에) ═════════════
def render_sheets(sheets, week, out_dir):
    """장면 HTML → shots/*.png → 시트 PNG(2열). sheets = [(키, 시트 제목, 장면함수), ...]
    장면함수는 [(이름, html 또는 "VIDEO:경로"[, 초]), ...] 를 돌려준다."""
    from playwright.sync_api import sync_playwright
    from PIL import Image, ImageDraw, ImageFont
    (HERE / "scenes").mkdir(exist_ok=True)
    (HERE / "shots").mkdir(exist_ok=True)
    out_dir.mkdir(parents=True, exist_ok=True)
    fb = ImageFont.truetype(str(HERE / "assets/fonts/Pretendard-Bold.otf"), 34)
    fh = ImageFont.truetype(str(HERE / "assets/fonts/Pretendard-ExtraBold.otf"), 52)
    outs = []
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": 1920, "height": 1080})
        for key, title, fn in sheets:
            shots = []
            for i, sc in enumerate(fn(), 1):
                name, html = sc[0], sc[1]
                f = HERE / "scenes" / f"{key[0]}_{i:02d}.html"
                png = HERE / "shots" / f"{key[0]}_{i:02d}.png"
                if html.startswith("VIDEO:"):  # 영상 장면은 4초 지점 한 장
                    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", "4", "-i", str(HERE / html[6:]), "-frames:v", "1", str(png)],
                                   check=True, stdin=subprocess.DEVNULL)
                    shots.append((name, png))
                    continue
                f.write_text(html, encoding="utf-8")
                pg.goto(f.as_uri())
                pg.evaluate("document.fonts.ready")
                pg.wait_for_timeout(250)
                pg.screenshot(path=str(png))
                shots.append((name, png))
            tw, th, lab, pad = 940, 529, 64, 20
            rows = (len(shots) + 1) // 2
            W = tw * 2 + pad * 3
            H = 120 + rows * (th + lab + pad)
            sheet = Image.new("RGB", (W, H), "#E9EDF3")
            d = ImageDraw.Draw(sheet)
            d.text((pad + 10, 34), f"{week} 이지 업데이트 장면 {title}", font=fh, fill="#0F172A")
            for i, (name, png) in enumerate(shots):
                x = pad + (i % 2) * (tw + pad)
                y = 120 + (i // 2) * (th + lab + pad)
                sheet.paste(Image.open(png).convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
                d.rectangle([x, y + th, x + tw, y + th + lab], fill="#fff")
                d.text((x + 18, y + th + 13), f"{i + 1:02d}  {name}", font=fb, fill="#0F172A")
            out = out_dir / f"장면{key}.png"
            sheet.save(out)
            outs.append(out)
            print(out)
        br.close()
    return outs
