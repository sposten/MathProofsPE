#!/usr/bin/env python3
"""Generate 7 clean, print-ready SVG figures for The "Pro Enough" Guide to Mathematical Proofs.

Standard library only. Run with:
    python3 figures/make_figures.py
"""
from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent

FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
INK = "#0f172a"
SLATE = "#475569"
MUTED = "#64748b"
LIGHT_BG = "#f8fafc"
BORDER = "#cbd5e1"
BLUE = "#2563eb"
BLUE_BG = "#eff6ff"
GREEN = "#16a34a"
GREEN_BG = "#f0fdf4"
RED = "#dc2626"
RED_BG = "#fef2f2"
AMBER = "#d97706"
AMBER_BG = "#fffbeb"
PURPLE = "#7c3aed"
PURPLE_BG = "#f5f3ff"


def svg_wrap(w: int, h: int, body: str, defs: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" fill="{INK}">\n'
        f"  <defs>\n"
        f"    <style>\n"
        f"      text {{ font-family: {FONT}; }}\n"
        f"      .mono {{ font-family: {MONO}; }}\n"
        f"      .title {{ font-size: 14px; font-weight: 700; fill: {INK}; }}\n"
        f"      .sub {{ font-size: 11.5px; font-weight: 700; fill: {SLATE}; }}\n"
        f"      .lbl {{ font-size: 11px; font-weight: 600; fill: {INK}; }}\n"
        f"      .sm {{ font-size: 10.5px; fill: {SLATE}; }}\n"
        f"      .cell {{ font-size: 10.5px; fill: {INK}; }}\n"
        f"      .hdr {{ font-size: 10.5px; font-weight: 700; fill: #ffffff; }}\n"
        f"    </style>\n"
        f'    <marker id="arrowBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{BLUE}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowSlate" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{SLATE}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowGreen" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{GREEN}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowRed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{RED}"/>\n'
        f"    </marker>\n"
        f'    <marker id="arrowAmber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        f'      <path d="M 0 1 L 10 5 L 0 9 z" fill="{AMBER}"/>\n'
        f"    </marker>\n"
        f"{defs}\n"
        f"  </defs>\n"
        f'  <rect width="{w}" height="{h}" fill="#ffffff" rx="8"/>\n'
        f"{body}\n"
        f"</svg>\n"
    )


def fig01_implication_quadrant() -> str:
    w, h = 740, 380
    p: list[str] = []

    p.append(
        f'<text x="24" y="28" class="title">The Four Variations of an Implication (P &#8658; Q)</text>'
    )
    p.append(
        f'<text x="24" y="45" class="sm">Diagonal pairs are always logically equivalent; horizontal and vertical neighbors are not.</text>'
    )

    cards = [
        # (x, y, title, formula, example, status, stroke, bg, status_color)
        (
            24,
            66,
            "Original Statement",
            "P \u21d2 Q",
            "If 4 | n, then n is even.",
            "TRUE",
            BLUE,
            BLUE_BG,
            GREEN,
        ),
        (
            426,
            66,
            "Converse",
            "Q \u21d2 P",
            "If n is even, then 4 | n.",
            "FALSE (counterexample: n = 6)",
            AMBER,
            AMBER_BG,
            RED,
        ),
        (
            24,
            226,
            "Inverse",
            "\u00acP \u21d2 \u00acQ",
            "If 4 \u2224 n, then n is odd.",
            "FALSE (counterexample: n = 6)",
            AMBER,
            AMBER_BG,
            RED,
        ),
        (
            426,
            226,
            "Contrapositive",
            "\u00acQ \u21d2 \u00acP",
            "If n is odd, then 4 \u2224 n.",
            "TRUE",
            BLUE,
            BLUE_BG,
            GREEN,
        ),
    ]

    cw, ch = 290, 112
    for x, y, title, formula, ex, status, stroke, bg, sc in cards:
        p.append(
            f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="8" fill="{bg}" stroke="{stroke}" stroke-width="2"/>'
        )
        p.append(
            f'<text x="{x + 14}" y="{y + 24}" font-size="12" font-weight="700" fill="{stroke}">{escape(title)}</text>'
        )
        p.append(
            f'<rect x="{x + cw - 92}" y="{y + 10}" width="78" height="22" rx="11" fill="#ffffff" stroke="{stroke}" stroke-width="1"/>'
        )
        p.append(
            f'<text x="{x + cw - 53}" y="{y + 25}" text-anchor="middle" class="mono" font-size="11" font-weight="700" fill="{INK}">{escape(formula)}</text>'
        )
        p.append(
            f'<text x="{x + 14}" y="{y + 56}" font-size="11.5" fill="{INK}">{escape(ex)}</text>'
        )
        p.append(
            f'<text x="{x + 14}" y="{y + 88}" font-size="10.5" font-weight="700" fill="{sc}">{escape(status)}</text>'
        )

    # Diagonal equivalence connectors in center gap (x=314..426, y=148..252)
    p.append(
        f'<line x1="316" y1="154" x2="424" y2="246" stroke="{BLUE}" stroke-width="2.2" '
        f'marker-start="url(#arrowBlue)" marker-end="url(#arrowBlue)"/>'
    )
    p.append(
        f'<line x1="424" y1="154" x2="316" y2="246" stroke="{AMBER}" stroke-width="2.2" stroke-dasharray="5,3" '
        f'marker-start="url(#arrowAmber)" marker-end="url(#arrowAmber)"/>'
    )
    p.append(
        f'<rect x="330" y="186" width="80" height="26" rx="13" fill="#ffffff" stroke="{BORDER}" stroke-width="1.2"/>'
    )
    p.append(
        f'<text x="370" y="203" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE}">Equivalent</text>'
    )

    # Bottom legend strip
    p.append(
        f'<rect x="24" y="348" width="692" height="24" rx="6" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1"/>'
    )
    p.append(
        f'<circle cx="40" cy="360" r="4.5" fill="{BLUE}"/>'
        f'<text x="51" y="364" font-size="10.2" fill="{INK}">Blue pair: (P \u21d2 Q) \u2261 (\u00acQ \u21d2 \u00acP) — always equal.</text>'
    )
    p.append(
        f'<circle cx="368" cy="360" r="4.5" fill="{AMBER}"/>'
        f'<text x="379" y="364" font-size="10.2" fill="{INK}">Amber pair: (Q \u21d2 P) \u2261 (\u00acP \u21d2 \u00acQ) — independent.</text>'
    )

    return svg_wrap(w, h, "\n".join(p))


