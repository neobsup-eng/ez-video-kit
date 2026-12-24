"""렌더본(효과음 포함) + 배경음악 → 완성본 (-14 LUFS, 2패스 loudnorm, 피크 -1.5 dB)
배경음악은 audio/ 폴더에 wav 또는 mp3 한 개를 넣는다(고르는 법은 SKILL.md 「배경음악」). 곡이 짧으면 자동으로 이어 붙인다.
끝 이지 로고 모션(3초) 2초 전부터 배경음악이 줄어들고, 로고음(도-미-솔)만 또렷이 남는다.
  python -X utf8 mix.py                      → ../<WEEK>_부동산이지업데이트_v1.mp4
  python -X utf8 mix.py v2                   → 파일 이름 끝 버전만 바꿈
"""
import json
import subprocess
import sys
from pathlib import Path

import sian

HERE = Path(__file__).resolve().parent
RAW = HERE / "hf" / "renders" / "raw.mp4"
BGM_VOL = 0.5   # 배경음악 크기(효과음보다 작게). 12월 3주차 = 0.5
LOGO_SEC = 3.0  # 맨 끝 이지 로고 모션


def dur(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True)
    return float(r.stdout)


def main():
    ver = sys.argv[1] if len(sys.argv) > 1 else "v1"
    bgms = sorted(p for p in (HERE / "audio").glob("*") if p.suffix.lower() in (".wav", ".mp3"))
    if not RAW.exists():
        raise SystemExit(f"렌더본이 없습니다: {RAW}  (hf 폴더에서 render -o renders/raw.mp4 먼저)")
    if not bgms:
        raise SystemExit("audio/ 에 배경음악이 없습니다. 고른 곡을 넣고 다시 실행하세요.")
    bgm = bgms[0]
    out = HERE.parent / f"{sian.WEEK.replace(' ', '')}_부동산이지업데이트_{ver}.mp4"
    d = dur(RAW)
    fade_at = d - LOGO_SEC - 2.0
    # ffmpeg 숫자는 0.4처럼 앞에 0을 붙인다(.4는 못 읽음)
    mix = (f"[1:a]aresample=48000,atrim=0:{d:.2f},volume={BGM_VOL},afade=t=in:d=1.0,afade=t=out:st={fade_at:.2f}:d=2.0[bg];"
           f"[0:a]aresample=48000[fx];[bg][fx]amix=inputs=2:normalize=0:duration=longest")
    base = ["ffmpeg", "-nostdin", "-hide_banner", "-y", "-i", str(RAW), "-stream_loop", "-1", "-i", str(bgm)]
    r = subprocess.run(base + ["-filter_complex", mix + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[a]", "-map", "[a]",
                               "-t", f"{d:.2f}", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="ignore", stdin=subprocess.DEVNULL)
    m = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(base + ["-filter_complex", mix + f",{ln},aresample=48000[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                           "-c:a", "aac", "-b:a", "192k", "-t", f"{d:.2f}", str(out)], check=True, stdin=subprocess.DEVNULL, capture_output=True)
    print(out, f"{d:.1f}초", "배경음악", bgm.name, "측정", m["input_i"], "→ -14 LUFS")


if __name__ == "__main__":
    main()
