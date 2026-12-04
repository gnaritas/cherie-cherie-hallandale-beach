#!/usr/bin/env python3
"""build_pages.py — Cherie Cherie (Hallandale Beach FL), template v2, card t_ef534271.
Custom identity: "cherry & checker" — a French burger-stand in cream, ink and
cherry red: a two-cherry line mark (the doubled "Cherie"), checkerboard tile
bands (the classic stand floor), gold hairlines, bistro menu cards with dotted
leaders, and a serif display stack. No builder runtime, no third-party JS,
system font stacks only. PRE-OPEN shop: zero photos exist yet, so the design is
typography- and pattern-driven (Brick & Basil 12-04 precedent; photos-first
gallery bar N/A until the shop's own photos land).

Facts ONLY from card t_ef534271 (source per claim):
- Name "Cherie Cherie"; French-inspired burger concept; compact ~5-item menu;
  smash burger; signature "Cherie burger" inspired by French burger styles,
  served cut in half with sauce and fries; chicken katsu burger; final two
  items being finalized; in-house "Cherie cream soda" comparable to a dirty
  Shirley / Shirley Temple style soda; compact, fast service, classic
  burger-stand feel — Business Debut article (2026-12-04), card body.
- Address 645 W Hallandale Beach Blvd Suite 104, Hallandale Beach, FL 33009 —
  BD article + its Google Maps link; re-resolved 2026-12-04.
- Owner: restaurateur Isaac Babaev; created the Otoro brand in NYC, moved it
  to Miami Beach; currently also opening Nawa (Asian gastropub, Hallandale
  Beach) — BD article.
- Opening: targeting early January 2027 — BD article + card.
- Operator email otoromiamib@gmail.com — self-published on otoromiami.com
  (homepage + /contact, curl 200 2026-12-04); sister-shop route per card.
- Geo 25.9846971, -80.1557513 — Google Maps embed blob for the exact address
  string (fetched 2026-12-04, code 200, 2329B).
NO hours, phone, or prices published anywhere for the shop — the site prints
none, never guesses ("not yet published" framing per Nawa precedent).

No-site evidence at dispatch 2026-12-04 (card + worker re-verify): only
cheriecherie.com resolves (HugeDomains broker for-sale lander, NS
forsale.hugedomainsdns.com, Cloudflare 403 challenge); .net/.org/.shop/.co/.us
+ cherycherie.{com,net} = no A, no NS; brand SERP restaurant-free; no GBP
place card yet (pre-open); no social handles printed anywhere.

Built 2026-12-04. <!-- BUILT-2026-12-04 --> marker per ruling uid 3034."""
import os, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(HERE, "public")
ORIGIN = "https://cherie-cherie-hallandale-beach-demo.up.railway.app"

SITE = "Cherie Cherie"
CITY = "Hallandale Beach, Florida"
OG_URL = ORIGIN + "/og.png"
LAT, LON = 25.9846971, -80.1557513
ADDR1 = "645 W Hallandale Beach Blvd, Suite 104"
ADDR_FULL = "645 W Hallandale Beach Blvd, Suite 104, Hallandale Beach, FL 33009"
MAPQ = "https://www.google.com/maps?q=645+W+Hallandale+Beach+Blvd,+Suite+104,+Hallandale+Beach,+FL+33009&output=embed"
EMAIL = "otoromiamib@gmail.com"
BUILT = "2026-12-04"

def esc(s):
    return html.escape(str(s), quote=True)

# ---------------- cherry mark (shared geometry with make_og.py + favicon) ----------------
# Two cherries on crossed stems with a leaf — "cherie, cherie". Strokes only,
# currentColor, so it inherits ink/cherry/cream per context.
CHERRY_MARK = (
    '<svg class="mark" viewBox="0 0 48 52" width="30" height="33" aria-hidden="true" focusable="false">'
    '<path d="M24 5 C 21 13, 15 19, 13.6 29.5" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round"/>'
    '<path d="M24 5 C 28 12, 32.5 20, 33.8 31" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round"/>'
    '<path d="M24 5 C 27.5 2.6, 31.5 2.2, 34.5 3.4 C 33.4 6.6, 30.4 8.6, 26.8 8.4 Z" fill="currentColor" opacity=".9"/>'
    '<circle cx="13" cy="38.5" r="7.6" fill="none" stroke="currentColor" stroke-width="2.3"/>'
    '<circle cx="34.2" cy="40" r="7.6" fill="none" stroke="currentColor" stroke-width="2.3"/>'
    '<path d="M9.6 35.4 a 4.6 4.6 0 0 1 3.2 -2.6 M30.9 36.9 a 4.6 4.6 0 0 1 3.2 -2.6" fill="none" stroke="currentColor" stroke-width="1.4" opacity=".65" stroke-linecap="round"/>'
    '</svg>')

