# Taste Anti-Slop Craft, Copy, and Layout Guide (v2.5.1)

Synthesized from `Leonxlnx/taste-skill` (`design-taste-frontend` v2.5.1). Use this guide so every website reads like a real company shipped it (figma.com / x.ai bar)—plain copy in its own voice, real visuals, equal edges, dealt moments, and a deterministic finish gate.

## 1. Scope & Business-Kind Routing

**Surface-Mode Scope:** The 11 hero layouts and "one section per screen" cadence below apply to **`Persuade`** (landing/marketing/pricing) and **`Experience`** (portfolios/showcases) surfaces. **`Operate`** (dashboards/web apps) and **`Read`** (docs/articles) surfaces follow `references/impeccable-design-vocabulary.md` for layout density and structure, while still enforcing Taste's copy clarity, zero-slop, safe-placeholder, and zero-overflow rules.

State the business kind on line 1 of your plan and pass `--kind <kind>` to `scripts/qa_gate.py`:

| Brief | `kind` | Visual Strategy |
| --- | --- | --- |
| App, SaaS, AI, dev tool, fintech, software studio | `software` | Live HTML product UI in one `app-frame`, real icons, pulsing diagrams (0–2), max 1 hero shader/effect |
| Video game or game studio | `gaming` | Full-bleed world key art or setting photography, game title + launch line in H1, never swap an effect for key art |
| Hardware or tech device (drone, keyboard, robot) | `tech` | Real hardware photos (or stand-ins of its kind; 3D render only if explicitly requested), close-up parts, bench/use context |
| Physical product or brand (chair, bike, coffee) | `product` | Large hero product photos, swatch-driven photo changes, flat grounds + 1 contrasting band, zero shaders |
| Agency, clinic, law firm, creative studio, trade | `service` | Real people, rooms, and work; real tool icons; max 1 still diagram; flat grounds + 1 brand band; zero shaders |
| Cafe, bakery, hotel, restaurant, local shop, gym | `place` | Photo-led (12–20 full page, 8–12 compact, <8 short 3-screen), flat grounds, square photos, visit/hours block on screen 2, zero shaders |

**Maker Rule:** A maker that opens its door or teaches (ceramics studio, bakery with web shop) is a `place`; its web shop is the goods section. It is `product` only when nothing happens at the door.

**Tech vs. Non-Tech Boundary:** Effects, shaders, CSS texture grounds, dark pages/heroes, card loops, counters, and WebGL scenes belong strictly on **tech** (`software`, `gaming`, `tech`). **Other** (`product`, `service`, `place`) pages use real photography, flat colour tokens, crisp typography, real icons, the hero's entrance, 1–2 photo/type-led dealt moments, and the hover layer.

## 2. Nine Non-Negotiable House Rules

1. **No captions under images, renders, or visuals** on marketing/showcase pages. Put attribution credits in one expandable footer line only.
2. **Every visual renders—never an empty ground** at `1440`, `1024`, `820`, `768`, and `390`.
3. **One section per screen (`Persuade`/`Experience` only).** Hero alone on screen 1; each subsequent section spans 1–2 screens tall at `1440x900` with no next-section heading peeking in (exception: live `photo-chapters` spanning 3–4 screens).
4. **Equal left and right content edges** aligned strictly to the grid with zero horizontal overflow down to `320px`.
5. **Tactile hover & dealt motion:** Linked cards lift `2px`, photos zoom `1.02–1.03` inside `overflow: hidden`, buttons step on hover and press on click, underlines draw, card loops cycle in `2.5–4s` (repeat and restart on hover). No 3D card tilt, auto-advancing carousels, or timed tabs. Every marketing hero enters once on load (`data-enter`), and carries 1 dealt moment (2 on a long page).
6. **Real visuals and real icons.** Use real full-colour product/tool icons (never hand-drawn look-alikes) and real or disclosed stand-in photographs.
7. **Product & object discipline.** Show the hero product whole at large scale in at most 3 sections (hero + 2 others); vary remaining sections with close-ups, usage context, diagrams, or typographic moments. Every headline promise must be pictured; swatches change the displayed photo; never repeat a fact twice.
8. **Effects & WebGL cap.** Cap live WebGL contexts at 4 max (ideally 1 shader/scene on tech pages) with static mobile and `prefers-reduced-motion` fallbacks. Never move cards with scroll.
9. **Safe placeholder data.** Street + district only (or district alone)—no fake house numbers, postcodes, coordinates, VAT/register IDs, or real-format phone numbers; use `.example` domains for placeholder emails.

## 3. Hero Layouts & Dealt Moments (`Persuade` / `Experience`)

- **11 Tested Hero Layouts:** Pick a hero layout that matches the brief and stress-test long headlines: `split`, `centred`, `product`, `photo`, `place`, `collage`, `editorial`, `word`, `film`, `statement`, `triptych`.
- **Client Asset Slots:** If the brief mentions a trailer, key art, screenshots, CAD renders, or motion video that aren't supplied yet, render a finished-looking slot (real `<video>` with stand-in poster, 3–5 stand-in photos, or CAD frame) with a clear HTML comment naming the client file—never an empty grey box.
- **Dealt Moments:** Every marketing page gets 1 dealt moment (2 on a long page) in its own section—photo- or type-led (e.g., large address/name typographic moment, `photo-chapters`) on non-tech pages; shader ground, scroll scene, or procedural 3D allowed on tech pages.

## 4. Copy-First Anti-Slop Rules & Copy Linting

Write all page copy before layout code. Aim for **60–80 words per screen** outside UI mocks on tech pages; `16px` list text on place pages.

- **H1:** Name the category and buyer/place in 2–8 plain words ("Shift planning for restaurant teams", not "Every shift, sorted").
- **First-screen hard fact:** Include at least one concrete number, price, location, or date above the fold.
- **Noun-led headings:** Concrete thing or plain claim in 1–6 words ("Rooms and prices", "Works with your tools").
- **Verb + object buttons:** 1–5 words stating what the user gets ("Book a room", "Start a free trial"). Ban "Learn more", "Discover", "Explore", "Click here".
- **Action discipline:** Max 2 actions in the hero (1 for a local `place`). Keep one consistent primary CTA label across nav, hero, and closing band.
- **Zero AI-slop clichés:** Strip "seamless", "elevate", "unlock", "revolutionize", "delve", "empower", "cutting-edge", "crafted with precision", and invented testimonials or metrics.

## 5. Automated QA Gate & 3-Round Finish Discipline

Run the bundled deterministic QA script before shipping (add `--browser` when Playwright is available for live viewport rendering across `1440x900`, `1024x768`, `820x1024`, `768x1024`, `390x844`, and `320x568`):

```bash
python3 scripts/qa_gate.py <index.html> --mode <persuade|operate|read|experience> --kind <software|gaming|tech|product|service|place> --browser
```

- **Finish Gate Discipline:** Hold delivery until `qa_gate.py` reports **0 P0 and 0 P1** failures (up to 3 batched fix-and-recheck rounds).
