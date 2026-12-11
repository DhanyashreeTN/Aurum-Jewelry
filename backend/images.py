"""Product artwork. Real photos placed in frontend/images/ override the generated illustrations.

Name photos like the URLs the products use, e.g.  gold-1-1.jpg  (category-productNumber-imageNumber).
"""
import math, os, re
from .config import FRONTEND_DIR

KINDS = {'gold': ['necklace', 'bangles', 'earrings', 'chain'],
         'silver': ['anklet', 'thali', 'pendant', 'kada'],
         'diamond': ['ring', 'studs', 'bracelet', 'heart']}
BG = {'gold': ('#3a2a0c', '#14100a'), 'silver': ('#3b4254', '#12151c'), 'diamond': ('#26426b', '#0b1220')}
METAL = {'gold': ('#fff1b8', '#e3b341', '#9a6b0e'), 'silver': ('#ffffff', '#c9ccd6', '#7d8190'), 'diamond': ('#ffffff', '#dfe6ee', '#8c9bb0')}
M, G = 'url(#m)', 'url(#g)'


def star(x, y, s, o):
    return f'<path d="M{x} {y-s}L{x+s*.25} {y-s*.25}L{x+s} {y}L{x+s*.25} {y+s*.25}L{x} {y+s}L{x-s*.25} {y+s*.25}L{x-s} {y}L{x-s*.25} {y-s*.25}Z" fill="#fff" opacity="{o}"/>'


def gem(x, y, s):
    return f'<polygon points="{x},{y-s} {x+s*.85},{y-s*.25} {x},{y+s} {x-s*.85},{y-s*.25}" fill="{G}" stroke="#fff" stroke-opacity=".8" stroke-width="1.5"/><path d="M{x-s*.85} {y-s*.25}H{x+s*.85}M{x} {y-s}L{x-s*.3} {y-s*.25}L{x} {y+s}M{x} {y-s}L{x+s*.3} {y-s*.25}L{x} {y+s}" stroke="#fff" stroke-opacity=".6" fill="none"/>'