def fig02_quantifier_game() -> str:
    w, h = 740, 355
    p: list[str] = []

    p.append(
        f'<text x="24" y="28" class="title">Why Quantifier Order Changes Truth: P(x, y) is "x + y = 0" on {{-2, -1, 0, 1, 2}}</text>'
    )
    p.append(
        f'<text x="24" y="45" class="sm">Reading left to right: the outer quantifier moves first; the inner quantifier sees that choice and responds.</text>'
    )

    vals = [-2, -1, 0, 1, 2]
    cell = 38

    def draw_grid(ox: int, oy: int, title: str, badge: str, badge_bg: str, badge_fg: str, mode: str) -> None:
        # Panel background
        p.append(
            f'<rect x="{ox}" y="{oy}" width="332" height="245" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>'
        )
        p.append(
            f'<text x="{ox + 14}" y="{oy + 24}" class="mono" font-size="12" font-weight="700" fill="{INK}">{escape(title)}</text>'
        )
        p.append(
            f'<rect x="{ox + 252}" y="{oy + 9}" width="66" height="22" rx="11" fill="{badge_bg}" stroke="{badge_fg}" stroke-width="1.2"/>'
        )
        p.append(
            f'<text x="{ox + 285}" y="{oy + 24}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{badge_fg}">{escape(badge)}</text>'
        )

        gx = ox + 56
        gy = oy + 58
        # Axis labels
        p.append(
            f'<text x="{gx + 2.5 * cell}" y="{gy - 22}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE}">y values (columns)</text>'
        )
        p.append(
            f'<text x="{ox + 18}" y="{gy + 2.5 * cell}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{SLATE}" '
            f'transform="rotate(-90 {ox + 18} {gy + 2.5 * cell})">x values (rows)</text>'
        )

        for ci, yv in enumerate(vals):
            cx = gx + ci * cell + cell // 2
            p.append(
                f'<text x="{cx}" y="{gy - 6}" text-anchor="middle" class="mono" font-size="10.5" font-weight="700" fill="{INK}">{yv}</text>'
            )

        for ri, xv in enumerate(vals):
            ry = gy + ri * cell
            p.append(
                f'<text x="{gx - 12}" y="{ry + 23}" text-anchor="end" class="mono" font-size="10.5" font-weight="700" fill="{INK}">{xv}</text>'
            )
            for ci, yv in enumerate(vals):
                cx = gx + ci * cell
                is_true = (xv + yv) == 0
                fill = GREEN_BG if is_true else "#ffffff"
                stroke = GREEN if is_true else BORDER
                txt = "T" if is_true else "F"
                tcol = GREEN if is_true else MUTED
                p.append(
                    f'<rect x="{cx + 2}" y="{ry + 2}" width="{cell - 4}" height="{cell - 4}" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
                )
                p.append(
                    f'<text x="{cx + cell // 2}" y="{ry + 23}" text-anchor="middle" font-size="11" font-weight="700" fill="{tcol}">{txt}</text>'
                )

            if mode == "rows":
                p.append(
                    f'<text x="{gx + 5 * cell + 10}" y="{ry + 23}" font-size="10" font-weight="700" fill="{GREEN}">hit (y={-xv})</text>'
                )

        if mode == "cols":
            # Highlight one column in red dashed outline to show failure
            col_x = gx + 2 * cell
            p.append(
                f'<rect x="{col_x}" y="{gy}" width="{cell}" height="{5 * cell}" rx="4" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="4,3"/>'
            )
            p.append(
                f'<text x="{gx + 5 * cell + 10}" y="{gy + 76}" font-size="10" font-weight="700" fill="{RED}">No column</text>'
                f'<text x="{gx + 5 * cell + 10}" y="{gy + 91}" font-size="10" font-weight="700" fill="{RED}">is all T!</text>'
                f'<text x="{gx + 5 * cell + 10}" y="{gy + 111}" font-size="9.5" fill="{SLATE}">Every fixed y</text>'
                f'<text x="{gx + 5 * cell + 10}" y="{gy + 124}" font-size="9.5" fill="{SLATE}">fails on 4 rows.</text>'
            )

    draw_grid(24, 62, "\u2200x \u2203y (x + y = 0)", "TRUE", GREEN_BG, GREEN, "rows")
    draw_grid(384, 62, "\u2203y \u2200x (x + y = 0)", "FALSE", RED_BG, RED, "cols")

    p.append(
        f'<rect x="24" y="316" width="692" height="30" rx="6" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1"/>'
    )
    p.append(
        f'<text x="370" y="335" text-anchor="middle" font-size="10.2" fill="{INK}">'
        f'In \u2200x \u2203y, y can depend on x (pick y = -x). '
        f'In \u2203y \u2200x, one single y must work for every x at once.</text>'
    )

    return svg_wrap(w, h, "\n".join(p))


