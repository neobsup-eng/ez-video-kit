"""이지 업데이트 썸네일(고정 틀) — 영상 첫 화면 틀 그대로, 주차·기능 카드만 바뀜.
로고 → 「N월 N주차 / 부동산이지(파랑·초록 밑줄) 업데이트」 → 번호 붙은 기능 카드(아이콘+이름+한 줄) → 아래 초록·파랑 띠.
후킹 문구형(「전에는→이제는」 카드)이나 얼굴 사진은 쓰지 않는다. 주차·기능은 sian.py 「바꿀 곳」에서 가져온다.
썸네일 카드 한 줄은 sian.py FEAT_LINES 대신 아래 THUMB_LINES에 더 짧게 따로 쓸 수 있다(15자 안팎).
  python -X utf8 make_thumb.py → ../썸네일/<주차>_썸네일.jpg (유튜브 2MB 제한 때문에 JPG)
"""
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

import sian
from ezkit import icon

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "썸네일"
FONT = (HERE / "assets" / "fonts").as_uri()
LOGO = (HERE / "assets" / "img" / "logo_orig.png").as_uri()
THUMB_LINES = None  # 예: ["광고 보내기 전, 틀린 칸 먼저", "구글·MS 엑셀·한컴 엑셀"]
COLORS = [("#1F5FE0", "#E6EEFD"), ("#2E9E44", "#E3F6E7"), ("#C98A00", "#FFF4D6")]  # 카드 순서대로 파랑·초록·노랑

CSS = f"""
@font-face{{font-family:P;src:url('{FONT}/Pretendard-Black.otf');font-weight:900}}
@font-face{{font-family:P;src:url('{FONT}/Pretendard-ExtraBold.otf');font-weight:800}}
@font-face{{font-family:P;src:url('{FONT}/Pretendard-Bold.otf');font-weight:700}}
*{{margin:0;box-sizing:border-box}}
body{{width:1920px;height:1080px;font-family:P;background:#F3F5FA;position:relative;overflow:hidden;
 background-image:radial-gradient(#C9D2E0 2.2px,transparent 2.6px);background-size:40px 40px;background-position:20px 20px}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:28px;background:linear-gradient(90deg,#3CC251,#1F5FE0)}}
.logo{{position:absolute;left:76px;top:62px;height:172px}}
.h{{position:absolute;left:90px;top:198px;font-weight:900;color:#0F1B3D;letter-spacing:-6px;line-height:1.2;font-size:154px}}
.h .b{{color:#1F5FE0;background:linear-gradient(transparent 58%,#A8E6B4 58%)}}
.cards{{position:absolute;left:90px;right:90px;top:620px;height:340px;display:flex;gap:46px}}
.card{{flex:1;background:#fff;border-radius:40px;box-shadow:0 26px 60px rgba(15,27,61,.10);padding:46px 46px 0}}
.no{{font-weight:800;font-size:46px;color:#8A97AD}}
.row{{display:flex;align-items:center;gap:36px;margin-top:22px}}
.ic{{width:130px;height:130px;border-radius:30px;display:flex;align-items:center;justify-content:center;flex:none}}
.nm{{font-weight:900;font-size:80px;color:#0F1B3D;letter-spacing:-3px;line-height:1.1;white-space:nowrap}}
.sb{{font-weight:800;font-size:42px;color:#4A5873;margin-top:10px;letter-spacing:-1px;white-space:nowrap}}
"""


def body():
    lines = THUMB_LINES or sian.FEAT_LINES
    small = len(sian.FEATS) > 2  # 기능 3개면 카드 글씨를 줄임
    cards = "".join(
        f'<div class="card"><div class="no">{i:02d}</div><div class="row">'
        f'<div class="ic" style="background:{COLORS[(i - 1) % 3][1]}">{icon(ic, 66, COLORS[(i - 1) % 3][0], 2.2)}</div>'
        f'<div><div class="nm" style="{"font-size:56px" if small else ""}">{nm}</div><div class="sb" style="{"font-size:32px" if small else ""}">{sb}</div></div></div></div>'
        for i, (ic, nm, sb) in enumerate(zip(sian.FEAT_ICONS, sian.FEATS, lines), 1))
    return (f'<img class="logo" src="{LOGO}">'
            f'<div class="h">{sian.WEEK}<br><span class="b">부동산이지</span> 업데이트</div>'
            f'<div class="cards">{cards}</div><div class="bar"></div>')


def main():
    OUT.mkdir(exist_ok=True)
    html = HERE / "_thumb.html"
    html.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body()}</body></html>", encoding="utf-8")
    png = HERE / "_thumb.png"
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": 1920, "height": 1080})
        pg.goto(html.as_uri())
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(png))
        br.close()
    out = OUT / f"{sian.WEEK.replace(' ', '')}_썸네일.jpg"
    Image.open(png).convert("RGB").save(out, quality=92)
    print(out, out.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
