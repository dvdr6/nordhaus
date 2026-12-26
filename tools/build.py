#!/usr/bin/env python3
"""Write the static NORDHAUS pages.

Usage:  python3 tools/build.py
Output: index.html, collection.html, ... in the repository root (plain HTML).

The committed HTML is the site. This script only keeps the shared header,
footer and SVG figures in sync — nothing is required to view or deploy the site.
"""

from pathlib import Path

from layout import (
    SITE,
    arrow,
    chair_elevation,
    chair_plan,
    cutting_list,
    cutting_plan,
    dim_vertical,
    joint_section,
    page,
    section_head,
    ticks,
)

ROOT = Path(__file__).resolve().parent.parent

PIECES = [
    {
        "no": "01",
        "name": "Øresund",
        "type": "Lounge chair",
        "cat": "seating",
        "img": "piece-oresund.jpg",
        "price": "€2 480",
        "dims": "W640 D780 H720",
        "year": "2021",
        "alt": "Øresund lounge chair: pale oak frame with an oatmeal wool seat and back, photographed against a plaster backdrop.",
        "spec": [
            ("Frame", "Solid quarter-sawn oak"),
            ("Seat", "Undyed Gotland wool"),
            ("Dimensions", "W 640 · D 780 · H 720"),
            ("Seat height", "380 mm"),
            ("Lead time", "8–10 weeks"),
        ],
        "page": "piece-oresund.html",
    },
    {
        "no": "02",
        "name": "Halden",
        "type": "Dining chair",
        "cat": "seating",
        "img": "piece-halden.jpg",
        "price": "€740",
        "dims": "W470 D510 H790",
        "year": "2018",
        "alt": "Halden dining chair in smoked oak with a woven natural paper-cord seat.",
        "spec": [
            ("Frame", "Solid smoked oak"),
            ("Seat", "Woven paper cord"),
            ("Dimensions", "W 470 · D 510 · H 790"),
            ("Seat height", "440 mm"),
            ("Lead time", "6–8 weeks"),
        ],
        "page": None,
    },
    {
        "no": "03",
        "name": "Vik",
        "type": "Dining table",
        "cat": "tables",
        "img": "piece-vik-table.jpg",
        "price": "from €3 900",
        "dims": "L2200 W920 H730",
        "year": "2019",
        "alt": "Vik dining table in pale oak with a chamfered top and tapered solid legs.",
        "spec": [
            ("Top", "Solid oak, 34 mm, chamfered"),
            ("Dimensions", "L 2200 or 2600 · W 920 · H 730"),
            ("Legs", "Tapered solid oak, knock-down"),
            ("Finish", "Natural oil or white oil"),
            ("Lead time", "8–10 weeks"),
        ],
        "page": None,
    },
    {
        "no": "04",
        "name": "Rye",
        "type": "Sideboard",
        "cat": "storage",
        "img": "piece-rye-sideboard.jpg",
        "price": "€4 200",
        "dims": "W1800 D450 H720",
        "year": "2023",
        "alt": "Rye sideboard in pale oak with four handleless doors on a recessed plinth.",
        "spec": [
            ("Carcass", "Solid oak, dovetailed corners"),
            ("Doors", "Four, push-latch, no handles"),
            ("Dimensions", "W 1800 · D 450 · H 720"),
            ("Interior", "Two adjustable shelves per bay"),
            ("Lead time", "10–12 weeks"),
        ],
        "page": None,
    },
    {
        "no": "05",
        "name": "Lyng",
        "type": "Floor lamp",
        "cat": "light",
        "img": "piece-lyng-lamp.jpg",
        "price": "€980",
        "dims": "H1480 Ø420",
        "year": "2020",
        "alt": "Lyng floor lamp with a slender oak stem, cast bronze base and pleated linen shade.",
        "spec": [
            ("Stem", "Solid oak, 26 mm"),
            ("Base", "Cast bronze, sand-blasted"),
            ("Shade", "Hand-pleated linen"),
            ("Dimensions", "H 1480 · Ø 420"),
            ("Lead time", "6 weeks"),
        ],
        "page": None,
    },
    {
        "no": "06",
        "name": "Skagen",
        "type": "Stool",
        "cat": "stools",
        "img": "piece-skagen-stool.jpg",
        "price": "€310",
        "dims": "Ø340 H450",
        "year": "2016",
        "alt": "Skagen stool: solid oak round seat on three splayed legs with a wedged joint.",
        "spec": [
            ("Seat", "Solid oak, 34 mm"),
            ("Legs", "Three, wedged through-tenons"),
            ("Dimensions", "Ø 340 · H 450"),
            ("Weight", "2.9 kg"),
            ("Lead time", "4–6 weeks"),
        ],
        "page": None,
    },
]


def price_cell(piece):
    return f'<span class="card__price">{piece["price"]}</span>'


def simple_card(p, root="", reveal=True):
    """Collection card: image + name + expandable specification."""
    href = p["page"]
    media = f"""
      <a class="card__media" href="{root}{href}" aria-label="{p['name']} — {p['type'].lower()}">
        <img src="{root}assets/img/{p['img']}" alt="{p['alt']}" width="912" height="1136" loading="lazy" decoding="async">
        <span class="card__idx">{p['no']}</span>
        <span class="card__tag">Study the piece</span>
      </a>"""
    if not href:
        media = f"""
      <div class="card__media">
        <img src="{root}assets/img/{p['img']}" alt="{p['alt']}" width="912" height="1136" loading="lazy" decoding="async">
        <span class="card__idx">{p['no']}</span>
        <span class="card__tag">Made to order</span>
      </div>"""

    name = (
        f'<a class="card__name" href="{root}{href}">{p["name"]}</a>'
        if href
        else f'<span class="card__name">{p["name"]}</span>'
    )
    spec_rows = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in p["spec"])
    study = (
        f'<a class="link" href="{root}{href}">Study the piece{arrow()}</a>'
        if href
        else f'<a class="link" href="{root}contact.html#enquire">Enquire{arrow()}</a>'
    )
    return f"""
    <article class="piece card" data-category="{p['cat']}"{' data-reveal' if reveal else ''}>
      {media}
      <div class="card__body">
        <div class="card__line">{name}{price_cell(p)}</div>
        <div class="card__dims"><span>{p['type']}</span><span>{p['dims']}</span></div>
        <details>
          <summary>Details</summary>
          <div class="piece__spec">
            <dl>{spec_rows}</dl>
            {study}
          </div>
        </details>
      </div>
    </article>"""


def piece_by(name):
    return next(p for p in PIECES if p["name"] == name)


# ===========================================================================
# HOME
# ===========================================================================

