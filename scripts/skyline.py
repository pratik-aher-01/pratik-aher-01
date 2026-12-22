"""Render 26 complete weeks from the public lowlighter metrics calendar."""
from datetime import date
from pathlib import Path
from sys import argv
from xml.etree import ElementTree as ET

stamp = date.fromisoformat(argv[1]).strftime("%d %b %Y").upper()
root = ET.parse("metrics.svg")
calendar, = [g for g in root.iter() if len(g) in (52, 53, 54)
             and g.find(".//*[@filter='url(#brightness2)']") is not None]
counts = []
for week in list(calendar)[-27:-1]:  # Exclude the current partial week
    days = [p.get("fill") for p in week.iter() if p.get("filter") == "url(#brightness2)"]
    if len(days) != 7 or not set(days) <= {"#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"}:
        raise ValueError("Unexpected calendar format. Keeping previous skyline.")
    counts.append(7 - days.count("#ebedf0"))

header = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 220" width="1080" height="220" role="img">
<title>Weekly active contribution days, oldest to newest | COUNTS</title>
<style>
svg{background:#f5f7fa;color:#10151e;fill:currentColor;font-family:Arial,Helvetica,sans-serif}
.bg{fill:#f5f7fa}.accent{fill:#006c88}.line{stroke:#0087a4}.muted{fill:#485767}
@media(prefers-color-scheme:dark){svg{background:#090d13;color:#eff4fa}.bg{fill:#090d13}.accent{fill:#69eaff}.line{stroke:#69eaff}.muted{fill:#a6b3c4}}
.mono{font-family:monospace;letter-spacing:2px}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes flow{to{stroke-dashoffset:-300}}
@keyframes pulse{to{opacity:.3}}
.pulse{animation:pulse 2.5s ease-in-out infinite alternate}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<rect class="bg" width="1080" height="220"/>
<text x="40" y="42" font-size="19" class="mono accent" >ACTIVE DAYS PER WEEK</text>
<text x="1037" y="42" font-size="18" class="mono muted" text-anchor="end">26 WEEKS  /  STAMP</text>
"""
parts = [header.replace("STAMP", stamp).replace("COUNTS", ", ".join(map(str, counts)))]
for level in range(1, 8):
    parts.append(f'<path d="M40 {195-level*18}H1040" stroke="currentColor" stroke-dasharray="2 6" opacity=".18"/>')
for i, count in enumerate(counts):
    x, y = 46 + i * 38, 195 - count * 18
    parts.append(f'<rect x="{x}" y="{y}" width="29" height="{18*count+3}" opacity=".92"/>')
    if count:
        parts.append(f'<path d="M{x+14} {y}v-8" class="line"/>')
        parts.append(f'<circle cx="{x+14}" cy="{y-8}" r="2" class="accent pulse"/>')
    for floor in range(count):
        delay = (i + floor) % 5 * 0.5
        parts.append(f'<path d="M{x+5} {y+floor*18+9}h19" class="pulse" stroke="#80eaff" '
                     f'stroke-width="5" stroke-dasharray="4 3" style="animation-delay:-{delay}s" opacity=".82"/>')
parts.append("</svg>\n")
Path("assets/skyline.svg").write_text("\n".join(parts))
