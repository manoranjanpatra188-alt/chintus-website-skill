#!/usr/bin/env python3
"""
Chintu's Website — Deterministic QA Gate, Copy-Lint & Slop Detector.

Runs zero-dependency static HTML/CSS/Copy/A11y/Motion checks on any HTML file,
and optionally runs real-browser multi-viewport checks (1440, 1024, 820, 768,
390, 320) via Playwright when --browser is passed and Playwright is installed.

Usage:
  python3 scripts/qa_gate.py index.html --mode persuade --kind software
  python3 scripts/qa_gate.py dist/index.html --mode operate --kind software --browser
  python3 scripts/qa_gate.py index.html --mode persuade --kind place --json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import List, Optional, Tuple


AI_SLOP_PHRASES = [
    "seamless",
    "elevate",
    "unlock",
    "revolutionize",
    "delve",
    "empower",
    "cutting-edge",
    "crafted with precision",
    "next-generation",
    "game-changer",
    "lorem ipsum",
    "insert date",
    "[tbd]",
]

WEAK_CTA_LABELS = {
    "learn more",
    "discover",
    "discover more",
    "explore",
    "explore more",
    "click here",
    "read more",
    "get started now",
}

VIEWPORTS: List[Tuple[str, int, int]] = [
    ("desktop-wide", 1440, 900),
    ("desktop-sm", 1024, 768),
    ("tablet-wide", 820, 1024),
    ("tablet", 768, 1024),
    ("mobile", 390, 844),
    ("mobile-min", 320, 568),
]


@dataclass
class Finding:
    severity: str  # P0, P1, P2, P3
    category: str  # copy, a11y, slop, motion, layout, browser
    rule: str
    message: str


class StaticAuditParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.html_lang: Optional[str] = None
        self.has_viewport_meta = False
        self.has_title = False
        self.in_title = False
        self.title_text = ""

        self.in_script = False
        self.in_style = False
        self.style_blocks: List[str] = []
        self.text_chunks: List[str] = []

        self.headings: List[Tuple[int, str]] = []
        self._active_heading: Optional[int] = None
        self._heading_buf: List[str] = []

        self._active_cta_tag: Optional[str] = None
        self._active_cta_attrs: dict = {}
        self._cta_buf: List[str] = []
        self.ctas: List[Tuple[str, str, dict]] = []

        self.imgs: List[dict] = []
        self.figcaptions = 0
        self.canvases = 0
        self.inputs_missing_label: List[str] = []
        self.label_fors: set = set()
        self.in_label = False
        self.card_depth = 0
        self.nested_card_count = 0
        self.class_tokens: List[str] = []

    def handle_starttag(self, tag: str, attrs_list: List[Tuple[str, Optional[str]]]) -> None:
        attrs = {k.lower(): (v or "") for k, v in attrs_list}
        t = tag.lower()
        cls = attrs.get("class", "")
        if cls:
            self.class_tokens.extend(cls.split())

        if t == "html":
            self.html_lang = attrs.get("lang")
        elif t == "meta" and attrs.get("name", "").lower() == "viewport":
            self.has_viewport_meta = True
        elif t == "title":
            self.in_title = True
        elif t == "script":
            self.in_script = True
        elif t == "style":
            self.in_style = True
        elif t in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._active_heading = int(t[1])
            self._heading_buf = []
        elif t in ("a", "button"):
            self._active_cta_tag = t
            self._active_cta_attrs = attrs
            self._cta_buf = []
        elif t == "img":
            self.imgs.append(attrs)
        elif t == "figcaption":
            self.figcaptions += 1
        elif t == "canvas":
            self.canvases += 1
        elif t == "label":
            self.in_label = True
            if attrs.get("for"):
                self.label_fors.add(attrs["for"])
        elif t in ("input", "select", "textarea"):
            input_type = attrs.get("type", "text").lower()
            if input_type not in ("hidden", "submit", "button", "reset"):
                has_aria = bool(attrs.get("aria-label") or attrs.get("aria-labelledby"))
                elem_id = attrs.get("id", "")
                if not (self.in_label or has_aria or (elem_id and elem_id in self.label_fors)):
                    self.inputs_missing_label.append(f"<{t} name='{attrs.get('name', elem_id or input_type)}'>")

        is_card = bool(re.search(r"(^|\s)(card|bento-card|feature-card)(\s|$)", cls))
        if is_card:
            if self.card_depth > 0:
                self.nested_card_count += 1
            self.card_depth += 1

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t == "title":
            self.in_title = False
            self.has_title = bool(self.title_text.strip())
        elif t == "script":
            self.in_script = False
        elif t == "style":
            self.in_style = False
        elif t in ("h1", "h2", "h3", "h4", "h5", "h6") and self._active_heading is not None:
            self.headings.append((self._active_heading, " ".join("".join(self._heading_buf).split())))
            self._active_heading = None
        elif t in ("a", "button") and self._active_cta_tag == t:
            label = " ".join("".join(self._cta_buf).split())
            self.ctas.append((t, label, self._active_cta_attrs))
            self._active_cta_tag = None
        elif t == "label":
            self.in_label = False
        if self.card_depth > 0 and t in ("div", "article", "section", "li"):
            self.card_depth = max(0, self.card_depth - 1)

    def handle_data(self, data: str) -> None:
        if self.in_script:
            return
        if self.in_style:
            self.style_blocks.append(data)
            return
        if self.in_title:
            self.title_text += data
        if self._active_heading is not None:
            self._heading_buf.append(data)
        if self._active_cta_tag is not None:
            self._cta_buf.append(data)
        self.text_chunks.append(data)


def run_static_checks(html_text: str, mode: str, kind: str) -> List[Finding]:
    findings: List[Finding] = []
    parser = StaticAuditParser()
    parser.feed(html_text)

    visible_text = " ".join(" ".join(parser.text_chunks).split())
    visible_lower = visible_text.lower()
    all_css = "\n".join(parser.style_blocks)
    all_classes = " ".join(parser.class_tokens)

    # --- A11y & Document Basics ---
    if not parser.html_lang:
        findings.append(Finding("P1", "a11y", "html-lang", "Missing lang attribute on <html>."))
    if not parser.has_viewport_meta:
        findings.append(Finding("P0", "a11y", "viewport-meta", "Missing <meta name='viewport'> tag."))
    if not parser.has_title:
        findings.append(Finding("P2", "a11y", "doc-title", "Missing or empty <title> element."))

    # Heading hierarchy
    h1s = [text for lvl, text in parser.headings if lvl == 1]
    if len(h1s) == 0:
        findings.append(Finding("P1", "a11y", "missing-h1", "Page has no <h1> heading."))
    elif len(h1s) > 1:
        findings.append(Finding("P2", "a11y", "multiple-h1", f"Found {len(h1s)} <h1> elements; prefer a single <h1>."))
    elif mode in ("persuade", "experience"):
        wc = len(h1s[0].split())
        if wc > 10:
            findings.append(Finding("P2", "copy", "h1-length", f"H1 has {wc} words ('{h1s[0][:60]}'); aim for 2-8 plain words."))

    prev_lvl = 0
    for lvl, txt in parser.headings:
        if prev_lvl and lvl > prev_lvl + 1:
            findings.append(
                Finding("P1", "a11y", "skipped-heading", f"Skipped heading level h{prev_lvl} -> h{lvl} ('{txt[:40]}').")
            )
            break
        prev_lvl = lvl

    # Images alt
    missing_alt = sum(1 for img in parser.imgs if "alt" not in img)
    if missing_alt:
        findings.append(Finding("P1", "a11y", "img-alt", f"{missing_alt} <img> tag(s) missing alt attribute."))

    # Icon-only buttons/links without accessible name
    unlabelled = 0
    for tag, label, attrs in parser.ctas:
        has_name = bool(label or attrs.get("aria-label") or attrs.get("aria-labelledby") or attrs.get("title"))
        if not has_name:
            unlabelled += 1
    if unlabelled:
        findings.append(
            Finding("P0", "a11y", "unlabelled-control", f"{unlabelled} interactive <button>/<a> element(s) lack text or aria-label.")
        )

    # Inputs without labels
    if parser.inputs_missing_label:
        sample = ", ".join(parser.inputs_missing_label[:3])
        findings.append(Finding("P1", "a11y", "unlabelled-input", f"Form control(s) missing label/aria-label: {sample}."))

    # Focus-visible check when outline is suppressed
    suppresses_outline = bool(re.search(r"outline\s*:\s*(none|0)\b", all_css)) or ("outline-none" in all_classes)
    has_focus_visible = ("focus-visible" in all_css) or ("focus-visible:" in all_classes)
    if suppresses_outline and not has_focus_visible:
        findings.append(
            Finding("P0", "a11y", "missing-focus-visible", "Outline is suppressed without a :focus-visible replacement.")
        )

    # --- Copy & Taste v2.5.1 Lint ---
    found_cliches = [p for p in AI_SLOP_PHRASES if re.search(rf"\b{re.escape(p)}\b", visible_lower)]
    if found_cliches:
        findings.append(
            Finding("P1", "copy", "ai-slop-copy", f"AI-slop / placeholder phrases detected: {', '.join(found_cliches)}.")
        )

    weak_ctas = sorted({label for _, label, _ in parser.ctas if label.lower() in WEAK_CTA_LABELS})
    if weak_ctas:
        findings.append(
            Finding("P2", "copy", "weak-cta", f"Generic CTA label(s) found: {', '.join(weak_ctas)}. Use verb+object CTAs.")
        )

    if mode in ("persuade", "experience") and parser.figcaptions > 0:
        findings.append(
            Finding("P2", "copy", "image-captions", f"Found {parser.figcaptions} <figcaption> element(s); Taste Rule #1 bans captions under marketing images.")
        )

    # Fake phone numbers
    if re.search(r"\b(\+?1[-.\s]?)?\(?555\)?[-.\s]?\d{3}[-.\s]?\d{4}\b|\b123[-.\s]456[-.\s]7890\b", visible_text):
        findings.append(Finding("P2", "copy", "fake-phone", "Placeholder phone number in real format detected; remove or omit."))

    # Non-tech WebGL / canvas check
    if kind in ("product", "service", "place") and parser.canvases > 0:
        findings.append(
            Finding("P1", "slop", "non-tech-canvas", f"Found {parser.canvases} <canvas> element(s) on non-tech '{kind}' site; use real photography unless 3D was explicitly requested.")
        )

    # --- Impeccable Slop Tells ---
    if parser.nested_card_count > 0:
        findings.append(Finding("P2", "slop", "nested-cards", f"Detected {parser.nested_card_count} nested card container(s)."))

    if re.search(r"(from|via|to)-(purple|violet|indigo)-(400|500|600)", all_classes) and re.search(
        r"(from|via|to)-(blue|cyan|indigo)-(400|500|600)", all_classes
    ):
        findings.append(
            Finding("P3", "slop", "purple-blue-gradient", "Purple/violet-to-blue gradient detected; confirm it matches the brand brief.")
        )

    # --- Emil Kowalski Motion Discipline ---
    uses_motion = bool(re.search(r"@keyframes|\banimation\b|\btransition\b", all_css)) or bool(
        re.search(r"\b(animate-|transition-)\w+", all_classes)
    )
    has_reduced_motion = ("prefers-reduced-motion" in all_css) or ("motion-reduce:" in all_classes)
    if uses_motion and not has_reduced_motion:
        findings.append(
            Finding("P1", "motion", "missing-reduced-motion", "Animations/transitions used without prefers-reduced-motion fallback.")
        )

    if re.search(r"transition(?:-property)?\s*:[^;]*\b(width|height|top|left|margin|padding)\b", all_css):
        findings.append(
            Finding("P2", "motion", "layout-prop-animation", "CSS transitions animate layout properties (width/height/top/left); prefer transform and opacity.")
        )

    return findings


def run_browser_checks(target: str, mode: str, kind: str) -> List[Finding]:
    findings: List[Finding] = []
    try:
        from playwright.sync_api import sync_playwright  # type: ignore
    except ImportError:
        findings.append(
            Finding(
                "P3",
                "browser",
                "playwright-unavailable",
                "Playwright is not installed; skipped live multi-viewport browser checks (static checks still ran).",
            )
        )
        return findings

    url = target if target.startswith(("http://", "https://", "file://")) else Path(target).resolve().as_uri()

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        for label, width, height in VIEWPORTS:
            page.set_viewport_size({"width": width, "height": height})
            page.goto(url, wait_until="networkidle")

            metrics = page.evaluate(
                """() => {
                    const overflow = document.documentElement.scrollWidth > window.innerWidth + 1;
                    const brokenImgs = Array.from(document.images).filter(i => !i.complete || i.naturalWidth === 0).length;
                    const canvases = document.querySelectorAll('canvas').length;
                    const smallTaps = Array.from(document.querySelectorAll('a, button')).filter(el => {
                        const r = el.getBoundingClientRect();
                        return r.width > 0 && r.height > 0 && (r.width < 44 || r.height < 44);
                    }).length;
                    return { overflow, brokenImgs, canvases, smallTaps };
                }"""
            )

            if metrics["overflow"]:
                findings.append(
                    Finding("P0", "browser", f"overflow-{width}", f"Horizontal overflow detected at {label} ({width}x{height}).")
                )
            if metrics["brokenImgs"] > 0:
                findings.append(
                    Finding("P0", "browser", f"broken-imgs-{width}", f"{metrics['brokenImgs']} broken/empty image(s) at {label} ({width}x{height}).")
                )
            if width == 390 and metrics["smallTaps"] > 0:
                findings.append(
                    Finding("P2", "browser", "tap-targets-390", f"{metrics['smallTaps']} interactive target(s) smaller than 44x44px at 390px.")
                )
            if width == 1440:
                max_ctx = 0 if kind in ("product", "service", "place") else 4
                if metrics["canvases"] > max_ctx:
                    findings.append(
                        Finding("P1", "browser", "canvas-cap", f"Found {metrics['canvases']} canvas elements (cap for '{kind}' is {max_ctx}).")
                    )
        browser.close()
    return findings


def main() -> int:
    ap = argparse.ArgumentParser(description="Chintu's Website QA Gate, Copy-Lint & Slop Detector")
    ap.add_argument("target", help="Path to local HTML file (or http(s) URL when using --browser)")
    ap.add_argument("--mode", choices=["persuade", "operate", "read", "experience"], default="persuade")
    ap.add_argument("--kind", choices=["software", "gaming", "tech", "product", "service", "place"], default="software")
    ap.add_argument("--browser", action="store_true", help="Also run Playwright multi-viewport browser checks")
    ap.add_argument("--json", action="store_true", help="Output findings as JSON")
    args = ap.parse_args()

    findings: List[Finding] = []
    if not args.target.startswith(("http://", "https://")):
        path = Path(args.target)
        if not path.is_file():
            print(f"ERROR: file not found: {path}", file=sys.stderr)
            return 2
        findings.extend(run_static_checks(path.read_text(encoding="utf-8", errors="replace"), args.mode, args.kind))

    if args.browser:
        findings.extend(run_browser_checks(args.target, args.mode, args.kind))

    counts = {sev: sum(1 for f in findings if f.severity == sev) for sev in ("P0", "P1", "P2", "P3")}
    blocking = counts["P0"] + counts["P1"]

    if args.json:
        print(json.dumps({"status": "FAIL" if blocking else "PASS", "counts": counts, "findings": [asdict(f) for f in findings]}, indent=2))
    else:
        status = "FAIL" if blocking else "PASS"
        print(f"QA GATE: {status} | mode={args.mode} kind={args.kind} | P0={counts['P0']} P1={counts['P1']} P2={counts['P2']} P3={counts['P3']}")
        for f in findings:
            print(f"  [{f.severity}] ({f.category}/{f.rule}) {f.message}")

    return 1 if blocking else 0


if __name__ == "__main__":
    raise SystemExit(main())
