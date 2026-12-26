"""NORDHAUS — layout partials and technical drawings.

The site itself is plain, committed HTML/CSS/JS. This module only exists so the
shared chrome (header, navigation sheet, footer) and the hand-drawn SVG figures
stay identical across pages. Run `python3 tools/build.py` after editing.

Design rules live in BRAND.md.
"""

SITE = {
    "name": "Nordhaus",
    "tagline": "Furniture workshop · Est. 2014",
    "email": "studio@nordhaus.dk",
    "phone": "+45 32 14 08 90",
}

NAV = [
    ("index.html", "Home"),
    ("collection.html", "Collection"),
    ("studio.html", "Workshop"),
    ("materials.html", "Materials"),
    ("journal.html", "Journal"),
    ("contact.html", "Contact"),
]


def arrow(cls="arw"):
    return (
        f'<svg class="{cls}" viewBox="0 0 15 10" fill="none" aria-hidden="true">'
        '<path d="M0 5h13M9 1l4 4-4 4" stroke="currentColor" stroke-width="1.2"/>'
        "</svg>"
    )


def head(title, description, page, root=""):
    """Document head. `root` is '' for root pages."""
    full_title = f"{title} — Nordhaus" if title else "Nordhaus — Furniture workshop, est. 2014"
    return f"""<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#f2ece3">
<meta property="og:type" content="website">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="assets/img/hero-room.jpg">
<link rel="icon" href="{root}assets/logos/favicon-64.png" sizes="64x64">
<link rel="apple-touch-icon" href="{root}assets/logos/favicon-64.png">
<link rel="preload" href="{root}assets/fonts/familjen-grotesk-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/css/fonts.css">
<link rel="stylesheet" href="{root}assets/css/site.css">
</head>
<body class="page-{page}">"""


def header(active="", root=""):
    links = "".join(
        f'<a class="nav__link" href="{root}{href}"'
        + (' aria-current="page"' if href == active else "")
        + f">{label}</a>"
        for href, label in NAV
        if href != "index.html"
    )
    sheet_links = "".join(
        f'<a href="{root}{href}">{label}</a>'
        for href, label in NAV
    )
    return f"""
<a class="skip" href="#main">Skip to content</a>
<header class="hdr">
  <div class="hdr__in">
    <a class="brand" href="{root}index.html" aria-label="Nordhaus — home">
      <img class="brand__mark" src="{root}assets/logos/mark-brown.png" alt="" width="21" height="27">
      <span class="brand__word">Nordhaus</span>
      <span class="brand__sub">Møbelsnedkeri · Est. 2014</span>
    </a>
    <nav class="nav" aria-label="Primary">{links}</nav>
    <div class="hdr__end">
      <a class="btn" href="{root}contact.html">Book a visit{arrow()}</a>
    </div>
    <button class="hdr__burger" type="button" aria-expanded="false" aria-controls="nav-sheet">
      <span></span>Menu
    </button>
  </div>
</header>
<div class="sheet" id="nav-sheet" aria-hidden="true">
  <nav class="sheet__nav" aria-label="Mobile">{sheet_links}</nav>
  <div class="sheet__foot">
    <div>
      <p class="label">Studio</p>
      <p class="mono">Refshalevej 213A, Copenhagen</p>
    </div>
    <div>
      <p class="label">Workshop</p>
      <p class="mono">ul. Doki 1, Gdańsk</p>
    </div>
    <a class="link" href="{root}contact.html">Book a visit{arrow()}</a>
  </div>
</div>"""


