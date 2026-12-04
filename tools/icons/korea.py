"""포장마차 Pojangmacha Night — a glowing orange street-food tent on a Seoul night street: string lights,
a cheerful vendor in an apron, a steaming pan of tteokbokki, eomuk skewers in broth and golden bungeoppang."""
from .common import icon, lg, rg, sparkle

def bulb(x, y, col):
    return f'<circle cx="{x}" cy="{y}" r="14" fill="{col}" opacity=".35"/><circle cx="{x}" cy="{y}" r="6.5" fill="{col}"/><circle cx="{x - 2}" cy="{y - 2}" r="2.2" fill="#fff"/>'

def bungeo(x, y, s, rot):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" filter="url(#sh2)">'
            '<path d="M-40 0 Q-30 -26 10 -24 Q34 -22 40 0 Q34 22 10 24 Q-30 26 -40 0 Z" fill="url(#fishg)" stroke="#8a4a10" stroke-width="4"/>'
            '<path d="M40 0 L62 -18 L58 0 L62 18 Z" fill="url(#fishg)" stroke="#8a4a10" stroke-width="4" stroke-linejoin="round"/>'
            '<circle cx="-22" cy="-6" r="4" fill="#5a2a08"/><path d="M-4 -14 q8 14 0 28 M10 -14 q8 14 0 28" stroke="#c8801a" stroke-width="3" fill="none"/></g>')

