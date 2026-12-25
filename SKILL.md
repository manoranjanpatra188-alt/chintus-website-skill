---
name: chintus-website
description: Full-stack website design and engineering system ("Chintu's Website") combining UI/UX Pro Max design intelligence, Taste v2.5.1 anti-slop craft, copywriting, dealt moments, and automated QA finish gate (scripts/qa_gate.py), Impeccable design vocabulary (4 surface modes, 24 steer/review/ finish commands, /30 critique rubric, P0-P3 audit matrix, slop detector), Emil Kowalski post-build motion polish (140-220ms micro-interactions), shadcn/ui components, Liquid Glass surfaces, and Remotion web motion. Use when designing, building, redesigning, critiquing, auditing, polishing, animating, or fixing any website, landing page, SaaS app, portfolio, dashboard, or e-commerce store in HTML/Tailwind, React, Next.js, Vite, or Astro.
---
# Chintu's Website — Unified Web Design & Engineering System

Use this skill to design, build, refine, critique, audit, and animate distinctive, production-grade websites and web apps without falling into generic AI templates.

## Core Architecture (Load Only What You Need)

This skill combines **7 integrated pillars** plus an **automated QA gate script (`scripts/qa_gate.py`)**. Always run the design-system search first for new builds or redesigns, then load only the relevant reference file(s) from `references/`:

1. **Design Intelligence (`references/design-intelligence.md` + `scripts/search.py`)**
   Local searchable CSV databases (80 UI styles, 194 product palettes & reasoning rules, 74 Google Font pairings, 141 UX guidelines, 105 icons, 20 GSAP motion presets, 25 chart types, web stack guides).
2. **Impeccable Design Vocabulary & Review (`references/impeccable-design-vocabulary.md`)**
   Four surface modes (`Persuade`, `Operate`, `Read`, `Experience`), `PRODUCT.md`/`DESIGN.md` context discipline, *refinement preserves / redesign replaces*, 24 targeted commands, `/30` heuristic `critique` rubric, P0–P3 `audit` matrix, `harden` checklist, and AI-slop rules.
3. **Taste v2.5.1 Anti-Slop Craft, Copy & Finish Gate (`references/taste-anti-slop.md`)**
   Business-kind routing (`software`, `gaming`, `tech`, `product`, `service`, `place`), 9 house rules, 11 hero layouts, dealt moments, copy-first rules, safe placeholder data, client asset slots, and a 3-round finish gate.
4. **Emil Kowalski Motion Follow-Up (`references/emilkowalski-motion.md`)**
   Post-build motion polish pass: inspect existing UI first, pick minimal clarifying moments, animate `transform`/`opacity` only, 140–220ms UI timing, one unified motion language, small staggers, `prefers-reduced-motion`, and observer/timer cleanup.
5. **Component Architecture (`references/shadcn-components.md`)**
   Semantic token discipline (`bg-background`, `text-foreground`, `bg-primary`), `cva` variants, accessible Radix/Base primitives, and clean composition.
6. **Liquid Glass Surfaces (`references/liquid-glass-surfaces.md`)**
   Authentic optical refraction glass via `liquid-glass-react` (or lightweight CSS fallback for static HTML) reserved strictly for floating chrome over high-contrast imagery or dark tech canvases.
7. **Programmatic Web Motion (`references/remotion-web-motion.md`)**
   Interactive hero loops, kinetic product demos, and frame-accurate animations embedded in React/Next.js via `@remotion/player`.

## End-to-End Workflow

### Step 1: Classify Surface Mode, Business Kind & Precedence
State these on line 1 of your plan:
- **Surface mode** (`references/impeccable-design-vocabulary.md`): `Persuade` (landing/marketing/pricing), `Experience` (portfolios/galleries), `Operate` (dashboards/tools), or `Read` (docs/articles).
- **Business kind** (`references/taste-anti-slop.md`): `software`, `gaming`, `tech`, `product`, `service`, or `place`.
- **Mode Precedence Rule:**
  - `Persuade` and `Experience` follow **Taste v2.5.1** for hero layouts (11 tested layouts), one-section-per-screen cadence, and 1–2 dealt moments.
  - `Operate` and `Read` follow **Impeccable** for scannable app density or comprehension-first reading rhythm (~60–75ch measure) and are exempt from Taste's one-section-per-screen marketing cadence.
  - Copy clarity, zero AI-slop clichés, safe placeholders, accessibility, and zero horizontal overflow apply to **all four modes**.