def footer(root=""):
    return f"""
<footer class="footer on-dark">
  <div class="wrap">
    <div class="footer__top">
      <div class="footer__brand">
        <img src="{root}assets/logos/mark-white.png" alt="Nordhaus" width="34" height="44">
        <p>Six pieces of furniture, cut from Baltic oak and finished by hand in Gdańsk. Repaired, re-oiled and re-woven for as long as you keep them.</p>
        <form class="newsletter" data-enquiry-form="studio@nordhaus.dk" aria-label="Workshop letters">
          <label class="sr-only" for="nl-email">Email address</label>
          <input id="nl-email" type="email" name="email" placeholder="Email for workshop letters" required>
          <button type="submit">Subscribe</button>
        </form>
      </div>
      <div>
        <h4>Collection</h4>
        <ul>
          <li><a href="{root}collection.html">All six pieces</a></li>
          <li><a href="{root}piece-oresund.html">Øresund lounge chair</a></li>
          <li><a href="{root}materials.html">Materials &amp; finishes</a></li>
          <li><a href="{root}materials.html#care">Care &amp; repair</a></li>
        </ul>
      </div>
      <div>
        <h4>Workshop</h4>
        <ul>
          <li><a href="{root}studio.html">About Nordhaus</a></li>
          <li><a href="{root}studio.html#method">How we build</a></li>
          <li><a href="{root}journal.html">Journal</a></li>
          <li><a href="{root}brand.html">Brand standard</a></li>
        </ul>
      </div>
      <div>
        <h4>Visit &amp; contact</h4>
        <address>
          Refshalevej 213A<br>
          1432 Copenhagen K<br>
          Thu–Sat, 11–17
        </address>
        <address style="margin-top:12px">
          <a href="mailto:studio@nordhaus.dk">studio@nordhaus.dk</a><br>
          <a href="tel:+4532140890">{SITE["phone"]}</a>
        </address>
      </div>
    </div>
    <div class="footer__mid">
      <p class="footer__word" aria-hidden="true">Nordhaus</p>
      <a class="link" href="{root}contact.html">Book a visit{arrow()}</a>
    </div>
    <div class="footer__legal">
      <span>© <span data-year>2026</span> Nordhaus ApS · CVR 36 41 09 27</span>
      <span>Furniture made to be repaired</span>
      <span>Static site · no trackers</span>
    </div>
  </div>
</footer>"""


def page(*, title, description, page_name, body, root="", active=""):
    return (
        head(title, description, page_name, root)
        + header(active, root)
        + f'<main id="main">{body}</main>'
        + footer(root)
        + f'<script src="{root}assets/js/site.js" defer></script>\n</body>\n</html>'
    )


# ---------------------------------------------------------------------------
# Shared copy blocks
# ---------------------------------------------------------------------------

def ticks():
    return '<div class="ticks" aria-hidden="true"><span></span><span></span><span></span><span></span></div>'


def section_head(index, title, link_href=None, link_label=None, root=""):
    link = (
        f'<a class="link" href="{root}{link_href}">{link_label}{arrow()}</a>'
        if link_href
        else ""
    )
    return f"""
    <div class="shead">
      <div class="shead__title">
        <p class="label">{index}</p>
        <h2>{title}</h2>
      </div>
      {link}
    </div>"""


# ---------------------------------------------------------------------------
# Technical drawings (hand-authored SVG, hairline style)
# ---------------------------------------------------------------------------

def dim_vertical(x, y1, y2, label, side="right"):
    """Vertical dimension line with end ticks."""
    t = 6
    tx = x + (-t if side == "right" else t)
    return f"""
      <line class="tick" x1="{x - 6}" y1="{y1}" x2="{x + 6}" y2="{y1}"/>
      <line class="tick" x1="{x - 6}" y1="{y2}" x2="{x + 6}" y2="{y2}"/>
      <line class="dim" x1="{x}" y1="{y1}" x2="{x}" y2="{y2}"/>
      <text class="val" x="{x - 8}" y="{(y1 + y2) / 2}" text-anchor="end" dominant-baseline="middle">{label}</text>"""