FAVICON = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 52">'
    '<rect width="48" height="52" rx="10" fill="#FAF4E8"/>'
    '<g stroke="#A81E28" stroke-width="2.4" fill="none" stroke-linecap="round">'
    '<path d="M24 6 C 21 13.5, 15.5 19, 14.2 28.8"/>'
    '<path d="M24 6 C 27.8 12.6, 32 20, 33.2 30.2"/>'
    '<circle cx="13.6" cy="37.6" r="7.2"/>'
    '<circle cx="34" cy="39" r="7.2"/></g>'
    '<path d="M24 6 C 27.3 3.8, 31 3.4, 33.8 4.5 C 32.8 7.5, 30 9.3, 26.6 9.1 Z" fill="#A81E28"/>'
    '</svg>')

# Checkerboard floor band — the classic stand tile, CSS-only (repeating-conic).
CHECKER_CSS = "checker{height:14px;background:repeating-conic-gradient(#26191B 0% 25%, #FAF4E8 0% 50%) 0 0/14px 14px;opacity:.9}"

NAV = [
    ("/menu", "Menu"),
    ("/cherie-burger-hallandale-beach", "The Cherie Burger"),
    ("/story", "Story"),
    ("/contact", "Visit"),
]

def head(title, desc, path, jsonld=None):
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">' + json.dumps(jsonld, separators=(",", ":")) + "</script>"
    return f'''<!DOCTYPE html>
<!-- BUILT-{BUILT} -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{ORIGIN}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(SITE)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{ORIGIN}{path}">
<meta property="og:image" content="{OG_URL}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="stylesheet" href="/style.css">
{ld}
</head>'''

def navhtml(active=None):
    items = []
    for href, label in NAV:
        cls = ' class="on"' if href == active else ""
        items.append(f'<a href="{href}"{cls}>{esc(label)}</a>')
    return (
        '<a class="skip" href="#main">Skip to content</a>'
        '<header class="top">'
        '<div class="strip"><span>Opening early January 2027 in Hallandale Beach</span> · '
        '<a href="/contact">Plan a visit</a></div>'
        '<nav class="nav" aria-label="Main">'
        f'<a class="brand" href="/">{CHERRY_MARK}<span>Cherie Cherie</span></a>'
        '<div class="links">' + "".join(items) + "</div>"
        "</nav></header>")

def footer():
    return (
        '<div class="checker" aria-hidden="true"></div>'
        '<footer class="foot"><div class="fin">'
        f'<p class="fname">{CHERRY_MARK}<span>{esc(SITE)}</span></p>'
        f'<p class="ftag">French-inspired burgers — a compact menu, fast service, and the feel of a classic burger stand.</p>'
        f'<p class="faddr">{esc(ADDR_FULL)}</p>'
        '<p class="fopen">Opening early January 2027 · Hours and phone not yet published</p>'
        f'<p class="fcontact"><a href="/contact">Write to the team</a> · <a href="mailto:{esc(EMAIL)}">{esc(EMAIL)}</a></p>'
        '<p class="fsmall"><a href="/privacy">Privacy</a> · © 2026 Cherie Cherie</p>'
        "</div></footer>")

def crumbs(trail):
    lis = "".join(f'<li><a href="{esc(h)}">{esc(t)}</a></li>' if h else f'<li aria-current="page">{esc(t)}</li>' for h, t in trail)
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{lis}</ol></nav>'

def breadld(trail):
    return {"@type": "BreadcrumbList", "@id": ORIGIN + "#bread",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t, **({"item": ORIGIN + h} if h else {})} for i, (h, t) in enumerate(trail)]}

MENU_ITEMS = [
    ("cherie-burger", "The Cherie Burger", "The signature — French burger styles, served cut in half with sauce and fries."),
    ("smash-burger", "Smash Burger", "A smash burger, straight out of the classic stand playbook."),
    ("katsu-burger", "Chicken Katsu Burger", "The line-up's chicken option: a chicken katsu burger."),
    ("cream-soda", "Cherie Cream Soda", "In-house, in the dirty-Shirley / Shirley Temple style the concept points to."),
]

def menu_cards(detail=True):
    out = []
    for slug, name, desc in MENU_ITEMS:
        href = ""
        if detail:
            if slug == "cherie-burger":
                href = "/cherie-burger-hallandale-beach"
            elif slug in ("smash-burger", "katsu-burger"):
                href = "/smash-burgers-hallandale-beach"
        link = f'<a class="mcard" href="{href}">' if href else '<div class="mcard">'
        out.append(link + f'<p class="mname">{esc(name)}</p><p class="mdesc">{esc(desc)}</p>' + ("</a>" if href else "</div>"))
    return "".join(out)

PAGES = {}