def home():
    p_oresund, p_halden, p_vik = piece_by("Øresund"), piece_by("Halden"), piece_by("Vik")

    body = f"""
<section class="hero">
  <div class="hero__media">
    <img src="assets/img/hero-room.jpg" alt="A low oak lounge chair with a pale wool cushion in an empty plastered room; winter light falls across a plank floor." width="1248" height="832" fetchpriority="high" decoding="async">
    {ticks()}
  </div>
  <div class="hero__inner wrap">
    <div class="hero__grid">
      <div class="hero__eyebrow">
        <p class="label">Nordhaus · Baltic oak · Est. 2014</p>
        <p class="hero__fig">Copenhagen · Gdańsk</p>
      </div>
      <div class="hero__title">
        <h1>Furniture for the long, low light.</h1>
        <p class="hero__sub">Six pieces, cut from Baltic oak and finished by hand in a workshop on the Gdańsk shipyard. Made to be sat on for forty years — then repaired, not replaced.</p>
        <div class="btn-row mt-s">
          <a class="btn" href="collection.html">See the collection{arrow()}</a>
          <a class="btn btn--ghost" href="studio.html">Inside the workshop</a>
        </div>
      </div>
    </div>
    <div class="hero__foot">
      <p class="hero__fig">Fig. 01 — Øresund lounge chair, oak &amp; undyed wool</p>
      <a class="hero__scroll" href="#workshop">Scroll
        <svg width="9" height="15" viewBox="0 0 9 15" fill="none" aria-hidden="true"><path d="M4.5 0v13M1 9.5l3.5 4 3.5-4" stroke="currentColor" stroke-width="1.1"/></svg>
      </a>
    </div>
  </div>
</section>

<section class="section" id="workshop">
  <div class="wrap">
    {section_head("01 — The workshop", "A small workshop that would rather be slow.")}
    <div class="grid">
      <div class="g-a">
        <p class="lead">Nordhaus is four people: two cabinetmakers, a designer, and the person who cuts the crates. We make six pieces of furniture, and we make them in the order they are asked for.</p>
      </div>
      <div class="g-b measure body-muted">
        <p>Every chair leaves the bench with its own measurement sheet — signed, dated, and filed under the name of whoever will live with it. Nothing is upholstered before it is sold, which is why nothing ends up in a sale.</p>
        <p>We buy oak from two mills in Pomerania, air-dry it for two years, and finish with soap, oil and wax that a customer can re-apply with a cloth. If a joint ever works loose, we take the piece back and re-cut it.</p>
        <p class="mt-s"><a class="link" href="studio.html">About the workshop{arrow()}</a></p>
      </div>
    </div>
    <div class="facts mt-l">
      <div><span class="mono">06</span><strong>Pieces in the collection</strong><p>No seasonal drops, no colour of the year.</p></div>
      <div><span class="mono">41 days</span><strong>Average time on the bench</strong><p>From planed board to crated chair.</p></div>
      <div><span class="mono">380 km</span><strong>Furthest the oak travels</strong><p>Felled and milled in Pomerania.</p></div>
      <div><span class="mono">10 years</span><strong>Repair promise</strong><p>We re-glue, re-weave and re-oil.</p></div>
    </div>
  </div>
</section>

<section class="section section--flush-top">
  <div class="wrap">
    {section_head("02 — Collection", "Six pieces. No more.", "collection.html", "All six pieces")}
    <div class="cards">
      {simple_card(p_oresund)}
      {simple_card(p_halden)}
      {simple_card(p_vik)}
    </div>
  </div>
</section>

<section class="band on-dark section">
  <div class="wrap">
    {section_head("03 — Method", "A chair is a drawing you can sit in.")}
    <div class="grid">
      <div class="g-c">
        <p class="lead">Before anything is cut, every piece is drawn full size on paper — leg sections, arm curves, the exact place a wedge splits a tenon.</p>
        <p class="body-muted mt-s">We keep the drawings because they are the only honest record of a piece. A photograph flatters; a dimension does not. The same elevation is printed on the sheet that ships with the chair, so the person who repairs it in thirty years knows what they are opening.</p>
        <p class="body-muted mt-s">That is also why we publish the cutting list. Eight parts from one board, 71 per cent of it used, the rest becoming wedges, pegs and stool stretchers.</p>
        <p class="mt-m"><a class="link" href="piece-oresund.html#drawing">See the Øresund drawing{arrow()}</a></p>
      </div>
      <div class="g-d">
        <figure class="figure">
          <div class="figure__frame figure__frame--dark">
            <div class="figure__scroll">{cutting_plan()}</div>
          </div>
          <figcaption><span>Fig. 02 — Cutting plan, Øresund, one chair</span><span>1 board · 2 400 × 310 mm</span></figcaption>
        </figure>
      </div>
    </div>
    <div class="grid mt-l">
      <div class="g-a">
        <figure class="figure">
          <div class="media media--3x2">
            <img src="assets/img/detail-joint.jpg" alt="Close-up of a wedged mortise and tenon in pale oak, tool marks visible on the end grain." width="1248" height="832" loading="lazy" decoding="async">
            <span class="media__cap">Fig. 03 — Wedged through-tenon, rail into leg</span>
          </div>
          <figcaption><span>Joint no. 4 of 18 in a lounge chair</span><span>Hand-cut, no screws</span></figcaption>
        </figure>
      </div>
      <div class="g-b">
        <p class="label mb-s">What the drawing will not tell you</p>
        <div class="annot">
          <div class="annot__row"><span>a</span><p>Oak moves about 8 mm across 300 mm between a wet January and a dry July. Every rail is slotted, never glued across its full width.</p></div>
          <div class="annot__row"><span>b</span><p>The wedge is cut from the same board as the tenon, so it swells and shrinks at the same rate as the joint it locks.</p></div>
          <div class="annot__row"><span>c</span><p>We draw-bore every peg 2 mm off-centre. It pulls the shoulder tight without a clamp and cannot work loose.</p></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {section_head("04 — Workshop", "Made by four pairs of hands.", "studio.html", "Inside the workshop")}
    <div class="split split--wide-right">
      <figure class="figure">
        <div class="media media--4x5">
          <img src="assets/img/workshop-hands.jpg" alt="A cabinetmaker's hands planing an oak board at a workbench, curled shavings in window light." width="1248" height="832" loading="lazy" decoding="async">
          <span class="media__cap">Rafał, bench 2, planing seat rails</span>
        </div>
        <figcaption><span>Gdańsk, Friday morning</span><span>Photo: workshop archive</span></figcaption>
      </figure>
      <div>
        <p class="lead">Nothing is cut until it is ordered. That sounds like a small thing; it means the workshop is quiet, the oak is dry, and nobody is sanding a chair that already exists.</p>
        <ol class="steps mt-m">
          <li><div><strong>One tree at a time</strong><span>We buy a single felled oak each autumn from a mill outside Chojnice, and work through it until it is gone.</span></div></li>
          <li><div><strong>Two years on stickers</strong><span>Boards are stacked with air between them until they reach 9 per cent moisture. Not kiln-dried fast, not wet.</span></div></li>
          <li><div><strong>Cut by hand, checked by gauge</strong><span>Mortise and tenon, wedged and draw-bored. No biscuits, no dowels, no hidden steel.</span></div></li>
          <li><div><strong>Finished with soap, oil, wax</strong><span>Three coats, hand-rubbed. The finish is repairable with a cloth and never needs stripping.</span></div></li>
        </ol>
      </div>
    </div>
  </div>
</section>

<section class="section section--flush-top">
  <div class="wrap">
    {section_head("05 — Materials", "Oak, wool, paper cord, bronze.", "materials.html", "Materials &amp; care")}
    <div class="mats">
      <a class="mat" href="materials.html#oak">
        <span class="mat__field mat__field--oak"></span>
        <span class="mat__body"><span class="mat__name">European oak</span><span class="mono">Pomerania · quarter-sawn</span></span>
      </a>
      <a class="mat" href="materials.html#wool">
        <span class="mat__field mat__field--wool"></span>
        <span class="mat__body"><span class="mat__name">Gotland wool</span><span class="mono">Undyed · 620 g/m²</span></span>
      </a>
      <a class="mat" href="materials.html#cord">
        <span class="mat__field mat__field--cord"></span>
        <span class="mat__body"><span class="mat__name">Paper cord</span><span class="mono">Danish · 3 mm</span></span>
      </a>
      <a class="mat" href="materials.html#bronze">
        <span class="mat__field mat__field--bronze"></span>
        <span class="mat__body"><span class="mat__name">Cast bronze</span><span class="mono">Sand-blasted · unlacquered</span></span>
      </a>
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    {section_head("06 — Journal", "From the bench.", "journal.html", "All entries")}
    <div class="entries">
      <a class="entry" href="journal-one-tree.html">
        <span class="entry__cat">Craft</span>
        <span><span class="entry__title">One tree, seven parts</span><span class="entry__excerpt">What happens between a felled oak outside Chojnice and eleven numbered parts on a cutting plan.</span></span>
        <span class="entry__date">12 Sep 2026</span>
        <span class="entry__arrow">{arrow()}</span>
      </a>
      <a class="entry" href="journal.html#dovetails">
        <span class="entry__cat">Method</span>
        <span><span class="entry__title">Why we still cut dovetails by hand</span><span class="entry__excerpt">A machine can make the same joint in nine seconds. It cannot make this one in nine seconds.</span></span>
        <span class="entry__date">21 Oct 2026</span>
        <span class="entry__arrow">{arrow()}</span>
      </a>
      <a class="entry" href="journal.html#light">
        <span class="entry__cat">Rooms</span>
        <span><span class="entry__title">A room at 07:40</span><span class="entry__excerpt">Notes on the low February light that decides where every piece is photographed.</span></span>
        <span class="entry__date">03 Jun 2026</span>
        <span class="entry__arrow">{arrow()}</span>
      </a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split split--middle">
      <div>
        <p class="label">07 — Visit</p>
        <h2 class="mt-s">Come and sit<br>in it.</h2>
        <p class="lead body-muted mt-s measure-sm">The studio keeps one of everything, in every finish. No appointment needed Thursday to Saturday; the workshop is open by arrangement on Fridays.</p>
      </div>
      <div>
        <div class="facts facts--stack">
          <div><span class="mono">Studio — Copenhagen</span><strong>Refshalevej 213A</strong><p>1432 Copenhagen K · Thu–Sat, 11–17</p></div>
          <div><span class="mono">Workshop — Gdańsk</span><strong>ul. Doki 1</strong><p>80-958 Gdańsk · Fridays by arrangement</p></div>
        </div>
        <div class="btn-row mt-m">
          <a class="btn" href="contact.html">Book a visit{arrow()}</a>
          <a class="link" href="mailto:studio@nordhaus.dk">studio@nordhaus.dk</a>
        </div>
      </div>
    </div>
  </div>
</section>
"""
    return page(
        title="Furniture workshop",
        description="Nordhaus is a furniture workshop on the Baltic coast. Six pieces cut from European oak and finished by hand in Gdańsk, made to be repaired for decades.",
        page_name="home",
        body=body,
    )


# ===========================================================================
# COLLECTION
# ===========================================================================