def fig03_proof_method_selector() -> str:
    w, h = 740, 396
    p: list[str] = []

    p.append(
        f'<text x="24" y="28" class="title">Proof Technique Selector: Matching Statement Shape to First Move</text>'
    )
    p.append(
        f'<text x="24" y="45" class="sm">Read the outer logical structure of the claim before writing a single line of algebra.</text>'
    )

    items = [
        (
            "Shape: P \u21d2 Q with clean definitions",
            "1. Direct Proof",
            "Assume P holds. Unpack every definition",
            "and push algebra forward until Q appears.",
            BLUE,
            BLUE_BG,
        ),
        (
            "Shape: P \u21d2 Q where \u00acQ is cleaner than P",
            "2. Proof by Contrapositive",
            "Assume \u00acQ instead. Prove \u00acP directly.",
            "Classic trigger: \"if n\u00b2 is even, then n is even.\"",
            PURPLE,
            PURPLE_BG,
        ),
        (
            "Shape: Irrational, impossible, or infinite",
            "3. Proof by Contradiction",
            "Assume the claim is FALSE. Derive an",
            "explicit clash (e.g., an integer both even & odd).",
            RED,
            RED_BG,
        ),
        (
            "Shape: True for all integers n \u2265 n\u2080",
            "4. Mathematical Induction",
            "Prove base case P(n\u2080), then prove P(k) \u21d2 P(k+1)",
            "(or strong induction using all P(n\u2080)..P(k)).",
            GREEN,
            GREEN_BG,
        ),
        (
            "Shape: \"There exists a unique x ...\"",
            "5. Existence & Uniqueness",
            "Existence: construct x (or prove set non-empty).",
            "Uniqueness: suppose x\u2081, x\u2082 both work; show x\u2081 = x\u2082.",
            AMBER,
            AMBER_BG,
        ),
        (
            "Shape: Universal claim that looks fishy",
            "6. Counterexample (Disproof)",
            "Test small/edge cases in Python first.",
            "ONE concrete x where P(x) holds & Q(x) fails wins.",
            SLATE,
            LIGHT_BG,
        ),
    ]

    cw, ch = 336, 98
    gx, gy = 20, 14
    for idx, (shape, method, line1, line2, color, bg) in enumerate(items):
        col = idx % 2
        row = idx // 2
        x = 24 + col * (cw + gx)
        y = 62 + row * (ch + gy)
        p.append(
            f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="8" fill="{bg}" stroke="{color}" stroke-width="1.6"/>'
        )
        p.append(
            f'<rect x="{x + 12}" y="{y + 10}" width="{cw - 24}" height="20" rx="4" fill="{color}"/>'
        )
        p.append(
            f'<text x="{x + 20}" y="{y + 24}" class="hdr">{escape(shape)}</text>'
        )
        p.append(
            f'<text x="{x + 14}" y="{y + 49}" font-size="12" font-weight="700" fill="{INK}">{escape(method)}</text>'
        )
        p.append(
            f'<text x="{x + 14}" y="{y + 68}" font-size="10.5" fill="{SLATE}">{escape(line1)}</text>'
        )
        p.append(
            f'<text x="{x + 14}" y="{y + 84}" font-size="10.5" fill="{SLATE}">{escape(line2)}</text>'
        )

    return svg_wrap(w, h, "\n".join(p))


