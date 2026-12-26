# NORDHAUS — brand & design standard

Read this before designing, building or writing anything in this repository.

---

## 1. Who it is for, and the idea in one line

**For:** someone furnishing a room for twenty years — a person who will check a
seat height, ask what a finish is made of, and wants to know the thing can be
repaired.

**Idea in one line:** *A workshop that publishes its measurements.* Six pieces,
one material, drawn full size and built to be taken apart.

The sentence that has to be true on every screen:

> Someone brings **a measurement and a room**, does **a piece cut from one board
> of Baltic oak**, and can now see **exactly how it is jointed, how it is
> repaired, and how it will age.**

The surprising change we show: **the drawing is the product.** Photographs
flatter; dimensions do not. So the signature visual is a dimensioned elevation,
a joint section and a cutting plan — not a mood shot.

## 2. Voice

Plain, specific, unhurried, in the first person plural. A cabinetmaker explaining
a joint to a curious customer.

**Do**
- Prefer a number to an adjective: “the back leans at 22°”, “620 g/m²”, “41 days on the bench”.
- Name what failed and what it cost: “the arm is 4 mm lower than in 2021, because the drawing said it should be”.
- Say where and by whom: “Gdańsk, bench 2, planed by hand”.
- Short sentences. Concrete nouns. Full stops.
- Own the constraint: “the bench is too cold to glue”.

**Don’t**
- No “curated”, “timeless”, “artisanal”, “elevate”, “crafted with care”, “Scandi soul”.
- No exclamation marks. No superlatives. No claims about “sustainability” without a fact behind it.
- No luxury vapour: no “icon”, no “investment piece”.

Example, approved:

> “Nothing is cut until it is ordered. That sounds like a small thing; it means
> the workshop is quiet, the oak is dry, and nobody is sanding a chair that
> already exists.”

## 3. Colour tokens

Sampled from `assets/brand/nordhaus_logo_color.png` (`#4D3C29`). One brand
colour; emphasis comes from scale, rules and the dark band — never from a second
accent.

| Token | Hex | Role |
| --- | --- | --- |
| `--paper` | `#F2ECE3` | Page ground. Warm unbleached paper. Never pure white. |
| `--paper-2` | `#E8DFD2` | Recessed panels, image backing, logo plates. |
| `--paper-3` | `#DCD1C0` | Placeholder fills, rules on imagery. |
| `--ink` | `#16130F` | Primary text on paper. |
| `--muted` | `#6E6459` | Secondary text. |
| `--faint` | `#6F6558` | Captions, indices, tertiary labels (4.9:1 on paper; `#A19584` on night). |
| `--brand` | `#4D3C29` | The logo brown: primary buttons, marks, section accents. |
| `--brand-deep` | `#382B1D` | Button hover / pressed. |
| `--oak` | `#A8855F` | Derived tint. Links and focus on dark grounds. |
| `--oak-light` | `#C9AC8A` | Drawing parts on dark, focus rings on dark. |
| `--night` | `#0C0B09` | Dark bands, figures, footer. |
| `--night-2` | `#15120F` | Raised surface on dark. |
| `--on-dark` | `#EFE8DD` | Text on night. |
| `--on-dark-muted` | `#A79C8E` | Secondary text on night. |
| `--line` | `rgba(22,19,15,.16)` | Hairline rules on paper. Strong: `.36`. |
| `--line-light` | `rgba(239,232,221,.16)` | Hairline rules on night. Strong: `.4`. |

**Rule:** on `--night`, the brand brown is invisible — use `--oak` / `--oak-light`
instead. Never place `#4D3C29` text on `#0C0B09`.

Contrast: ink on paper 18.6:1; muted on paper 4.9:1; faint on paper 4.9:1;
on-dark on night 16.9:1; on-dark-muted on night 7.3:1; oak on night 5.8:1;
paper on brand 9:1. Hero type over photography sits on the brightest part of the
frame at 8:1; the hero eyebrow is forced darker (`#3C342B`) for this reason. Body copy must stay at or
above 4.5:1 in both themes.

## 4. Type

| Role | Family | Size / weight / tracking |
| --- | --- | --- |
| Display (h1) | Familjen Grotesk 500 | `clamp(2.55rem, 5.4vw, 5.25rem)`, line-height 1.04, `-0.035em` |
| Section (h2) | Familjen Grotesk 500 | `clamp(1.85rem, 3.1vw, 3.1rem)`, `-0.022em` |
| Sub (h3) | Familjen Grotesk 500 | `clamp(1.2rem, 1.5vw, 1.5rem)`, `-0.014em` |
| Lead | Familjen Grotesk 400 | `clamp(1.0625rem, 1.15vw + .72rem, 1.375rem)`, 1.48 |
| Body | Familjen Grotesk 400 | `clamp(1rem, .62vw + .85rem, 1.0625rem)`, 1.62 |
| Label / spec | IBM Plex Mono 400 | `0.6875rem`, `+0.16em`, uppercase |
| Figure annotation | IBM Plex Mono 400 | `0.625–0.8125rem`, `+0.04–0.1em` |

