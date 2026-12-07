"""샌드백 팡팡 — a goofy burlap ragdoll with a blank name tag gets bopped by a big red boxing glove,
a comic 'POW' burst, stars spinning, a toy squeaky hammer waiting nearby (cartoon, no gore)."""
import math
from .common import icon, lg, rg, sparkle, star_path

def build():
    defs = (rg("bg", (0, "#ffe07a"), (.55, "#ffa83a"), (1, "#e8602a"), cx=.42, cy=.42, r=.8)
            + rg("burlap", (0, "#f0d8a8"), (.7, "#d0a870"), (1, "#a87a48"), cx=.4, cy=.3)
            + rg("glove", (0, "#ff8a7a"), (.6, "#e8302a"), (1, "#a8100a"), cx=.35, cy=.3)
            + lg("cuff", (0, "#ffffff"), (1, "#d8d8e0"))
            + lg("hammerH", (0, "#ff9ac8"), (1, "#e8508a"))
            + lg("hammerS", (0, "#ffe07a"), (1, "#e8a020")))
    stitch = 'stroke="#7a5028" stroke-width="3" stroke-dasharray="6 5" fill="none"'
    O = 'stroke="#6a4420" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
    burst = " ".join(f"{'M' if i == 0 else 'L'}{math.cos(i / 24 * math.tau) * (120 if i % 2 else 78):.1f} {math.sin(i / 24 * math.tau) * (120 if i % 2 else 78):.1f}" for i in range(24)) + " Z"
    art = f'''
<rect width="512" height="512" fill="url(#bg)"/>
<g fill="#fff" opacity=".18">{''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x in range(0, 540, 36) for y, r in [((x * 7) % 512, 6)])}</g>
<!-- POW burst behind the impact -->
<g transform="translate(300 170) rotate(-8)">
  <path d="{burst}" fill="#fff6a0" stroke="#e8302a" stroke-width="7" stroke-linejoin="round"/>
  <g transform="translate(-58 22) skewX(-10)" fill="#e8302a" stroke="#7a1008" stroke-width="4" stroke-linejoin="round">
    <path d="M0 0 V-52 H26 Q44 -52 44 -36 Q44 -20 26 -20 H14 V0 Z M14 -40 V-32 H24 Q30 -32 30 -36 Q30 -40 24 -40 Z"/>
    <path d="M52 -26 Q52 -54 76 -54 Q100 -54 100 -26 Q100 2 76 2 Q52 2 52 -26 Z M66 -26 Q66 -12 76 -12 Q86 -12 86 -26 Q86 -40 76 -40 Q66 -40 66 -26 Z"/>
    <path d="M106 -52 H120 L126 -18 L134 -52 H144 L152 -18 L158 -52 H172 L160 0 H146 L139 -30 L132 0 H118 Z"/>
  </g>
</g>
<!-- floor -->
<ellipse cx="200" cy="470" rx="170" ry="26" fill="#000" opacity=".18"/>
<!-- ragdoll -->
<g transform="translate(190 300) rotate(-14)">
  <g filter="url(#sh)">
    <path d="M-40 150 L-30 90 M40 150 L30 90" stroke="url(#burlap)" stroke-width="34" stroke-linecap="round"/>
    <path d="M-40 150 L-30 90 M40 150 L30 90" {stitch}/>
    <path d="M-60 100 Q-70 10 0 0 Q70 10 60 100 Q0 116 -60 100 Z" fill="url(#burlap)" {O}/>
    <path d="M-58 40 Q-110 20 -120 -30 M58 40 Q110 30 130 -10" stroke="url(#burlap)" stroke-width="30" fill="none" stroke-linecap="round"/>
    <circle cx="0" cy="-60" r="66" fill="url(#burlap)" {O}/>
  </g>
  <path d="M-46 -100 Q0 -126 46 -100" {stitch}/><path d="M-60 -40 Q-66 -70 -48 -100" {stitch}/>
  <path d="M-40 50 Q0 64 40 50" {stitch}/>
  <!-- dizzy X eyes, button nose, wobbly mouth -->
  <g stroke="#3a2010" stroke-width="7" stroke-linecap="round"><path d="M-36 -78 L-16 -58 M-16 -78 L-36 -58"/><path d="M14 -76 L34 -56 M34 -76 L14 -56"/></g>
  <circle cx="0" cy="-40" r="8" fill="#e85a4a" stroke="#7a1a10" stroke-width="3"/>
  <path d="M-22 -14 Q-12 -24 -2 -14 Q8 -4 18 -14" stroke="#3a2010" stroke-width="5" fill="none" stroke-linecap="round"/>
  <!-- blank name tag -->
  <g transform="translate(0 66) rotate(4)">
    <path d="M-20 -40 L0 -26 L20 -40" stroke="#5a3a20" stroke-width="3" fill="none"/>
    <rect x="-44" y="-26" width="88" height="40" rx="8" fill="#ffffff" stroke="#3a7ad8" stroke-width="4"/>
    <rect x="-44" y="-26" width="88" height="12" rx="6" fill="#3a7ad8"/>
    <path d="M-28 4 H28" stroke="#c8d0e0" stroke-width="4" stroke-linecap="round"/>
  </g>
  <!-- patch -->
  <rect x="26" y="20" width="26" height="22" rx="4" fill="#7ac8ff" stroke="#3a6a9a" stroke-width="3" transform="rotate(12 39 31)"/>
</g>
<!-- dizzy stars -->
<g fill="#ffe06a" stroke="#c88a0a" stroke-width="3">{''.join(f'<path d="{star_path(170 + math.cos(a) * 70, 196 + math.sin(a) * 22, 13)}"/>' for a in [0, 2.1, 4.2])}</g>
<!-- boxing glove coming in -->
<g transform="translate(370 250) rotate(-24)" filter="url(#sh)">
  <rect x="40" y="-34" width="90" height="68" rx="14" fill="url(#cuff)" stroke="#5a5a68" stroke-width="6"/>
  <path d="M60 -34 V34 M86 -34 V34" stroke="#c8c8d0" stroke-width="4"/>
  <path d="M-70 -40 Q-90 -70 -40 -80 Q20 -90 50 -50 Q66 -20 56 22 Q40 70 -20 66 Q-80 60 -86 10 Q-90 -20 -70 -40 Z" fill="url(#glove)" stroke="#7a1008" stroke-width="6" stroke-linejoin="round"/>
  <path d="M-40 -10 Q-10 -30 20 -6" stroke="#7a1008" stroke-width="5" fill="none" stroke-linecap="round"/>
  <path d="M-60 -50 Q-30 -70 10 -64" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".5"/>
</g>
<g stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".85"><path d="M450 330 L500 350"/><path d="M460 300 L510 304"/><path d="M440 360 L486 392"/></g>
<!-- squeaky hammer -->
<g transform="translate(410 430) rotate(30)" filter="url(#sh2)">
  <rect x="-8" y="-10" width="16" height="90" rx="6" fill="url(#hammerS)" stroke="#8a5a00" stroke-width="4"/>
  <rect x="-44" y="-44" width="88" height="44" rx="16" fill="url(#hammerH)" stroke="#8a1a4a" stroke-width="5"/>
  <rect x="-36" y="-38" width="40" height="10" rx="5" fill="#fff" opacity=".55"/>
</g>
{sparkle(80, 90, .7)}{sparkle(470, 60, .55)}{sparkle(60, 420, .5)}
'''
    return icon(defs, art)