def fig04_domino_induction() -> str:
    w, h = 740, 410
    p: list[str] = []

    p.append(
        f'<text x="24" y="28" class="title">Weak vs. Strong Induction — And Where the "All Horses" Proof Breaks</text>'
    )

    # Top-left: Weak induction
    p.append(
        f'<rect x="24" y="46" width="338" height="150" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>'
    )
    p.append(
        f'<text x="38" y="68" font-size="12" font-weight="700" fill="{BLUE}">Weak Induction: P(k) \u21d2 P(k+1)</text>'
    )
    p.append(
        f'<text x="38" y="84" class="sm">Each domino only needs the single domino right before it.</text>'
    )
    dom_labels = ["P(1)", "P(2)", "P(3)", "...", "P(k)", "P(k+1)"]
    for i, lbl in enumerate(dom_labels):
        dx = 38 + i * 52
        dy = 104
        if lbl == "...":
            p.append(
                f'<text x="{dx + 14}" y="{dy + 34}" text-anchor="middle" font-size="14" font-weight="700" fill="{SLATE}">...</text>'
            )
            continue
        is_base = i == 0
        fill = GREEN_BG if is_base else BLUE_BG
        stroke = GREEN if is_base else BLUE
        p.append(
            f'<rect x="{dx}" y="{dy}" width="40" height="58" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>'
        )
        p.append(
            f'<text x="{dx + 20}" y="{dy + 33}" text-anchor="middle" font-size="10" font-weight="700" fill="{INK}">{escape(lbl)}</text>'
        )
        if i in (0, 1, 4):
            p.append(
                f'<line x1="{dx + 41}" y1="{dy + 29}" x2="{dx + 51}" y2="{dy + 29}" stroke="{BLUE}" stroke-width="1.8" marker-end="url(#arrowBlue)"/>'
            )
    p.append(
        f'<text x="58" y="180" text-anchor="middle" font-size="9.5" font-weight="700" fill="{GREEN}">Base case</text>'
    )
    p.append(
        f'<text x="292" y="180" text-anchor="middle" font-size="9.5" font-weight="700" fill="{BLUE}">Inductive step</text>'
    )

    # Top-right: Strong induction
    p.append(
        f'<rect x="378" y="46" width="338" height="150" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>'
    )
    p.append(
        f'<text x="392" y="68" font-size="12" font-weight="700" fill="{PURPLE}">Strong Induction: P(1)..P(k) \u21d2 P(k+1)</text>'
    )
    p.append(
        f'<text x="392" y="84" class="sm">Use ALL earlier dominoes (crucial for factoring or Fibonacci).</text>'
    )
    s_labels = ["P(1)", "P(2)", "P(3)", "...", "P(k)"]
    for i, lbl in enumerate(s_labels):
        dx = 392 + i * 44
        dy = 112
        if lbl == "...":
            p.append(
                f'<text x="{dx + 16}" y="{dy + 28}" text-anchor="middle" font-size="13" font-weight="700" fill="{SLATE}">...</text>'
            )
            continue
        fill = GREEN_BG if i == 0 else PURPLE_BG
        stroke = GREEN if i == 0 else PURPLE
        p.append(
            f'<rect x="{dx}" y="{dy}" width="36" height="46" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>'
        )
        p.append(
            f'<text x="{dx + 18}" y="{dy + 27}" text-anchor="middle" font-size="9.5" font-weight="700" fill="{INK}">{escape(lbl)}</text>'
        )
    # Bracket + target P(k+1)
    p.append(
        f'<path d="M 392 164 L 392 172 L 604 172 L 604 164" fill="none" stroke="{PURPLE}" stroke-width="1.8"/>'
    )
    p.append(
        f'<path d="M 604 172 Q 664 172 674 160" fill="none" stroke="{PURPLE}" stroke-width="2" marker-end="url(#arrowBlue)"/>'
    )
    p.append(
        f'<rect x="646" y="106" width="56" height="52" rx="6" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="2"/>'
    )
    p.append(
        f'<text x="674" y="136" text-anchor="middle" font-size="10.5" font-weight="700" fill="{INK}">P(k+1)</text>'
    )
    p.append(
        f'<text x="498" y="187" text-anchor="middle" font-size="9.5" font-weight="700" fill="{PURPLE}">Assume every case up to k</text>'
    )

    # Bottom panel: All horses fallacy
    p.append(
        f'<rect x="24" y="214" width="692" height="178" rx="8" fill="#ffffff" stroke="{RED}" stroke-width="1.6"/>'
    )
    p.append(
        f'<rect x="24" y="214" width="692" height="28" rx="8" fill="{RED_BG}"/>'
    )
    p.append(
        f'<text x="38" y="232" font-size="11.5" font-weight="700" fill="{RED}">Anatomy of a Broken Induction Step: "All Horses Are the Same Color"</text>'
    )

    # Left: k=3 -> 4 works
    p.append(
        f'<text x="44" y="264" font-size="11" font-weight="700" fill="{GREEN}">For k = 3 \u21d2 4 (overlap exists)</text>'
    )
    p.append(
        f'<rect x="44" y="276" width="182" height="44" rx="22" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.6" fill-opacity="0.7"/>'
    )
    p.append(
        f'<rect x="148" y="276" width="182" height="44" rx="22" fill="{GREEN_BG}" stroke="{GREEN}" stroke-width="1.6" fill-opacity="0.7"/>'
    )
    for i, hname in enumerate(["H1", "H2", "H3", "H4"]):
        hx = 74 + i * 66
        p.append(
            f'<circle cx="{hx}" cy="298" r="14" fill="#ffffff" stroke="{INK}" stroke-width="1.3"/>'
            f'<text x="{hx}" y="302" text-anchor="middle" font-size="10" font-weight="700" fill="{INK}">{hname}</text>'
        )
    p.append(
        f'<text x="187" y="342" text-anchor="middle" font-size="10" font-weight="700" fill="{GREEN}">Shared bridge: {{H2, H3}} links H1 to H4</text>'
    )
    p.append(
        f'<text x="187" y="358" text-anchor="middle" font-size="10" fill="{SLATE}">Left group = {{H1,H2,H3}}, right group = {{H2,H3,H4}}</text>'
    )

    # Divider
    p.append(
        f'<line x1="370" y1="254" x2="370" y2="378" stroke="{BORDER}" stroke-width="1.2" stroke-dasharray="4,3"/>'
    )

    # Right: k=1 -> 2 FAILS
    p.append(
        f'<text x="394" y="264" font-size="11" font-weight="700" fill="{RED}">For k = 1 \u21d2 2 (ZERO overlap!)</text>'
    )
    p.append(
        f'<rect x="414" y="276" width="96" height="44" rx="22" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.6"/>'
    )
    p.append(
        f'<circle cx="462" cy="298" r="14" fill="#ffffff" stroke="{INK}" stroke-width="1.3"/>'
        f'<text x="462" y="302" text-anchor="middle" font-size="10" font-weight="700" fill="{INK}">H1</text>'
    )
    p.append(
        f'<rect x="576" y="276" width="96" height="44" rx="22" fill="{GREEN_BG}" stroke="{GREEN}" stroke-width="1.6"/>'
    )
    p.append(
        f'<circle cx="624" cy="298" r="14" fill="#ffffff" stroke="{INK}" stroke-width="1.3"/>'
        f'<text x="624" y="302" text-anchor="middle" font-size="10" font-weight="700" fill="{INK}">H2</text>'
    )
    # Gap indicator
    p.append(
        f'<text x="543" y="303" text-anchor="middle" font-size="16" font-weight="700" fill="{RED}">\u2205</text>'
    )
    p.append(
        f'<text x="543" y="342" text-anchor="middle" font-size="10" font-weight="700" fill="{RED}">Empty intersection! No bridge from H1 to H2.</text>'
    )
    p.append(
        f'<text x="543" y="358" text-anchor="middle" font-size="10" fill="{SLATE}">Left group = {{H1}}, right group = {{H2}}</text>'
    )

    return svg_wrap(w, h, "\n".join(p))


