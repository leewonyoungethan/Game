"""구름 질주 — under a blazing red-orange sky, a little parkour runner leaps between floating sky islands,
a cyan wall-run wall and a glowing jump pad below, speed lines trailing behind."""
from .common import icon, lg, rg, sparkle, rays

def island(cx, cy, w, top="url(#grass)"):
    return (f'<g filter="url(#sh)"><path d="M{cx - w / 2} {cy} Q{cx} {cy - 14} {cx + w / 2} {cy} L{cx + w * .32} {cy + w * .22} Q{cx} {cy + w * .62} {cx - w * .32} {cy + w * .22} Z" fill="url(#rock)" stroke="#4a2a3a" stroke-width="5" stroke-linejoin="round"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{w / 2}" ry="{w * .1:.0f}" fill="{top}" stroke="#2a6a3a" stroke-width="4"/></g>')

def cloud(x, y, s, op=1):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="url(#cloudg)" opacity="{op}">'
            '<ellipse cx="0" cy="10" rx="110" ry="30"/><circle cx="-56" cy="-4" r="38"/><circle cx="-6" cy="-24" r="52"/><circle cx="50" cy="-8" r="40"/></g>')

def build():
    defs = (lg("sky", (0, "#5a1a4a"), (.45, "#e8403a"), (.8, "#ff9a4a"), (1, "#ffd08a"))
            + rg("sun", (0, "#fff6c0"), (.35, "#ffd27a", .8), (1, "#ff7a3a", 0))
            + lg("grass", (0, "#9af07a"), (1, "#4ab04a"))
            + lg("rock", (0, "#c88a6a"), (1, "#6a3a3a"))
            + lg("cloudg", (0, "#ffffff"), (1, "#ffd0d8"))
            + lg("wall", (0, "#8af8f0"), (1, "#1ab8c8"), x1=0, y1=0, x2=1, y2=0)
            + rg("pad", (0, "#ffffff"), (.4, "#fff3a0"), (1, "#ffb02a", 0))
            + lg("hoodie", (0, "#3a8aff"), (1, "#1a4ac8"))
            + rg("skin", (0, "#ffe8d0"), (1, "#f0b890"))
            + lg("speed", (0, "#ffffff", 0), (1, "#ffffff", .9), x1=0, y1=0, x2=1, y2=0))
    O = 'stroke="#1a1a3a" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
    art = f'''
<rect width="512" height="512" fill="url(#sky)"/>
{rays("#fff3c0", .08, 18, 380, 330, 760)}
<circle cx="380" cy="330" r="150" fill="url(#sun)"/>
{cloud(90, 420, 1.0, .9)}{cloud(430, 450, 1.1, .9)}{cloud(260, 500, 1.2)}
<!-- far islands -->
<g opacity=".55">{island(440, 200, 70)}{island(60, 170, 56)}</g>
<!-- cyan wall-run wall -->
<g filter="url(#sh)"><path d="M380 70 L440 50 L440 300 L380 320 Z" fill="url(#wall)" stroke="#0a5a6a" stroke-width="5" stroke-linejoin="round"/>
<path d="M392 90 L428 78 M392 140 L428 128 M392 190 L428 178 M392 240 L428 228" stroke="#fff" stroke-width="5" opacity=".55" stroke-linecap="round"/></g>
<!-- islands: take-off (left) and landing (right) -->
{island(110, 350, 170)}
{island(388, 352, 150)}
<!-- jump pad glow on the landing island -->
<ellipse cx="388" cy="350" rx="46" ry="12" fill="#ffd24a" stroke="#a86a00" stroke-width="4"/>
<ellipse cx="388" cy="336" rx="70" ry="50" fill="url(#pad)" opacity=".8"/>
<!-- dotted jump arc -->
<path d="M150 330 Q250 70 372 300" stroke="#fff" stroke-width="7" stroke-dasharray="2 18" stroke-linecap="round" fill="none" opacity=".9"/>
<!-- speed lines -->
<g stroke="url(#speed)" stroke-width="7" stroke-linecap="round"><path d="M60 170 H190"/><path d="M40 210 H170"/><path d="M80 250 H180"/></g>
<!-- runner mid-leap -->
<g transform="translate(262 196) rotate(-12)" filter="url(#sh)">
  <!-- back leg -->
  <path d="M-10 40 Q-50 60 -70 96" stroke="#2a2a4a" stroke-width="22" fill="none" stroke-linecap="round"/>
  <path d="M-70 96 L-92 94" stroke="#ff4a5a" stroke-width="20" stroke-linecap="round"/>
  <!-- front leg tucked -->
  <path d="M14 40 Q60 44 56 82" stroke="#2a2a4a" stroke-width="22" fill="none" stroke-linecap="round"/>
  <path d="M56 82 L76 86" stroke="#ff4a5a" stroke-width="20" stroke-linecap="round"/>
  <!-- body -->
  <path d="M-34 -10 Q-40 40 0 50 Q40 40 34 -10 Q0 -26 -34 -10 Z" fill="url(#hoodie)" {O}/>
  <!-- arms swinging -->
  <path d="M28 -4 Q70 -24 84 -60" stroke="url(#hoodie)" stroke-width="18" fill="none" stroke-linecap="round"/>
  <circle cx="86" cy="-64" r="11" fill="url(#skin)" {O}/>
  <path d="M-28 0 Q-70 20 -84 0" stroke="url(#hoodie)" stroke-width="18" fill="none" stroke-linecap="round"/>
  <circle cx="-88" cy="-2" r="11" fill="url(#skin)" {O}/>
  <!-- head -->
  <circle cx="4" cy="-48" r="38" fill="url(#skin)" {O}/>
  <path d="M-34 -58 Q-30 -94 6 -92 Q42 -90 40 -56 Q24 -74 4 -70 Q-16 -74 -34 -58 Z" fill="#3a2418" {O}/>
  <path d="M-36 -62 L-70 -76 L-50 -54 Z" fill="#ff4a5a" stroke="#1a1a3a" stroke-width="4" stroke-linejoin="round"/>
  <path d="M-36 -70 Q4 -84 42 -66" stroke="#ff4a5a" stroke-width="9" fill="none" stroke-linecap="round"/>
  <ellipse cx="-8" cy="-44" rx="6" ry="8" fill="#1a0a10"/><ellipse cx="20" cy="-44" rx="6" ry="8" fill="#1a0a10"/>
  <circle cx="-6" cy="-47" r="2.4" fill="#fff"/><circle cx="22" cy="-47" r="2.4" fill="#fff"/>
  <path d="M-2 -24 Q8 -16 18 -24" stroke="#1a0a10" stroke-width="5" fill="#e85a4a" stroke-linecap="round"/>
  <ellipse cx="-22" cy="-32" rx="7" ry="4" fill="#ff8a8a" opacity=".55"/><ellipse cx="32" cy="-32" rx="7" ry="4" fill="#ff8a8a" opacity=".55"/>
</g>
{sparkle(388, 300, .9, "#fff6c0")}{sparkle(200, 80, .6)}{sparkle(470, 110, .5)}{sparkle(40, 300, .45)}
'''
    return icon(defs, art)