def draw(kind):
    if kind == 'necklace':
        return (f'<path d="M75 105Q200 345 325 105" fill="none" stroke="{M}" stroke-width="7" stroke-linecap="round"/>'
                f'<path d="M75 105Q200 345 325 105" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2" stroke-dasharray="2 9"/>'
                f'<path d="M200 225l34 28-14 44h-40l-14-44z" fill="{M}" stroke="#fff" stroke-opacity=".5"/><circle cx="200" cy="262" r="15" fill="{G}"/>'
                + ''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="{M}"/>' for x, y in ((130, 215), (270, 215), (160, 245), (240, 245))))
    if kind == 'bangles':
        return (f'<ellipse cx="190" cy="215" rx="115" ry="105" fill="none" stroke="{M}" stroke-width="24"/>'
                f'<ellipse cx="215" cy="195" rx="100" ry="92" fill="none" stroke="{M}" stroke-width="22"/>'
                f'<ellipse cx="215" cy="195" rx="100" ry="92" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="3" stroke-dasharray="6 12"/>')
    if kind == 'earrings':
        return ''.join(f'<circle cx="{x}" cy="100" r="13" fill="{M}"/><path d="M{x} 113C{x-52} 180 {x-40} 270 {x} 300C{x+40} 270 {x+52} 180 {x} 113Z" fill="{M}" stroke="#fff" stroke-opacity=".5"/>'
                       f'<path d="M{x} 140C{x-28} 190 {x-22} 250 {x} 272C{x+22} 250 {x+28} 190 {x} 140Z" fill="none" stroke="#7a560c" stroke-opacity=".5" stroke-width="2"/>{gem(x, 215, 17)}' for x in (135, 265))
    if kind == 'chain':
        return (f'<path d="M70 110Q200 335 330 110" fill="none" stroke="{M}" stroke-width="17" stroke-linecap="round" stroke-dasharray="4 8"/>'
                f'<path d="M70 110Q200 335 330 110" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="3" stroke-dasharray="1 11"/>'
                f'<circle cx="70" cy="110" r="12" fill="{M}"/><circle cx="330" cy="110" r="12" fill="{M}"/>')
    if kind == 'anklet':
        return (f'<path d="M55 200Q200 340 345 200" fill="none" stroke="{M}" stroke-width="7" stroke-linecap="round"/>'
                f'<path d="M55 200Q200 340 345 200" fill="none" stroke="{M}" stroke-width="16" stroke-dasharray="3 9" stroke-linecap="round"/>'
                + ''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="{M}" stroke="#fff" stroke-opacity=".6"/><path d="M{x-8} {y+2}H{x+8}" stroke="#555" stroke-opacity=".6" stroke-width="2"/>' for x, y in ((100, 260), (150, 287), (200, 296), (250, 287), (300, 260))))
    if kind == 'thali':
        return (f'<ellipse cx="200" cy="215" rx="160" ry="115" fill="{M}" stroke="#fff" stroke-opacity=".6" stroke-width="2"/>'
                + ''.join(f'<ellipse cx="200" cy="215" rx="{rx}" ry="{ry}" fill="none" stroke="#555" stroke-opacity=".35" stroke-width="2"/>' for rx, ry in ((135, 92), (108, 70)))
                + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="25" ry="17" fill="{M}" stroke="#555" stroke-opacity=".45"/>' for x, y in ((135, 205), (265, 205), (200, 255)))
                + '<path d="M200 160c-12 14-12 26 0 34 12-8 12-20 0-34z" fill="#ff9d2e"/>')
    if kind == 'pendant':
        return (f'<path d="M105 80L200 235L295 80" fill="none" stroke="{M}" stroke-width="5" stroke-linecap="round"/>'
                f'<circle cx="200" cy="270" r="48" fill="{M}" stroke="#fff" stroke-opacity=".6" stroke-width="2"/><circle cx="200" cy="270" r="34" fill="none" stroke="#555" stroke-opacity=".4" stroke-width="2"/>'
                f'<circle cx="200" cy="270" r="9" fill="{G}"/><circle cx="200" cy="224" r="8" fill="none" stroke="{M}" stroke-width="4"/>')
    if kind == 'kada':
        return (f'<ellipse cx="200" cy="205" rx="130" ry="110" fill="none" stroke="{M}" stroke-width="34"/>'
                f'<ellipse cx="200" cy="205" rx="130" ry="110" fill="none" stroke="#555" stroke-opacity=".35" stroke-width="3" stroke-dasharray="3 14"/>'
                f'<ellipse cx="200" cy="205" rx="143" ry="123" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>')
    if kind == 'ring':
        return (f'<circle cx="200" cy="262" r="82" fill="none" stroke="{M}" stroke-width="20"/><circle cx="200" cy="262" r="82" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2" transform="translate(0 -6)"/>'
                f'<path d="M168 175l32-16 32 16v28h-64z" fill="{M}"/>{gem(200, 135, 48)}' + star(278, 120, 14, .9))
    if kind == 'studs':
        return ''.join(f'<circle cx="{x}" cy="205" r="62" fill="{M}" stroke="#fff" stroke-opacity=".6" stroke-width="2"/>'
                       f'<circle cx="{x}" cy="205" r="48" fill="none" stroke="#555" stroke-opacity=".3"/>{gem(x, 205, 36)}' for x in (122, 278))
    if kind == 'bracelet':
        pts = [(200 + 135 * math.cos(a * math.pi / 9), 215 + 100 * math.sin(a * math.pi / 9)) for a in range(18)]
        return (f'<ellipse cx="200" cy="215" rx="135" ry="100" fill="none" stroke="{M}" stroke-width="12"/>'
                + ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="14" fill="{M}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{G}" stroke="#fff" stroke-opacity=".8"/>' for x, y in pts))
    return (f'<path d="M125 55L180 150M275 55L220 150" stroke="{M}" stroke-width="5" stroke-linecap="round"/>'  # heart
            f'<path d="M200 335C70 245 80 140 148 140C178 140 195 158 200 175C205 158 222 140 252 140C320 140 330 245 200 335Z" fill="{M}" stroke="#fff" stroke-opacity=".6" stroke-width="2"/>'
            f'{gem(200, 225, 34)}' + gem(150, 185, 10) + gem(250, 185, 10))


def art_svg(name):
    m = re.match(r'(\w+)-(\d+)-(\d)\.svg', name)
    cat, i, k = (m.group(1), int(m.group(2)), int(m.group(3))) if m and m.group(1) in KINDS else ('gold', 1, 1)
    kind = KINDS[cat][(i - 1) % 4]; b1, b2 = BG[cat]; c1, c2, c3 = METAL[cat]
    rot, sc = {1: (0, 1), 2: (-9, 1.1), 3: (8, .92)}.get(k, (0, 1))
    stars = star(70, 70, 16, .8) + star(335, 95, 11, .6) + star(310, 335, 14, .7) + star(60, 320, 9, .5)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400"><defs>'
            f'<radialGradient id="bg" cx="{.5 if k != 2 else .3}" cy="{.4 if k != 3 else .6}" r=".85"><stop offset="0" stop-color="{b1}"/><stop offset="1" stop-color="{b2}"/></radialGradient>'
            f'<linearGradient id="m" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset=".5" stop-color="{c2}"/><stop offset="1" stop-color="{c3}"/></linearGradient>'
            f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#bfe3ff"/><stop offset="1" stop-color="#7fb8ee"/></linearGradient>'
            f'<filter id="s"><feDropShadow dx="0" dy="10" stdDeviation="9" flood-color="#000" flood-opacity=".45"/></filter></defs>'
            f'<rect width="400" height="400" fill="url(#bg)"/><ellipse cx="200" cy="365" rx="120" ry="12" fill="#000" opacity=".25"/>{stars}'
            f'<g filter="url(#s)" transform="translate(200 200) rotate({rot}) scale({sc}) translate(-200 -200)">{draw(kind)}</g></svg>')


def find_photo(stem):
    """Return the path of a real photo that overrides generated art, if one exists."""
    for ext in ('jpg', 'jpeg', 'png', 'webp'):
        p = os.path.join(FRONTEND_DIR, 'images', f'{stem}.{ext}')
        if os.path.isfile(p):
            return p