def fig05_set_function_maps() -> str:
    w, h = 740, 360
    p: list[str] = []

    p.append(
        f'<text x="24" y="28" class="title">Proving Set Equality (Double Inclusion) and Function Types</text>'
    )

    # Left panel: Double Inclusion
    p.append(
        f'<rect x="24" y="48" width="206" height="292" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>'
    )
    p.append(
        f'<text x="127" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="{INK}">Double Inclusion (A = B)</text>'
    )
    p.append(
        f'<rect x="40" y="88" width="174" height="66" rx="6" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.5"/>'
        f'<text x="127" y="109" text-anchor="middle" font-size="11" font-weight="700" fill="{BLUE}">Part 1: Prove A \u2286 B</text>'
        f'<text x="127" y="128" text-anchor="middle" font-size="10" fill="{INK}">Pick arbitrary x \u2208 A.</text>'
        f'<text x="127" y="143" text-anchor="middle" font-size="10" fill="{INK}">Deduce x \u2208 B.</text>'
    )
    p.append(
        f'<rect x="40" y="168" width="174" height="66" rx="6" fill="{PURPLE_BG}" stroke="{PURPLE}" stroke-width="1.5"/>'
        f'<text x="127" y="189" text-anchor="middle" font-size="11" font-weight="700" fill="{PURPLE}">Part 2: Prove B \u2286 A</text>'
        f'<text x="127" y="208" text-anchor="middle" font-size="10" fill="{INK}">Pick arbitrary x \u2208 B.</text>'
        f'<text x="127" y="223" text-anchor="middle" font-size="10" fill="{INK}">Deduce x \u2208 A.</text>'
    )
    p.append(
        f'<line x1="127" y1="236" x2="127" y2="262" stroke="{GREEN}" stroke-width="2" marker-end="url(#arrowGreen)"/>'
    )
    p.append(
        f'<rect x="40" y="268" width="174" height="54" rx="6" fill="{GREEN_BG}" stroke="{GREEN}" stroke-width="1.8"/>'
        f'<text x="127" y="291" text-anchor="middle" font-size="12" font-weight="700" fill="{GREEN}">Conclude A = B</text>'
        f'<text x="127" y="309" text-anchor="middle" font-size="9.5" fill="{SLATE}">Same elements, both ways</text>'
    )

    # Right 3 panels: Injective, Surjective, Bijective
    def draw_func_panel(
        ox: int,
        title: str,
        subtitle: str,
        dom: list[str],
        cod: list[str],
        arrows: list[tuple[int, int]],
        accent: str,
        note1: str,
        note2: str,
    ) -> None:
        pw = 152
        p.append(
            f'<rect x="{ox}" y="48" width="{pw}" height="292" rx="8" fill="#ffffff" stroke="{BORDER}" stroke-width="1.2"/>'
        )
        p.append(
            f'<text x="{ox + pw // 2}" y="70" text-anchor="middle" font-size="11.5" font-weight="700" fill="{accent}">{escape(title)}</text>'
        )
        p.append(
            f'<text x="{ox + pw // 2}" y="86" text-anchor="middle" font-size="10" fill="{SLATE}">{escape(subtitle)}</text>'
        )
        # Domain and Codomain ovals
        lx, rx = ox + 34, ox + 118
        p.append(
            f'<ellipse cx="{lx}" cy="184" rx="22" ry="74" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.4"/>'
        )
        p.append(
            f'<ellipse cx="{rx}" cy="184" rx="22" ry="74" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.4"/>'
        )
        p.append(
            f'<text x="{lx}" y="104" text-anchor="middle" font-size="9.5" font-weight="700" fill="{MUTED}">A</text>'
        )
        p.append(
            f'<text x="{rx}" y="104" text-anchor="middle" font-size="9.5" font-weight="700" fill="{MUTED}">B</text>'
        )

        def y_pos(count: int, i: int) -> int:
            top = 136 if count == 4 else 144
            step = 32 if count == 4 else 40
            return top + i * step

        d_ys = [y_pos(len(dom), i) for i in range(len(dom))]
        c_ys = [y_pos(len(cod), i) for i in range(len(cod))]

        for di, ci in arrows:
            p.append(
                f'<line x1="{lx + 10}" y1="{d_ys[di]}" x2="{rx - 13}" y2="{c_ys[ci]}" '
                f'stroke="{accent}" stroke-width="1.8" marker-end="url(#arrowBlue)"/>'
            )

        for i, lbl in enumerate(dom):
            p.append(
                f'<circle cx="{lx}" cy="{d_ys[i]}" r="9" fill="#ffffff" stroke="{INK}" stroke-width="1.2"/>'
                f'<text x="{lx}" y="{d_ys[i] + 3.5}" text-anchor="middle" font-size="9.5" font-weight="700" fill="{INK}">{escape(lbl)}</text>'
            )
        for i, lbl in enumerate(cod):
            hit = any(ci == i for _, ci in arrows)
            sc = accent if hit else RED
            p.append(
                f'<circle cx="{rx}" cy="{c_ys[i]}" r="9" fill="#ffffff" stroke="{sc}" stroke-width="1.3"/>'
                f'<text x="{rx}" y="{c_ys[i] + 3.5}" text-anchor="middle" font-size="9.5" font-weight="700" fill="{INK}">{escape(lbl)}</text>'
            )

        p.append(
            f'<text x="{ox + pw // 2}" y="286" text-anchor="middle" font-size="9.8" font-weight="600" fill="{INK}">{escape(note1)}</text>'
        )
        p.append(
            f'<text x="{ox + pw // 2}" y="302" text-anchor="middle" font-size="9.5" fill="{SLATE}">{escape(note2)}</text>'
        )

    draw_func_panel(
        244,
        "Injective",
        "One-to-One",
        ["1", "2", "3"],
        ["a", "b", "c", "d"],
        [(0, 0), (1, 1), (2, 2)],
        BLUE,
        "f(x1)=f(x2) \u21d2 x1=x2",
        "d is unhit (not onto)",
    )
    draw_func_panel(
        406,
        "Surjective",
        "Onto",
        ["1", "2", "3", "4"],
        ["a", "b", "c"],
        [(0, 0), (1, 1), (2, 2), (3, 2)],
        AMBER,
        "Every y \u2208 B is hit",
        "3 & 4 collide on c",
    )
    draw_func_panel(
        568,
        "Bijective",
        "1-to-1 and Onto",
        ["1", "2", "3"],
        ["a", "b", "c"],
        [(0, 0), (1, 1), (2, 2)],
        GREEN,
        "Exact pairing |A|=|B|",
        "Two-sided inverse f\u207b\u00b9",
    )

    return svg_wrap(w, h, "\n".join(p))


