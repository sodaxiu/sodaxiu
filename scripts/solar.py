import os
import json
import math
import urllib.request

USERNAME = os.getenv("GITHUB_USER", "sodaxiu")
OUT_PATH = "solar.svg"

LANG_COLORS = {
    "JavaScript": "#f1e05a",
    "TypeScript": "#3178c6",
    "HTML": "#e34c26",
    "CSS": "#563d7c",
    "Python": "#3572A5",
    "Go": "#00ADD8",
    "Java": "#b07219",
    "Vue": "#41b883",
    "Shell": "#89e051",
}

def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "solar-svg-generator"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode("utf-8"))

def main():
    try:
        repos = fetch_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=updated")
    except Exception:
        repos = [{"name": "neon-botany", "language": "HTML"}]

    lang_counts = {}
    for r in repos:
        lang = r.get("language") or "HTML"
        lang_counts[lang] = lang_counts.get(lang, 0) + 1

    if not lang_counts:
        lang_counts = {"HTML": 1}

    sorted_langs = sorted(lang_counts.items(), key=lambda x: -x[1])[:6]
    total = sum(v for _, v in sorted_langs) or 1

    w, h = 800, 420
    cx, cy = w // 2, h // 2

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">',
        '<defs>',
        '  <radialGradient id="bg" cx="50%" cy="50%" r="70%">',
        '    <stop offset="0%" stop-color="#0f172a"/>',
        '    <stop offset="100%" stop-color="#050811"/>',
        '  </radialGradient>',
        '  <radialGradient id="sunGlow" cx="50%" cy="50%" r="50%">',
        '    <stop offset="0%" stop-color="#fde68a" stop-opacity="0.95"/>',
        '    <stop offset="50%" stop-color="#f59e0b" stop-opacity="0.4"/>',
        '    <stop offset="100%" stop-color="#f59e0b" stop-opacity="0"/>',
        '  </radialGradient>',
        '</defs>',
        '<style>',
        '  @keyframes spin { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }',
        '  @keyframes spinRev { from { transform: rotate(360deg); } to { transform: rotate(0deg); } }',
        '  .orbit-rot { transform-origin: 400px 210px; animation: spin linear infinite; }',
        '  .orbit-rev { transform-origin: 400px 210px; animation: spinRev linear infinite; }',
        '  .label { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 11px; fill: #e2e8f0; }',
        '  .title { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 13px; fill: #93c5fd; letter-spacing: 2px; }',
        '</style>',
        f'<rect width="{w}" height="{h}" rx="16" fill="url(#bg)"/>',
    ]

    # Sao nền
    for i in range(55):
        sx = (i * 137) % w
        sy = (i * 91 + 29) % h
        sr = 0.8 + (i % 3) * 0.6
        op = 0.3 + (i % 5) * 0.14
        parts.append(f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="#e0f2fe" opacity="{op:.2f}"/>')

    parts.append(f'<text x="24" y="32" class="title">SOLAR SYSTEM · @{USERNAME.upper()}</text>')

    # Quỹ đạo & hành tinh xoay
    for idx, (lang, count) in enumerate(sorted_langs):
        pct = max(1, round((count / total) * 100))
        r = 68 + idx * 30
        pr = 7 + min(9, count * 2)
        color = LANG_COLORS.get(lang, "#60a5fa")
        dur = 10 + idx * 5
        cls = "orbit-rot" if idx % 2 == 0 else "orbit-rev"
        angle = idx * 1.1
        px = cx + math.cos(angle) * r
        py = cy + math.sin(angle) * r

        # Đường quỹ đạo
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#94a3b8" stroke-opacity="0.22" stroke-dasharray="4 4"/>')
        # Nhóm xoay
        parts.append(f'<g class="{cls}" style="animation-duration: {dur}s;">')
        parts.append(f'  <circle cx="{px:.1f}" cy="{py:.1f}" r="{pr}" fill="{color}"/>')
        parts.append(f'  <circle cx="{px + pr + 7:.1f}" cy="{py - 4:.1f}" r="2.3" fill="#e0f2fe" opacity="0.85"/>')
        parts.append(f'  <text x="{px:.1f}" y="{py + pr + 13:.1f}" text-anchor="middle" class="label">{lang} {pct}%</text>')
        parts.append('</g>')

    # Mặt trời trung tâm
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="58" fill="url(#sunGlow)"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="22" fill="#f59e0b" stroke="#fef08a" stroke-width="2"/>')
    parts.append(f'<text x="{cx}" y="{cy + 4}" text-anchor="middle" font-family="ui-monospace, monospace" font-size="10" font-weight="bold" fill="#0f172a">{USERNAME[:6]}</text>')
    parts.append('</svg>')

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))

if __name__ == "__main__":
    main()