Familjen Grotesk is a Swedish grotesque — chosen because the subject is
Scandinavian and the letterforms hold up at display size without decoration.
IBM Plex Mono carries every number, dimension and annotation so that
measurements read as data, not copy.

Fallbacks: `"Helvetica Neue", Helvetica, Arial, sans-serif` and
`ui-monospace, SFMono-Regular, Menlo, monospace`. Both families are **self-hosted**
as latin-subset woff2 in `assets/fonts/` with `@font-face` rules in
`assets/css/fonts.css` (SIL OFL 1.1). The site makes no third-party requests.

**Never** set a measurement in Familjen Grotesk. Numbers are mono.
**Never** use the display size for two statements on one screen.

## 5. Layout

- Max width **1560 px**; gutter `clamp(20px, 4vw, 56px)`.
- 12-column grid, `gap: var(--gutter)`. Placement helpers: `.g-a` (1–6),
  `.g-b` (7–12), `.g-c` (1–5), `.g-d` (6–12). Everything stacks below 860 px.
- Section rhythm: `padding-block: clamp(56px, 7.5vw, 128px)`.
- **Radius 0** on all surfaces. Circles only for finish swatches and material dots.
- **One chamfer**, 12 px, bottom-right only, on primary buttons and the
  collection's “study” affordance (`clip-path`). It is the logo's 45° cut.
- Hairline rules (1 px) separate and index everything: section heads, spec rows,
  journal entries, footer columns.
- Header is fixed, 76 px (64 px on phones), transparent over the hero and
  `rgba(242,236,227,.92)` with blur once scrolled.

## 6. How to depict the product

**Medium:** technical drawing first, photography second. Photography shows the
object and its material; drawings show the decisions.

### The worked example (must survive any redesign)

The Øresund lounge chair, `piece-oresund.html`, section `#drawing`:

1. **Elevation, 1:10, dimensioned** — W 640, H 720, seat height 380, arm 560.
   Drawn as SVG with 0.7–1 px strokes, end ticks and mono figures. A scale bar
   sits bottom-left; the title “Elevation · 1:10” bottom-right.
2. **Plan, 1:10** — 640 × 780, four legs inside the seat envelope.
3. **Joint section, 1:2** — the wedged through-tenon, with a 40 mm tenon, 12 mm
   shoulder, 10 mm draw-bored peg. Annotated with leaders, not a legend.
4. **Cutting plan** — 11 numbered parts on one 2 400 × 310 mm board, yield 71 %,
   next to the printed cutting list. Numbered parts match the list one-to-one.
5. **Specification table** — mono, right-aligned values, identical numbers to the
   drawing. If the drawing says 380, the table says 380.

**State cues:** finish swatches (natural oil / white oil / smoked) are real
buttons with `aria-pressed` and a finite-state label above them; they change the
label above them, not the photograph. No fake 3D.

**Phone crop:** drawings inside `.figure__scroll` keep a **560 px minimum width**
and scroll horizontally rather than shrinking. Labels never go below 11 px.
The gallery becomes a 4:5 image with two square thumbs beneath; the buy column
un-sticks and follows the image.

**Reduced-motion frame:** with `prefers-reduced-motion: reduce` nothing moves —
no reveals, no image scale on hover, no arrow translation. The page must read
identically as a still frame: the drawing, the numbers and the captions carry
everything.

**Glance check (the five-second test):** cover the headline and nav. A stranger
should be able to say (a) it is a furniture workshop, (b) this is a lounge chair,
(c) here is exactly how big it is and how it is jointed, (d) it can be repaired.
If the scene could sell a mattress or a perfume, it has failed.

**Never:** stock photography of smiling people, styled flat-lays, 3D renders
pretending to be photographs, decorative charts, or a dimension line without a
number.

## 7. Components

| Component | Spec |
| --- | --- |
| Primary button | brand brown, paper text, mono 0.6875rem `+0.14em` uppercase, 15/24 px padding, 12 px chamfer, hover `--brand-deep` + 1 px rise, focus = inset 1 px ring inside the chamfer |
| Ghost button | 1 px `--line-strong` inset, ink text, hover 5.5 % ink wash |
| Text link | mono 0.6875rem uppercase, 1 px bottom rule, arrow translates 5 px on hover |
| Chip / filter | 1 px border, pressed = ink fill + paper text, count at 55 % opacity |
| Collection card | 4:5 image on `--paper-2`, index top-left, action tag bottom-left on hover, hairline above the body, mono dimensions row, native `<details>` for the spec |
| Spec table | mono 0.8125rem; `th` 46 % width in 0.625rem uppercase `--muted`; values right-aligned; 1 px row rules |
| Facts strip | 4 columns, rules between, mono number above a 1.0625rem statement |
| Journal row | 130 / 1fr / 150 / 28 px columns; hover: 4.5 % brown wash + 10 px indent |
| Figure plate | 1 px `--line-strong`, paper or night ground, `padding: clamp(10px, 1.6vw, 26px)`, mono caption row beneath, split left/right |
| Annotation row | 26 px index + text, 1 px rules, used beside photographs |
| Contact | none. No addresses, emails, phone numbers, opening hours or forms appear on the site. |