def build():
    defs = (lg("sky", (0, "#0e0e30"), (1, "#2a1a4a"))
            + lg("tarp", (0, "#ff8a3a"), (1, "#e8501a"))
            + rg("inside", (0, "#ffe0a0", .9), (1, "#ff8a3a", .2), cx=.5, cy=.4)
            + lg("counter", (0, "#8a5a3a"), (1, "#4a2a14"))
            + rg("sauce", (0, "#ff7a5a"), (.7, "#e8301a"), (1, "#a8100a"), cx=.4, cy=.35)
            + lg("pan", (0, "#4a4a58"), (1, "#1a1a22"))
            + lg("broth", (0, "#f0c878"), (1, "#c88a3a"))
            + lg("fishg", (0, "#ffd890"), (1, "#e09a3a"))
            + rg("skin", (0, "#ffe8d0"), (1, "#f0b890")))
    O = 'stroke="#3a1a0a" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
    tteok = "".join(f'<rect x="{x}" y="{y}" width="34" height="13" rx="6.5" fill="#fff0e0" stroke="#c83a1a" stroke-width="3" transform="rotate({a} {x + 17} {y + 6})"/>' for x, y, a in [(-60, -14, 20), (-20, -20, -15), (18, -10, 30), (-40, 4, -30), (4, 6, 10), (-76, 4, 60)])
    steam = "".join(f'<path d="M{x} {y} q-14 -24 0 -46 q14 -22 0 -46" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".55"/>' for x, y in [(200, 330), (240, 320), (360, 320)])
    art = f'''
<rect width="512" height="512" fill="url(#sky)"/>
<g fill="#fff">{''.join(f'<circle cx="{(i * 97) % 512}" cy="{(i * 41) % 130}" r="{1 + (i % 3) * .5}" opacity="{.3 + (i % 4) * .15}"/>' for i in range(24))}</g>
<!-- distant city -->
<g fill="#1e1a3e">{''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{512 - y}"/>' for x, y, w in [(0, 150, 60), (54, 120, 48), (100, 170, 40), (400, 130, 52), (452, 100, 60)])}</g>
<g fill="#ffd27a" opacity=".6">{''.join(f'<rect x="{x}" y="{y}" width="8" height="10"/>' for x, y in [(14, 170), (30, 200), (66, 140), (78, 180), (414, 150), (430, 190), (466, 120), (480, 160)])}</g>
<!-- tent -->
<g filter="url(#sh)">
  <path d="M40 140 L472 140 L452 420 L60 420 Z" fill="url(#inside)"/>
  <path d="M20 160 Q256 70 492 160 L492 190 Q256 110 20 190 Z" fill="url(#tarp)" stroke="#8a2a0a" stroke-width="6" stroke-linejoin="round"/>
  <path d="M40 186 V430 M472 186 V430" stroke="#c8601a" stroke-width="12" stroke-linecap="round"/>
</g>
<path d="M60 200 Q256 140 452 200" stroke="#3a2a1a" stroke-width="3" fill="none"/>
{''.join(bulb(60 + i * 49, 199 - 60 * (1 - ((i - 4) / 4) ** 2) * .5 + 5, c) for i, c in enumerate(["#ffd24a", "#ff6a8a", "#7ae0ff", "#ffd24a", "#8af07a", "#ff6a8a", "#ffd24a", "#7ae0ff", "#ffd24a"]))}
<!-- vendor -->
<g transform="translate(256 300)">
  <g filter="url(#sh2)">
    <path d="M-70 120 Q-74 20 0 8 Q74 20 70 120 Z" fill="#ff5a6a" {O}/>
    <path d="M-40 40 Q0 30 40 40 L44 120 L-44 120 Z" fill="#fff6e8" stroke="#3a1a0a" stroke-width="5"/>
    <circle cx="0" cy="-36" r="46" fill="url(#skin)" {O}/>
    <path d="M-48 -36 Q-50 -94 0 -94 Q50 -94 48 -36 Q38 -70 0 -70 Q-38 -70 -48 -36 Z" fill="#3a2418" {O}/>
    <path d="M-50 -60 Q0 -84 50 -60" stroke="#ff8a3a" stroke-width="12" fill="none" stroke-linecap="round"/>
  </g>
  <path d="M-24 -40 Q-16 -32 -8 -40 M8 -40 Q16 -32 24 -40" stroke="#2a1408" stroke-width="5" fill="none" stroke-linecap="round"/>
  <path d="M-14 -16 Q0 -2 14 -16" stroke="#2a1408" stroke-width="5" fill="#e85a4a" stroke-linecap="round"/>
  <ellipse cx="-30" cy="-22" rx="9" ry="6" fill="#ff8a7a" opacity=".55"/><ellipse cx="30" cy="-22" rx="9" ry="6" fill="#ff8a7a" opacity=".55"/>
  <circle cx="-66" cy="60" r="14" fill="url(#skin)" {O}/><circle cx="66" cy="54" r="14" fill="url(#skin)" {O}/>
</g>
<!-- counter -->
<rect x="30" y="380" width="452" height="132" fill="url(#counter)" stroke="#2a1408" stroke-width="6"/>
<rect x="30" y="380" width="452" height="14" fill="#a87a4a"/>
{steam}
<!-- tteokbokki pan -->
<g transform="translate(150 404)" filter="url(#sh2)">
  <ellipse cx="0" cy="8" rx="104" ry="34" fill="url(#pan)"/>
  <ellipse cx="0" cy="0" rx="92" ry="26" fill="url(#sauce)"/>
  {tteok}
  <path d="M-70 -14 q6 -6 12 0 M40 -18 q6 -6 12 0" stroke="#5ad86a" stroke-width="4" fill="none" stroke-linecap="round"/>
</g>
<!-- eomuk pot with skewers -->
<g transform="translate(360 404)" filter="url(#sh2)">
  <path d="M-62 0 L62 0 L54 50 L-54 50 Z" fill="#c8c8d0" stroke="#5a5a68" stroke-width="5"/>
  <ellipse cx="0" cy="0" rx="62" ry="16" fill="url(#broth)" stroke="#5a5a68" stroke-width="5"/>
  {''.join(f'<g transform="rotate({a})"><path d="M{x} 6 L{x + 10} -90" stroke="#d8b878" stroke-width="5"/><path d="M{x + 2} -14 q10 -10 6 -22 q-10 -8 -2 -20 q10 -10 4 -22" stroke="#e8b060" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>' for x, a in [(-30, -8), (0, 4), (26, 14)])}
</g>
{bungeo(250, 470, .9, -10)}{bungeo(452, 476, .8, 14)}
{sparkle(400, 260, .7, "#fff6c0")}{sparkle(110, 250, .55, "#fff6c0")}
'''
    return icon(defs, art)
