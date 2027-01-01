"""Build trellis.html, carehub.html, maplecal.html and maplemed.html from index.html."""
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

# mingo.html is no longer generated here: since the redesign that follows the
# user's reference site it is a hand-maintained page with its own layout.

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
print("built trellis", len(trellis))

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
# "by maple" endorsement: a divided co-brand next to the wordmark, set in Maple's own mark and ink.
BY = '<span class="endorse"><small>by</small><i class="leaf" aria-hidden="true"></i><b>maple</b></span>'
cb = rep(cb, '<span class="word">care<b>hub</b></span>', '<span class="word">care<b>hub</b></span>' + BY, 2)
cb = rep(cb, 'aria-label="CareHub home"', 'aria-label="CareHub by Maple home"')
cb = rep(cb, 'CareHub · © 2026', 'CareHub by Maple · © 2026')
cb = rep(cb, '<h1>whole care, for the <br><em>whole community.</em></h1>', '<h1>Managed care, <br><em>translated.</em></h1>')
a, z = cb.index('<div class="four">'), cb.index('<p class="note">')
cb = cb[:a] + XLATE + cb[z:]
carehub = head("CareHub by Maple", "carehub-icon.svg",
  "https://fonts.googleapis.com/css2?family=Archivo:wght@400..800&family=IBM+Plex+Mono:wght@400;500&display=swap",
  open(sys.argv[2] + "/carehub.css", encoding="utf-8").read() + BASE) + cb
open(repo + "/carehub.html", "w", encoding="utf-8").write(carehub)
print("built carehub", len(carehub))


# ---------- maplecal: Maple, on a mission to improve Medi-Cal ----------
KEEP = "\n/* Proper nouns keep their capitals inside lowercase headings. */\n.keep{text-transform:none}\n"
mc = src
mc = rep(mc, '<title>Maple — A nonprofit Community Care Hub</title>', '<title>Maple — On a mission to improve Medi-Cal</title>')
mc = rep(mc, 'content="Maple is a nonprofit Community Care Hub. We support community organizations and agencies with the contracting, billing, data, and quality work Medi-Cal managed care plans require."',
  'content="Maple is a nonprofit Community Care Hub on a mission to improve Medi-Cal, by helping the organizations people already trust take part in it."')
mc = rep(mc, '</style>', KEEP + '</style>')
mc = rep(mc, '<h1>whole care, for the <br><em>whole community.</em></h1>', '<h1>on a mission to <br><em>improve <span class="keep">Medi-Cal.</span></em></h1>')
mc = rep(mc, '<p class="lede">We support community organizations and agencies with the contracting, billing, data, and quality work Medi-Cal managed care plans require.</p>',
  '<p class="lede">Medi-Cal works best when the organizations people already trust can take part. Maple is a nonprofit Community Care Hub that supports them with the contracting, billing, data, and quality work managed care plans require.</p>')
mc = rep(mc, '<a class="btn ghost" href="#hub">Why a Community Care Hub?</a>', '<a class="btn ghost" href="#hub">Our approach</a>')
mc = rep(mc, '<a href="#means">Why it matters</a>', '<a href="#means">The gap</a>')
mc = rep(mc, '<a href="#hub">Why a hub</a>', '<a href="#hub">Our approach</a>')
mc = rep(mc, '<h2 class="first">why it <em>matters.</em></h2>', '<h2 class="first">where <span class="keep">Medi-Cal</span> <em>can do better.</em></h2>')
mc = rep(mc, '<h2 class="first">why a community <em>care hub?</em></h2>', '<h2 class="first">our approach: <em>a community care hub.</em></h2>')
mc = rep(mc, '<h2>work <em>with maple.</em></h2>', '<h2>improve <span class="keep">Medi-Cal</span> <em>with maple.</em></h2>')
open(repo + "/maplecal.html", "w", encoding="utf-8").write(mc)
print("built maplecal", len(mc))

# ---------- maplemed: Maple, medicine the way it should be ----------
MED_CSS = KEEP + """
/* maplemed */
.story{list-style:none;margin:34px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:0 36px}
.story li{position:relative;border-top:1px solid rgba(43,24,16,.2);padding:20px 0 0}
.story li::before{content:"";position:absolute;left:0;top:-5px;width:9px;height:9px;border-radius:50%;background:var(--maple)}
.story h3{margin-top:12px;font-size:19px;font-weight:600;line-height:1.25}
.story p{margin-top:8px;font-size:16px;line-height:1.55;color:#44403c}
.story + .lead{margin-top:38px;max-width:30em;color:var(--ink);font-weight:500}
.state{position:relative;overflow:hidden;margin:32px 0 0;background:var(--ink);color:#fff;border-radius:20px;padding:clamp(28px,4.6vw,56px)}
.state .leaf{position:absolute;width:260px;height:260px;right:-50px;top:-60px;opacity:.07;transform:rotate(25deg);background:var(--amber-soft)}
.state p{position:relative;max-width:20em;font-family:'Fraunces',Georgia,serif;font-variation-settings:"opsz" 144;font-weight:500;text-transform:lowercase;font-size:clamp(25px,3.2vw,40px);line-height:1.12;letter-spacing:-.015em}
.state em{font-style:italic;font-weight:700;color:var(--amber-soft)}
.aud h3{margin-top:8px;font-size:17px;font-weight:600;line-height:1.3}
.aud cite{display:block;margin-top:10px;font-style:normal;font-size:12.5px;line-height:1.45;color:var(--quiet)}
.aud cite a{color:var(--quiet)}.aud cite a:hover{color:var(--maple)}
@media (max-width:720px){.story{grid-template-columns:1fr;gap:26px 0}}
"""
md_head = src[:src.index("<body>")]
md_head = rep(md_head, '<title>Maple — A nonprofit Community Care Hub</title>', '<title>Maple — Medicine, the way it should be</title>')
md_head = rep(md_head, 'content="Maple is a nonprofit Community Care Hub. We support community organizations and agencies with the contracting, billing, data, and quality work Medi-Cal managed care plans require."',
  'content="Maple is a practice two physicians built around the medicine they believe in: a physician and a community health worker, caring for people they know."')
