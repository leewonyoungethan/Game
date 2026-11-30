"""말모이 언어학교 — a cheerful open-book creature in a graduation cap, surrounded by colorful speech bubbles
in different scripts (가, A, あ, Я, ¡Ñ!) floating over a sunny globe."""
from .common import icon, lg, rg, sparkle, text_path

def bubble(x, y, w, h, col, txt, size, tail="left", tc="#fff"):
    tx = x - w * .25 if tail == "left" else x + w * .25
    return (f'<g filter="url(#sh2)"><rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="{h * .38:.0f}" fill="{col}" stroke="#fff" stroke-width="5"/>'
            f'<path d="M{tx - 10} {y + h / 2 - 3} L{tx + (-14 if tail == "left" else 14)} {y + h / 2 + 22} L{tx + 12} {y + h / 2 - 3} Z" fill="{col}" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="{tx - 12}" y="{y + h / 2 - 10}" width="26" height="9" fill="{col}"/></g>'
            + text_path(txt, x, y + size * .36, size, tc))

def build():
    defs = (lg("sky", (0, "#5ac8ff"), (1, "#c8f0ff"))
            + rg("sun", (0, "#ffffff", .9), (1, "#ffffff", 0))
            + rg("globe", (0, "#8ae0ff"), (.6, "#3a9ae8"), (1, "#1a5ab0"), cx=.38, cy=.3)
            + lg("land", (0, "#8ae86a"), (1, "#3aa84a"))
            + lg("page", (0, "#ffffff"), (1, "#f0e8d8"))
            + lg("cover", (0, "#ff8a5a"), (1, "#e0402a"))
            + lg("cap", (0, "#4a4a6a"), (1, "#1a1a2e")))
    O = 'stroke="#5a2a10" stroke-width="6" stroke-linejoin="round"'
    art = f'''
<rect width="512" height="512" fill="url(#sky)"/>
<circle cx="256" cy="200" r="260" fill="url(#sun)"/>
<!-- globe -->
<g transform="translate(256 470)">
  <circle r="210" fill="url(#globe)" stroke="#1a4a8a" stroke-width="6"/>
  <path d="M-150 -110 Q-100 -150 -40 -130 Q-20 -90 -70 -70 Q-120 -60 -150 -110 Z M30 -150 Q90 -170 140 -120 Q120 -80 70 -90 Q30 -100 30 -150 Z M-40 -40 Q20 -60 60 -20 Q30 20 -20 0 Z" fill="url(#land)" opacity=".95"/>
  <g stroke="#fff" stroke-width="2" fill="none" opacity=".35"><ellipse rx="210" ry="80"/><ellipse rx="90" ry="210"/></g>
</g>
<!-- book creature -->
<g transform="translate(256 300)">
  <ellipse cx="0" cy="96" rx="120" ry="16" fill="#000" opacity=".2"/>
  <g filter="url(#sh)">
    <path d="M-150 -40 L0 -10 L150 -40 L150 80 L0 108 L-150 80 Z" fill="url(#cover)" {O}/>
    <path d="M-136 -50 Q-60 -76 0 -20 L0 92 Q-60 40 -136 62 Z" fill="url(#page)" {O}/>
    <path d="M136 -50 Q60 -76 0 -20 L0 92 Q60 40 136 62 Z" fill="url(#page)" {O}/>
  </g>
  <g stroke="#d8c8a8" stroke-width="4" stroke-linecap="round"><path d="M-112 30 Q-64 14 -22 40"/><path d="M112 30 Q64 14 22 40"/><path d="M-112 50 Q-64 34 -22 60"/></g>
  <!-- face on the pages -->
  <ellipse cx="-50" cy="-8" rx="13" ry="17" fill="#2a1430"/><ellipse cx="50" cy="-8" rx="13" ry="17" fill="#2a1430"/>
  <circle cx="-46" cy="-14" r="5" fill="#fff"/><circle cx="54" cy="-14" r="5" fill="#fff"/>
  <path d="M-22 24 Q0 44 22 24" stroke="#2a1430" stroke-width="7" fill="#ff6a7a" stroke-linecap="round" stroke-linejoin="round"/>
  <ellipse cx="-82" cy="14" rx="14" ry="8" fill="#ff8aa8" opacity=".55"/><ellipse cx="82" cy="14" rx="14" ry="8" fill="#ff8aa8" opacity=".55"/>
  <!-- little hands -->
  <circle cx="-160" cy="10" r="16" fill="url(#cover)" {O}/><circle cx="168" cy="-6" r="16" fill="url(#cover)" {O}/>
  <!-- graduation cap -->
  <g transform="translate(0 -78) rotate(-6)" filter="url(#sh2)">
    <path d="M-34 6 L-34 26 Q0 42 34 26 L34 6 Z" fill="url(#cap)"/>
    <path d="M-92 0 L0 -36 L92 0 L0 36 Z" fill="url(#cap)" stroke="#000" stroke-width="3"/>
    <path d="M0 0 L66 22 V60" stroke="#ffd24a" stroke-width="5" fill="none"/><circle cx="66" cy="64" r="9" fill="#ffd24a"/>
  </g>
</g>
<!-- speech bubbles -->
{bubble(110, 92, 108, 82, "#ff5a8a", "가", 56, "right")}
{bubble(400, 86, 104, 80, "#7a5aff", "A", 56, "left")}
{bubble(62, 238, 86, 70, "#ffb02a", "あ", 44, "right")}
{bubble(452, 224, 86, 70, "#2ab07a", "Я", 46, "left")}
{bubble(256, 70, 128, 70, "#ffffff", "¡Ñ!", 42, "left", "#e8402a")}
{sparkle(330, 150, .7)}{sparkle(180, 170, .5)}{sparkle(470, 330, .45)}
'''
    return icon(defs, art)