def collection():
    counts = {"all": len(PIECES)}
    for p in PIECES:
        counts[p["cat"]] = counts.get(p["cat"], 0) + 1
    filters = [
        ("all", "All"),
        ("seating", "Seating"),
        ("tables", "Tables"),
        ("storage", "Storage"),
        ("light", "Light"),
        ("stools", "Stools"),
    ]
    chips = "".join(
        f'<button class="chip" type="button" data-filter="{key}" aria-pressed="{"true" if key == "all" else "false"}">'
        f'{label}<span class="chip__count">{counts.get(key, 0):02d}</span></button>'
        for key, label in filters
    )
    cards = "\n".join(simple_card(p) for p in PIECES)

    body = f"""
<header class="page-head">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Nordhaus</a><span>/</span><span>Collection</span></nav>
    <div class="page-head__row">
      <div>
        <h1>Six pieces,<br>made to order.</h1>
        <p class="lead body-muted mt-s measure">One chair, one dining chair, one table, one sideboard, one lamp, one stool. Each is built when it is ordered, in an edition of one.</p>
      </div>
      <p class="page-head__aside mono">Prices include a natural-oil finish and delivery to the ground floor anywhere in the EU. Other finishes and woods are quoted per piece. Lead times are between four and twelve weeks.</p>
    </div>
  </div>
</header>

<section class="section section--tight">
  <div class="wrap">
    <div class="filter-bar" data-filter-bar>
      <div class="chips" role="group" aria-label="Filter the collection by type">{chips}</div>
      <p class="mono filter-bar__count" data-result-count aria-live="polite">06 pieces</p>
    </div>
    <div class="cards">{cards}</div>
    <noscript><p class="form__note mt-m">Filtering needs JavaScript. All six pieces are listed above regardless.</p></noscript>
  </div>
</section>

<section class="band on-dark section">
  <div class="wrap">
    <div class="split split--middle">
      <div>
        <p class="label">Made to be repaired</p>
        <h2 class="mt-s">Nothing here is<br>disposable.</h2>
        <p class="lead mt-s measure-sm">We keep the drawings, the jigs and a stock of the exact oak for ten years after a piece leaves the workshop. Re-weaving a paper-cord seat takes us a day; re-oiling a table, an afternoon.</p>
        <p class="mt-m"><a class="link" href="materials.html#care">Care &amp; repair{arrow()}</a></p>
      </div>
      <div class="facts facts--stack">
        <div><span class="mono">Editions</span><strong>One of one</strong><p>Built to the order, never to stock.</p></div>
        <div><span class="mono">Warranty</span><strong>Ten years</strong><p>Frame, joints and joinery.</p></div>
        <div><span class="mono">Spares</span><strong>Held for a decade</strong><p>Matching oak, cord, wool, bronze.</p></div>
      </div>
    </div>
  </div>
</section>
"""
    return page(
        title="Collection",
        description="The six Nordhaus pieces: the Øresund lounge chair, Halden dining chair, Vik table, Rye sideboard, Lyng floor lamp and Skagen stool. Made to order in Gdańsk.",
        page_name="collection",
        body=body,
        active="collection.html",
    )


# ===========================================================================
# PIECE — ØRESUND
# ===========================================================================

def piece_page():
    p = piece_by("Øresund")
    related = [piece_by("Halden"), piece_by("Skagen"), piece_by("Vik")]

    body = f"""
<article class="piece-hero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Nordhaus</a><span>/</span><a href="collection.html">Collection</a><span>/</span><span>Øresund</span></nav>
  </div>
  <div class="wrap piece-hero__grid">
    <div class="gallery">
      <div class="gallery__main">
        <img data-gallery-main src="assets/img/piece-oresund.jpg" alt="Øresund lounge chair, three-quarter view: pale oak frame with oatmeal wool seat and back." width="912" height="1136" decoding="async">
      </div>
      <div class="gallery__strip">
        <button class="gallery__thumb" type="button" data-gallery-thumb data-full="assets/img/hero-room.jpg" aria-current="false">
          <img src="assets/img/hero-room.jpg" alt="The Øresund chair in a plastered room, winter light on a plank floor." width="1248" height="832" loading="lazy" decoding="async">
        </button>
        <button class="gallery__thumb" type="button" data-gallery-thumb data-full="assets/img/detail-joint.jpg" aria-current="false">
          <img src="assets/img/detail-joint.jpg" alt="Detail of the wedged mortise and tenon joint." width="1248" height="832" loading="lazy" decoding="async">
        </button>
      </div>
    </div>

    <div class="buy">
      <div class="buy__top">
        <div>
          <p class="label">Lounge chair · {p['year']}</p>
          <h1 class="mt-s">Øresund</h1>
        </div>
        <p class="buy__price">from {p['price'].replace('€', '€ ')}</p>
      </div>
      <p class="lead mt-s">A low lounge chair with an open oak frame and a wool seat that sits like a folded blanket. The grain runs unbroken from the front leg through the arm.</p>
      <p class="body-muted mt-s">Cut from quarter-sawn Pomeranian oak, joined with wedged through-tenons and draw-bored pegs, and upholstered in undyed Gotland wool over jute webbing. The frame is left visible: nothing is boxed in, so you can see — and repair — every joint.</p>

      <div class="finish-group">
        <div class="finish-group__label">
          <span class="label">Oak finish</span>
          <span class="mono" data-finish-label>Natural oil</span>
        </div>
        <div class="swatches" data-swatches="[data-finish-label]" role="group" aria-label="Choose an oak finish">
          <button class="swatch swatch--neutral" type="button" aria-pressed="true" data-finish="Natural oil" aria-label="Natural oil"></button>
          <button class="swatch swatch--white" type="button" aria-pressed="false" data-finish="White oil" aria-label="White oil"></button>
          <button class="swatch swatch--smoked" type="button" aria-pressed="false" data-finish="Smoked" aria-label="Smoked oak"></button>
        </div>
      </div>

      <table class="spec buy__specs">
        <tbody>
          <tr><th>Dimensions</th><td>W 640 · D 780 · H 720</td></tr>
          <tr><th>Seat height</th><td>380 mm</td></tr>
          <tr><th>Arm height</th><td>560 mm</td></tr>
          <tr><th>Weight</th><td>11.4 kg</td></tr>
          <tr><th>Frame</th><td>Solid European oak</td></tr>
          <tr><th>Upholstery</th><td>Undyed Gotland wool</td></tr>
          <tr><th>Lead time</th><td>8–10 weeks</td></tr>
        </tbody>
      </table>

      <div class="buy__actions">
        <a class="btn" href="contact.html#enquire">Enquire about this piece{arrow()}</a>
        <button class="btn btn--ghost" type="button" data-print>Print spec sheet</button>
      </div>
      <p class="buy__note">Made to order in the Gdańsk workshop. Delivery across the EU two to three weeks after finishing; the chair ships assembled in a returnable crate.</p>
    </div>
  </div>
</article>

<section class="section" id="drawing">
  <div class="wrap">
    {section_head("Fig. 02 — Drawing", "Measured, then made.")}
    <div class="grid">
      <div class="g-a">
        <figure class="figure">
          <div class="figure__frame">
            <div class="figure__scroll">{chair_elevation()}</div>
          </div>
          <figcaption><span>Elevation · front · 1:10</span><span>Dimensions in millimetres</span></figcaption>
        </figure>
      </div>
      <div class="g-b">
        <figure class="figure">
          <div class="figure__frame">
            <div class="figure__scroll">{chair_plan()}</div>
          </div>
          <figcaption><span>Plan · 1:10</span><span>All four legs sit within the seat</span></figcaption>
        </figure>
        <p class="body-muted mt-s">The chair is 640 mm wide and 780 mm deep — 60 mm deeper than most lounge chairs, so that a tall person can sit without their knees rising above the seat. The back leans at 22°.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="grid">
      <div class="g-a">
        <figure class="figure">
          <div class="media media--3x2">
            <img src="assets/img/detail-joint.jpg" alt="Close-up of a wedged mortise and tenon in pale oak." width="1248" height="832" loading="lazy" decoding="async">
            <span class="media__cap">Leg-to-rail joint, wedge visible on the outside face</span>
          </div>
        </figure>
      </div>
      <div class="g-b">
        <p class="label">The frame</p>
        <h2 class="mt-s">Eighteen joints,<br>no screws.</h2>
        <p class="body-muted mt-s">Each Øresund frame takes eleven hours of joinery. The legs are cut as pairs from one blank so the grain mirrors left to right; the arms are shaped with a spokeshave and finished with a card scraper, which leaves the surface sealed by its own fibres rather than sanded open.</p>
        <div class="annot mt-s">
          <div class="annot__row"><span>01</span><p>Legs and arms from one quarter-sawn blank — mirrored grain, matched colour.</p></div>
          <div class="annot__row"><span>02</span><p>Wedged through-tenons, draw-bored pegs. Reversible with a hammer and a block.</p></div>
          <div class="annot__row"><span>03</span><p>Seat webbing is screwed, not stapled, so it can be re-tensioned in ten years.</p></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="band on-dark section">
  <div class="wrap">
    {section_head("Specification", "The sheet that ships with it.", "materials.html#oak", "The oak")}
    <div class="grid">
      <div class="g-c">
        <table class="spec">
          <caption class="label" style="text-align:left;padding-bottom:12px">Øresund · technical</caption>
          <tbody>
            <tr><th>Overall</th><td>W 640 · D 780 · H 720</td></tr>
            <tr><th>Seat height</th><td>380 mm</td></tr>
            <tr><th>Arm height</th><td>560 mm</td></tr>
            <tr><th>Back angle</th><td>22° from vertical</td></tr>
            <tr><th>Leg section</th><td>38 × 38 mm, tapered to 30</td></tr>
            <tr><th>Frame weight</th><td>8.1 kg · 11.4 kg upholstered</td></tr>
            <tr><th>Joints</th><td>18, all knock-apart</td></tr>
            <tr><th>Finish</th><td>Natural oil, white oil or smoked</td></tr>
            <tr><th>Upholstery</th><td>Undyed Gotland wool, 620 g/m²</td></tr>
            <tr><th>Fire</th><td>EN 1021-1 and -2</td></tr>
          </tbody>
        </table>
      </div>
      <div class="g-d">
        <div class="split split--middle">
          <figure class="figure">
            <div class="figure__frame figure__frame--dark">
              <div class="figure__scroll">{joint_section()}</div>
            </div>
            <figcaption><span>Fig. 04 — Section through the rail joint</span><span>1:2</span></figcaption>
          </figure>
        </div>
        <p class="body-muted mt-s">The joint is a wedged through-tenon: it can be tapped apart, cleaned and re-glued in the workshop, or in a kitchen, with a mallet and a block of wood. We publish the section because a joint you cannot see is a joint you cannot repair.</p>
        <p class="mt-s"><a class="link" href="materials.html#care">Care &amp; repair{arrow()}</a></p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {section_head("How it is made", "Eleven hours on the bench.")}
    <div class="split split--wide-left">
      <figure class="figure">
        <div class="media media--4x5">
          <img src="assets/img/workshop-hands.jpg" alt="Hands planing an oak board in the Nordhaus workshop." width="1248" height="832" loading="lazy" decoding="async">
          <span class="media__cap">Shaping the arm, bench 1</span>
        </div>
      </figure>
      <ol class="steps">
        <li><div><strong>Selected</strong><span>Board chosen against the drawing: straight grain for the legs, a little figure for the crest rail.</span></div></li>
        <li><div><strong>Cut &amp; planed</strong><span>Sawn oversize, rested, then planed by hand to the line of the template.</span></div></li>
        <li><div><strong>Joined</strong><span>Nine mortises, nine tenons, wedges cut from the offcut. Dry-fitted twice before glue.</span></div></li>
        <li><div><strong>Upholstered</strong><span>Webbing, jute, cold-cured foam, then 620 g wool, cut and sewn in Copenhagen.</span></div></li>
        <li><div><strong>Signed &amp; crated</strong><span>Number, date and finisher's initials on the underside of the seat rail.</span></div></li>
      </ol>
    </div>
  </div>
</section>

<section class="section section--flush-top">
  <div class="wrap">
    {section_head("Also in the collection", "Three to sit with it.", "collection.html", "All six pieces")}
    <div class="cards">
      {''.join(simple_card(r) for r in related)}
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="enquiry-band">
      <div>
        <p class="label">Enquire</p>
        <h2 class="mt-s">Want to sit in one?</h2>
        <p class="body-muted mt-s measure-sm">There is a Øresund in every finish at the Copenhagen studio. We can also send a sample of the oak and the wool before you decide.</p>
      </div>
      <div class="btn-row">
        <a class="btn" href="contact.html#enquire">Book a visit{arrow()}</a>
        <a class="link" href="mailto:studio@nordhaus.dk">Email the studio</a>
      </div>
    </div>
  </div>
</section>
"""
    return page(
        title="Øresund lounge chair",
        description="The Øresund lounge chair: solid quarter-sawn European oak, undyed Gotland wool, wedged through-tenons. W 640 · D 780 · H 720. Made to order in Gdańsk.",
        page_name="piece",
        body=body,
        active="collection.html",
    )