md_head = rep(md_head, '</style>', MED_CSS + '</style>')
LOCK = '<span class="leaf" aria-hidden="true"></span><span class="word">maple<sup>™</sup></span>'
md_body = f"""<body>

<header class="top">
  <div class="inner">
    <a class="lockup" href="#top" aria-label="Maple home">{LOCK}</a>
    <nav aria-label="Sections">
      <a href="#story">Our story</a>
      <a href="#practice">The practice</a>
      <a href="#hub">Community Care Hub</a>
    </nav>
    <a class="btn solid" href="#contact">Contact</a>
  </div>
</header>

<main id="top">

<div class="hero">
  <div class="inner">
    <div class="pill"><i aria-hidden="true"></i>Physician-founded nonprofit</div>
    <h1>medicine, <br><em>the way it should be.</em></h1>
    <p class="lede">Maple is a practice two physicians built around the medicine they believe in: a physician and a community health worker, caring for people they know.</p>
    <div class="actions">
      <a class="btn solid" href="mailto:partners@carehub.org">Contact us</a>
      <a class="btn ghost" href="#story">Our story</a>
    </div>
  </div>
</div>

<section id="story" class="warm">
  <div class="inner">
    <h2 class="first">two physicians, <em>one practice.</em></h2>
    <ol class="story">
      <li><div class="num">01</div><h3>They met at UCSF</h3><p>Two physicians met in medical school at UCSF.</p></li>
      <li><div class="num">02</div><h3>They took two paths</h3><p>One went into clinical care. The other went into health care administration.</p></li>
      <li><div class="num">03</div><h3>They built one practice</h3><p>They came back together to build a practice around the medicine, and the practice of medicine, they believe in.</p></li>
    </ol>
    <p class="lead">One knows the exam room. The other knows the system around it. Maple is what they built together.</p>
  </div>
</section>

<section id="practice">
  <div class="inner">
    <div class="eyebrow">The practice</div>
    <h2>the way we want <em>to practice.</em></h2>
    <div class="state"><span class="leaf" aria-hidden="true"></span><p>a return to an older model of care with modern resources, <em>rooted in connection.</em></p></div>
    <div class="trio">
      <div class="aud"><div class="eyebrow">People who know you</div><p>A physician and a community health worker, caring for people they know.</p></div>
      <div class="aud"><div class="eyebrow">The whole person</div><p>“The coordination of health, behavioral health, and social services in a patient-centered manner.”</p><cite>California Department of Health Care Services, <a href="https://www.dhcs.ca.gov/services/whole-person-care-pilots/" target="_blank" rel="noopener">Whole Person Care</a></cite></div>
      <div class="aud"><div class="eyebrow">Between visits</div><p>Support for scheduling, rides to visits, and medication refills, so people stay connected to care.</p></div>
    </div>
  </div>
</section>

<section id="hub" class="tint">
  <div class="inner">
    <div class="eyebrow">Beyond our own practice</div>
    <h2>a nonprofit <em>community care hub.</em></h2>
    <p class="intro">Maple also supports community organizations and agencies with the contracting, billing, data, and quality work <span class="keep">Medi-Cal</span> managed care plans require, so more people get care from organizations they already trust.</p>
  </div>
</section>

</main>

<footer id="contact">
  <span class="leaf mark" aria-hidden="true"></span>
  <div class="inner">
    <h2>work <em>with maple.</em></h2>
    <div class="contact">
      <a class="btn light" href="mailto:partners@carehub.org">partners@carehub.org</a>
      <a class="btn line" href="tel:+16506145651">(650) 614-5651</a>
      <span class="fax">Fax (650) 689-4568</span>
    </div>
    <div class="base">
      <span class="lockup">{LOCK}</span>
      <span class="legal">Maple · © 2026</span>
    </div>
  </div>
</footer>

</body>
</html>
"""
open(repo + "/maplemed.html", "w", encoding="utf-8").write(md_head + md_body)
print("built maplemed", len(md_head + md_body))