def fig06_cantor_diagonal() -> str:
    w, h = 740, 360
    p: list[str] = []

    p.append(
        f'<text x="24" y="28" class="title">Cantor\'s Diagonal Argument: Why the Real Numbers in (0, 1) Are Uncountable</text>'
    )
    p.append(
        f'<text x="24" y="45" class="sm">Assume you listed every real number in (0, 1). Build a new number x by flipping every diagonal digit.</text>'
    )

    rows = [
        ("r\u2081", [5, 1, 7, 2, 9]),
        ("r\u2082", [8, 3, 0, 5, 1]),
        ("r\u2083", [2, 9, 5, 4, 8]),
        ("r\u2084", [6, 0, 1, 7, 3]),
        ("r\u2085", [1, 6, 4, 8, 5]),
    ]
    flipped = [4 if rows[i][1][i] == 5 else 5 for i in range(5)]

    ox, oy = 32, 70
    cw, rh = 38, 34

    # Header note
    p.append(
        f'<text x="{ox}" y="{oy - 6}" font-size="10.5" font-weight="700" fill="{SLATE}">Hypothetical complete list of reals in (0, 1):</text>'
    )

    for ri, (rname, digits) in enumerate(rows):
        y = oy + ri * rh
        p.append(
            f'<text x="{ox}" y="{y + 22}" class="mono" font-size="12" font-weight="700" fill="{INK}">{rname} = 0 .</text>'
        )
        for ci, d in enumerate(digits):
            x = ox + 86 + ci * cw
            is_diag = ri == ci
            fill = BLUE_BG if is_diag else "#ffffff"
            stroke = BLUE if is_diag else BORDER
            sw = "2" if is_diag else "1"
            tcol = BLUE if is_diag else INK
            p.append(
                f'<rect x="{x}" y="{y + 4}" width="32" height="26" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
            )
            p.append(
                f'<text x="{x + 16}" y="{y + 22}" text-anchor="middle" class="mono" font-size="13" font-weight="700" fill="{tcol}">{d}</text>'
            )
        p.append(
            f'<text x="{ox + 86 + 5 * cw + 6}" y="{y + 22}" class="mono" font-size="12" fill="{MUTED}">...</text>'
        )

    # Down arrows from columns to constructed number x
    y_bot = oy + 5 * rh + 6
    for ci in range(5):
        cx = ox + 86 + ci * cw + 16
        p.append(
            f'<line x1="{cx}" y1="{y_bot}" x2="{cx}" y2="{y_bot + 28}" stroke="{RED}" stroke-width="1.8" marker-end="url(#arrowRed)"/>'
        )

    # Constructed number x
    yx = y_bot + 36
    p.append(
        f'<rect x="{ox - 8}" y="{yx - 4}" width="330" height="44" rx="8" fill="{RED_BG}" stroke="{RED}" stroke-width="1.8"/>'
    )
    p.append(
        f'<text x="{ox}" y="{yx + 23}" class="mono" font-size="12.5" font-weight="700" fill="{RED}">x  = 0 .</text>'
    )
    for ci, d in enumerate(flipped):
        x = ox + 86 + ci * cw
        p.append(
            f'<rect x="{x}" y="{yx + 5}" width="32" height="26" rx="4" fill="#ffffff" stroke="{RED}" stroke-width="1.8"/>'
        )
        p.append(
            f'<text x="{x + 16}" y="{yx + 23}" text-anchor="middle" class="mono" font-size="13" font-weight="700" fill="{RED}">{d}</text>'
        )
    p.append(
        f'<text x="{ox + 86 + 5 * cw + 6}" y="{yx + 23}" class="mono" font-size="12" fill="{RED}">...</text>'
    )

    # Right explanation card
    rx, ry = 382, 70
    p.append(
        f'<rect x="{rx}" y="{ry}" width="334" height="256" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.3"/>'
    )
    p.append(
        f'<text x="{rx + 16}" y="{ry + 26}" font-size="12" font-weight="700" fill="{INK}">The Diagonal Flip Rule</text>'
    )
    p.append(
        f'<rect x="{rx + 16}" y="{ry + 38}" width="302" height="48" rx="6" fill="#ffffff" stroke="{BLUE}" stroke-width="1.2"/>'
        f'<text x="{rx + 28}" y="{ry + 58}" class="mono" font-size="10.5" fill="{INK}">If digit n of r_n is 5, set d_n = 4.</text>'
        f'<text x="{rx + 28}" y="{ry + 76}" class="mono" font-size="10.5" fill="{INK}">Otherwise, set d_n = 5.</text>'
    )
    bullets = [
        ("1. x is in (0, 1):", "Every digit is 4 or 5, so 0 < x < 1."),
        ("2. No 0.999... trap:", "Avoiding 0 and 9 makes x\'s decimal"),
        ("", "expansion completely unique."),
        ("3. x is missing:", "x differs from r_1 in place 1, r_2 in"),
        ("", "place 2, ..., and r_n in place n."),
        ("4. Contradiction:", "No countable list can ever hold all"),
        ("", "real numbers in (0, 1)."),
    ]
    by = ry + 110
    for bold, rest in bullets:
        if bold:
            p.append(
                f'<text x="{rx + 16}" y="{by}" font-size="10.2" font-weight="700" fill="{INK}">{escape(bold)}</text>'
                f'<text x="{rx + 122}" y="{by}" font-size="10.2" fill="{SLATE}">{escape(rest)}</text>'
            )
            by += 18
        else:
            p.append(
                f'<text x="{rx + 122}" y="{by - 3}" font-size="10.2" fill="{SLATE}">{escape(rest)}</text>'
            )
            by += 17

    return svg_wrap(w, h, "\n".join(p))


