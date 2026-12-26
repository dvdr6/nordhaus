<div align="center">

<img src="assets/logos/lockup-brown.png" alt="Nordhaus — mark and wordmark" width="420">

### Furniture workshop · Baltic oak · Est. 2014

A static website for **Nordhaus**, a small Scandinavian furniture workshop:
six pieces in solid oak, made to order and built to be repaired.

</div>

---

## What is in here

A complete, framework-free static site — plain HTML, one CSS file, one small
progressive-enhancement JS file. **No build step is required to view or deploy it.**

| Page | What it does |
| --- | --- |
| [`index.html`](index.html) | The house: hero, workshop, collection preview, the cutting-plan method band, materials, journal, visit |
| [`collection.html`](collection.html) | All six pieces, filterable by type, each with an expandable specification |
| [`piece-oresund.html`](piece-oresund.html) | The Øresund lounge chair: gallery, live finish swatches, measured elevation and plan, joint section, specification, print-to-PDF spec sheet |
| [`studio.html`](studio.html) | Workshop, four rules, the people, a short history |
| [`materials.html`](materials.html) | Oak, wool, paper cord, bronze; the joint; the cutting list; care, repair and the repair register |
| [`journal.html`](journal.html) | Notes from the bench |
| [`journal-one-tree.html`](journal-one-tree.html) | Long-read: “One tree, seven parts” |
| [`contact.html`](contact.html) | Studio and workshop addresses, visits, enquiry form (opens your mail client) |
| [`brand.html`](brand.html) | The brand standard drawn live: colour, type, drawing language, components, voice |
| [`404.html`](404.html) | Off the cutting plan |

The written design standard is [`BRAND.md`](BRAND.md). Read it before changing
anything visual.

## Run it locally

```bash
# any static server works
python3 -m http.server 8000
# then open http://localhost:8000
```

Opening `index.html` directly from disk also works — fonts are self-hosted, so
the site needs **no network requests at all**.

## The supplied logo files

The four PNGs supplied for this project are kept in `assets/brand/` at their
original 2000 × 2000 size, and trimmed web versions are generated in
`assets/logos/`.

<table>
<tr>
<td align="center" width="25%">
<img src="assets/brand/nordhaus_logo.png" alt="Nordhaus mark, black on transparent" width="170"><br>
<sub><b>nordhaus_logo.png</b><br>Mark · black on transparent</sub>
</td>
<td align="center" width="25%">
<img src="assets/brand/nordhaus_logo_color.png" alt="Nordhaus mark in brand brown" width="170"><br>
<sub><b>nordhaus_logo_color.png</b><br>Mark · #4D3C29, the brand brown</sub>
</td>
<td align="center" width="25%">
<img src="assets/brand/nordhaus_logo_white.png" alt="Nordhaus mark in white on black" width="170"><br>
<sub><b>nordhaus_logo_white.png</b><br>Mark · white, for dark grounds</sub>
</td>
<td align="center" width="25%">
<img src="assets/brand/nordhaus_logo_full.png" alt="Nordhaus lockup: mark and wordmark" width="170"><br>
<sub><b>nordhaus_logo_full.png</b><br>Lock-up · mark + wordmark</sub>
</td>
</tr>
</table>

Where each one is used:

- **`nordhaus_logo_color.png`** → the brand colour was sampled from this file
  (`#4D3C29`). Trimmed to `assets/logos/mark-brown.png`, used in the site header
  and the favicon.
- **`nordhaus_logo_white.png`** → trimmed and keyed to
  `assets/logos/mark-white.png`, used in the footer and on dark grounds.
- **`nordhaus_logo_full.png`** → trimmed to `assets/logos/lockup-brown.png`,
  shown on the brand page and above.
- **`nordhaus_logo.png`** → the black master, kept unmodified as the source of
  the `mark-ink.png` variant.

## Structure

```
index.html … 404.html          the pages (generated output, committed)
assets/
  css/site.css                 the whole design system, one file
  js/site.js                   header, mobile sheet, filters, swatches, mailto forms
  img/                         photography used on the site
  fonts/                       self-hosted Familjen Grotesk + IBM Plex Mono (woff2)
  logos/                       trimmed web versions of the supplied marks + favicon
  brand/                       the four supplied PNGs, untouched
tools/
  build.py                     writes the HTML pages from content + partials
  layout.py                    shared header/footer + the hand-drawn SVG figures
BRAND.md                       the design standard
AGENTS.md                      one instruction for agents working in this repo
```

All pages share the chrome and the SVG technical drawings through
`tools/build.py`. The committed HTML is the site; the generator is optional
housekeeping:

```bash
python3 tools/build.py        # rewrite all pages
```

## Design notes

- **Palette:** warm paper `#F2ECE3`, ink `#16130F`, brand brown `#4D3C29`
  sampled from the logo, oak tint `#A8855F` for dark grounds, night `#0C0B09`.
- **Type:** Familjen Grotesk (Swedish grotesque) for everything structural;
  IBM Plex Mono for measurements, labels and the drafting language. Both are
  self-hosted as latin-subset woff2 in `assets/fonts/` (SIL OFL 1.1).
- **The logo drives the layout:** the mark is a monoline N inside a house, built
  from 45° cuts and hairline strokes. That becomes corner registration ticks,
  1 px rules, a 12 px chamfer on buttons, and the dimensioned drawings.
- **The product visual is a drawing, not a lifestyle photo:** the Øresund page
  carries a real measured elevation, a plan, a joint section and a cutting
  plan, with the dimensions matching the specification table.

## Content status

The brand, the people, the addresses, the prices and the copy are **written
placeholder content for this demo**. The photography is **AI-generated imagery
standing in for real product photographs** — no claim is made that these are
photographs of existing Nordhaus products. Replace the images in
`assets/img/` and the copy in `tools/build.py` before publishing commercially.

The enquiry forms are static: they open the visitor's mail client
(`mailto:`), and nothing is stored or tracked.

## Deploy

Any static host works. GitHub Pages:

1. Settings → Pages → Source: *Deploy from a branch*
2. Branch `main`, folder `/ (root)`
3. `index.html` is the entry point; `404.html` is picked up automatically

## License

Site code: MIT. Logo files: © Nordhaus (supplied by the project owner).
Fonts: Familjen Grotesk (Swedish Type Foundry) and IBM Plex Mono (IBM), both
SIL OFL 1.1, self-hosted. Photography: AI-generated stand-ins, free to replace.
