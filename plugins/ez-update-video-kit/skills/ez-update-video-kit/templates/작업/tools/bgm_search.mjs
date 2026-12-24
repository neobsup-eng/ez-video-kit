// HeyGen 무료 음원 검색 (hyperframes 로그인 필요) — 사용: node bgm_search.mjs "검색어1" "검색어2" ...
import { pathToFileURL } from "node:url";
import os from "node:os";
const lib = pathToFileURL(os.homedir() + "/.claude/skills/media-use/audio/scripts/lib/heygen.mjs").href;
const { searchSounds, heygenAuthHeaders } = await import(lib);
const headers = heygenAuthHeaders();
const out = {};
for (const q of process.argv.slice(2)) {
  try {
    const r = await searchSounds(q, "music", headers, { limit: 6 });
    out[q] = r.map((x) => ({ id: x.id, name: x.name ?? x.title, dur: x.duration, desc: (x.description ?? "").slice(0, 120), url: x.url ?? x.audio_url ?? x.preview_url, score: x.score }));
  } catch (e) { out[q] = { error: String(e.message ?? e) }; }
}
console.log(JSON.stringify(out, null, 1));