# ---------------- HOME ----------------
home_jsonld = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebSite", "@id": ORIGIN + "/#website", "url": ORIGIN + "/", "name": SITE,
     "publisher": {"@id": ORIGIN + "/#restaurant"}, "inLanguage": "en"},
    {"@type": "Restaurant", "@id": ORIGIN + "/#restaurant", "name": SITE,
     "description": "French-inspired burger concept with a compact ~5-item menu, fast service, and a classic burger-stand feel. Opening early January 2027 in Hallandale Beach, Florida.",
     "url": ORIGIN + "/", "image": OG_URL, "email": EMAIL,
     "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Hallandale Beach",
                 "addressRegion": "FL", "postalCode": "33009", "addressCountry": "US"},
     "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LON},
     "servesCuisine": ["French"]},
]}
PAGES["/index.html"] = head(
    "Cherie Cherie — French-Inspired Burgers in Hallandale Beach FL",
    "Cherie Cherie: a French-inspired burger concept with a compact ~5-item menu and classic burger-stand speed. Opening early January 2027 at 645 W Hallandale Beach Blvd, Suite 104, Hallandale Beach FL.",
    "/", home_jsonld) + f"""
<body>
{navhtml("/")}
<main id="main">
<section class="hero">
  <p class="kick">French-inspired burgers</p>
  <h1>Cherie<span class="amp"> Cherie</span></h1>
  <p class="sub">A compact menu, fast service, and the feel of a classic burger stand — with a French accent. Opening early January 2027 in Hallandale Beach.</p>
  <p class="ctas"><a class="btn" href="/menu">See the menu</a><a class="btn ghost" href="/contact">Plan a visit</a></p>
</section>
<div class="checker" aria-hidden="true"></div>
<section class="band">
  <h2>On the board</h2>
  <p class="lede">Five items. That's the plan — two are still being finalized. Here is everything published so far.</p>
  <div class="grid">{menu_cards()}</div>
  <p class="note">The final two items are being finalized; the menu stays at about five.</p>
</section>
<section class="band alt">
  <h2>The idea</h2>
  <p>Cherie Cherie is a French-inspired burger concept: compact, focused on fast service, and built to feel like a classic burger stand. The menu stays small on purpose — around five items — from a signature Cherie burger in the French style to an in-house cream soda.</p>
</section>
<section class="band">
  <h2>Find us</h2>
  <div class="visit">
    <div class="vcard">
      <p class="vname">{esc(SITE)}</p>
      <p class="vaddr">{esc(ADDR_FULL)}</p>
      <p class="vopen">Opening early January 2027<br>Hours and phone not yet published</p>
      <p class="vcta"><a class="btn" href="/contact">Write to the team</a></p>
    </div>
    <div class="vmap"><iframe src="{MAPQ}" title="Map: Cherie Cherie, {esc(ADDR_FULL)}" loading="eager" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
  </div>
</section>
</main>
{footer()}
</body></html>"""

# ---------------- MENU ----------------
menu_jsonld = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebPage", "@id": ORIGIN + "/menu#webpage", "url": ORIGIN + "/menu",
     "name": "Menu — Cherie Cherie", "description": "The Cherie Cherie menu: smash burger, signature Cherie burger, chicken katsu burger, in-house Cherie cream soda — two more items being finalized.",
     "isPartOf": {"@id": ORIGIN + "/#website"}, "about": {"@id": ORIGIN + "/#restaurant"}},
    {"@type": "Menu", "@id": ORIGIN + "/menu#menu", "name": "Cherie Cherie menu",
     "hasMenuSection": {"@type": "MenuSection", "name": "The board (opening January 2027)",
       "hasMenuItem": [{"@type": "MenuItem", "name": n, "description": d} for _, n, d in MENU_ITEMS]}},
    breadld([("/", "Home"), (None, "Menu")]),
]}
PAGES["/menu.html"] = head(
    "Menu — Cherie Cherie, Hallandale Beach FL",
    "The Cherie Cherie menu: a smash burger, the signature Cherie burger cut in half with sauce and fries, a chicken katsu burger, and an in-house dirty-Shirley-style cream soda. Two more items being finalized.",
    "/menu", menu_jsonld) + f"""
<body>
{navhtml("/menu")}
<main id="main">
{crumbs([("/", "Home"), (None, "Menu")])}
<section class="band">
  <h1 class="pt">The menu</h1>
  <p class="lede">About five items, and that's the point. Everything published so far — the final two are being finalized.</p>
  <ol class="mlist">
    <li><span class="mno">01</span><div><p class="mname"><a href="/cherie-burger-hallandale-beach">The Cherie Burger</a> <em class="sig">signature</em></p><p class="mdesc">French burger styles, served cut in half with sauce and fries.</p></div></li>
    <li><span class="mno">02</span><div><p class="mname"><a href="/smash-burgers-hallandale-beach">Smash Burger</a></p><p class="mdesc">A smash burger, straight out of the classic stand playbook.</p></div></li>
    <li><span class="mno">03</span><div><p class="mname"><a href="/smash-burgers-hallandale-beach">Chicken Katsu Burger</a></p><p class="mdesc">The line-up's chicken option: a chicken katsu burger.</p></div></li>
    <li><span class="mno">04</span><div><p class="mname">Cherie Cream Soda</p><p class="mdesc">In-house, in the dirty-Shirley / Shirley Temple style the concept points to.</p></div></li>
    <li class="pend"><span class="mno">05</span><div><p class="mname">Two more items</p><p class="mdesc">Being finalized — the menu stays at about five.</p></div></li>
  </ol>
  <p class="note">Prices and hours are not published yet — they land with the opening announcement.</p>
  <p class="ctas"><a class="btn" href="/contact">Write to the team</a></p>
</section>
</main>
{footer()}
</body></html>"""