- **Refinement vs. Redesign:** Preserve incumbent identity, copy, and `DESIGN.md` tokens during a refinement; treat the old look as anti-reference and replace `DESIGN.md` cleanly during a full redesign. **The brief wins** over generic warnings.
- **Tech vs. Non-Tech Boundary:** Dark heroes, WebGL shaders, Liquid Glass chrome, card loops, and Remotion/kinetic scenes fit `software`, `gaming`, and `tech`. Non-tech (`product`, `service`, `place`) sites lead with real photography, flat colour tokens, crisp typography, and quiet hover feedback.
- **Targeted Impeccable Commands:** If the user asks for a specific pass (`critique`, `audit`, `polish`, `bolder`, `quieter`, `distill`, `harden`, `clarify`, `adapt`, `optimize`, `onboard`, etc.), load `references/impeccable-design-vocabulary.md` and execute that playbook directly.

### Step 2: Generate the Design System (New Builds & Redesigns)
Run the local search engine from the skill directory to pull a curated palette, typography pairing, layout pattern, and anti-patterns:

```bash
python3 scripts/search.py "<industry / product / vibe keywords>" --design-system -p "<Project Name>"
```

Optionally layer web stack rules (`html-tailwind`, `react`, `nextjs`, `shadcn`, `astro`, `vue`, `svelte`, `nuxtjs`, `angular`, `threejs`):

```bash
python3 scripts/search.py "<topic>" --stack <stack-name>
```

### Step 3: Write Plain Copy First & Choose Layout
Before writing layout code, draft all page copy (`references/taste-anti-slop.md`):
- Name the category and buyer/place in 2–8 plain words in the H1; include one concrete number, price, location, or date above the fold.
- Use noun-led section headings (1–6 words) and verb+object CTAs (1–5 words). Ban "Learn more", "Discover", "Explore", and AI clichés ("seamless", "elevate", "unlock", "revolutionize").
- Enforce safe placeholder rules (street + district only, `.example` emails, no fake house numbers/postcodes/VAT/real-format phones) and zero captions under marketing images.
- For `Persuade`/`Experience`, pick from the 11 tested hero layouts (`split`, `centred`, `product`, `photo`, `place`, `collage`, `editorial`, `word`, `film`, `statement`, `triptych`) and assign 1 dealt moment (2 on a long page).

### Step 4: Build Layout, Components, Glass & Programmatic Motion
- **Structure:** Equal left/right edges, zero horizontal overflow down to `320px`, finished-looking client asset slots (never empty boxes), and all four UI states (default, loading, empty, error) on interactive surfaces.
- **Components:** Follow `references/shadcn-components.md` for semantic CSS variables, accessible primitives, and clean state styling.
- **Liquid Glass (Selective):** Load `references/liquid-glass-surfaces.md` only when glass chrome fits a `software`/`tech`/`Experience` surface—never glass-on-glass or over dense text.
- **Remotion Player (Selective):** Load `references/remotion-web-motion.md` when embedding an animated hero showcase or kinetic product demo in React/Next.js.

### Step 5: Emil Kowalski Motion Follow-Up Pass
Once the interface is built and visually solid, run a restrained motion pass (`references/emilkowalski-motion.md`):
- Pick only the smallest set of clarifying moments (hero `data-enter` reveal, 140–220ms hover/press control feedback, UI state transitions, story-serving scroll reveals).
- Animate `transform` and `opacity` only; keep one unified easing/duration language; stagger only small groups; wire `prefers-reduced-motion` fallbacks and clean up all observers/timers.
- Keep copy, data, and layout intent untouched.

### Step 6: Automated Quality Gate (`qa_gate.py`, `critique` & 3-Round Finish Gate)
Before delivering any built page or UI edit, run the bundled QA gate script:

```bash
python3 scripts/qa_gate.py <index.html> --mode <persuade|operate|read|experience> --kind <software|gaming|tech|product|service|place> --browser
```

- **Gate Threshold:** Hold delivery until `qa_gate.py` reports **0 P0 and 0 P1** failures (up to 3 batched fix-and-recheck rounds) and the `/30` Impeccable `critique` rubric scores `>= 25/30` with no dimension `< 4`.