# ===========================================================================
# WORKSHOP / STUDIO
# ===========================================================================

def studio():
    body = f"""
<header class="page-head">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Nordhaus</a><span>/</span><span>Workshop</span></nav>
    <div class="page-head__row">
      <div>
        <p class="label">Refshalevej 213A, Copenhagen · ul. Doki 1, Gdańsk</p>
        <h1 class="mt-s">A workshop,<br>not a label.</h1>
      </div>
      <p class="page-head__aside lead">Nordhaus was started in 2014 by a cabinetmaker who could not find a chair he was willing to repair. We have kept the workshop small on purpose: four people, six pieces, one tree at a time.</p>
    </div>
  </div>
</header>

<section class="section section--flush-top">
  <div class="wrap">
    <figure class="figure">
      <div class="media media--16x9">
        <img src="assets/img/workshop-timber.jpg" alt="Stacked pale oak planks drying in a Nordic timber store, daylight falling across the board ends." width="1248" height="832" decoding="async">
        <span class="media__cap">Timber store, Pomerania — boards stickered for two years</span>
      </div>
      <figcaption><span>Fig. 05 — The oak we are working through this winter</span><span>Felled 2024 · 9% moisture</span></figcaption>
    </figure>
  </div>
</section>

<section class="section section--flush-top">
  <div class="wrap">
    <div class="grid">
      <div class="g-a">
        <p class="lead">Furniture is a slow material. Oak needs two years to settle, a joint needs a dry afternoon, and a finish needs three days between coats. We build around that instead of against it.</p>
      </div>
      <div class="g-b body-muted">
        <p>The design studio is on Refshaleøen in Copenhagen, in a former shipyard canteen with north light and a very long table. The workshop is 900 kilometres south-east, on the Gdańsk shipyard, where oak arrives by lorry from mills we have used since 2016.</p>
        <p>Two places sounds impractical. It is not: drawings are made where the light is, chairs where the timber is. Every Friday one of us is on the bench, and every second Thursday a crate comes back to Copenhagen.</p>
      </div>
    </div>
    <div class="facts mt-l">
      <div><span class="mono">2014</span><strong>Founded in Nørrebro</strong><p>One bench, one chair, a borrowed van.</p></div>
      <div><span class="mono">4</span><strong>People</strong><p>Two makers, one designer, one packer.</p></div>
      <div><span class="mono">900 km</span><strong>Between studio and bench</strong><p>Copenhagen north, Gdańsk south.</p></div>
      <div><span class="mono">62</span><strong>Pieces a year</strong><p>The number we can finish properly.</p></div>
    </div>
  </div>
</section>

<section class="band on-dark section" id="method">
  <div class="wrap">
    {section_head("Method", "Four rules we do not trade.")}
    <div class="grid">
      <div class="g-c">
        <h3>01 · One material at a time</h3>
        <p class="body-muted mt-s">We work in oak. Not because other woods are worse, but because a workshop that knows one material can predict how it will move in twenty years. The exceptions are the ones you can see: wool, paper cord, linen, bronze.</p>
      </div>
      <div class="g-d">
        <h3>02 · The drawing comes first</h3>
        <p class="body-muted mt-s">Every piece is drawn full size before it is cut, and the drawing is revised after every edition. Six chairs in, the Øresund arm is 4 mm lower than it was in 2021 because the drawing said it should be.</p>
      </div>
      <div class="g-c mt-l">
        <h3>03 · Nothing hidden</h3>
        <p class="body-muted mt-s">No screws under veneer, no foam that cannot be replaced, no finish that needs a factory to repair. If we would not show a joint, we do not make it.</p>
      </div>
      <div class="g-d mt-l">
        <h3>04 · Small enough to answer the phone</h3>
        <p class="body-muted mt-s">Whoever answers your email has touched your chair. We do not have a sales department, a showroom manager or a seasonal collection.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {section_head("People", "Four pairs of hands.")}
    <div class="people">
      <div class="person">
        <span class="person__initials">MB</span>
        <h3>Mikkel Bruun</h3>
        <p class="mono">Founder · cabinetmaker</p>
        <p class="body-muted mt-s">Trained in Copenhagen, fifteen years on the bench. Draws every piece full size and signs the underside of the seat rail.</p>
      </div>
      <div class="person">
        <span class="person__initials">EN</span>
        <h3>Ewa Nowak</h3>
        <p class="mono">Workshop lead · Gdańsk</p>
        <p class="body-muted mt-s">Runs the bench, the timber store and the moisture meter. Joined in 2017; has cut more mortises than anyone here.</p>
      </div>
      <div class="person">
        <span class="person__initials">HV</span>
        <h3>Hedda Voss</h3>
        <p class="mono">Design · Copenhagen</p>
        <p class="body-muted mt-s">Works between the drawing and the prototype, mostly removing things. Responsible for the Øresund back angle.</p>
      </div>
      <div class="person">
        <span class="person__initials">TS</span>
        <h3>Tomas Sowa</h3>
        <p class="mono">Finishing &amp; dispatch</p>
        <p class="body-muted mt-s">Oils, waxes, wraps and crates. Keeps the repair register, which is currently 41 chairs long.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--flush-top">
  <div class="wrap">
    <div class="split split--wide-right">
      <figure class="figure">
        <div class="media media--4x5">
          <img src="assets/img/workshop-hands.jpg" alt="A maker planing an oak board by hand." width="1248" height="832" loading="lazy" decoding="async">
          <span class="media__cap">Bench 2, Friday</span>
        </div>
      </figure>
      <div>
        <p class="label">A short history</p>
        <div class="timeline mt-s">
          <div class="timeline__row"><span class="mono">2014</span><p>Mikkel Bruun starts Nordhaus in a shared workshop in Nørrebro with one bench and a borrowed bandsaw.</p></div>
          <div class="timeline__row"><span class="mono">2016</span><p>The Skagen stool is drawn on a ferry and becomes the first piece in the collection.</p></div>
          <div class="timeline__row"><span class="mono">2018</span><p>The Halden dining chair; the first order leaves Denmark, for a restaurant in Malmö.</p></div>
          <div class="timeline__row"><span class="mono">2021</span><p>The Øresund lounge chair, and the move to the studio on Refshaleøen.</p></div>
          <div class="timeline__row"><span class="mono">2023</span><p>The bench moves to Gdańsk; the Rye sideboard joins the collection.</p></div>
          <div class="timeline__row"><span class="mono">2026</span><p>Six pieces, sixty-two a year, and a repair workshop that now takes in other people's furniture too.</p></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="enquiry-band">
      <div>
        <p class="label">Visit</p>
        <h2 class="mt-s">The kettle is usually on.</h2>
        <p class="body-muted mt-s measure-sm">The studio is open Thursday to Saturday, 11–17, and the workshop on Fridays by arrangement. Ring the bell on the loading dock.</p>
      </div>
      <div class="btn-row"><a class="btn" href="contact.html">Plan a visit{arrow()}</a></div>
    </div>
  </div>
</section>
"""
    return page(
        title="Workshop",
        description="Nordhaus: a four-person furniture workshop with a design studio in Copenhagen and a bench in Gdańsk. One material, full-size drawings, and a ten-year repair promise.",
        page_name="studio",
        body=body,
        active="studio.html",
    )


