# 소리 후보 듣기 HTML 만들기 (대표님 지시: 효과음·배경음악 후보는 HTML로 띄우고 파일 저장 안 함)
# 사용: python audio_preview.py spec.json out.html  → 브라우저로 열기
# spec: {"title":..,"lead":..,"sections":[{"title":..,"note":..,"items":[{"no":..,"title":..,"mood":..,"use":..,"file":..}]}]}
import base64, json, sys, html, os, subprocess
spec = json.load(open(sys.argv[1], encoding="utf8"))
def mime(f): return "audio/wav" if f.lower().endswith(".wav") else "audio/mpeg"
secs = []
for s in spec["sections"]:
    cards = []
    for it in s["items"]:
        b = base64.b64encode(open(it["file"], "rb").read()).decode()
        dur = it.get("dur", "")
        cards.append(f'''<div class="card"><div class="num">{html.escape(str(it["no"]))}</div><div class="body">
<div class="t">{html.escape(it["title"])} <span>{dur}</span></div><div class="m">{html.escape(it.get("mood",""))}</div>
<div class="u">{html.escape(it.get("use",""))}</div><audio controls preload="metadata" src="data:{mime(it["file"])};base64,{b}"></audio></div></div>''')
    secs.append(f'<h2>{html.escape(s["title"])}</h2><p class="note">{html.escape(s.get("note",""))}</p>' + "".join(cards))
page = f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>{html.escape(spec["title"])}</title><style>
:root{{--bg:#f6f4ef;--card:#fff;--ink:#1d2433;--sub:#5b6474;--accent:#1c335e;--line:#e4e0d6}}
@media (prefers-color-scheme:dark){{:root{{--bg:#16181d;--card:#20242c;--ink:#eef0f4;--sub:#a7afbd;--accent:#8fb0ff;--line:#2e333d}}}}
body{{margin:0;background:var(--bg);color:var(--ink);font-family:'Malgun Gothic',sans-serif}}
.wrap{{max-width:780px;margin:0 auto;padding:32px 16px 48px}} h1{{font-size:26px;margin:0 0 6px}}
h2{{font-size:20px;margin:30px 0 4px;padding-top:14px;border-top:2px solid var(--line)}} .lead,.note{{color:var(--sub);line-height:1.6;margin:0 0 14px}}
.card{{display:flex;gap:16px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;margin-bottom:12px}}
.num{{flex:0 0 52px;height:46px;border-radius:23px;background:var(--accent);color:var(--bg);font-size:19px;font-weight:700;display:flex;align-items:center;justify-content:center}}
.body{{flex:1;min-width:0}} .t{{font-size:18px;font-weight:700}} .t span{{font-size:14px;color:var(--sub);font-weight:400;margin-left:6px}}
.m{{color:var(--sub);margin:4px 0}} .u{{font-size:14px;margin-bottom:8px}} audio{{width:100%}}
</style></head><body><div class="wrap"><h1>{html.escape(spec["title"])}</h1><p class="lead">{html.escape(spec.get("lead",""))}</p>{"".join(secs)}
<script>document.querySelectorAll('audio').forEach(a=>a.addEventListener('play',()=>document.querySelectorAll('audio').forEach(b=>{{if(b!==a)b.pause()}})));</script>
</div></body></html>'''
open(sys.argv[2], "w", encoding="utf8").write(page)
print(sys.argv[2], os.path.getsize(sys.argv[2]) // 1024, "KB")
