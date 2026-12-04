"""왁뿌볼 ASMR — a glossy strawberry-milk wax ball cracks open on a pastel cutting mat, thick wax shards
peeling off to reveal a mint inner layer, crunchy 'crack' marks bursting around it."""
import math
from .common import icon, lg, rg, sparkle

def shard(x, y, s, rot, col="url(#waxA)"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" filter="url(#sh2)">'
            f'<path d="M0 0 L36 -8 L44 18 L14 30 L-6 20 Z" fill="#e8508a"/>'
            f'<path d="M0 -6 L36 -14 L44 12 L14 24 L-6 14 Z" fill="{col}" stroke="#c83a72" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<path d="M6 -2 L30 -8" stroke="#fff" stroke-width="3" opacity=".7" stroke-linecap="round"/></g>')

def build():
    defs = (lg("bg", (0, "#d8f0ff"), (1, "#ffd8ec"))
            + lg("mat", (0, "#5ac8a8"), (1, "#2a9a80"))
            + rg("waxA", (0, "#ffffff"), (.25, "#ffd0e4"), (.7, "#ff8ab8"), (1, "#e0508a"), cx=.35, cy=.3)
            + rg("inner", (0, "#e8fff4"), (.6, "#8af0c8"), (1, "#3ac898"), cx=.4, cy=.35)
            + rg("core", (0, "#fff8d0"), (1, "#ffd27a"), cx=.4, cy=.35))
    # cracked ball: an outer shell with a bite-shaped chunk missing showing the mint layer
    crack = "M-40 -96 L-26 -60 L-50 -34 L-22 -8 L-34 24"
    art = f'''
<rect width="512" height="512" fill="url(#bg)"/>
<g fill="#fff" opacity=".6">{''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in [(60, 60, 8), (450, 90, 6), (90, 200, 4), (440, 220, 5), (250, 40, 4)])}</g>
<!-- cutting mat in perspective -->
<path d="M30 330 L482 330 L512 512 L0 512 Z" fill="url(#mat)"/>
<g stroke="#fff" stroke-width="2" opacity=".35">{''.join(f'<path d="M{30 + i * 452 / 8:.0f} 330 L{i * 512 / 8:.0f} 512"/>' for i in range(9))}{''.join(f'<path d="M{30 - k * 6} {330 + k * 30} H{482 + k * 6}"/>' for k in range(7))}</g>
<path d="M30 330 L482 330" stroke="#fff" stroke-width="4" opacity=".6"/>
<!-- shard pile on the mat -->
{shard(90, 420, 1.2, -20)}{shard(140, 460, 1.0, 30)}{shard(380, 430, 1.25, 15)}{shard(420, 470, .9, -40)}{shard(300, 470, 1.0, 70)}{shard(60, 470, .8, 10)}
<ellipse cx="256" cy="410" rx="150" ry="26" fill="#000" opacity=".22"/>
<!-- ball -->
<g transform="translate(256 260)">
  <g filter="url(#sh)"><circle r="150" fill="url(#waxA)" stroke="#c83a72" stroke-width="6"/></g>
  <!-- peeled-away region shows the mint inner layer -->
  <path d="M30 -140 Q120 -120 146 -30 Q150 30 110 70 Q80 30 40 20 Q10 -40 30 -140 Z" fill="url(#inner)" stroke="#1a8a68" stroke-width="5" stroke-linejoin="round"/>
  <path d="M62 -60 Q96 -40 104 10 Q90 20 70 4 Q54 -30 62 -60 Z" fill="url(#core)" stroke="#c8901a" stroke-width="4"/>
  <!-- thick cut edge of the outer wax -->
  <path d="M30 -140 Q10 -40 40 20 Q80 30 110 70" stroke="#ffb0d0" stroke-width="10" fill="none" stroke-linejoin="round"/>
  <!-- cracks -->
  <g stroke="#a82a5a" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path d="{crack}"/><path d="M-26 -60 L-70 -70"/><path d="M-22 -8 L-80 0 L-100 30"/><path d="M-34 24 L-20 70 L-50 110"/>
  </g>
  <!-- shine -->
  <ellipse cx="-70" cy="-80" rx="34" ry="18" fill="#fff" opacity=".75" transform="rotate(-35 -70 -80)"/>
  <circle cx="-30" cy="-116" r="8" fill="#fff" opacity=".8"/>
  <!-- a chunk breaking off -->
  <g transform="translate(150 -110) rotate(30)" filter="url(#sh2)">
    <path d="M0 0 L50 -14 L62 26 L20 44 L-10 28 Z" fill="#e8508a"/>
    <path d="M0 -10 L50 -24 L62 16 L20 34 L-10 18 Z" fill="url(#waxA)" stroke="#c83a72" stroke-width="3" stroke-linejoin="round"/>
  </g>
</g>
<!-- crunch marks -->
<g stroke="#ffffff" stroke-width="7" stroke-linecap="round">{''.join(f'<path d="M{256 + math.cos(a) * 178:.0f} {250 + math.sin(a) * 178:.0f} L{256 + math.cos(a) * 214:.0f} {250 + math.sin(a) * 214:.0f}"/>' for a in [-2.6, -2.2, -1.0, -.6, 3.3])}</g>
<g stroke="#ff7ab0" stroke-width="5" stroke-linecap="round">{''.join(f'<path d="M{256 + math.cos(a) * 184:.0f} {250 + math.sin(a) * 184:.0f} L{256 + math.cos(a) * 204:.0f} {250 + math.sin(a) * 204:.0f}"/>' for a in [-2.6, -2.2, -1.0, -.6, 3.3])}</g>
{sparkle(410, 150, .9)}{sparkle(110, 140, .6, "#fff0f8")}{sparkle(460, 300, .5)}
'''
    return icon(defs, art)