# ===========================================================================
# MATERIALS
# ===========================================================================

def materials():
    body = f"""
<header class="page-head">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Nordhaus</a><span>/</span><span>Materials</span></nav>
    <div class="page-head__row">
      <div>
        <p class="label">Four materials, all of them old</p>
        <h1 class="mt-s">Oak, wool, paper<br>cord, bronze.</h1>
      </div>
      <p class="page-head__aside lead">We use what can be repaired with a cloth, a needle or a mallet. Nothing here needs a factory, a solvent or a specialist.</p>
    </div>
  </div>
</header>

<section class="section section--tight">
  <div class="wrap">
    <div class="material" id="oak">
      <div class="material__field material__field--oak"><span class="material__no mono">01</span></div>
      <div class="material__text">
        <h2>European oak</h2>
        <p class="mono mt-s">Quercus robur · Pomerania, Poland · quarter-sawn</p>
        <p class="lead mt-s">One tree fills the workshop for a season. Oak is dense enough to hold a thread-like tenon, pale enough to sit with wool, and willing to be re-sanded four or five times over its life.</p>
        <p class="body-muted mt-s">We buy from two mills within 380 km of the bench, air-dry for two years to 9 per cent, then machine oversize and rest the boards again before the final pass. Quarter-sawn stock is slower to produce and 30 per cent more expensive; it also moves less, which is the whole point of a chair that should last forty years.</p>
        <table class="spec mt-m">
          <tbody>
            <tr><th>Species</th><td>European oak, FSC mix</td></tr>
            <tr><th>Cut</th><td>Quarter-sawn, 52 and 34 mm</td></tr>
            <tr><th>Moisture</th><td>9% ± 1</td></tr>
            <tr><th>Finishes</th><td>Natural oil · white oil · smoked</td></tr>
            <tr><th>Repair</th><td>Soap, oil, wax — at home</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div class="material material--flip" id="wool">
      <div class="material__field material__field--wool"><span class="material__no mono">02</span></div>
      <div class="material__text">
        <h2>Gotland wool</h2>
        <p class="mono mt-s">Undyed · 620 g/m² · woven in Sweden</p>
        <p class="lead mt-s">Undyed wool from Gotland sheep, woven in a small mill in Kinna. It is grey, then greyer, then warmer as it ages — the colours are the animal's, not a dye house's.</p>
        <p class="body-muted mt-s">A wool seat is firmer than it looks and cool in summer. The covers on the Øresund and Halden are removable: four screws, two hooks, and the cover comes off for cleaning or replacement. We keep the pattern.</p>
        <table class="spec mt-m">
          <tbody>
            <tr><th>Fibre</th><td>100% Gotland wool, undyed</td></tr>
            <tr><th>Weight</th><td>620 g/m²</td></tr>
            <tr><th>Abrasion</th><td>40 000 Martindale</td></tr>
            <tr><th>Colours</th><td>Natural · oat · charcoal</td></tr>
            <tr><th>Care</th><td>Vacuum, cold sponge, re-cover</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div class="material" id="cord">
      <div class="material__field material__field--cord"><span class="material__no mono">03</span></div>
      <div class="material__text">
        <h2>Paper cord</h2>
        <p class="mono mt-s">Danish · 3 mm · 400 m per seat</p>
        <p class="lead mt-s">The Halden seat is woven from 400 metres of paper cord in a six-strand weave. It takes Ewa two days and, in return, needs nothing but a slightly damp cloth.</p>
        <p class="body-muted mt-s">Paper cord is twisted kraft paper — the same fibre as a strong envelope. It is springy, breathable, and it can be re-woven without touching the frame. We keep three colours and the loom.</p>
        <table class="spec mt-m">
          <tbody>
            <tr><th>Cord</th><td>3 mm twisted kraft paper</td></tr>
            <tr><th>Weave</th><td>Six-strand, 400 m per seat</td></tr>
            <tr><th>Colours</th><td>Natural · black · linen</td></tr>
            <tr><th>Repair</th><td>Re-weave in Gdańsk, one day</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div class="material material--flip" id="bronze">
      <div class="material__field material__field--bronze"><span class="material__no mono">04</span></div>
      <div class="material__text">
        <h2>Cast bronze</h2>
        <p class="mono mt-s">Sand-cast · unlacquered · it will darken</p>
        <p class="lead mt-s">The foot of the Lyng lamp is cast bronze, left raw. It starts the colour of a penny and ends the colour of a dark oak floor; that is the material doing its own finishing.</p>
        <p class="body-muted mt-s">Unlacquered metal is the only honest way to use it in furniture: a lacquer would scratch and then look worse than the patina it was hiding. Ours is sand-cast in a foundry outside Poznań.</p>
        <table class="spec mt-m">
          <tbody>
            <tr><th>Alloy</th><td>CuSn8 bronze, sand-cast</td></tr>
            <tr><th>Finish</th><td>Sand-blasted, unlacquered</td></tr>
            <tr><th>Ageing</th><td>Warm brown patina over 2–3 years</td></tr>
            <tr><th>Care</th><td>Dry cloth; no polish</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</section>

<section class="band on-dark section">
  <div class="wrap">
    {section_head("Fig. 06 — Joint", "The joint is the design.")}
    <div class="grid">
      <div class="g-a">
        <figure class="figure">
          <div class="figure__frame figure__frame--dark">
            <div class="figure__scroll">{joint_section()}</div>
          </div>
          <figcaption><span>Rail into leg · wedged through-tenon · 1:2</span><span>Used on every frame we make</span></figcaption>
        </figure>
      </div>
      <div class="g-b">
        <p class="lead">A wedged through-tenon is older than the chair it holds. The tenon passes right through the leg; two wedges, cut from the same board, split it from the end and lock it against the pull of the sitter.</p>
        <p class="body-muted mt-s">There is no glue in the load path, no screw to rust, and no way for the joint to fail quietly. If it loosens after thirty years, you tap it out, clean the shoulders and re-fit it — with a mallet, a block of wood and forty minutes.</p>
        <div class="annot mt-m">
          <div class="annot__row"><span>01</span><p>Tenon: 40 mm tall, 12 mm shoulder, cut to a gauge not a jig.</p></div>
          <div class="annot__row"><span>02</span><p>Wedges: oak offcut, driven across the grain of the tenon.</p></div>
          <div class="annot__row"><span>03</span><p>Peg: 10 mm, draw-bored 2 mm off-centre to pull the shoulder tight.</p></div>
        </div>
      </div>
    </div>
    <div class="grid mt-l">
      <div class="g-a">
        <figure class="figure">
          <div class="media media--3x2">
            <img src="assets/img/detail-joint.jpg" alt="Photograph of the wedged tenon joint in pale oak." width="1248" height="832" loading="lazy" decoding="async">
            <span class="media__cap">The same joint, 1:1</span>
          </div>
        </figure>
      </div>
      <div class="g-b">
        <p class="label">Fig. 07 — Cutting list</p>
        {cutting_list()}
        <p class="mono mt-s">One board · 2 400 × 310 × 52 mm · yield 71%</p>
      </div>
    </div>
  </div>
</section>

<section class="section" id="care">
  <div class="wrap">
    {section_head("Care", "How to keep it for forty years.")}
    <div class="split split--wide-left">
      <div>
        <div class="care-grid">
          <div class="care">
            <h3>Week one</h3>
            <p class="body-muted">Nothing. Let the piece settle for a week before loading it heavily. Keep it out of direct sun and away from radiators for the first month.</p>
          </div>
          <div class="care">
            <h3>Everyday</h3>
            <p class="body-muted">Wipe with a damp cloth and a little pH-neutral soap. No spray polish, no silicone, no microfibre on an oiled surface.</p>
          </div>
          <div class="care">
            <h3>Once a year</h3>
            <p class="body-muted">Re-oil with the kit that ships with the piece: a lint-free cloth, 20 ml of linseed oil and a small block of wax. Twenty minutes per chair.</p>
          </div>
          <div class="care">
            <h3>When it needs more</h3>
            <p class="body-muted">Write to us. Re-weaving a paper-cord seat, re-covering a wool cushion or re-cutting a tenon is a day's work in Gdańsk, and it is free within ten years.</p>
          </div>
        </div>
      </div>
      <div>
        <div class="plate">
          <p class="label mb-s">The repair register</p>
          <p class="lead">41 pieces have come back since 2016. 22 were re-oiled, 11 re-woven, 6 re-glued, 2 re-upholstered in a new wool. None were replaced.</p>
          <p class="mono mt-s">Last updated 14 December 2026</p>
        </div>
        <p class="mt-m"><a class="link" href="contact.html#enquire">Ask about a repair{arrow()}</a></p>
      </div>
    </div>
  </div>
</section>
"""
    return page(
        title="Materials & care",
        description="European oak, undyed Gotland wool, Danish paper cord and cast bronze: what the Nordhaus furniture is made from, how to care for it, and how the joints are repaired.",
        page_name="materials",
        body=body,
        active="materials.html",
    )