# ---------------- CHERIE BURGER DETAIL ----------------
cb_jsonld = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebPage", "@id": ORIGIN + "/cherie-burger-hallandale-beach#webpage",
     "url": ORIGIN + "/cherie-burger-hallandale-beach", "name": "The Cherie Burger — Cherie Cherie",
     "description": "The signature Cherie Burger: French burger styles, served cut in half with sauce and fries, at the Cherie Cherie burger stand opening January 2027 in Hallandale Beach FL.",
     "isPartOf": {"@id": ORIGIN + "/#website"}, "about": {"@id": ORIGIN + "/#restaurant"}},
    {"@type": "FAQPage", "@id": ORIGIN + "/cherie-burger-hallandale-beach#faq", "mainEntity": [
        {"@type": "Question", "name": "What is the Cherie Burger?", "acceptedAnswer": {"@type": "Answer", "text": "The signature of the Cherie Cherie line-up: a burger inspired by French burger styles, served cut in half with sauce and fries."}},
        {"@type": "Question", "name": "When does Cherie Cherie open?", "acceptedAnswer": {"@type": "Answer", "text": "Cherie Cherie is targeting an early January 2027 opening in Hallandale Beach, Florida."}},
        {"@type": "Question", "name": "Where is Cherie Cherie?", "acceptedAnswer": {"@type": "Answer", "text": "645 W Hallandale Beach Blvd, Suite 104, Hallandale Beach, FL 33009."}},
        {"@type": "Question", "name": "What else is on the menu?", "acceptedAnswer": {"@type": "Answer", "text": "A compact menu of about five items: a smash burger, the signature Cherie Burger, a chicken katsu burger, an in-house Cherie cream soda, and two items being finalized."}},
    ]},
    breadld([("/", "Home"), ("/menu", "Menu"), (None, "The Cherie Burger")]),
]}
PAGES["/cherie-burger-hallandale-beach.html"] = head(
    "The Cherie Burger — Cherie Cherie, Hallandale Beach FL",
    "The signature Cherie Burger: French burger styles, served cut in half with sauce and fries. One of four named items on the compact Cherie Cherie menu, opening January 2027 in Hallandale Beach.",
    "/cherie-burger-hallandale-beach", cb_jsonld) + f"""
<body>
{navhtml("/cherie-burger-hallandale-beach")}
<main id="main">
{crumbs([("/", "Home"), ("/menu", "Menu"), (None, "The Cherie Burger")])}
<section class="band">
  <p class="kick">The signature</p>
  <h1 class="pt">The Cherie Burger</h1>
  <p class="lede">The burger the room is built around.</p>
  <p>The Cherie Burger takes its cue from French burger styles and arrives cut in half, with sauce and fries — a stand-up plate you can actually finish at the counter. It anchors a menu that stays deliberately small: about five items, fast service, the feel of a classic burger stand with a French accent.</p>
  <div class="grid two">{menu_cards(detail=False)}</div>
  <p class="ctas"><a class="btn" href="/menu">Full menu</a><a class="btn ghost" href="/contact">Plan a visit</a></p>
</section>
</main>
{footer()}
</body></html>"""

# ---------------- SMASH & KATSU DETAIL ----------------
sk_jsonld = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebPage", "@id": ORIGIN + "/smash-burgers-hallandale-beach#webpage",
     "url": ORIGIN + "/smash-burgers-hallandale-beach", "name": "Smash & Katsu Burgers — Cherie Cherie, Hallandale Beach FL",
     "description": "The smash burger and the chicken katsu burger: two of the named items on the compact Cherie Cherie menu, opening January 2027 in Hallandale Beach FL.",
     "isPartOf": {"@id": ORIGIN + "/#website"}, "about": {"@id": ORIGIN + "/#restaurant"}},
    {"@type": "FAQPage", "@id": ORIGIN + "/smash-burgers-hallandale-beach#faq", "mainEntity": [
        {"@type": "Question", "name": "What burgers are on the Cherie Cherie menu?", "acceptedAnswer": {"@type": "Answer", "text": "A smash burger, the signature Cherie Burger in French burger styles, and a chicken katsu burger are named so far; two more items are being finalized."}},
        {"@type": "Question", "name": "When does Cherie Cherie open?", "acceptedAnswer": {"@type": "Answer", "text": "Cherie Cherie is targeting an early January 2027 opening in Hallandale Beach, Florida."}},
        {"@type": "Question", "name": "Where is Cherie Cherie?", "acceptedAnswer": {"@type": "Answer", "text": "645 W Hallandale Beach Blvd, Suite 104, Hallandale Beach, FL 33009."}},
    ]},
    breadld([("/", "Home"), ("/menu", "Menu"), (None, "Smash & Katsu")]),
]}
PAGES["/smash-burgers-hallandale-beach.html"] = head(
    "Smash & Katsu Burgers — Cherie Cherie, Hallandale Beach FL",
    "Smash burger and chicken katsu burger: two of the named items on the compact ~5-item Cherie Cherie menu. Opening early January 2027 at 645 W Hallandale Beach Blvd, Hallandale Beach FL.",
    "/smash-burgers-hallandale-beach", sk_jsonld) + f"""
<body>
{navhtml("/smash-burgers-hallandale-beach")}
<main id="main">
{crumbs([("/", "Home"), ("/menu", "Menu"), (None, "Smash & Katsu")])}
<section class="band">
  <p class="kick">From the board</p>
  <h1 class="pt">Smash &amp; Katsu</h1>
  <p class="lede">Two of the named burgers — the stand classics and the crossover.</p>
  <p><strong>Smash Burger.</strong> The burger-stand order done the stand way: fast, compact, and built for the counter. <strong>Chicken Katsu Burger.</strong> The line-up's chicken option — katsu format, burger-stand speed.</p>
  <p>Between them, the signature Cherie Burger, an in-house cream soda, and two items still being finalized, the menu stays at about five. No sprawling list — a short board and a fast line.</p>
  <div class="grid two">{menu_cards(detail=False)}</div>
  <p class="ctas"><a class="btn" href="/menu">Full menu</a><a class="btn ghost" href="/contact">Plan a visit</a></p>
</section>
</main>
{footer()}
</body></html>"""

