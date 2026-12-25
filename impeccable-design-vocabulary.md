# Impeccable Design Vocabulary, Review & Refinement Guide (v4.13.x)

Synthesized from `pbakaus/impeccable`. Use this guide to calibrate ambition to the surface, preserve identity during refinements, execute targeted design commands, and run structured UX critiques and technical audits.

## 1. Core Principles

- **Finish the job.** No hedging or partial stubs—deliver complete, production-grade code (leaving clean slots only for assets the user must provide).
- **Scale ambition to the surface mode.** Choose the mode from the requested *surface*, not the company or product.
- **The brief wins.** Honor pinned aesthetics, eras, materials, fonts, and palettes even if they conflict with an anti-pattern warning. Redirecting a clear brief toward generic taste is a failure.
- **Refinement preserves; redesign replaces.**
  - *Refinement* keeps the incumbent identity, behavior, copy, and everything outside scope (ask before replacing factual copy or adding claims).
  - *Redesign* preserves product truth, content, and function, but treats the old look as anti-reference and replaces `DESIGN.md` cleanly rather than splitting the difference into mild polish on a discarded look.
- **Inspect rendered output in batched rounds.** Check the live rendered UI at shipping viewports and fix everything one look reveals before re-checking.

## 2. Four Surface Modes & Precedence Rule

Pick one mode up front and record it in your plan or `PRODUCT.md`:

