# chintus-website-skill
# Chintu's Website Skill (`chintus-website`)

A full-stack website design and engineering skill for AI coding agents. It combines a searchable local UI/UX design database, anti-slop layout and copywriting rules, `shadcn/ui` component patterns, Liquid Glass surfaces, Remotion web motion, Emil Kowalski micro-interaction polish, and an automated QA finish gate.

## Instructions for AI Agents

If you are an AI assistant loading this repository, **read `SKILL.md` first** and follow its 6-step workflow in order:

1. **Classify the task** before coding: choose a **Surface Mode** (`Persuade`, `Operate`, `Read`, or `Experience`) and **Business Kind** (`software`, `gaming`, `tech`, `product`, `service`, or `place`).
2. **Query the local design database** for new builds or redesigns:
   ```bash
   python3 scripts/search.py "<industry / product / vibe keywords>" --design-system -p "<Project Name>"
   ```
   Optionally add stack-specific rules (`html-tailwind`, `react`, `nextjs`, `shadcn`, `astro`, `vue`, `svelte`, `nuxtjs`, `angular`, `threejs`):
   ```bash
   python3 scripts/search.py "<topic>" --stack <stack-name>
   ```
3. **Load only the relevant files from `references/`** based on what the task needs (do not dump all reference files into context at once).
4. **Run the automated QA gate** before delivering any built HTML/UI:
   ```bash
   python3 scripts/qa_gate.py <index.html> --mode <persuade|operate|read|experience> --kind <software|gaming|tech|product|service|place> --browser
   ```
   Fix all **P0** and **P1** issues before finishing.

## Repository Structure

```text
.
├── SKILL.md                          # Main AI skill entry point & 6-step workflow
├── references/
│   ├── design-intelligence.md        # How to query styles, palettes, fonts & UX rules
│   ├── impeccable-design-vocabulary.md # 4 surface modes, 24 commands, /30 critique & P0-P3 audit
│   ├── taste-anti-slop.md            # 11 hero layouts, plain copy rules & finish gate
│   ├── emilkowalski-motion.md        # 140-220ms post-build motion polish rules
│   ├── shadcn-components.md          # Semantic tokens, cva variants & accessible primitives
│   ├── liquid-glass-surfaces.md      # Optical refraction glass rules (tech/dark surfaces only)
│   └── remotion-web-motion.md        # Programmatic hero/demo animations via @remotion/player
├── scripts/
│   ├── search.py                     # CLI to generate design systems & query stack guides
│   ├── qa_gate.py                    # Automated HTML/UI quality gate (P0-P3 checks)
│   ├── core.py                       # Search engine core utilities
│   ├── design_system.py              # Design system synthesis logic
│   ├── reasoning_contract.py         # UI reasoning rules engine
│   ├── preview.py                    # Preview helper
│   └── validate_data.py              # Dataset integrity validator
└── data/
    ├── *.csv / *.json                # Styles, colors, fonts, icons, charts, motion & UX rules
    └── stacks/                       # 23 framework-specific guideline CSVs (React, Next.js, Tailwind, etc.)
```

## How to Use This Skill in Your AI

### Option 1: Clone into Your AI Skills Folder (Recommended)
```bash
git clone [https://github.com/manoranjanpatra188-alt/chintus-website-skill.git](https://github.com/manoranjanpatra188-alt/chintus-website-skill.git)
```
Point your AI tool (Claude Code, Gemini Skills, Cursor, Antigravity, or Windsurf) to the cloned folder so it loads `SKILL.md` along with `scripts/`, `references/`, and `data/`.

### Option 2: Use Directly in a Coding Agent
Tell your AI:
> *"Read `SKILL.md` in this repo and follow its full workflow to build [describe your website or app]."*

### Example Prompts
- *"Use `chintus-website` to design and build a SaaS landing page in Next.js and Tailwind."*
- *"Run an `audit` and `critique` on my `index.html` using `chintus-website`."*
- *"Apply the Emil Kowalski motion polish pass from `chintus-website` to my portfolio."*
- *"Redesign this dashboard using `Operate` mode and verify it with `scripts/qa_gate.py`."*

## Requirements

- **Python 3.8+** (for `scripts/search.py` and `scripts/qa_gate.py`)
- Optional: Playwright / Chromium if running `qa_gate.py` with the `--browser` flag.
.