# ---------------- STORY ----------------
story_jsonld = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebPage", "@id": ORIGIN + "/story#webpage", "url": ORIGIN + "/story",
     "name": "Story — Cherie Cherie", "description": "The story of Cherie Cherie: a French-inspired burger concept from restaurateur Isaac Babaev, creator of the Otoro brand, opening early January 2027 in Hallandale Beach.",
     "isPartOf": {"@id": ORIGIN + "/#website"}, "about": {"@id": ORIGIN + "/#restaurant"}},
    breadld([("/", "Home"), (None, "Story")]),
]}
PAGES["/story.html"] = head(
    "Story — Cherie Cherie, Hallandale Beach FL",
    "Cherie Cherie: a French-inspired burger concept from restaurateur Isaac Babaev — creator of the Otoro brand in New York City and Miami Beach. Opening early January 2027 in Hallandale Beach.",
    "/story", story_jsonld) + f"""
<body>
{navhtml("/story")}
<main id="main">
{crumbs([("/", "Home"), (None, "Story")])}
<section class="band">
  <h1 class="pt">The story so far</h1>
  <p class="lede">A burger stand with a French accent, from a restaurateur who builds small rooms with long memories.</p>
  <p>Cherie Cherie is a French-inspired burger concept: a compact menu of about five items, fast service, and the feel of a classic burger stand. The signature is the Cherie Burger — French burger styles, served cut in half with sauce and fries — backed by a smash burger, a chicken katsu burger, and an in-house cream soda in the dirty-Shirley style.</p>
  <p>The mind behind it is restaurateur Isaac Babaev, who created the Otoro restaurant brand in New York City and later moved the business to Miami Beach. He is also opening Nawa, an Asian-inspired gastropub, in Hallandale Beach. Cherie Cherie brings the third seat to that stretch of Hallandale Beach Boulevard.</p>
  <p class="note">Opening: targeting early January 2027 — {esc(ADDR_FULL)}. Hours and phone will be published with the opening announcement.</p>
  <p class="ctas"><a class="btn" href="/menu">See the menu</a><a class="btn ghost" href="/contact">Write to the team</a></p>
</section>
</main>
{footer()}
</body></html>"""

# ---------------- CONTACT ----------------
contact_jsonld = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebPage", "@id": ORIGIN + "/contact#webpage", "url": ORIGIN + "/contact",
     "name": "Visit & Contact — Cherie Cherie", "description": "Visit Cherie Cherie at 645 W Hallandale Beach Blvd, Suite 104, Hallandale Beach FL 33009 — opening early January 2027. Contact form and published team email.",
     "isPartOf": {"@id": ORIGIN + "/#website"}, "about": {"@id": ORIGIN + "/#restaurant"}},
    breadld([("/", "Home"), (None, "Visit")]),
]}
PAGES["/contact.html"] = head(
    "Visit & Contact — Cherie Cherie, Hallandale Beach FL",
    "Cherie Cherie opens early January 2027 at 645 W Hallandale Beach Blvd, Suite 104, Hallandale Beach FL 33009. Send a note through the contact form or email the team.",
    "/contact", contact_jsonld) + f"""
<body>
{navhtml("/contact")}
<main id="main">
{crumbs([("/", "Home"), (None, "Visit")])}
<section class="band">
  <h1 class="pt">Visit &amp; contact</h1>
  <p class="lede">Opening early January 2027. The counter isn't open yet — the inbox is.</p>
  <div class="visit">
    <div class="vcard">
      <p class="vname">{esc(SITE)}</p>
      <p class="vaddr">{esc(ADDR_FULL)}</p>
      <p class="vopen">Opening early January 2027<br>Hours and phone not yet published</p>
      <p class="vmail"><a href="mailto:{esc(EMAIL)}">{esc(EMAIL)}</a><br><span class="fsmall">the contact self-published by the Otoro kitchens — the team behind Cherie Cherie</span></p>
    </div>
    <div class="vmap"><iframe src="{MAPQ}" title="Map: Cherie Cherie, {esc(ADDR_FULL)}" loading="eager" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
  </div>
  <form class="cform" method="post" action="/contact">
    <h2>Write to the team</h2>
    <label>Name<input name="name" required maxlength="120" autocomplete="name"></label>
    <label>Phone (optional)<input name="phone" type="tel" maxlength="40" autocomplete="tel"></label>
    <label>Email (optional)<input name="email" type="email" maxlength="160" autocomplete="email"></label>
    <label>Message<textarea name="message" required maxlength="2000" rows="5"></textarea></label>
    <button class="btn" type="submit">Send message</button>
  </form>
</section>
</main>
{footer()}
</body></html>"""