def chair_elevation():
    """Front elevation of the Øresund lounge chair, 1:10, with dimensions."""
    return """
<svg class="drawing" viewBox="0 0 640 700" role="img" aria-label="Front elevation of the Øresund lounge chair: 640 mm wide, 720 mm high, seat height 380 mm, arm height 560 mm.">
  <!-- ground -->
  <line class="hair" x1="40" y1="580" x2="560" y2="580"/>
  <!-- frame -->
  <path class="part" d="M100 244 L126 244 L120 580 L100 580 Z"/>
  <path class="part" d="M470 244 L444 244 L450 580 L470 580 Z"/>
  <rect class="part" x="88" y="352" width="384" height="20"/>
  <rect class="part" x="138" y="212" width="16" height="140"/>
  <rect class="part" x="406" y="212" width="16" height="140"/>
  <path class="part" d="M132 196 Q280 148 428 196 L428 214 Q280 166 132 214 Z"/>
  <rect class="part" x="88" y="244" width="80" height="14"/>
  <rect class="part" x="392" y="244" width="80" height="14"/>
  <!-- upholstery -->
  <rect class="part-2" x="162" y="216" width="236" height="132" rx="10"/>
  <rect class="part-2" x="112" y="316" width="336" height="36" rx="6"/>
  <!-- dimensions: heights -->
  <line class="hair" x1="88" y1="352" x2="66" y2="352"/>
  <line class="tick" x1="52" y1="352" x2="64" y2="352"/>
  <line class="tick" x1="52" y1="580" x2="64" y2="580"/>
  <line class="dim" x1="58" y1="352" x2="58" y2="580"/>
  <text class="val" text-anchor="middle" transform="rotate(-90 40 466)" x="40" y="466">SH 380</text>
  <line class="hair" x1="472" y1="244" x2="524" y2="244"/>
  <line class="tick" x1="510" y1="244" x2="522" y2="244"/>
  <line class="tick" x1="510" y1="580" x2="522" y2="580"/>
  <line class="dim" x1="516" y1="244" x2="516" y2="580"/>
  <text class="val" text-anchor="middle" transform="rotate(-90 500 412)" x="500" y="412">560</text>
  <line class="tick" x1="550" y1="148" x2="562" y2="148"/>
  <line class="tick" x1="550" y1="580" x2="562" y2="580"/>
  <line class="dim" x1="556" y1="148" x2="556" y2="580"/>
  <text class="val" text-anchor="middle" transform="rotate(-90 584 364)" x="584" y="364">H 720</text>
  <!-- dimension: width -->
  <line class="tick" x1="88" y1="618" x2="88" y2="630"/>
  <line class="tick" x1="472" y1="618" x2="472" y2="630"/>
  <line class="dim" x1="88" y1="624" x2="472" y2="624"/>
  <text class="val" x="280" y="614" text-anchor="middle">W 640</text>
  <!-- callout -->
  <line class="hair" x1="118" y1="470" x2="206" y2="470"/>
  <text class="note" x="212" y="466">Quarter-sawn oak</text>
  <text class="note" x="212" y="480">38 × 38 mm legs</text>
  <!-- scale bar -->
  <g transform="translate(40,664)">
    <line class="dim" x1="0" y1="0" x2="120" y2="0"/>
    <line class="tick" x1="0" y1="-4" x2="0" y2="4"/>
    <line class="tick" x1="60" y1="-4" x2="60" y2="4"/>
    <line class="tick" x1="120" y1="-4" x2="120" y2="4"/>
    <text class="note" x="0" y="16">0</text>
    <text class="note" x="52" y="16">100</text>
    <text class="note" x="104" y="16">200 mm</text>
  </g>
  <text class="note" x="560" y="688" text-anchor="end">Elevation · 1:10</text>
</svg>"""


