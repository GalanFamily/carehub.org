"""Build mingo.html and trellis.html from index.html's body copy plus a brand head."""
import sys, re
repo = sys.argv[1]
src = open(repo + "/index.html", encoding="utf-8").read()
body = src[src.index("<body>"):]

def rep(s, old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:60])
    return s.replace(old, new)

LOGO = '<svg class="logo" aria-hidden="true"><use href="#mark"/></svg>'

def make_body(name, symbol, hero_art="", logo=LOGO, word=None, main_art=""):
    b = body
    b = rep(b, '<span class="leaf mark" aria-hidden="true"></span>', '<svg class="mark" aria-hidden="true"><use href="#mark"/></svg>')
    b = rep(b, '<span class="leaf" aria-hidden="true"></span>', logo, 2)
    b = rep(b, '<span class="word">maple<sup>™</sup></span>', word or '<span class="word">%s</span>' % name.lower(), 2)
    b = rep(b, 'aria-label="Maple home"', 'aria-label="%s home"' % name)
    b = rep(b, 'work <em>with maple.</em>', 'work <em>with %s.</em>' % name.lower())
    b = rep(b, 'Maple · © 2026', '%s · © 2026' % name)
    b = rep(b, '<body>\n', '<body>\n<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>%s</defs></svg>\n' % symbol)
    if main_art:
        b = rep(b, '</main>', '%s\n</main>' % main_art)
    if hero_art:
        b = rep(b, '<div class="hero">\n', '<div class="hero">\n  %s\n' % hero_art)
    assert not re.search(r'maple', b, re.I), re.findall(r'.{30}maple.{20}', b, re.I)
    return b