# ===========================================================================
# JOURNAL
# ===========================================================================

def journal():
    entries = [
        ("Craft", "One tree, seven parts", "journal-one-tree.html",
         "Between a felled oak outside Chojnice and eight numbered parts on a cutting plan: what a season of timber actually looks like.",
         "12 Sep 2026", "09 min"),
        ("Method", "Why we still cut dovetails by hand", "#dovetails",
         "A machine can make the same joint in nine seconds. It cannot make this one in nine seconds.",
         "21 Oct 2026", "04 min"),
        ("Rooms", "A room at 07:40", "#light",
         "Notes on the low February light that decides where every piece is photographed, and why we photograph in other people's houses.",
         "03 Jun 2026", "06 min"),
        ("Repair", "Forty-one chairs come home", "#repair",
         "The repair register, read plainly: what fails, what does not, and what we changed in the drawings because of it.",
         "14 Dec 2026", "07 min"),
    ]
    rows = "".join(
        f"""
      <a class="entry" href="{href}" id="{href.lstrip('#') if href.startswith('#') else ''}">
        <span class="entry__cat">{cat}</span>
        <span><span class="entry__title">{title}</span><span class="entry__excerpt">{ex}</span></span>
        <span class="entry__date">{date} · {mins}</span>
        <span class="entry__arrow">{arrow()}</span>
      </a>"""
        for cat, title, href, ex, date, mins in entries
    )

    body = f"""
<header class="page-head">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Nordhaus</a><span>/</span><span>Journal</span></nav>
    <div class="page-head__row">
      <div>
        <p class="label">Notes from the bench</p>
        <h1 class="mt-s">From the bench.</h1>
      </div>
      <p class="page-head__aside lead">Four or five times a year, one of us writes down something we learned the hard way — about timber, joints, or the light in a room.</p>
    </div>
  </div>
</header>

<section class="section section--tight">
  <div class="wrap">
    <div class="entries">{rows}</div>
  </div>
</section>

<section class="section section--flush-top">
  <div class="wrap">
    <div class="plate journal-note">
      <p class="label">Letters</p>
      <h2 class="mt-s">One letter per season.</h2>
      <p class="body-muted mt-s measure-sm">The cutting list, the timber we are working through, and what is on the bench. No offers.</p>
      <form class="newsletter newsletter--light mt-m" data-enquiry-form="studio@nordhaus.dk">
        <label class="sr-only" for="letter-email">Email address</label>
        <input id="letter-email" type="email" name="email" placeholder="you@example.com" required>
        <button type="submit">Subscribe</button>
      </form>
      <p class="form__note mt-s" data-form-note>Static site: the form opens your mail client. Nothing is stored.</p>
    </div>
  </div>
</section>
"""
    return page(
        title="Journal",
        description="Notes from the Nordhaus workshop: timber, joinery, rooms, and the repair register.",
        page_name="journal",
        body=body,
        active="journal.html",
    )


def journal_article():
    body = f"""
<article class="article">
  <header class="article__head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Nordhaus</a><span>/</span><a href="journal.html">Journal</a><span>/</span><span>One tree, seven parts</span></nav>
    <p class="label">Craft · 12 September 2026</p>
    <h1 class="mt-s">One tree,<br>seven parts.</h1>
    <p class="lead body-muted mt-s">Every autumn we buy a single oak and work through it until it is gone. This is what happens between the mill and eight numbered parts on a cutting plan.</p>
    <div class="article__meta">
      <span class="mono">Ewa Nowak</span>
      <span class="mono">Workshop lead</span>
      <span class="mono">9 min read</span>
      <span class="mono">Filed under Craft</span>
    </div>
  </header>

  <div class="article__body mt-l">
    <p>The oak arrives on a lorry in the last week of September, in boards that still smell of the yard. It is not a romantic moment. A tree is heavy, wet and awkward, and for the first two days it is mostly in the way.</p>
    <p>We buy one tree a year from a mill outside Chojnice, about 300 kilometres south of the workshop. The mill knows what we make, which matters more than the grade stamp: we need straight, clean stock for legs, and we can use a little figure in the crest rail, where a knot is a feature rather than a fault.</p>
    <p class="pull">A cutting plan is not an efficient use of a board. It is an honest one.</p>
    <p>Before any board is cross-cut, the drawing goes up on the wall and the cutting plan is marked in chalk. Eight parts, one chair, one board of 2 400 by 310 millimetres, and a known yield of about 71 per cent. The rest becomes wedges, pegs and stool stretchers — and then, at the end, kindling for the stove in the yard.</p>

    <figure class="figure mt-l">
      <div class="figure__frame">
        <div class="figure__scroll">{cutting_plan()}</div>
      </div>
      <figcaption><span>Fig. 08 — Cutting plan, one Øresund frame</span><span>Diagram, not to scale</span></figcaption>
    </figure>

    <h2>Why the parts are numbered</h2>
    <p>Each shape on the board gets a number, and each number is written on the end grain of the part in pencil. Three months later, when the chair is being dry-fitted, we can still tell which leg came from which end of the tree. When a customer asks why the two arms are slightly different colours, we can answer precisely: because they are. Oak is not a colour; it is a range.</p>
    <p>Numbering also makes the waste visible. If a board yields 71 per cent, the plan says so at the top. If a new drawing needs a ninth part, we see the extra board before it is bought, not after.</p>
    <h2>The two-year part</h2>
    <p>The tree is felled in winter, milled in spring, and stacked with stickers between the boards so air can move. It stays that way for two years, until a moisture meter pushed into the middle of a board reads nine per cent. Then it comes inside for a month, is machined oversize, and rests again.</p>
    <p>This is the part customers never see and the part that decides whether a chair is still tight in 2060. You cannot rush it, and you cannot fix it later. A board cut at 14 per cent will lose 3 millimetres across its width in a heated room; a joint that was tight in Gdańsk will be loose in a Copenhagen February.</p>
    <h2>What the offcuts are for</h2>
    <p>The wedges are cut from the same board as the tenon, because they need to move at the same rate. The pegs come from the straightest offcut. Anything longer than 300 millimetres becomes a stool stretcher; anything shorter becomes a sample for a customer deciding between natural oil and white oil.</p>
    <p>There is very little left. In a good year the stove gets one crate of kindling, and the workshop gets a chair. That seems like the right ratio.</p>
  </div>

  <div class="article__wide mt-l">
    <figure class="figure">
      <div class="media media--16x9">
        <img src="assets/img/workshop-timber.jpg" alt="Stacked pale oak boards air-drying in the timber store." width="1248" height="832" loading="lazy" decoding="async">
        <span class="media__cap">The 2024 tree, stickered and drying — third season</span>
      </div>
      <figcaption><span>Fig. 09 — Timber store, Pomerania</span><span>Photo: workshop archive</span></figcaption>
    </figure>
  </div>

  <div class="article__body mt-l">
    <p>If you would like to see the boards before they are chairs, the timber store is ten minutes from the bench and open on Fridays by arrangement. Bring a coat.</p>
    <p class="mt-l"><a class="link" href="journal.html">Back to the journal{arrow()}</a></p>
  </div>
</article>

<section class="section">
  <div class="wrap">
    {section_head("Next", "Read next")}
    <div class="entries">
      <a class="entry" href="journal.html#dovetails">
        <span class="entry__cat">Method</span>
        <span><span class="entry__title">Why we still cut dovetails by hand</span><span class="entry__excerpt">Nine seconds, versus an afternoon.</span></span>
        <span class="entry__date">21 Oct 2026</span>
        <span class="entry__arrow">{arrow()}</span>
      </a>
      <a class="entry" href="piece-oresund.html">
        <span class="entry__cat">Piece</span>
        <span><span class="entry__title">Øresund lounge chair</span><span class="entry__excerpt">The measured drawing, the joint section and the specification.</span></span>
        <span class="entry__date">2021 —</span>
        <span class="entry__arrow">{arrow()}</span>
      </a>
    </div>
  </div>
</section>
"""
    return page(
        title="One tree, seven parts",
        description="From a felled oak outside Chojnice to eleven numbered parts on a cutting plan: the Nordhaus timber year, written by workshop lead Ewa Nowak.",
        page_name="journal",
        body=body,
        active="journal.html",
    )


