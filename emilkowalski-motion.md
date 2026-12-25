# Emil Kowalski Motion Follow-Up Guide

Synthesized from `emilkowalski-motion` (`https://emilkowal.ski/skill`). Use this as a **post-build motion polish pass** after a page, component, or interface already exists. The goal is to make the interface feel alive and tactile with product-grade restraint—never turning it into a motion demo.

## 1. Six-Step Motion Polish Workflow

1. **Inspect first.** Read the current HTML, CSS, or component structure before adding any animation.
2. **Pick the smallest set of motion moments** that genuinely clarify state or hierarchy:
   - Entry reveal for primary content
   - Hover and active/press feedback for important controls
   - Smooth transitions between UI states (tabs, drawers, accordions, toasts, modals)
   - Scroll reveal *only* when it helps the story (never fade-in every card on scroll)
3. **Animate `transform` and `opacity` only.** Avoid animating layout-triggering properties (`top`, `left`, `width`, `height`, `margin`, `padding`).
4. **Enforce one motion language.** Pick one cohesive easing curve and timing scale across the entire artifact—never mix unrelated easings, durations, or spring physics.
5. **Respect `prefers-reduced-motion`.** Provide `@media (prefers-reduced-motion: reduce)` fallbacks for every automatic, looping, or scroll-linked motion.
6. **Preserve copy, data, and layout intent.** Never alter content, hierarchy, or structure during a motion pass unless the user explicitly asked for a redesign.

## 2. Product-Grade Motion Rules

- **UI control timing:** Keep interactive controls quick and crisp—**140–220ms** for buttons, toggles, menus, and hover/press states.
- **Page reveals:** Larger entry reveals may run slightly slower, but must never block reading or interaction.
- **Zero decorative noise:** Avoid endless decorative loops unless they communicate real status or progress. Never add custom cursors, noisy particle fields, or motion that competes with content.
- **Disciplined staggers:** Stagger only small groups (e.g., 3–5 hero items or compact nav/card clusters). Long staggered lists make an interface feel sluggish.

## 3. Stack & Cleanup Guidelines

- **Plain HTML / Tailwind:** CSS keyframes, transitions, and lightweight `IntersectionObserver` scripts are sufficient—no heavy libraries required.
- **React / Next.js / Vue / Astro:** Use the animation stack already present in the repo (CSS transitions, Motion/Framer Motion, or existing utilities) rather than introducing duplicate dependencies.
- **Sequenced choreography:** If GSAP is already available and complex sequencing is needed, pair with `gsap-core`, `gsap-timeline`, or `gsap-scrolltrigger` (and consult `data/motion.csv`).
- **Always clean up:** Disconnect `IntersectionObserver`s, clear `setTimeout`/`setInterval` timers, and kill/revert animation instances on unmount or route change.