def head(name, favicon, fonts, css):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{name} — A nonprofit Community Care Hub</title>
<meta name="description" content="{name} is a nonprofit Community Care Hub. We support community organizations and agencies with the contracting, billing, data, and quality work Medi-Cal managed care plans require." />
<meta name="robots" content="noindex" />
<link rel="icon" type="image/svg+xml" href="/assets/{favicon}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{fonts}" rel="stylesheet">
<style>
{css}</style>
</head>
'''

BASE = open(sys.argv[2] + "/base.css", encoding="utf-8").read()

# ---------- mingo ----------
FLAMINGO = ('<g fill="currentColor" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">'
  '<ellipse cx="26" cy="40" rx="15" ry="10" transform="rotate(-14 26 40)" stroke="none"/>'
  '<path d="M37 37C50 35 52 23 44 18.5C37 14.5 38 6 46.5 6" fill="none" stroke-width="4.6"/>'
  '<circle cx="47.5" cy="7.6" r="4.3" stroke="none"/>'
  '<path d="M50.5 4.2C55.5 4.4 58.6 7 58 11.5C57.7 13.9 56.5 15.6 55 16.6C55.3 13.4 53.8 11.6 50.2 11.2Z" stroke-width="1"/>'
  '<path d="M14 42L5 51.5L19 48.5Z" stroke-width="1.5"/>'
  '<path d="M25 48V84" fill="none" stroke-width="2.8"/>'
  '<path d="M31 48L39 59L28.5 62.5" fill="none" stroke-width="2.8"/>'
  '</g>')
# The wordmark: the flamingo stands in for the letter i (its leg is the stem, its head the dot).
MINGO_WORD = ('<span class="word" role="img" aria-label="mingo">m<svg class="bird" viewBox="0 0 54 100" aria-hidden="true">'
  '<g fill="currentColor" stroke="currentColor" stroke-linejoin="round">'
  '<ellipse cx="20" cy="53" rx="15.5" ry="10.5" transform="rotate(-14 20 53)" stroke="none"/>'
  '<path d="M8 55L0 64L13 61Z" stroke-width="1.5"/>'
  '<path d="M31 50C44 48 46 36 38 31.5C31 27.5 32 19 40.5 19" fill="none" stroke-width="7.4" stroke-linecap="round"/>'
  '<circle cx="41.5" cy="20.6" r="5.2" stroke="none"/>'
  '<path d="M44.5 17.2C49.5 17.4 52.6 20 52 24.5C51.7 26.9 50.5 28.6 49 29.6C49.3 26.4 47.8 24.6 44.2 24.2Z" stroke-width="1"/>'
  '<path d="M19 60V100" fill="none" stroke-width="10"/>'
  '<path d="M26 61L33 71L25 74" fill="none" stroke-width="4.6" stroke-linecap="round"/>'
  '</g></svg>ngo</span>')
# The page-size background bird: same drawing, with the standing leg running down the page.
BIG_BIRD = '<svg class="bigbird" viewBox="0 0 64 80" aria-hidden="true">%s</svg>' % FLAMINGO.replace('M25 48V84', 'M25 48V900')
assert 'V900' in BIG_BIRD
mingo_symbol = '<symbol id="mark" viewBox="0 0 64 80">%s</symbol>' % FLAMINGO
open(repo + "/assets/mingo-icon.svg", "w", encoding="utf-8").write(
  '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 0 80 80"><rect x="-8" width="80" height="80" rx="18" fill="#FFE8E3"/><g color="#E9476C" transform="translate(4 5) scale(.88)">%s</g></svg>\n' % FLAMINGO)
mingo = head("Mingo", "mingo-icon.svg",
  "https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&family=DM+Sans:opsz,wght@9..40,400..700&display=swap",
  open(sys.argv[2] + "/mingo.css", encoding="utf-8").read() + BASE) + make_body("Mingo", mingo_symbol, logo="", word=MINGO_WORD, main_art=BIG_BIRD)
open(repo + "/mingo.html", "w", encoding="utf-8").write(mingo)

# ---------- trellis ----------
lines = ""
for y0 in (10, 24, 38, 52, 66, 80):
    lines += '<path d="M0 %d L64 %d M0 %d L64 %d"/>' % (y0 - 32, y0 + 32, y0 + 32, y0 - 32)
ARCH = "M12 58V30a20 20 0 0 1 40 0v28"
LATTICE = ('<clipPath id="arch"><path d="%sz"/></clipPath>'
  '<g fill="none" stroke="currentColor" stroke-linecap="round">'
  '<g clip-path="url(#arch)" style="stroke-width:var(--sw,2.6)">%s</g>'
  '<path d="%s" style="stroke-width:var(--sw2,3.6)"/><path d="M7 58H57" style="stroke-width:var(--sw2,3.6)"/></g>') % (ARCH, lines, ARCH)
leaf = "M0 0C2-3.3 5.6-3.3 7.8 0C5.6 3.3 2 3.3 0 0Z"
leaves = "".join('<path d="%s" transform="translate(%s %s) rotate(%s)"/>' % (leaf, x, y, a) for x, y, a in
  [(21.6, 52, -155), (26.6, 45.5, -18), (27.6, 38.5, -160), (31.4, 30.5, -22), (35.6, 22.5, -152), (36.6, 15.5, -28), (39.6, 9.6, -62)])
VINE = ('<svg class="art" viewBox="0 0 64 64" aria-hidden="true"><g class="frame"><use href="#mark"/></g>'
  '<path class="stem" d="M22 58C18 48 30 44 28 36C26 28 38 26 36 18C35 14 38 11 40 9" fill="none" stroke-linecap="round"/>'
  '<g class="leaves">%s</g></svg>') % leaves
trellis_symbol = '<symbol id="mark" viewBox="0 0 64 64">%s</symbol>' % LATTICE
open(repo + "/assets/trellis-icon.svg", "w", encoding="utf-8").write(
  '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="10" fill="#1C4530"/><g color="#DCE8CB" transform="translate(6.4 5) scale(.8)">%s</g></svg>\n' % LATTICE)
trellis = head("Trellis", "trellis-icon.svg",
  "https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Instrument+Sans:wght@400..700&display=swap",
  open(sys.argv[2] + "/trellis.css", encoding="utf-8").read() + BASE) + make_body("Trellis", trellis_symbol, VINE)
trellis = rep(trellis, 'work <em>with trellis.</em>', 'work <em>with Trellis.</em>')
open(repo + "/trellis.html", "w", encoding="utf-8").write(trellis)
print("built", len(mingo), len(trellis))

# ---------- carehub ----------
HUBMARK = ('<g fill="none" stroke="currentColor" stroke-linecap="round" stroke-width="4">'
  '<circle cx="16" cy="16" r="6"/><path d="M16 2.5V10M21.2 19L27.7 22.75M10.8 19L4.3 22.75"/></g>')
carehub_symbol = '<symbol id="mark" viewBox="0 0 32 32">%s</symbol>' % HUBMARK
open(repo + "/assets/carehub-icon.svg", "w", encoding="utf-8").write(
  '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#10263B"/><g color="#8FC0F2" transform="translate(3.2 3.6) scale(.8)">%s</g></svg>\n' % HUBMARK)
def box(x, y, w, h, l1, l2=None):
    cx = x + w / 2
    if l2 is None:
        t = '<text class="lbl" x="%g" y="%g">%s</text>' % (cx, y + h / 2 + 4.5, l1)
    else:
        t = '<text class="lbl" x="%g" y="%g">%s</text><text class="lbl" x="%g" y="%g">%s</text>' % (cx, y + h / 2 - 3, l1, cx, y + h / 2 + 13, l2)
    return '<rect class="box" x="%g" y="%g" width="%g" height="%g" rx="7"/>%s' % (x, y, w, h, t)
collars = "".join('<rect class="collar" x="%g" y="%g" width="20" height="7" rx="1.5"/>' % (x, y) for x, y in
  [(190, 60), (190, 118), (190, 215), (56, 295), (190, 295), (324, 295)])
PIPES = ('<svg class="art" viewBox="0 0 400 366" aria-hidden="true">'
  '<g class="pipe"><path d="M200 60V126"/><path d="M200 214V302"/><path d="M66 302V272a10 10 0 0 1 10-10H324a10 10 0 0 1 10 10V302"/></g>'
  + collars +
  box(72, 6, 256, 54, "Medi-Cal managed care plans") +
  '<text class="tag" x="218" y="88">contracting · billing</text><text class="tag" x="218" y="104">data · quality</text>'
  '<circle class="hubring" cx="200" cy="170" r="51"/><circle class="hub" cx="200" cy="170" r="44"/>'
  '<text class="hublbl" x="200" y="175.5">care<tspan>hub</tspan></text>'
  + box(4, 302, 124, 58, "Community", "organizations") + box(138, 302, 124, 58, "Local", "agencies") + box(272, 302, 124, 58, "Community", "providers") +
  '</svg>')
XLATE = '''<table class="xlate">
      <thead><tr><th scope="col">Plan speak</th><th scope="col">Plain speak</th></tr></thead>
      <tbody>
        <tr><th scope="row"><span class="num">01</span>Contracting and network management</th><td>Joining a health plan's network, and staying in good standing.</td></tr>
        <tr><th scope="row"><span class="num">02</span>Payment operations</th><td>Billing the plan correctly for the services you deliver.</td></tr>
        <tr><th scope="row"><span class="num">03</span>Data and reporting</th><td>Getting the plan the records it asks for, in the format it expects.</td></tr>
        <tr><th scope="row"><span class="num">04</span>Performance and quality</th><td>Showing that the work meets the plan's standards.</td></tr>
      </tbody>
    </table>
    '''
cb = make_body("CareHub", carehub_symbol, PIPES, word='<span class="word">care<b>hub</b></span>')
cb = rep(cb, 'work <em>with carehub.</em>', 'work <em>with CareHub.</em>')
cb = rep(cb, '<h1>whole care, for the <br><em>whole community.</em></h1>', '<h1>Managed care, <br><em>translated.</em></h1>')
a, z = cb.index('<div class="four">'), cb.index('<p class="note">')
cb = cb[:a] + XLATE + cb[z:]
carehub = head("CareHub", "carehub-icon.svg",
  "https://fonts.googleapis.com/css2?family=Archivo:wght@400..800&family=IBM+Plex+Mono:wght@400;500&display=swap",
  open(sys.argv[2] + "/carehub.css", encoding="utf-8").read() + BASE) + cb
open(repo + "/carehub.html", "w", encoding="utf-8").write(carehub)
print("built carehub", len(carehub))
