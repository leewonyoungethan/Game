"""총 게임: 좀비 아레나 — in a moonlit arena, a helmeted cartoon survivor fires a rifle with a bright muzzle flash
while goofy green zombies shamble in, a grenade mid-air and shell casings flying (cartoon, no gore)."""
from .common import icon, lg, rg, sparkle

def zombie(x, y, s, flip=1):
    O = 'stroke="#1a3a1a" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
    return (f'<g transform="translate({x} {y}) scale({s * flip} {s})" filter="url(#sh2)">'
            f'<path d="M-30 90 Q-36 20 0 12 Q36 20 30 90 Z" fill="#6a5a8a" {O}/>'
            f'<path d="M-24 30 Q-70 20 -88 34 M-20 48 Q-64 46 -84 62" stroke="#8ad06a" stroke-width="14" fill="none" stroke-linecap="round"/>'
            f'<circle cx="0" cy="-20" r="38" fill="url(#zskin)" {O}/>'
            f'<circle cx="-14" cy="-24" r="11" fill="#fff" stroke="#1a3a1a" stroke-width="3"/><circle cx="16" cy="-20" r="8" fill="#fff" stroke="#1a3a1a" stroke-width="3"/>'
            f'<circle cx="-12" cy="-22" r="4.5" fill="#c8202a"/><circle cx="17" cy="-19" r="3.5" fill="#c8202a"/>'
            f'<path d="M-14 4 L-6 0 L2 6 L10 0 L16 4" stroke="#1a3a1a" stroke-width="4" fill="none"/>'
            f'<path d="M-30 -48 l6 -14 l6 12 M10 -54 l4 -12 l6 12" stroke="#3a4a2a" stroke-width="4" fill="none"/></g>')