# ===========================================================================
# CONTACT
# ===========================================================================

def contact():
    options = "".join(f'<option value="{p["name"]}">{p["name"]} — {p["type"].lower()}</option>' for p in PIECES)
    body = f"""
<header class="page-head">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Nordhaus</a><span>/</span><span>Contact</span></nav>
    <div class="page-head__row">
      <div>
        <p class="label">Copenhagen studio · Gdańsk workshop</p>
        <h1 class="mt-s">Come and<br>sit in it.</h1>
      </div>
      <p class="page-head__aside lead">Write to us about a piece, a repair, a project or a visit. Whoever answers has been on the bench this month — usually Ewa or Mikkel.</p>
    </div>
  </div>
</header>

<section class="section section--tight" id="enquire">
  <div class="wrap">
    <div class="split split--wide-left">
      <div>
        <div class="grid">
          <div class="g-a">
            <p class="label">Studio</p>
            <h3 class="mt-s">Refshalevej 213A</h3>
            <p class="body-muted">1432 Copenhagen K, Denmark<br>Thursday–Saturday, 11–17<br>No appointment needed.</p>
            <p class="mono mt-s">+45 32 14 08 90</p>
            <p class="mono">studio@nordhaus.dk</p>
          </div>
          <div class="g-b">
            <p class="label">Workshop</p>
            <h3 class="mt-s">ul. Doki 1</h3>
            <p class="body-muted">80-958 Gdańsk, Poland<br>Fridays by arrangement<br>Ring the bell on the loading dock.</p>
            <p class="mono mt-s">+48 58 300 21 40</p>
            <p class="mono">bench@nordhaus.dk</p>
          </div>
        </div>

        <div class="facts facts--stack mt-l">
          <div><span class="mono">By train</span><strong>Ten minutes on foot</strong><p>From Refshaleøen stop, bus 2A; or 20 minutes by bike from Nyhavn.</p></div>
          <div><span class="mono">By car</span><strong>Park at the loading dock</strong><p>Two spaces for visitors; the gate closes at 18.</p></div>
          <div><span class="mono">Trade &amp; press</span><strong>trade@nordhaus.dk</strong><p>CAD files, finish samples and photography on request.</p></div>
        </div>

        <div class="plate mt-l">
          <p class="label mb-s">Repairs</p>
          <p class="body-muted">Send a photograph and the number stamped under the seat rail. Most repairs can be quoted from that, and we will tell you honestly if a repair is not worth the journey.</p>
        </div>
      </div>

      <div>
        <div class="form-card">
          <p class="label">Enquiry</p>
          <h2 class="mt-s">Tell us what you need.</h2>
          <form class="form mt-m" data-enquiry-form="studio@nordhaus.dk">
            <div class="form__row">
              <label class="field"><span>Name</span><input type="text" name="name" autocomplete="name" required></label>
              <label class="field"><span>Email</span><input type="email" name="email" autocomplete="email" required></label>
            </div>
            <label class="field"><span>Piece</span>
              <select name="piece">
                <option value="">A general enquiry</option>
                {options}
                <option value="Repair">A repair</option>
                <option value="Trade">Trade or press</option>
              </select>
            </label>
            <label class="field"><span>Finish</span><input type="text" name="finish" data-finish-input placeholder="Natural oil, white oil, smoked…"></label>
            <label class="field"><span>Message</span><textarea name="message" rows="4" placeholder="What are you furnishing, and by when?"></textarea></label>
            <div class="btn-row">
              <button class="btn" type="submit">Send enquiry{arrow()}</button>
            </div>
            <p class="form__note" data-form-note>This is a static site: the form opens your mail client with the message ready to send. Nothing is stored or tracked. You can also write to studio@nordhaus.dk.</p>
          </form>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="band on-dark section section--tight">
  <div class="wrap">
    <div class="split split--middle">
      <div>
        <p class="label">Studio calendar</p>
        <h2 class="mt-s">Closed 21 Dec – 6 Jan.</h2>
        <p class="body-muted mt-s measure-sm">The workshop closes for two weeks over midwinter; the bench is too cold to glue. Orders placed in December are drawn in January and cut in February.</p>
      </div>
      <div class="facts facts--stack">
        <div><span class="mono">Next open day</span><strong>Friday 6 February 2027</strong><p>Bench tours at 10, 13 and 15. Twelve places.</p></div>
        <div><span class="mono">Lead times</span><strong>4–12 weeks</strong><p>Quoted per piece, in writing.</p></div>
      </div>
    </div>
  </div>
</section>
"""
    return page(
        title="Contact & visits",
        description="Visit the Nordhaus studio on Refshaleøen in Copenhagen, or the workshop on the Gdańsk shipyard. Enquiries, repairs, trade and press.",
        page_name="contact",
        body=body,
        active="contact.html",
    )


# ===========================================================================
# BRAND
# ===========================================================================

