"""두근두근 우리 반 — two cheerful classmates lean out from behind a big smartphone messenger screen,
chat bubbles popping up with hearts and a friendship meter filling up, on a pink classroom-chalkboard backdrop."""
from .common import icon, lg, rg, sparkle, heart_path

def kid(x, y, s, hair, shirt, flip=1, bow=False):
    O = 'stroke="#3a1a2a" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
    extra = (f'<path d="M24 -92 l26 -16 l4 22 Z M24 -92 l20 22 l-24 4 Z" fill="#ff5a8a" {O}/>' if bow else
             f'<path d="M-36 -86 Q-10 -110 30 -96" stroke="{hair}" stroke-width="14" fill="none" stroke-linecap="round"/>')
    return (f'<g transform="translate({x} {y}) scale({s * flip} {s})" filter="url(#sh)">'
            f'<path d="M-52 80 Q-56 10 0 0 Q56 10 52 80 Z" fill="{shirt}" {O}/>'
            f'<path d="M-14 4 L0 26 L14 4" fill="#fff" {O}/>'
            f'<circle cx="0" cy="-50" r="50" fill="url(#skin)" {O}/>'
            f'<path d="M-50 -46 Q-54 -104 0 -104 Q54 -104 50 -46 Q40 -80 0 -76 Q-40 -80 -50 -46 Z" fill="{hair}" {O}/>{extra}'
            f'<ellipse cx="-17" cy="-44" rx="7" ry="9.5" fill="#2a1420"/><ellipse cx="19" cy="-44" rx="7" ry="9.5" fill="#2a1420"/>'
            f'<circle cx="-15" cy="-48" r="3" fill="#fff"/><circle cx="21" cy="-48" r="3" fill="#fff"/>'
            f'<path d="M-10 -20 Q2 -8 14 -20" stroke="#2a1420" stroke-width="5" fill="#ff6a7a" stroke-linecap="round"/>'
            f'<ellipse cx="-34" cy="-28" rx="10" ry="6" fill="#ff7a9a" opacity=".6"/><ellipse cx="36" cy="-28" rx="10" ry="6" fill="#ff7a9a" opacity=".6"/></g>')

def bubble(x, y, w, h, col, me=True, content=""):
    tail = (f'<path d="M{x + w / 2 - 22} {y + h / 2 - 4} l18 16 l-2 -18 Z" fill="{col}"/>' if me else
            f'<path d="M{x - w / 2 + 22} {y + h / 2 - 4} l-18 16 l2 -18 Z" fill="{col}"/>')
    return f'<g filter="url(#sh2)"><rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="{h / 2}" fill="{col}"/>{tail}{content}</g>'

def build():
    defs = (lg("bg", (0, "#ffb0cc"), (1, "#ff7aa8"))
            + lg("board", (0, "#3a7a5a"), (1, "#2a5a44"))
            + lg("phone", (0, "#3a3a4a"), (1, "#1a1a24"))
            + lg("screen", (0, "#fff8fc"), (1, "#ffe0ec"))
            + rg("skin", (0, "#ffeedd"), (1, "#f8c4a0"))
            + lg("meter", (0, "#ff5a8a"), (1, "#ffb02a"), x1=0, y1=0, x2=1, y2=0))
    dots = "".join(f'<circle cx="{x}" cy="0" r="6" fill="#c8a0b8"/>' for x in (-14, 0, 14))
    art = f'''
<rect width="512" height="512" fill="url(#bg)"/>
<g fill="#fff" opacity=".25">{''.join(f'<path d="{heart_path(x, y, s)}"/>' for x, y, s in [(60, 60, 22), (460, 80, 18), (40, 300, 16), (470, 330, 20), (250, 30, 14)])}</g>
<!-- chalkboard -->
<rect x="40" y="40" width="432" height="150" rx="14" fill="url(#board)" stroke="#8a5a3a" stroke-width="10" opacity=".9"/>
<g stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none" opacity=".7"><path d="M80 80 q20 -16 40 0 t40 0"/><path d="M380 90 l30 -10 M380 110 l40 -6"/></g>
<path d="{heart_path(256, 108, 26)}" fill="none" stroke="#fff" stroke-width="4" opacity=".75"/>
<!-- phone -->
<g transform="translate(256 290) rotate(-4)" filter="url(#sh)">
  <rect x="-96" y="-170" width="192" height="330" rx="32" fill="url(#phone)"/>
  <rect x="-84" y="-152" width="168" height="296" rx="22" fill="url(#screen)"/>
  <rect x="-30" y="-164" width="60" height="8" rx="4" fill="#0a0a10"/>
  <!-- friendship meter -->
  <rect x="-70" y="-136" width="140" height="18" rx="9" fill="#f0d0e0"/>
  <rect x="-70" y="-136" width="112" height="18" rx="9" fill="url(#meter)"/>
  <path d="{heart_path(54, -127, 15)}" fill="#ff3a6a" stroke="#fff" stroke-width="3"/>
  {bubble(-20, -82, 116, 40, "#ffffff", False, '<rect x="-62" y="-88" width="70" height="8" rx="4" fill="#c8b0c0"/><rect x="-62" y="-76" width="44" height="8" rx="4" fill="#c8b0c0"/>')}
  {bubble(22, -24, 112, 40, "#ff5a8a", True, f'<path d="{heart_path(22, -24, 14)}" fill="#fff"/><path d="{heart_path(52, -24, 10)}" fill="#fff" opacity=".8"/><path d="{heart_path(-6, -24, 10)}" fill="#fff" opacity=".8"/>')}
  {bubble(-26, 34, 96, 40, "#ffffff", False, f'<g transform="translate(-26 34)">{dots}</g>')}
</g>
<!-- two classmates peeking out -->
{kid(96, 420, 1.0, "#3a2418", "#5a9aff", 1, bow=True)}
{kid(420, 424, 1.0, "#5a3a20", "#ffb02a", -1)}
<!-- floating hearts -->
<g filter="url(#sh2)"><path d="{heart_path(170, 250, 28)}" fill="#ff3a6a" stroke="#fff" stroke-width="4"/><path d="{heart_path(350, 210, 20)}" fill="#ff7aa8" stroke="#fff" stroke-width="3"/></g>
{sparkle(400, 260, .7)}{sparkle(120, 230, .55)}{sparkle(250, 470, .45)}
'''
    return icon(defs, art)