## 8. Motion

- One gesture: **16 px rise + fade**, 900 ms, `cubic-bezier(.22,.68,.18,1)`, once
  per element via `IntersectionObserver`. Stagger with `--d: 80ms` steps.
- Hover: images scale 1.028 over 900 ms; arrows translate 5 px over 350 ms;
  buttons rise 1 px.
- The mobile navigation sheet translates from −102 % over 550 ms.
- Nothing loops, nothing parallaxes, nothing autoplays.
- Everything collapses to 0.001 ms under `prefers-reduced-motion: reduce`.

## 9. Imagery

- Two crops: **4:5** for objects, **3:2 / 16:9** for rooms and process.
- Warm, low, directional daylight; plaster, oak, wool, bone. No props except a
  jug, a book, a stack of paper.
- Photographs always carry a mono caption (object, place, time) in a paper or
  night plate at the bottom-left.
- Drawings are inline SVG, authored by hand in the pages, using `currentColor`
  and the same part fills on light and dark grounds.
- **Current status:** all photography in `assets/img/` is AI-generated stand-in
  imagery. Replace with real product photography before commercial use.

## 10. Accessibility

- Body text ≥ 4.5:1 on both grounds; large display type ≥ 3:1.
- Skip link; one `<h1>` per page; landmarks (`header`, `nav`, `main`, `footer`).
- The mobile sheet is `aria-expanded` / `aria-hidden` with Escape to close.
- Filters are `button[aria-pressed]` with an `aria-live` result count.
- Swatches are `button[aria-pressed]` with `aria-label`; state never relies on
  colour alone (the label text changes).
- Every image has a description of the object and its finish; decorative SVGs are
  `aria-hidden`, technical SVGs have `role="img"` and a full `aria-label`.
- Focus is visible everywhere; the chamfered button uses an inset ring because
  `clip-path` would crop an outer outline.
- Nothing is hidden behind hover alone: dimensions and specs are in the DOM.
- No contact details are published; there is nothing to harvest and nothing to answer that the workshop cannot.

## 11. Checklist before shipping a change

- [ ] Numbers on the page match the drawing, the table and the photograph caption.
- [ ] Any dimension visible is legible at 320 px (scrolls, never shrinks below 11 px).
- [ ] No new colour outside the token table; dark grounds use the oak tints.
- [ ] Voice: could a cabinetmaker say this sentence out loud without wincing?
- [ ] One `<h1>`; heading order intact; focus visible; alt text describes object + finish.
- [ ] Reduced motion stills read correctly.
- [ ] Brand brown never sits on night; contrast checked in both themes.
- [ ] New bitmap images compressed (≤ 200 kB) and given width/height.
- [ ] Header, footer and drawings kept in sync across the ten pages.

## 12. Where things live

| Thing | File |
| --- | --- |
| Tokens, all components, responsive rules, print | `assets/css/site.css` (sections 1–21) |
| Behaviour (nav, filters, swatches, print) | `assets/js/site.js` |
| Header, footer, nav sheet, page shell | the top and bottom of each `*.html` file |
| Technical drawings (elevation, plan, joint, cutting plan) | inline `<svg class="drawing">` in `piece-oresund.html`, `index.html`, `materials.html`, `journal-one-tree.html` |
| Copy and page structure | the `*.html` files |
| Logo assets | `assets/brand/` (originals), `assets/logos/` (trimmed web versions) |
| Photography | `assets/img/` |
| Webfonts | `assets/fonts/` + `assets/css/fonts.css` |
| Live brand page | `brand.html` |
| Delivery notes for the site itself | `README.md` |

## 13. References, honestly

The system is derived from the **supplied logo files**: the brown
`#4D3C29`, the monoline N, the 45° diagonal and the gabled arch. Those
produced the hairline rules, the corner registration ticks, the chamfer and the
dimensioned-drawing language.

**What is not in here:** no reference crops were measured for this system. The
typographic and layout decisions come from the logo, the subject (Scandinavian
furniture workshops, technical drawing) and general craft. If a reference site is
supplied later, record its fonts, scale and colour by role before changing
anything, and compare the result at equal width, desktop and phone. If a reference site is supplied later, run the extractor on it
and record fonts, scale and colour by role before changing the system — and
compare the result at equal width, desktop and phone, before accepting it.