def fig07_scratchwork_to_proof() -> str:
    w, h = 740, 355
    p: list[str] = []

    p.append(
        f'<text x="24" y="28" class="title">How Proofs Are Actually Made: Backward Scratchwork vs. Forward Prose</text>'
    )
    p.append(
        f'<text x="24" y="45" class="sm">Example: proving lim (3x - 1) = 5 as x \u2192 2. You discover \u03b4 backwards, then write the proof forwards.</text>'
    )

    # Left column: Scratchwork
    p.append(
        f'<rect x="24" y="62" width="312" height="270" rx="8" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1.8"/>'
    )
    p.append(
        f'<rect x="24" y="62" width="312" height="30" rx="8" fill="{AMBER}"/>'
    )
    p.append(
        f'<text x="180" y="81" text-anchor="middle" class="hdr">1. Private Scratchwork (Work Backward)</text>'
    )

    s_steps = [
        ("Goal:", "Want |(3x - 1) - 5| < \u03b5"),
        ("Simplify:", "|3x - 6| < \u03b5"),
        ("Factor out 3:", "3|x - 2| < \u03b5"),
        ("Solve for |x-2|:", "|x - 2| < \u03b5 / 3"),
        ("Eureka!", "Pick \u03b4 = \u03b5 / 3"),
    ]
    for i, (tag, eq) in enumerate(s_steps):
        y = 106 + i * 44
        fill = "#ffffff" if i < 4 else "#fef3c7"
        p.append(
            f'<rect x="38" y="{y}" width="284" height="32" rx="5" fill="{fill}" stroke="{AMBER}" stroke-width="1"/>'
        )
        p.append(
            f'<text x="48" y="{y + 20}" font-size="10.5" font-weight="700" fill="{AMBER}">{escape(tag)}</text>'
        )
        p.append(
            f'<text x="148" y="{y + 20}" class="mono" font-size="10.8" font-weight="600" fill="{INK}">{escape(eq)}</text>'
        )
        if i < 4:
            p.append(
                f'<line x1="180" y1="{y + 32}" x2="180" y2="{y + 42}" stroke="{AMBER}" stroke-width="1.5" marker-end="url(#arrowAmber)"/>'
            )

    # Center bridge
    p.append(
        f'<line x1="342" y1="196" x2="398" y2="196" stroke="{BLUE}" stroke-width="2.4" marker-end="url(#arrowBlue)"/>'
    )
    p.append(
        f'<text x="370" y="176" text-anchor="middle" font-size="10" font-weight="700" fill="{BLUE}">Reverse</text>'
        f'<text x="370" y="189" text-anchor="middle" font-size="10" font-weight="700" fill="{BLUE}">&amp; polish</text>'
    )

    # Right column: Polished Proof
    p.append(
        f'<rect x="404" y="62" width="316" height="270" rx="8" fill="{GREEN_BG}" stroke="{GREEN}" stroke-width="1.8"/>'
    )
    p.append(
        f'<rect x="404" y="62" width="316" height="30" rx="8" fill="{GREEN}"/>'
    )
    p.append(
        f'<text x="562" y="81" text-anchor="middle" class="hdr">2. Polished Proof (Read Forward)</text>'
    )

    p_steps = [
        ("1. Setup:", "Let \u03b5 > 0 be arbitrary."),
        ("2. Choose \u03b4:", "Set \u03b4 = \u03b5 / 3 > 0."),
        ("3. Assume:", "Suppose 0 < |x - 2| < \u03b4."),
        ("4. Deduce:", "|(3x-1)-5| = 3|x-2| < 3\u03b4 = \u03b5"),
        ("5. Close:", "Thus lim (3x - 1) = 5.  \u25a1"),
    ]
    for i, (tag, eq) in enumerate(p_steps):
        y = 106 + i * 44
        fill = "#ffffff" if i < 4 else "#dcfce7"
        p.append(
            f'<rect x="416" y="{y}" width="292" height="32" rx="5" fill="{fill}" stroke="{GREEN}" stroke-width="1"/>'
        )
        p.append(
            f'<text x="424" y="{y + 20}" font-size="10.2" font-weight="700" fill="{GREEN}">{escape(tag)}</text>'
        )
        p.append(
            f'<text x="498" y="{y + 20}" class="mono" font-size="9.8" font-weight="600" fill="{INK}">{escape(eq)}</text>'
        )
        if i < 4:
            p.append(
                f'<line x1="562" y1="{y + 32}" x2="562" y2="{y + 42}" stroke="{GREEN}" stroke-width="1.5" marker-end="url(#arrowGreen)"/>'
            )

    return svg_wrap(w, h, "\n".join(p))


def main() -> None:
    figs = {
        "fig01_implication_quadrant.svg": fig01_implication_quadrant(),
        "fig02_quantifier_game.svg": fig02_quantifier_game(),
        "fig03_proof_method_selector.svg": fig03_proof_method_selector(),
        "fig04_domino_induction.svg": fig04_domino_induction(),
        "fig05_set_function_maps.svg": fig05_set_function_maps(),
        "fig06_cantor_diagonal.svg": fig06_cantor_diagonal(),
        "fig07_scratchwork_to_proof.svg": fig07_scratchwork_to_proof(),
    }
    for name, content in figs.items():
        ET.fromstring(content)  # Validate well-formed XML
        path = OUT / name
        path.write_text(content, encoding="utf-8")
        print(f"Generated and validated {name} ({len(content):,} bytes)")


if __name__ == "__main__":
    main()
