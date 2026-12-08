"""총 게임: 스카이 아레나 — first-person view over floating sky islands: a glowing skinned rifle in the
foreground, a crosshair on a distant opponent, a glass bridge between islands and a bouncing jump pad."""
from .common import icon, lg, rg, sparkle, rays

def island(cx, cy, w, top="url(#grass)"):
    return (f'<g filter="url(#sh2)"><path d="M{cx - w / 2} {cy} Q{cx} {cy - 12} {cx + w / 2} {cy} L{cx + w * .3} {cy + w * .24} Q{cx} {cy + w * .55} {cx - w * .3} {cy + w * .24} Z" fill="url(#rock)" stroke="#3a2a4a" stroke-width="4" stroke-linejoin="round"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{w / 2}" ry="{w * .1:.0f}" fill="{top}" stroke="#2a6a3a" stroke-width="3"/></g>')

def bot(x, y, s, col):
    return (f'<g transform="translate({x} {y}) scale({s})" filter="url(#sh2)">'
            f'<rect x="-14" y="-6" width="28" height="30" rx="8" fill="{col}" stroke="#1a1a2a" stroke-width="3"/>'
            f'<circle cx="0" cy="-16" r="14" fill="{col}" stroke="#1a1a2a" stroke-width="3"/>'
            f'<rect x="-10" y="-22" width="20" height="9" rx="4" fill="#1a1a2a"/><rect x="-7" y="-20" width="14" height="4" rx="2" fill="#7af0ff"/>'
            f'<path d="M-10 24 V36 M10 24 V36" stroke="#1a1a2a" stroke-width="6" stroke-linecap="round"/></g>')

def build():
    defs = (lg("sky", (0, "#3a6aff"), (.55, "#8ac8ff"), (1, "#ffd8f0"))
            + rg("sun", (0, "#ffffff", .95), (1, "#ffffff", 0))
            + lg("grass", (0, "#8af07a"), (1, "#3ab04a"))
            + lg("rock", (0, "#b8a0d8"), (1, "#5a4a8a"))
            + lg("glass", (0, "#e8fbff", .75), (1, "#8ae0ff", .35))
            + rg("pad", (0, "#ffffff"), (.4, "#fff3a0"), (1, "#ffb02a", 0))
            + lg("body", (0, "#ffd86a"), (.5, "#f0a020"), (1, "#a8600a"))
            + lg("bodyDark", (0, "#3a3a4a"), (1, "#14141c"))
            + lg("energy", (0, "#c8a8ff"), (1, "#6a3ae8"))
            + rg("skin", (0, "#ffe2c8"), (1, "#e8a878")))
    art = f'''
<rect width="512" height="512" fill="url(#sky)"/>
{rays("#ffffff", .08, 16, 140, 110, 700)}
<circle cx="140" cy="110" r="110" fill="url(#sun)"/>
<g fill="#fff" opacity=".85"><ellipse cx="400" cy="90" rx="70" ry="18"/><ellipse cx="430" cy="78" rx="38" ry="16"/><ellipse cx="80" cy="250" rx="60" ry="14"/></g>
<!-- far islands with opponents -->
{island(330, 190, 150)}{island(110, 220, 110)}{island(470, 250, 90)}
<!-- glass bridge between islands -->
<path d="M160 214 L270 186 L270 196 L160 226 Z" fill="url(#glass)" stroke="#fff" stroke-width="2"/>
<path d="M160 206 L270 178" stroke="#fff" stroke-width="2" opacity=".8"/>
{bot(320, 160, 1.1, "#ff5a6a")}{bot(370, 168, .85, "#ff5a6a")}{bot(108, 196, .8, "#4a8aff")}
<!-- near island with jump pad -->
{island(170, 400, 300)}
<ellipse cx="150" cy="392" rx="40" ry="10" fill="#ffd24a" stroke="#a86a00" stroke-width="4"/>
<ellipse cx="150" cy="380" rx="60" ry="40" fill="url(#pad)" opacity=".8"/>
<g stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".8"><path d="M130 360 v-24 M150 352 v-30 M170 360 v-24"/></g>
<!-- crosshair on the red opponent -->
<g stroke="#fff" stroke-width="5" stroke-linecap="round"><path d="M320 120 V138 M320 166 V184 M288 152 H306 M334 152 H352"/></g>
<circle cx="320" cy="152" r="4" fill="#ff3a4a"/>
<g stroke="#ff3a4a" stroke-width="2.5" stroke-linecap="round"><path d="M320 120 V138 M320 166 V184 M288 152 H306 M334 152 H352"/></g>
<!-- first-person rifle (golden skin with energy core) -->
<g transform="translate(330 400) rotate(-16)" filter="url(#sh)">
  <path d="M-130 30 L-60 -20 L40 -20 L40 34 L-40 34 L-80 80 L-150 80 Z" fill="url(#bodyDark)" stroke="#0a0a10" stroke-width="5" stroke-linejoin="round"/>
  <path d="M-60 -20 L150 -36 L160 -6 L40 6 Z" fill="url(#body)" stroke="#5a3000" stroke-width="5" stroke-linejoin="round"/>
  <rect x="150" y="-40" width="70" height="22" rx="6" fill="url(#bodyDark)" stroke="#0a0a10" stroke-width="4"/>
  <rect x="-30" y="-56" width="90" height="26" rx="8" fill="url(#bodyDark)" stroke="#0a0a10" stroke-width="4"/>
  <circle cx="44" cy="-43" r="9" fill="#ff3a4a"/>
  <rect x="-20" y="-14" width="56" height="16" rx="8" fill="url(#energy)" stroke="#2a0a6a" stroke-width="3"/>
  <rect x="-14" y="-10" width="30" height="5" rx="2.5" fill="#fff" opacity=".7"/>
  <path d="M-40 -14 L120 -28" stroke="#fff3b0" stroke-width="4" opacity=".7" stroke-linecap="round"/>
  <path d="M10 34 L-4 90 L30 92 L40 34 Z" fill="url(#bodyDark)" stroke="#0a0a10" stroke-width="4"/>
</g>
<!-- hands -->
<g filter="url(#sh2)">
  <path d="M300 520 Q290 470 320 450 Q350 436 366 458 L380 520 Z" fill="url(#skin)" stroke="#6a3a1a" stroke-width="5"/>
  <path d="M420 520 Q420 440 470 410 Q500 400 512 420 V520 Z" fill="#3a6aff" stroke="#1a2a6a" stroke-width="5"/>
  <circle cx="440" cy="390" r="26" fill="url(#skin)" stroke="#6a3a1a" stroke-width="5"/>
</g>
{sparkle(460, 160, .7)}{sparkle(220, 60, .55)}{sparkle(60, 330, .5)}
'''
    return icon(defs, art)