| Mode | Visitor Goal | Typical Surfaces | Layout & Craft Precedence |
| --- | --- | --- | --- |
| **Persuade** | Decide and act | Landing pages, marketing, pricing | Full POV + **Taste v2.5.1** hero layouts, one-section-per-screen cadence, and dealt moments |
| **Experience** | Be inside the work | Portfolios, galleries, showcases | Artifact leads, chrome recedes + **Taste v2.5.1** hero/editorial rhythm |
| **Operate** | Complete a task | Dashboards, web apps, internal tools | **Impeccable** density, scannability, familiar patterns lead (exempt from Taste's one-section-per-screen marketing cadence) |
| **Read** | Understand | Docs, articles, knowledge bases | **Impeccable** comprehension-first rhythm, ~60–75ch measure, quiet chrome (exempt from Taste's hero/section-height rules) |

*Note:* Copy clarity, zero AI-slop clichés, safe placeholders, accessibility, and zero horizontal overflow apply across **all four modes**.

## 3. Project Context Files

- **`PRODUCT.md` (`init`):** Captures who the product is for, the job it does, the surface mode, and hard constraints. Create before greenfield or replacement-world builds when missing.
- **`DESIGN.md` (`document`):** Documents an existing codebase's visual system (tokens, type, spacing, surfaces, components) so refinements stay strictly on-brand.

## 4. The 24 Design Commands

### Steer & Craft
- `bolder` — Amplify safe, bland, or timid layouts, contrast, and hierarchy.
- `quieter` — Tone down loud, cluttered, or visually aggressive surfaces.
- `distill` — Strip to essence; remove redundant chrome, borders, and complexity.
- `colorize` — Introduce strategic, restrained brand/accent colour with proper contrast.
- `typeset` — Fix type scale, font pairing, measure, line-height, and optical alignment.
- `layout` — Fix spacing rhythm, grid alignment, visual hierarchy, and section cadence.
- `animate` — Add purposeful state transitions and motion (pair with `emilkowalski-motion.md`).
- `delight` — Add memorable, brand-appropriate tactile details without slowing tasks.
- `overdrive` — Push past conventional limits for flagship `Persuade` or `Experience` surfaces.

### Review & Diagnostics
- `critique` — Scored UX heuristic review (see Section 5 rubric) with ranked actionable fixes.
- `audit` — Technical quality report ranked **P0 (blocking)** to **P3 (polish)** (see Section 6 matrix + `scripts/qa_gate.py`).

### Finish & Harden
- `polish` — Final pre-ship visual and interaction pass (alignment, hover/focus states, spacing).
- `harden` — Production resilience pass (see Section 7 edge-case checklist).
- `clarify` — Tighten UX copy, button labels, form hints, and actionable error messages.
- `adapt` — Tailor layout, density, and touch ergonomics across desktop, tablet, and mobile.
- `optimize` — Diagnose and fix rendering, layout shift (CLS), asset weight, and animation perf.
- `onboard` — Design clear first-run flows, empty states, and progressive disclosure.

### Plan, Extract & Iterate
- `shape` — Plan UX architecture and information hierarchy before writing code.
- `init` / `document` / `extract` — Capture `PRODUCT.md`, generate `DESIGN.md`, or extract reusable tokens/components.
- `live` / `generate` — Visually target elements or generate side-by-side variants of a named element.

## 5. `critique` Heuristic Scoring Rubric (/30)

Score each dimension `1` (broken/generic) to `5` (commissioned craft). Any score `<= 3` gets a ranked fix:

1. **Hierarchy & First-Screen Clarity (1–5):** Is the primary purpose, hard fact, and main action unmistakable in <3 seconds?
2. **Surface-Mode Fit (1–5):** Does ambition and density match `Persuade` / `Operate` / `Read` / `Experience`?
3. **Typography & Rhythm (1–5):** Intentional pairing, clear scale, comfortable measure, optical alignment, zero skipped heading levels.
4. **Visual Craft & Anti-Slop (1–5):** Distinctive palette/imagery, equal edges, zero nested-card or icon-tile clichés.
5. **Copy & Microcopy (1–5):** Plain human voice, verb+object CTAs, zero filler buzzwords or fake metrics.
6. **Interaction & Motion Restraint (1–5):** Crisp 140–220ms feedback, unified easing, `prefers-reduced-motion`, zero distracting noise.

**Ship threshold:** `>= 25/30` with no individual dimension `< 4`.

## 6. `audit` P0–P3 Severity Matrix

| Severity | Meaning | Examples (Must Fix Before Shipping: P0 & P1) |
| --- | --- | --- |
| **P0 — Blocker** | Breaks usability, accessibility, or rendering | Horizontal overflow at `320–1440px`; broken/empty visuals; unlabelled icon-only buttons; suppressed focus outline with no `:focus-visible`; missing viewport meta; text contrast `< 3:1` |
| **P1 — Major** | Serious craft, a11y, or rule violation | Body contrast `< 4.5:1`; skipped heading levels; `<img>` missing `alt`; form inputs without labels; AI-slop/placeholder copy left in; missing `prefers-reduced-motion`; WebGL/canvas on non-tech site or >4 contexts |
| **P2 — Moderate** | Noticeable polish or UX drag | Weak CTA labels ("Learn more"); nested cards; layout-property CSS transitions (`width`/`height`/`top`/`left`); mobile tap targets `< 44x44px`; overly long H1; captions under marketing photos |
| **P3 — Polish** | Subtle refinement opportunity | Default purple-to-blue gradients (unless briefed); micro-alignment tweaks; redundant utility classes |

## 7. `harden` Production Edge-Case Checklist

- **All four UI states implemented:** Default, Loading (skeleton/spinner without layout jump), Empty (clear next action), and Error (actionable recovery message, never raw stack traces).
- **Content stress tests:** Very long user names/titles (`truncate` or clean wrap), zero items vs. 100+ items, missing avatars/images (graceful fallback), and localized/expanded text (+35% width).
- **Keyboard & touch safety:** Full Tab/Shift+Tab/Escape navigation, focus trap inside modals/drawers, `>= 44x44px` tap targets with `>= 8px` spacing on mobile, and clean observer/timer teardown on unmount.

## 8. Deterministic AI-Slop Tells to Eliminate

Run `python3 scripts/qa_gate.py <file> --mode <mode> --kind <kind>` and verify zero occurrences of:
- Inter/Roboto everywhere without intent; skipped heading levels; body lines `> 75ch`.
- Purple-to-blue/indigo gradients on dark backgrounds; low-contrast grey text on tinted surfaces; neon glows on non-tech sites.
- Cards nested inside cards; rounded-square icon tiles stamped above every heading; identical 3-column icon-card grids repeated across sections; fake live status dots.
