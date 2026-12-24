"""캡처 그림 좌표 읽기 도우미: 크기를 출력하고 50px 눈금(100px마다 숫자)을 그린 그림을 만든다.
  python -X utf8 tools/grid.py assets/img/그림.png   → 크기 출력 + assets/img/그림_grid.png
눈금 그림을 열어 누를 버튼의 (x, y, 폭, 높이)를 읽고 sian.py shot(boxes=...)에 적는다. 눈금 그림은 영상에 쓰지 않는다.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

p = Path(sys.argv[1])
im = Image.open(p).convert("RGB")
w, h = im.size
d = ImageDraw.Draw(im)
for x in range(0, w, 50):
    d.line([(x, 0), (x, h)], fill=(255, 0, 0) if x % 100 == 0 else (255, 170, 170), width=1)
    if x % 100 == 0:
        d.text((x + 2, 2), str(x), fill=(200, 0, 0))
for y in range(0, h, 50):
    d.line([(0, y), (w, y)], fill=(0, 0, 255) if y % 100 == 0 else (170, 170, 255), width=1)
    if y % 100 == 0:
        d.text((2, y + 2), str(y), fill=(0, 0, 200))
out = p.with_name(p.stem + "_grid.png")
im.save(out)
print(f"크기 iw={w}, ih={h}  →  {out}")
