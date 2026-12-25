# UI/UX Pro Max Design Intelligence Guide

Synthesized from `nextlevelbuilder/ui-ux-pro-max-skill`. This skill bundles the zero-dependency Python search engine in `scripts/search.py` and CSV databases in `data/` (80 UI styles, 194 product palettes and reasoning rules, 74 font pairings, 141 UX guidelines, 105 icons, 20 GSAP presets, 25 chart types, and 23 stacks).

## 1. Running the Local Design-Intelligence Engine

Run `scripts/search.py` from the skill directory (or pass its absolute path) using `python3`:

```bash
# Generate a complete design system (pattern, style, palette, typography, anti-patterns)
python3 scripts/search.py "<product_type> <industry> <keywords>" --design-system -p "Project Name"

# Tune with Design Dials (1-10 sliders)
python3 scripts/search.py "<query>" --design-system --variance 7 --motion 6 --density 4 -p "Project Name"

# Export machine-readable W3C DTCG JSON or CSS :root variables
python3 scripts/search.py "<query>" --design-system --tokens css
python3 scripts/search.py "<query>" --design-system --tokens dtcg

# Persist Master + Page overrides and optional static preview.html
python3 scripts/search.py "<query>" --design-system --persist --preview -p "Project Name" --output-dir "<project-root>"
```

### Design Dials Reference

| Dial | Low (1-3) | Mid (4-7) | High (8-10) |
| --- | --- | --- | --- |
| `--variance` | Centered, minimal | Balanced, modern | Bold, asymmetric, bento/brutalist |
| `--motion` | Subtle micro-interactions | Standard scroll/stagger | Complex choreography (pin, Flip, SplitText) |
| `--density` | Spacious marketing (24-96px) | Standard (16-64px) | Dense dashboard/ops (8-32px, app-shell) |

## 2. Targeted Domain and Stack Queries

Use focused 2 to 5 word queries with an explicit `--domain` or `--stack`:

```bash
python3 scripts/search.py "<keyword>" --domain <domain> [-n 5]
python3 scripts/search.py "<keyword>" --stack <stack>
```

- **Domains:** `product`, `style`, `color`, `typography`, `google-fonts`, `chart`, `ux`, `landing`, `icons`, `gsap`, `react`, `web`.
- **Stacks:** `react`, `nextjs`, `shadcn`, `html-tailwind`, `threejs`, `vue`, `svelte`, `astro`, `nuxtjs`, `angular`, `flutter`, `swiftui`, `react-native`.
- **RTL Support:** Add `--rtl` or `--rtl=full` on `style` and `product` queries for Arabic, Hebrew, Persian, or Urdu sites.
- **Zero-Result Rule:** Retry once with narrower terms. If still empty, state that built-in defaults are being used rather than fabricating a database match.

## 3. Ten-Priority UX and Quality Hierarchy

Always resolve higher-priority rules before visual polish:

1. **Accessibility (CRITICAL):** 4.5:1 text contrast, 3:1 non-text contrast, alt text, keyboard nav, descriptive `aria-label` on icon-only controls, visible focus rings.
2. **Touch and Interaction (CRITICAL):** 44x44px min tap targets, 8px+ target spacing, immediate loading/pressed feedback (80-150ms), never hover-only interactions.
3. **Performance (HIGH):** WebP/AVIF imagery, lazy loading below the fold, explicit dimensions to keep CLS < 0.1, avoid layout thrashing.
4. **Style Selection (HIGH):** Match the product category; use consistent vector SVGs (never emojis as structural UI icons).
5. **Layout and Responsive (HIGH):** Mobile-first breakpoints, viewport meta, no horizontal scroll, readable text measure (`max-w-prose` / 60-75ch).
6. **Typography and Color (MEDIUM):** 16px base body, 1.5 line-height, semantic color tokens, never gray-on-gray or raw hex inside components.
7. **Animation (MEDIUM):** Animate transform/opacity only (never width/height), context-aware durations, always honor `prefers-reduced-motion`.
8. **Forms and Feedback (MEDIUM):** Visible persistent labels (never placeholder-only), inline errors directly below the field, progressive disclosure.
9. **Navigation (HIGH):** Predictable back behavior, <= 5 primary mobile nav items, clean deep links.
10. **Charts and Data (LOW):** Clear legends, interactive tooltips, accessible palettes that do not rely on color alone.