def build():
    defs = (rg("bg", (0, "#4a3a8a"), (.6, "#1e1a4a"), (1, "#0a0820"), cx=.5, cy=.4, r=.8)
            + rg("moon", (0, "#fffbe0"), (1, "#e8e0b0"))
            + lg("floor", (0, "#5a5a6a"), (1, "#2a2a3a"))
            + rg("zskin", (0, "#c8f0a0"), (.7, "#7ac85a"), (1, "#4a9a3a"), cx=.4, cy=.3)
            + rg("skin", (0, "#ffe8d0"), (1, "#f0b890"))
            + lg("helmet", (0, "#7a9a5a"), (1, "#3a5a2a"))
            + lg("vest", (0, "#4a6a8a"), (1, "#2a3a5a"))
            + lg("gun", (0, "#5a5a68"), (1, "#22222a"))
            + rg("flash", (0, "#ffffff"), (.3, "#fff3a0", .95), (.7, "#ff9a2a", .5), (1, "#ff5a1a", 0)))
    O = 'stroke="#1a1a2a" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
    art = f'''
<rect width="512" height="512" fill="url(#bg)"/>
<circle cx="420" cy="80" r="44" fill="url(#moon)"/><circle cx="406" cy="70" r="8" fill="#d8d0a0"/><circle cx="430" cy="96" r="6" fill="#d8d0a0"/>
<g fill="#fff">{''.join(f'<circle cx="{(i * 97) % 512}" cy="{(i * 53) % 220}" r="{1 + (i % 3) * .6}" opacity="{.3 + (i % 4) * .15}"/>' for i in range(30))}</g>
<!-- arena floor & fence -->
<ellipse cx="256" cy="470" rx="320" ry="120" fill="url(#floor)"/>
<g stroke="#8a8a9a" stroke-width="4" opacity=".5">{''.join(f'<path d="M{x} 300 V356"/>' for x in range(0, 520, 40))}<path d="M-10 312 H522 M-10 340 H522"/></g>
<!-- zombies -->
{zombie(380, 300, 1.15, -1)}{zombie(460, 360, .9, -1)}{zombie(320, 380, 1.0, -1)}
<!-- survivor -->
<g transform="translate(140 330)">
  <ellipse cx="0" cy="110" rx="70" ry="14" fill="#000" opacity=".4"/>
  <g filter="url(#sh)">
    <path d="M-30 110 L-24 60 M24 60 L30 110" stroke="#3a3a4a" stroke-width="22" stroke-linecap="round"/>
    <path d="M-46 64 Q-50 0 0 -8 Q50 0 46 64 Z" fill="url(#vest)" {O}/>
    <rect x="-30" y="14" width="22" height="18" rx="4" fill="#3a5a7a" stroke="#1a1a2a" stroke-width="3"/><rect x="8" y="14" width="22" height="18" rx="4" fill="#3a5a7a" stroke="#1a1a2a" stroke-width="3"/>
    <circle cx="0" cy="-48" r="42" fill="url(#skin)" {O}/>
    <path d="M-48 -50 Q-48 -104 0 -104 Q48 -104 48 -50 Q30 -62 0 -62 Q-30 -62 -48 -50 Z" fill="url(#helmet)" {O}/>
    <path d="M-50 -50 H54" stroke="#1a1a2a" stroke-width="6" stroke-linecap="round"/>
  </g>
  <path d="M-6 -42 L12 -42" stroke="#1a1a2a" stroke-width="5" stroke-linecap="round"/>
  <ellipse cx="22" cy="-38" rx="6" ry="8" fill="#1a1020"/><circle cx="24" cy="-41" r="2.4" fill="#fff"/>
  <path d="M10 -18 Q20 -14 30 -20" stroke="#1a1020" stroke-width="4" fill="none" stroke-linecap="round"/>
  <ellipse cx="-14" cy="-26" rx="8" ry="5" fill="#ff8a7a" opacity=".45"/>
  <!-- rifle -->
  <g transform="translate(20 12) rotate(-8)" filter="url(#sh2)">
    <rect x="-10" y="-12" width="150" height="24" rx="6" fill="url(#gun)" stroke="#0a0a10" stroke-width="4"/>
    <rect x="130" y="-7" width="40" height="12" rx="3" fill="#2a2a34" stroke="#0a0a10" stroke-width="3"/>
    <rect x="30" y="10" width="20" height="36" rx="4" fill="#2a2a34" stroke="#0a0a10" stroke-width="3" transform="rotate(10 40 10)"/>
    <rect x="-40" y="-8" width="36" height="22" rx="6" fill="#6a4a2a" stroke="#0a0a10" stroke-width="3"/>
    <rect x="40" y="-24" width="46" height="12" rx="4" fill="#1a1a22"/>
  </g>
  <circle cx="-10" cy="22" r="14" fill="url(#skin)" {O}/><circle cx="70" cy="18" r="13" fill="url(#skin)" {O}/>
</g>
<!-- muzzle flash + tracer -->
<circle cx="328" cy="322" r="58" fill="url(#flash)"/>
<path d="M320 322 L382 300 L360 322 L384 344 Z" fill="#fff6c0"/>
<path d="M340 318 L470 290" stroke="#ffe08a" stroke-width="6" stroke-linecap="round" opacity=".9"/>
<!-- shell casings -->
<g fill="#ffcf4a" stroke="#8a5a00" stroke-width="2">{''.join(f'<rect x="{x}" y="{y}" width="8" height="16" rx="3" transform="rotate({a} {x} {y})"/>' for x, y, a in [(210, 250, 30), (232, 226, -20), (196, 220, 60)])}</g>
<!-- grenade -->
<g transform="translate(250 150) rotate(-20)" filter="url(#sh2)">
  <ellipse rx="22" ry="26" fill="#5a7a3a" stroke="#1a2a10" stroke-width="5"/>
  <path d="M-14 -8 H14 M-16 6 H16" stroke="#3a5a2a" stroke-width="4"/>
  <rect x="-8" y="-38" width="16" height="12" rx="3" fill="#8a8a9a" stroke="#1a1a2a" stroke-width="3"/>
  <path d="M8 -34 q18 -6 20 8" stroke="#c8c8d0" stroke-width="4" fill="none"/>
</g>
<path d="M150 210 Q190 140 232 150" stroke="#fff" stroke-width="5" stroke-dasharray="2 12" stroke-linecap="round" fill="none" opacity=".7"/>
{sparkle(328, 322, .8, "#fff6c0")}{sparkle(90, 120, .5)}{sparkle(480, 200, .45)}
'''
    return icon(defs, art)