def chair_plan():
    """Plan of the same chair: 640 × 780."""
    return """
<svg class="drawing" viewBox="0 0 600 500" role="img" aria-label="Plan view of the Øresund lounge chair, 640 mm wide by 780 mm deep: back rail, two arms, seat cushion and four legs.">
  <!-- back rail -->
  <rect class="part" x="120" y="34" width="320" height="26"/>
  <!-- arms -->
  <rect class="part" x="120" y="34" width="26" height="292"/>
  <rect class="part" x="414" y="34" width="26" height="292"/>
  <!-- front rail -->
  <rect class="part" x="120" y="300" width="320" height="26"/>
  <!-- seat -->
  <rect class="part-2" x="152" y="66" width="256" height="228" rx="8"/>
  <!-- legs, seen from above -->
  <rect class="part" x="120" y="52" width="26" height="26"/>
  <rect class="part" x="414" y="52" width="26" height="26"/>
  <rect class="part" x="120" y="300" width="26" height="26"/>
  <rect class="part" x="414" y="300" width="26" height="26"/>
  <text class="note" x="280" y="176" text-anchor="middle">Seat · wool</text>
  <text class="note" x="280" y="50" text-anchor="middle" opacity="0">back</text>
  <!-- depth -->
  <line class="hair" x1="440" y1="34" x2="468" y2="34"/>
  <line class="hair" x1="440" y1="326" x2="468" y2="326"/>
  <line class="tick" x1="462" y1="34" x2="474" y2="34"/>
  <line class="tick" x1="462" y1="326" x2="474" y2="326"/>
  <line class="dim" x1="468" y1="34" x2="468" y2="326"/>
  <text class="val" text-anchor="middle" transform="rotate(-90 496 180)" x="496" y="180">D 780</text>
  <!-- width -->
  <line class="tick" x1="120" y1="362" x2="120" y2="374"/>
  <line class="tick" x1="440" y1="362" x2="440" y2="374"/>
  <line class="dim" x1="120" y1="368" x2="440" y2="368"/>
  <text class="val" x="280" y="358" text-anchor="middle">W 640</text>
  <!-- orientation -->
  <text class="note" x="133" y="22">Back</text>
  <text class="note" x="133" y="410">Front</text>
  <text class="note" x="120" y="470">Plan · 1:10</text>
  <text class="note" x="440" y="470" text-anchor="end">Seat 380 above floor</text>
</svg>"""


def joint_section():
    """Schematic of the wedged through-tenon used on every frame."""
    return """
<svg class="drawing" viewBox="0 0 600 420" role="img" aria-label="Section through a wedged through-tenon joint: a 40 mm tenon passes through the leg and is secured by two oak wedges and a 10 mm draw-bored peg, with a 12 mm shoulder.">
  <!-- leg -->
  <rect class="part-2" x="300" y="40" width="100" height="300"/>
  <!-- rail -->
  <rect class="part-2" x="60" y="150" width="240" height="76"/>
  <!-- tenon, passing through the leg -->
  <rect class="part" x="250" y="166" width="186" height="44"/>
  <line class="thin" x1="400" y1="166" x2="400" y2="210"/>
  <!-- kerf and wedges in the protruding end -->
  <line class="thin" x1="418" y1="166" x2="418" y2="210"/>
  <path class="part" d="M404 170 L416 170 L418 206 L408 206 Z"/>
  <path class="part" d="M432 170 L420 170 L418 206 L428 206 Z"/>
  <!-- peg through the leg and tenon -->
  <circle class="thin" cx="350" cy="188" r="7"/>
  <line class="hair" x1="343" y1="188" x2="357" y2="188"/>
  <!-- rail end-grain hatch -->
  <g class="hair">
    <line x1="66" y1="156" x2="84" y2="220"/>
    <line x1="82" y1="156" x2="100" y2="220"/>
    <line x1="98" y1="156" x2="116" y2="220"/>
  </g>
  <!-- labels -->
  <line class="hair" x1="350" y1="30" x2="350" y2="40"/>
  <text class="note" x="350" y="24" text-anchor="middle">Wedged through-tenon</text>
  <line class="hair" x1="250" y1="164" x2="206" y2="128"/>
  <text class="note" x="200" y="124" text-anchor="end">Shoulder 12</text>
  <line class="hair" x1="343" y1="192" x2="206" y2="296"/>
  <text class="note" x="200" y="300" text-anchor="end">10 mm oak peg, draw-bored</text>
  <text class="note" x="350" y="338" text-anchor="middle">Leg</text>
  <text class="note" x="100" y="248">Rail</text>
  <!-- dimension: tenon height -->
  <line class="tick" x1="440" y1="166" x2="452" y2="166"/>
  <line class="tick" x1="440" y1="210" x2="452" y2="210"/>
  <line class="dim" x1="446" y1="166" x2="446" y2="210"/>
  <text class="sub" x="456" y="192">40</text>
  <text class="note" x="60" y="392">Section · rail into leg · 1:2</text>
</svg>"""