def brand():
    colors = [
        ("Paper", "#F2ECE3", "Page ground. Never pure white.", "paper"),
        ("Ink", "#16130F", "Primary text on paper.", "ink"),
        ("Brand brown", "#4D3C29", "Sampled from the logo. Buttons, marks, accents.", "brand"),
        ("Oak", "#A8855F", "Derived tint. Links and focus on dark grounds.", "oak"),
        ("Night", "#0C0B09", "Dark bands, footer, technical drawings.", "night"),
        ("Muted", "#6E6459", "Secondary text on paper.", "muted"),
    ]
    swatches = "".join(
        f"""<div class="swatch-card">
          <div class="swatch-card__chip" style="background:{hexv}"></div>
          <div class="swatch-card__meta"><strong>{name}</strong><code>{hexv}</code><p class="mono" style="margin-top:4px">{use}</p></div>
        </div>"""
        for name, hexv, use, _ in colors
    )

    body = f"""
<header class="page-head">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Nordhaus</a><span>/</span><span>Brand standard</span></nav>
    <div class="page-head__row">
      <div>
        <p class="label">The living document</p>
        <h1 class="mt-s">Measured,<br>not decorated.</h1>
      </div>
      <p class="page-head__aside lead">This page draws the system: colour, type, the drawing language and the components used across the site. The written standard is in <a href="BRAND.md">BRAND.md</a>.</p>
    </div>
  </div>
</header>

<section class="section section--tight">
  <div class="wrap">
    {section_head("01 — Logo", "An N inside a house.")}
    <div class="grid">
      <div class="g-a">
        <div class="logo-plate logo-plate--light">
          <img src="assets/logos/lockup-brown.png" alt="Nordhaus logo: the mark and wordmark in brand brown." width="1200" height="301">
        </div>
      </div>
      <div class="g-b">
        <div class="logo-plate logo-plate--dark">
          <img src="assets/logos/mark-white.png" alt="The Nordhaus mark in white on near-black." width="480" height="622" style="width:96px">
        </div>
      </div>
    </div>
    <div class="grid mt-m">
      <div class="g-c">
        <p class="label">Mark</p>
        <p class="body-muted mt-s">The mark is a monoline N built from a house: two verticals, a 45° diagonal and a gabled top. Use the supplied PNGs — never redraw, rotate, outline or stretch it. Clear space is half the width of the mark on all sides.</p>
      </div>
      <div class="g-d">
        <p class="label">Wordmark</p>
        <p class="body-muted mt-s">Where the liquid glass lock-up is not appropriate (site header, favicon, embroidery), set NORDHAUS in Familjen Grotesk 600, +0.28em tracking, uppercase — as in the supplied <code class="mono">lockup-brown.png</code>. The brown is <code class="mono">#4D3C29</code>; on dark grounds use white.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--flush-top">
  <div class="wrap">
    {section_head("02 — Colour", "Warm paper, dark oak, one brown.")}
    <div class="swatch-grid">{swatches}</div>
    <p class="body-muted mt-m measure">The palette is warm neutrals and one brand brown sampled from the logo. No second accent colour: emphasis comes from scale, rules and the dark band. On the night ground, the brown is replaced by its oak tint so text and lines stay legible.</p>
  </div>
</section>

<section class="section section--flush-top">
  <div class="wrap">
    {section_head("03 — Type", "Grotesque, mono, nothing else.")}
    <div class="specimen">
      <div class="specimen__label"><span class="label">Display · Familjen Grotesk 500</span><span class="mono">clamp(2.55rem, 5.4vw, 5.25rem) · -0.035em</span></div>
      <p class="h1-demo">Furniture for the long, low light.</p>
    </div>
    <div class="specimen">
      <div class="specimen__label"><span class="label">Heading · 500</span><span class="mono">clamp(1.85rem, 3.1vw, 3.1rem)</span></div>
      <p class="h2-demo">A chair is a drawing you can sit in.</p>
    </div>
    <div class="specimen">
      <div class="specimen__label"><span class="label">Lead · 400</span><span class="mono">1.375rem / 1.48</span></div>
      <p class="lead">Six pieces, cut from Baltic oak and finished by hand in a workshop on the Gdańsk shipyard.</p>
    </div>
    <div class="specimen">
      <div class="specimen__label"><span class="label">Body · 400</span><span class="mono">1.0625rem / 1.62</span></div>
      <p class="body-muted measure">Every chair leaves the bench with its own measurement sheet — signed, dated, and filed under the name of whoever will live with it. Nothing is upholstered before it is sold.</p>
    </div>
    <div class="specimen">
      <div class="specimen__label"><span class="label">Label · IBM Plex Mono 400</span><span class="mono">0.6875rem · +0.16em · uppercase</span></div>
      <p class="label">Fig. 02 — Cutting plan, Øresund, one chair · W 640 · D 780 · H 720</p>
    </div>
  </div>
</section>

<section class="section section--flush-top">
  <div class="wrap">
    {section_head("04 — Drawing language", "Every claim gets a dimension.")}
    <div class="grid">
      <div class="g-a">
        <figure class="figure">
          <div class="figure__frame"><div class="figure__scroll">{chair_elevation()}</div></div>
          <figcaption><span>Elevation with dimension lines</span><span>Hairline, 0.7 – 1 px</span></figcaption>
        </figure>
      </div>
      <div class="g-b">
        <p class="body-muted">The logo's 45° cuts and gabled roof become the site's graphic language: hairline rules, corner registration ticks, chamfered button corners and measured drawings. Dimension lines run to the object they describe, with end ticks and figures in mono — never as decoration without a number.</p>
        <p class="body-muted mt-s">Drawings sit on paper or night plates with a 1 px border. Where a dimension cannot be legible on a phone, the figure scrolls horizontally instead of shrinking below 11 px.</p>
        <div class="token-table-wrap">
          <table class="token-table">
            <tbody>
              <tr><th>Rule weight</th><td>1 px, <code>rgba(22,19,15,.16)</code>; strong <code>.36</code></td></tr>
              <tr><th>Chamfer</th><td>12 px cut, bottom-right corner</td></tr>
              <tr><th>Radius</th><td>0 on surfaces; circles only for swatches</td></tr>
              <tr><th>Gutter</th><td><code>clamp(20px, 4vw, 56px)</code></td></tr>
              <tr><th>Max width</th><td>1560 px</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--flush-top">
  <div class="wrap">
    {section_head("05 — Components", "Live, not screenshots.")}
    <div class="grid">
      <div class="g-c">
        <p class="label mb-s">Buttons and links</p>
        <div class="btn-row"><a class="btn" href="collection.html">See the collection{arrow()}</a><a class="btn btn--ghost" href="contact.html">Book a visit</a></div>
        <p class="mt-m"><a class="link" href="collection.html">A text link{arrow()}</a></p>
        <p class="label mt-m mb-s">Filter chips</p>
        <div class="chips"><button class="chip" type="button" aria-pressed="true">Seating <span class="chip__count">02</span></button><button class="chip" type="button" aria-pressed="false">Tables <span class="chip__count">01</span></button></div>
      </div>
      <div class="g-d">
        <p class="label mb-s">Specification table</p>
        <table class="spec">
          <tbody>
            <tr><th>Overall</th><td>W 640 · D 780 · H 720</td></tr>
            <tr><th>Seat height</th><td>380 mm</td></tr>
            <tr><th>Frame</th><td>Solid European oak</td></tr>
            <tr><th>Lead time</th><td>8–10 weeks</td></tr>
          </tbody>
        </table>
        <p class="label mt-m mb-s">Swatches</p>
        <div class="swatches">
          <button class="swatch swatch--neutral" type="button" aria-pressed="true" aria-label="Natural oil"></button>
          <button class="swatch swatch--white" type="button" aria-pressed="false" aria-label="White oil"></button>
          <button class="swatch swatch--smoked" type="button" aria-pressed="false" aria-label="Smoked oak"></button>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="band on-dark section">
  <div class="wrap">
    {section_head("06 — Voice", "Measurements, not adjectives.")}
    <div class="grid">
      <div class="g-c">
        <p class="lead">Write like a cabinetmaker explaining a joint: specific, dry, unhurried. Prefer a number to a superlative. Name what failed and what it cost.</p>
        <p class="body-muted mt-s">First person plural. Short sentences. No “curated”, “timeless”, “artisanal”, “elevate”. A piece is made, not crafted. Say where it is made and by whom.</p>
      </div>
      <div class="g-d">
        <div class="voice-row"><span class="label">Write</span><p>“The back leans at 22°, 4 mm lower than in 2021, because the drawing said it should be.”</p></div>
        <div class="voice-row"><span class="label">Not</span><p>“A timeless silhouette, crafted to elevate your living space.”</p></div>
        <div class="voice-row"><span class="label">Accessibility</span><p>Body text meets 4.5:1 on both grounds. Every image has a description of the object and its finish. Motion is one-way, 16 px, and off under <code class="mono">prefers-reduced-motion</code>.</p></div>
        <div class="voice-row"><span class="label">Formats</span><p>Photography 4:5 for objects, 3:2 for rooms. No stock imagery. Drawings are SVG, drawn to the same scale as the piece.</p></div>
      </div>
    </div>
  </div>
</section>
"""
    return page(
        title="Brand standard",
        description="The Nordhaus brand standard: colour tokens sampled from the logo, type scale, drawing language, components and voice.",
        page_name="brand",
        body=body,
    )


# ===========================================================================
# 404
# ===========================================================================

def not_found():
    body = f"""
<section class="section" style="padding-top:calc(var(--hdr-h) + 60px)">
  <div class="wrap">
    <p class="label">404 · Off the cutting plan</p>
    <h1 class="mt-s">This page<br>was an offcut.</h1>
    <p class="lead body-muted mt-s measure-sm">The address does not exist — or it did, and we have since re-drawn it. The collection, the workshop and the journal are all still where you left them.</p>
    <div class="btn-row mt-m">
      <a class="btn" href="index.html">Back to the house{arrow()}</a>
      <a class="btn btn--ghost" href="collection.html">See the collection</a>
    </div>
  </div>
</section>
"""
    return page(
        title="Page not found",
        description="This page does not exist.",
        page_name="404",
        body=body,
    )


# ===========================================================================
# Build
# ===========================================================================

PAGES = {
    "index.html": home,
    "collection.html": collection,
    "piece-oresund.html": piece_page,
    "studio.html": studio,
    "materials.html": materials,
    "journal.html": journal,
    "journal-one-tree.html": journal_article,
    "contact.html": contact,
    "brand.html": brand,
    "404.html": not_found,
}


def main():
    for filename, builder in PAGES.items():
        html = builder()
        (ROOT / filename).write_text(html, encoding="utf-8")
        print(f"wrote {filename:28} {len(html) / 1024:6.1f} kB")


if __name__ == "__main__":
    main()
