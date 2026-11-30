"""조선상인: 보부상에서 거상까지 — at dusk over a Joseon market street, a cheerful young peddler in a straw hat
shoulders his cloth bundle before a giant glowing yeopjeon coin, strings of coins and hanging lanterns around him."""
from .common import icon, lg, rg, sparkle, rays

def coin(x, y, r, rot=0, op=1):
    h = r * .32
    return (f'<g transform="translate({x} {y}) rotate({rot})" opacity="{op}">'
            f'<circle r="{r}" fill="url(#gold)" stroke="#7a4a08" stroke-width="{max(2, r * .07):.1f}"/>'
            f'<circle r="{r * .78:.1f}" fill="none" stroke="#fff3b0" stroke-width="{max(1.5, r * .04):.1f}" opacity=".6"/>'
            f'<rect x="{-h}" y="{-h}" width="{2 * h}" height="{2 * h}" fill="#5a3008" stroke="#7a4a08" stroke-width="{max(1.5, r * .04):.1f}"/>'
            f'<path d="M{-r * .6:.1f} {-r * .5:.1f} A{r * .8:.1f} {r * .8:.1f} 0 0 1 {r * .1:.1f} {-r * .78:.1f}" stroke="#fff" stroke-width="{max(2, r * .08):.1f}" fill="none" opacity=".6" stroke-linecap="round"/></g>')

def roof(x, y, w, col):
    return (f'<path d="M{x - w / 2 - 20} {y} Q{x} {y - 26} {x + w / 2 + 20} {y} L{x + w / 2} {y + 12} L{x - w / 2} {y + 12} Z" fill="{col}" stroke="#1a1410" stroke-width="3"/>'
            f'<path d="M{x - w / 2 - 20} {y} q-8 -10 -2 -16 M{x + w / 2 + 20} {y} q8 -10 2 -16" stroke="{col}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<rect x="{x - w / 2 + 8}" y="{y + 12}" width="{w - 16}" height="60" fill="#c8a878"/><rect x="{x - w / 2 + 14}" y="{y + 22}" width="22" height="30" fill="#5a3a20" opacity=".7"/>')

def lantern(x, y):
    return (f'<path d="M{x} {y - 40} V{y - 18}" stroke="#3a2010" stroke-width="2"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="14" ry="18" fill="url(#lamp)" stroke="#8a2010" stroke-width="2.5"/>'
            f'<circle cx="{x}" cy="{y}" r="26" fill="#ffb84a" opacity=".22"/>'
            f'<rect x="{x - 7}" y="{y - 21}" width="14" height="5" fill="#3a2010"/><rect x="{x - 7}" y="{y + 16}" width="14" height="5" fill="#3a2010"/>')