def cutting_plan():
    """Parts laid out on one quarter-sawn board, numbered to the cutting list."""
    parts = [
        # x, y, w, h, number
        (60, 72, 356, 46, "01"),   # crest rail
        (430, 72, 200, 46, "02"),  # arm
        (644, 72, 196, 46, "02"),  # arm
        (60, 132, 46, 62, "04"),   # back leg
        (116, 132, 46, 62, "04"),  # back leg
        (176, 132, 40, 62, "05"),  # front leg
        (226, 132, 40, 62, "05"),  # front leg
        (290, 132, 240, 62, "06"), # seat rail
        (540, 132, 300, 62, "06"), # seat rail
        (60, 208, 300, 56, "07"),  # back splat
        (374, 208, 300, 56, "07"), # back splat
        (686, 208, 154, 56, "08"), # wedges, pegs, stretchers
    ]
    shapes = "".join(
        f'<rect class="{"part" if i % 2 == 0 else "part-2"}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
        f'<text class="note" x="{x + 10}" y="{y + 22}">{n}</text>'
        for i, (x, y, w, h, n) in enumerate(parts)
    )
    return f"""
<svg class="drawing" viewBox="0 0 900 420" role="img" aria-label="Cutting plan: eight numbered parts, twenty pieces in total, laid out on one quarter-sawn oak board, 2400 by 310 millimetres.">
  <rect class="hair" x="40" y="52" width="820" height="248"/>
  <g class="hair" opacity="0.55">
    <line x1="40" y1="286" x2="860" y2="286"/>
    <line x1="40" y1="294" x2="400" y2="294"/>
    <line x1="410" y1="294" x2="860" y2="294"/>
  </g>
  {shapes}
  <!-- board dimensions -->
  <line class="tick" x1="40" y1="32" x2="40" y2="44"/>
  <line class="tick" x1="860" y1="32" x2="860" y2="44"/>
  <line class="dim" x1="40" y1="38" x2="860" y2="38"/>
  <text class="val" x="450" y="30" text-anchor="middle">2 400</text>
  <line class="tick" x1="872" y1="52" x2="884" y2="52"/>
  <line class="tick" x1="872" y1="300" x2="884" y2="300"/>
  <line class="dim" x1="878" y1="52" x2="878" y2="300"/>
  <text class="val" text-anchor="middle" transform="rotate(-90 892 176)" x="892" y="176">310 × 52</text>
  <text class="note" x="40" y="336">One board · quarter-sawn oak · diagram not to scale</text>
  <text class="note" x="40" y="356">Yield 71% · offcuts become wedges, pegs and the Skagen stool stretchers</text>
</svg>"""


def cutting_list():
    rows = [
        ("01", "Crest rail", "640 × 70 × 30", "1"),
        ("02", "Arm, left / right", "560 × 60 × 28", "2"),
        ("04", "Back leg", "32 × 48 × 740", "2"),
        ("05", "Front leg", "38 × 38 × 720", "2"),
        ("06", "Seat rail", "560 × 40 × 26", "2"),
        ("07", "Back splat blank", "240 × 34 × 20", "2"),
        ("08", "Wedges, pegs, stretchers", "offcut", "9"),
    ]
    body = "".join(
        f"<tr><th>{n}</th><td>{name}</td><td>{dim}</td><td class='num'>{qty}</td></tr>"
        for n, name, dim, qty in rows
    )
    return f"""
    <table class="spec spec--list">
      <caption class="label" style="text-align:left;padding-bottom:10px">Cutting list · Øresund · one chair</caption>
      <thead><tr><th>Part</th><td>Piece</td><td>mm</td><td class="num">Qty</td></tr></thead>
      <tbody>{body}</tbody>
    </table>"""
