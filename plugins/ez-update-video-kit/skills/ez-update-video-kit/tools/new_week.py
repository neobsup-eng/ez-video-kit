"""새 주차 작업 폴더 만들기 — 키트의 templates/작업 + assets 를 통째로 복사한다(원본 키트는 건드리지 않음).
  python -X utf8 <키트>/tools/new_week.py "<만들 폴더>"
  예) python -X utf8 ~/.claude/skills/ez-video-kit/tools/new_week.py "~/Documents/이지업데이트영상/260105_1월1주차"
만들어지는 것:
  <폴더>/작업/   sian.py · ezkit.py · hf_build.py · mix.py · make_thumb.py · 쇼츠/ · tools/ · hf/ · audio/ · assets/
  <폴더>/시안/   <폴더>/쇼츠/   <폴더>/썸네일/
이미 있는 폴더면 멈춘다(지난 작업을 덮어쓰지 않게).
"""
import shutil
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parents[1]


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    dst = Path(sys.argv[1]).expanduser().resolve()
    work = dst / "작업"
    if work.exists():
        raise SystemExit(f"이미 있습니다: {work}  (다른 폴더 이름을 쓰세요)")
    shutil.copytree(KIT / "templates" / "작업", work, ignore=shutil.ignore_patterns("__pycache__", "scenes", "shots", "renders", "hf[0-9]*"))
    for d in ("fonts", "img", "icons", "sfx", "video"):
        shutil.copytree(KIT / "assets" / d, work / "assets" / d, dirs_exist_ok=True)
    for d in ("시안", "쇼츠", "썸네일"):
        (dst / d).mkdir(exist_ok=True)
    print("만들었습니다:", dst)
    print("다음: 작업/sian.py 맨 위 「바꿀 곳」(WEEK·FEATS)을 고치고 →  cd 작업  →  python -X utf8 sian.py")


if __name__ == "__main__":
    main()