def build():
    defs = (lg("sky", (0, "#2a1a4a"), (.5, "#c8503a"), (1, "#ffb86a"))
            + rg("glow", (0, "#fff6c0", .95), (.4, "#ffd24a", .45), (1, "#ffd24a", 0))
            + rg("gold", (0, "#fff4b0"), (.55, "#f0b830"), (1, "#b87810"), cx=.36, cy=.3)
            + rg("lamp", (0, "#fff0b0"), (.6, "#ff6a3a"), (1, "#c82a1a"), cx=.4, cy=.4)
            + rg("skin", (0, "#ffe8d0"), (1, "#f0b890"))
            + lg("hat", (0, "#f0d89a"), (1, "#b8904a"))
            + lg("robe", (0, "#f4f0e4"), (1, "#c8c0a8"))
            + lg("bundle", (0, "#5a8ad8"), (1, "#2a4a9a"))
            + lg("ground", (0, "#8a6a4a"), (1, "#4a3420")))
    art = f'''
<rect width="512" height="512" fill="url(#sky)"/>
{rays("#fff0c0", .07, 18, 300, 230, 720)}
<!-- distant mountains -->
<path d="M-10 300 L70 230 L130 270 L210 200 L300 270 L380 220 L460 260 L522 230 V320 H-10 Z" fill="#5a2a4a" opacity=".6"/>
<!-- market houses -->
{roof(70, 300, 120, "#2a2a3a")}{roof(440, 296, 120, "#2a2a3a")}
<rect y="370" width="512" height="142" fill="url(#ground)"/>
<path d="M-10 370 H522" stroke="#3a2010" stroke-width="4"/>
<!-- giant coin behind the merchant -->
<circle cx="300" cy="220" r="190" fill="url(#glow)"/>
<g filter="url(#sh)">{coin(300, 214, 128)}</g>
<!-- strings of coins (꾸러미) -->
<g>{''.join(coin(40 + i * 0, 110 + i * 26, 15, i * 8) for i in range(5))}</g>
<path d="M40 80 V230" stroke="#8a3a10" stroke-width="3"/>
{lantern(120, 120)}{lantern(470, 160)}
<!-- merchant -->
<g transform="translate(200 330)">
  <ellipse cx="0" cy="150" rx="90" ry="16" fill="#000" opacity=".3"/>
  <!-- bundle on the back -->
  <g filter="url(#sh2)"><path d="M30 -40 Q120 -60 130 20 Q120 80 40 60 Z" fill="url(#bundle)" stroke="#1a2a5a" stroke-width="6" stroke-linejoin="round"/>
  <path d="M60 -46 Q86 -10 70 60" stroke="#fff" stroke-width="5" fill="none" opacity=".35"/>
  <path d="M110 -40 q16 -20 26 -6 q-6 14 -24 10" fill="url(#bundle)" stroke="#1a2a5a" stroke-width="5"/></g>
  <!-- body (white hanbok) -->
  <g filter="url(#sh)">
    <path d="M-60 150 Q-70 40 0 20 Q70 40 60 150 Z" fill="url(#robe)" stroke="#5a4a30" stroke-width="6" stroke-linejoin="round"/>
    <path d="M-30 30 L10 90 L40 32" stroke="#5a4a30" stroke-width="5" fill="none"/>
    <path d="M10 90 l-10 34 M10 90 l14 32" stroke="#c83a2a" stroke-width="7" stroke-linecap="round"/>
    <circle cx="0" cy="-30" r="54" fill="url(#skin)" stroke="#5a3a20" stroke-width="6"/>
  </g>
  <!-- strap -->
  <path d="M-40 40 Q10 0 50 -30" stroke="#8a5a2a" stroke-width="10" stroke-linecap="round"/>
  <!-- face -->
  <ellipse cx="-18" cy="-28" rx="7" ry="9" fill="#2a1408"/><ellipse cx="20" cy="-28" rx="7" ry="9" fill="#2a1408"/>
  <circle cx="-16" cy="-31" r="2.6" fill="#fff"/><circle cx="22" cy="-31" r="2.6" fill="#fff"/>
  <path d="M-12 -4 Q2 10 16 -4" stroke="#2a1408" stroke-width="5" fill="#e85a4a" stroke-linecap="round"/>
  <ellipse cx="-36" cy="-10" rx="10" ry="6" fill="#ff8a7a" opacity=".5"/><ellipse cx="38" cy="-10" rx="10" ry="6" fill="#ff8a7a" opacity=".5"/>
  <!-- straw hat (패랭이) -->
  <g filter="url(#sh2)">
    <ellipse cx="0" cy="-64" rx="92" ry="18" fill="url(#hat)" stroke="#6a4a1a" stroke-width="5"/>
    <path d="M-44 -66 Q-40 -112 0 -114 Q40 -112 44 -66 Z" fill="url(#hat)" stroke="#6a4a1a" stroke-width="5" stroke-linejoin="round"/>
    <path d="M-44 -76 Q0 -66 44 -76" stroke="#6a4a1a" stroke-width="3" fill="none"/>
  </g>
  <g fill="#ffffff" opacity=".9"><circle cx="-56" cy="-74" r="9"/><circle cx="-48" cy="-82" r="7"/></g>
  <!-- hand holding a coin -->
  <circle cx="-74" cy="56" r="16" fill="url(#skin)" stroke="#5a3a20" stroke-width="5"/>
  {coin(-92, 30, 22, -18)}
</g>
<!-- flying coins -->
{coin(430, 70, 22, 20)}{coin(460, 380, 18, -10, .95)}{coin(60, 420, 16, 30)}
{sparkle(300, 90, .9, "#fff6c0")}{sparkle(410, 300, .6)}{sparkle(150, 200, .5)}
'''
    return icon(defs, art)