# ---------------- PRIVACY ----------------
privacy_jsonld = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebPage", "@id": ORIGIN + "/privacy#webpage", "url": ORIGIN + "/privacy",
     "name": "Privacy — Cherie Cherie", "description": "Privacy notice for the Cherie Cherie website: the contact form sends your name, email, optional phone and message to the team behind Cherie Cherie. No cookies, no analytics scripts.",
     "inLanguage": "en", "isPartOf": {"@id": ORIGIN + "/#website"}, "about": {"@id": ORIGIN + "/#restaurant"}},
    breadld([("/", "Home"), (None, "Privacy")]),
]}
PAGES["/privacy.html"] = head(
    "Privacy — Cherie Cherie, Hallandale Beach FL",
    "Privacy notice for the Cherie Cherie website: the contact form sends your name, email, optional phone and message to the team behind Cherie Cherie. No cookies, no analytics scripts.",
    "/privacy", privacy_jsonld) + f"""
<body>
{navhtml("/privacy")}
<main id="main">
{crumbs([("/", "Home"), (None, "Privacy")])}
<section class="band">
  <h1 class="pt">Privacy</h1>
  <h2 class="ph">The contact form</h2>
  <p>If you use the contact form, the name, phone number, email address and message you type are sent to the team behind Cherie Cherie and kept in their mailbox. Phone and email are optional; the form needs a name and a message. Nothing else is collected, and the form is never used for anything other than answering you.</p>
  <h2 class="ph">What this site does NOT do</h2>
  <p>No cookies. No analytics scripts. No third-party trackers and no social-media buttons. The page you are reading is plain HTML and CSS.</p>
  <h2 class="ph">The little pixel</h2>
  <p>Links sent by email carry a tiny transparent image that counts a visit when the link is opened. It stores nothing on your device and identifies nobody — it is a tally mark, not a tracker.</p>
  <p class="note">Questions about this notice? <a href="/contact">Write to the team</a>.</p>
</section>
</main>
{footer()}
</body></html>"""

# ---------------- 404 ----------------
PAGES["/404.html"] = head(
    "Page not found — Cherie Cherie, Hallandale Beach FL",
    "That page isn't on the menu. The front page, menu, story and contact page of the Cherie Cherie website are all still here.",
    "/404", {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": ORIGIN + "/404#webpage", "url": ORIGIN + "/404", "name": "Page not found — Cherie Cherie",
         "isPartOf": {"@id": ORIGIN + "/#website"}},
        breadld([("/", "Home"), (None, "404")]),
    ]}) + f"""
<body>
{navhtml()}
<main id="main">
<section class="band">
  <p class="kick">404</p>
  <h1 class="pt">That page isn't on the menu</h1>
  <p>The page you asked for is not here. The front page, the menu, the story and the contact page all still are.</p>
  <p class="ctas"><a class="btn" href="/">Front page</a><a class="btn ghost" href="/contact">Contact</a></p>
</section>
</main>
{footer()}
</body></html>"""

# ---------------- THANKS ----------------
PAGES["/thanks.html"] = head(
    "Message sent — thank you — Cherie Cherie",
    "Your message is on its way to the team behind Cherie Cherie. For anything about the opening, the front page and the menu carry everything published so far.",
    "/thanks", {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": ORIGIN + "/thanks#webpage", "url": ORIGIN + "/thanks", "name": "Message sent — thank you",
         "isPartOf": {"@id": ORIGIN + "/#website"}},
        breadld([("/", "Home"), (None, "Thanks")]),
    ]}) + f"""
<body>
{navhtml()}
<main id="main">
<section class="band">
  <p class="kick">Sent</p>
  <h1 class="pt">Your message is on its way</h1>
  <p>The team behind Cherie Cherie has your note. For anything about the opening, the front page and the menu page carry everything published so far.</p>
  <p class="ctas"><a class="btn" href="/">Back to the front page</a></p>
</section>
</main>
{footer()}
</body></html>"""

