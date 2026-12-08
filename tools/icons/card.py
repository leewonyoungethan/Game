"""카드깡 시뮬레이터 — a shiny foil booster pack tears open on a table and a glowing holographic rare card
bursts out (an original little star-dragon), more cards fanning behind it, rarity sparkles everywhere."""
import math
from .common import icon, lg, rg, sparkle, rays, star_path

def card_back(x, y, rot, s=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" filter="url(#sh2)">'
            '<rect x="-58" y="-82" width="116" height="164" rx="12" fill="url(#back)" stroke="#fff" stroke-width="5"/>'
            '<rect x="-46" y="-70" width="92" height="140" rx="8" fill="none" stroke="#ffd24a" stroke-width="3" opacity=".8"/>'
            f'<path d="{star_path(0, 0, 26, .45)}" fill="#ffd24a"/></g>')

def build():
    defs = (rg("bg", (0, "#7a3ad8"), (.55, "#3a1a7a"), (1, "#14082e"), cx=.5, cy=.4, r=.85)
            + lg("table", (0, "#2a8a5a"), (1, "#145a3a"))
            + lg("foil", (0, "#ff7ac8"), (.25, "#ffd86a"), (.5, "#7af0ff"), (.75, "#b08aff"), (1, "#ff7ac8"), x1=0, y1=0, x2=1, y2=1)
            + lg("back", (0, "#3a5ad8"), (1, "#1a2a7a"))
            + lg("holo", (0, "#ffe0f0"), (.3, "#d8f8ff"), (.6, "#fff6c0"), (1, "#e8d8ff"), x1=0, y1=0, x2=1, y2=1)
            + rg("burst", (0, "#ffffff"), (.3, "#fff3b0", .9), (1, "#ffb02a", 0))
            + rg("dragon", (0, "#a8f0ff"), (.6, "#4ab0ff"), (1, "#1a5ad8"), cx=.38, cy=.3)
            + lg("gold", (0, "#fff3a0"), (1, "#e8a020")))
    art = f'''
<rect width="512" height="512" fill="url(#bg)"/>
{rays("#fff3c0", .1, 18, 270, 210, 760)}
<path d="M-10 400 Q256 360 522 400 V522 H-10 Z" fill="url(#table)"/>
<!-- fanned card backs -->
{card_back(140, 260, -24, .95)}{card_back(390, 262, 22, .95)}
<!-- booster pack, torn top -->
<g transform="translate(256 380) rotate(-6)" filter="url(#sh)">
  <path d="M-110 -110 L-100 -120 L-80 -104 L-60 -122 L-40 -106 L-20 -124 L0 -108 L20 -124 L40 -106 L60 -122 L80 -104 L100 -120 L110 -110 L116 100 L-116 100 Z" fill="url(#foil)" stroke="#5a2a8a" stroke-width="6" stroke-linejoin="round"/>
  <path d="M-116 90 H116" stroke="#5a2a8a" stroke-width="4"/>
  <path d="M-96 -90 L-70 80" stroke="#fff" stroke-width="10" opacity=".45" stroke-linecap="round"/>
  <circle cx="0" cy="10" r="46" fill="#ffffff" opacity=".35"/>
  <path d="{star_path(0, 10, 34, .45)}" fill="#fff" stroke="#e8a020" stroke-width="4"/>
</g>
<!-- torn strip flying off -->
<g transform="translate(400 160) rotate(30)" filter="url(#sh2)">
  <path d="M-70 0 L-60 -10 L-40 6 L-20 -12 L0 4 L20 -12 L40 6 L60 -10 L70 0 L70 18 L-70 18 Z" fill="url(#foil)" stroke="#5a2a8a" stroke-width="4" stroke-linejoin="round"/>
</g>
<!-- rare card bursting out -->
<circle cx="262" cy="190" r="150" fill="url(#burst)"/>
<g transform="translate(262 196) rotate(8)" filter="url(#sh)">
  <rect x="-80" y="-112" width="160" height="224" rx="14" fill="url(#gold)" stroke="#fff" stroke-width="6"/>
  <rect x="-68" y="-100" width="136" height="200" rx="9" fill="url(#holo)"/>
  <g opacity=".5" stroke="#ffffff" stroke-width="10">{''.join(f'<path d="M{-68 + i * 34} -100 L{-68 + i * 34 + 60} 100"/>' for i in range(-1, 4))}</g>
  <rect x="-60" y="-92" width="120" height="110" rx="8" fill="#2a3a8a"/>
  <!-- original star-dragon -->
  <g transform="translate(0 -38)">
    <path d="M-30 6 Q-50 -16 -38 -34 Q-26 -20 -18 -12 Z M30 6 Q50 -16 38 -34 Q26 -20 18 -12 Z" fill="#7ad8ff" stroke="#0a2a6a" stroke-width="3"/>
    <circle r="30" fill="url(#dragon)" stroke="#0a2a6a" stroke-width="4"/>
    <path d="M-12 -28 L-8 -44 L-2 -30 M12 -28 L8 -44 L2 -30" fill="#ffd24a" stroke="#8a5a00" stroke-width="2.5"/>
    <circle cx="-10" cy="-4" r="6" fill="#fff"/><circle cx="10" cy="-4" r="6" fill="#fff"/><circle cx="-9" cy="-3" r="3.5" fill="#0a1a3a"/><circle cx="11" cy="-3" r="3.5" fill="#0a1a3a"/>
    <path d="M-6 12 Q0 18 6 12" stroke="#0a1a3a" stroke-width="3" fill="none" stroke-linecap="round"/>
    <path d="{star_path(0, -54, 9, .45)}" fill="#fff6a0"/>
  </g>
  <rect x="-60" y="26" width="120" height="14" rx="5" fill="#fff" opacity=".85"/>
  <rect x="-60" y="48" width="84" height="9" rx="4" fill="#fff" opacity=".6"/><rect x="-60" y="64" width="100" height="9" rx="4" fill="#fff" opacity=".6"/>
  <g fill="#ffd24a" stroke="#8a5a00" stroke-width="2">{''.join(f'<path d="{star_path(20 + i * 16, 86, 7, .45)}"/>' for i in range(3))}</g>
</g>
{sparkle(160, 120, .9, "#fff6c0")}{sparkle(380, 100, .8)}{sparkle(110, 340, .55, "#ffd0f0")}{sparkle(430, 340, .55, "#d0f8ff")}{sparkle(262, 40, .6)}
'''
    return icon(defs, art)