# ---------------- STYLE ----------------
STYLE = f"""/* Cherie Cherie — cherry & checker. Built {BUILT}, card t_ef534271. */
:root {{
  --cream:#FAF4E8; --cream2:#F3EAD6; --ink:#26191B; --ink2:#4A3A3B;
  --cherry:#A81E28; --cherry-d:#7E161F; --wine:#561D26; --gold:#C09643;
}}
* {{ box-sizing:border-box; }}
html {{ scroll-behavior:smooth; }}
body {{ margin:0; background:var(--cream); color:var(--ink);
  font:17px/1.6 system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif; }}
h1,h2,.fname,.mname {{ font-family:Georgia,'Iowan Old Style','Palatino Linotype','Times New Roman',serif; }}
a {{ color:var(--cherry); }}
a:hover {{ color:var(--cherry-d); }}
.skip {{ position:absolute; left:-9999px; }}
.skip:focus {{ left:12px; top:12px; z-index:99; background:var(--ink); color:var(--cream); padding:8px 14px; border-radius:8px; }}
.top {{ position:sticky; top:0; z-index:50; background:var(--cream); border-bottom:1px solid rgba(38,25,27,.14); }}
.strip {{ background:var(--wine); color:var(--cream); text-align:center; font-size:13.5px; letter-spacing:.04em; padding:7px 12px; }}
.strip a {{ color:var(--cream); font-weight:600; text-decoration:none; border-bottom:1px solid rgba(250,244,232,.5); }}
.nav {{ max-width:1060px; margin:0 auto; padding:14px 20px; display:flex; flex-wrap:wrap; gap:10px 22px; align-items:center; justify-content:space-between; }}
.brand {{ display:inline-flex; align-items:center; gap:10px; text-decoration:none; color:var(--ink);
  font-family:Georgia,'Iowan Old Style',serif; font-size:24px; font-weight:700; letter-spacing:.01em; }}
.brand .mark {{ color:var(--cherry); }}
.links {{ display:flex; flex-wrap:wrap; gap:4px 18px; }}
.links a {{ text-decoration:none; color:var(--ink2); font-size:15px; padding:6px 2px; border-bottom:2px solid transparent; }}
.links a:hover {{ color:var(--cherry); }}
.links a.on {{ color:var(--cherry); border-bottom-color:var(--cherry); font-weight:600; }}
.checker {{ height:14px; background:repeating-conic-gradient(#26191B 0% 25%, #FAF4E8 0% 50%) 0 0/14px 14px; opacity:.9; }}
main {{ display:block; }}
.band {{ max-width:1060px; margin:0 auto; padding:52px 20px; }}
.band.alt {{ background:var(--cream2); max-width:none; }}
.band.alt > * {{ max-width:1060px; margin-left:auto; margin-right:auto; }}
.hero {{ max-width:1060px; margin:0 auto; padding:74px 20px 58px; text-align:center; }}
.kick {{ text-transform:uppercase; letter-spacing:.24em; font-size:13px; color:var(--cherry); font-weight:700; margin:0 0 14px; }}
.hero h1 {{ font-size:clamp(52px,9vw,96px); line-height:.98; margin:0 0 18px; color:var(--ink); }}
.hero h1 .amp {{ color:var(--cherry); }}
.sub {{ max-width:640px; margin:0 auto 26px; color:var(--ink2); font-size:19px; }}
.ctas {{ display:flex; gap:12px; flex-wrap:wrap; justify-content:center; margin:26px 0 0; }}
.btn {{ display:inline-block; background:var(--cherry); color:var(--cream); text-decoration:none; font-weight:600;
  padding:12px 22px; border-radius:999px; border:2px solid var(--cherry); }}
.btn:hover {{ background:var(--cherry-d); border-color:var(--cherry-d); color:var(--cream); }}
.btn.ghost {{ background:transparent; color:var(--cherry); }}
.btn.ghost:hover {{ background:var(--cherry); color:var(--cream); }}
h2 {{ font-size:34px; margin:0 0 10px; }}
.pt {{ font-size:clamp(38px,6vw,56px); margin:0 0 8px; line-height:1.05; }}
.ph {{ font-size:22px; margin:30px 0 6px; }}
.lede {{ color:var(--ink2); font-size:19px; max-width:720px; margin:0 0 26px; }}
.note {{ color:var(--ink2); font-size:15px; border-left:3px solid var(--gold); padding-left:12px; margin:22px 0 0; }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(230px,1fr)); gap:14px; }}
.mcard {{ display:block; background:#FFFDF7; border:1px solid rgba(38,25,27,.16); border-radius:14px; padding:18px 18px 16px;
  text-decoration:none; color:var(--ink); box-shadow:0 1px 0 rgba(38,25,27,.08); }}
a.mcard:hover {{ border-color:var(--cherry); color:var(--ink); }}
.mname {{ font-size:20px; font-weight:700; margin:0 0 6px; }}
.mname .sig {{ color:var(--cherry); font-size:12px; letter-spacing:.14em; text-transform:uppercase; font-style:normal; vertical-align:2px; }}
.mdesc {{ font-size:15px; color:var(--ink2); margin:0; }}
.mlist {{ list-style:none; margin:0; padding:0; max-width:760px; }}
.mlist li {{ display:flex; gap:16px; padding:18px 4px; border-bottom:1px dashed rgba(38,25,27,.28); }}
.mlist li.pend .mname {{ color:var(--ink2); font-style:italic; }}
.mno {{ font-family:Georgia,serif; color:var(--gold); font-size:15px; padding-top:3px; min-width:30px; }}
.mlist .mname {{ margin:0 0 4px; font-size:21px; }}
.mlist .mname a {{ color:var(--ink); text-decoration:none; border-bottom:1px solid rgba(168,30,40,.4); }}
.mlist .mname a:hover {{ color:var(--cherry); }}
.visit {{ display:grid; grid-template-columns:minmax(260px,380px) 1fr; gap:18px; align-items:stretch; }}
.vcard {{ background:var(--wine); color:var(--cream); border-radius:16px; padding:26px 24px; }}
.vname {{ font-family:Georgia,serif; font-size:26px; font-weight:700; margin:0 0 10px; }}
.vaddr {{ margin:0 0 14px; font-size:16px; line-height:1.5; }}
.vopen {{ margin:0 0 16px; font-size:14.5px; color:#E9D9C4; }}
.vcta {{ margin:0; }}
.vcard .btn {{ background:var(--cream); color:var(--wine); border-color:var(--cream); }}
.vcard .btn:hover {{ background:#fff; color:var(--wine); }}
.vmail {{ margin:0; font-size:15px; }}
.vmail a {{ color:var(--cream); }}
.vmap {{ border-radius:16px; overflow:hidden; border:1px solid rgba(38,25,27,.16); min-height:320px; background:var(--cream2); }}
.vmap iframe {{ width:100%; height:100%; min-height:320px; border:0; display:block; }}
.cform {{ max-width:560px; margin:44px auto 0; background:#FFFDF7; border:1px solid rgba(38,25,27,.16); border-radius:16px; padding:26px 24px; }}
.cform h2 {{ font-size:26px; margin:0 0 16px; }}
.cform label {{ display:block; font-size:14px; font-weight:600; color:var(--ink2); margin:0 0 14px; }}
.cform input,.cform textarea {{ display:block; width:100%; margin-top:6px; padding:11px 12px; font:inherit; color:var(--ink);
  background:var(--cream); border:1px solid rgba(38,25,27,.25); border-radius:10px; }}
.cform input:focus,.cform textarea:focus {{ outline:2px solid var(--cherry); border-color:var(--cherry); }}
.cform .btn {{ border:0; cursor:pointer; font:inherit; }}
.crumbs {{ max-width:1060px; margin:0 auto; padding:18px 20px 0; }}
.crumbs ol {{ list-style:none; display:flex; gap:8px; flex-wrap:wrap; margin:0; padding:0; font-size:13.5px; color:var(--ink2); }}
.crumbs li+li::before {{ content:"·"; margin-right:8px; color:var(--gold); }}
.crumbs a {{ color:var(--ink2); text-decoration:none; }}
.crumbs a:hover {{ color:var(--cherry); }}
.foot {{ background:var(--ink); color:var(--cream); }}
.fin {{ max-width:1060px; margin:0 auto; padding:44px 20px 38px; text-align:center; }}
.fname {{ display:flex; gap:10px; align-items:center; justify-content:center; font-size:26px; font-weight:700; margin:0 0 10px; }}
.fname .mark {{ color:var(--cherry); }}
.ftag {{ max-width:560px; margin:0 auto 16px; color:#D8C9B4; font-size:15px; }}
.faddr {{ margin:0 0 6px; font-size:15.5px; }}
.fopen {{ margin:0 0 14px; font-size:13.5px; color:#B7A48E; }}
.fcontact {{ margin:0 0 6px; font-size:14.5px; }}
.fcontact a {{ color:var(--cream); }}
.fsmall {{ font-size:12.5px; color:#9C8A76; }}
.fsmall a {{ color:#9C8A76; }}
@media (max-width:760px) {{
  .visit {{ grid-template-columns:1fr; }}
  .nav {{ justify-content:center; }}
  .band {{ padding:40px 18px; }}
  .hero {{ padding:56px 18px 44px; }}
}}
"""

def main():
    os.makedirs(PUBLIC, exist_ok=True)
    for name, content in PAGES.items():
        with open(os.path.join(PUBLIC, name.lstrip("/")), "w", encoding="utf-8") as f:
            f.write(content)
    with open(os.path.join(PUBLIC, "style.css"), "w", encoding="utf-8") as f:
        f.write(STYLE)
    with open(os.path.join(PUBLIC, "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(FAVICON)
    sitemap_urls = ["/", "/menu", "/cherie-burger-hallandale-beach", "/smash-burgers-hallandale-beach",
                    "/story", "/contact", "/privacy"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in sitemap_urls:
        sm.append(f"<url><loc>{ORIGIN}{u}</loc></url>")
    sm.append("</urlset>")
    with open(os.path.join(PUBLIC, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm) + "\n")
    with open(os.path.join(PUBLIC, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\nSitemap: " + ORIGIN + "/sitemap.xml\n")
    for name in sorted(PAGES):
        print(f"wrote public/{name} ({len(PAGES[name])} bytes)")
    print(f"wrote public/style.css ({len(STYLE)} bytes), favicon.svg, sitemap.xml, robots.txt")

if __name__ == "__main__":
    main()