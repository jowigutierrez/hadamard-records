#!/usr/bin/env python3
"""Draw the three record matrices as assets/hero-light.svg / hero-dark.svg.

Each matrix becomes a grid of small squares, filled for +1 and faint for
-1, labelled underneath with its order and |det| formula. The +1 cells are
emitted as one path of horizontal runs over a faint panel, which keeps the
files small. Standard library only, no external assets, deterministic
output:  python3 make_hero.py
"""

from pathlib import Path

from verify import RECORDS, load_certificate

ASSETS = Path(__file__).parent / "assets"
CELL = 3      # side of one matrix entry, in SVG units
PAD = 36      # margin around the whole figure
GAP = 42      # space between neighbouring grids
LABEL_H = 44  # room reserved under the grids for the labels

THEMES = {
    "light": {"bg": "#ffffff", "filled": "#16283a", "faint": "#e3e9ef",
              "text": "#16283a"},
    "dark": {"bg": "#0b1622", "filled": "#e8eef4", "faint": "#1d3049",
             "text": "#e8eef4"},
}


def filled_path(matrix, x0, y0):
    """One path covering every +1 cell, merging horizontal runs."""
    parts = []
    for r, row in enumerate(matrix):
        c = 0
        while c < len(row):
            if row[c] != 1:
                c += 1
                continue
            start = c
            while c < len(row) and row[c] == 1:
                c += 1
            x, y, w = x0 + start * CELL, y0 + r * CELL, (c - start) * CELL
            parts.append(f"M{x} {y}h{w}v{CELL}h{-w}Z")
    return "".join(parts)


def render(theme):
    grids = []
    for order, coeff, base, base_exp, two_exp, _ in RECORDS:
        matrix, _ = load_certificate(order)
        label = f"{order} × {order} · {coeff} · {base}^{base_exp} · 2^{two_exp}"
        grids.append((matrix, order * CELL, label))

    tallest = max(size for _, size, _ in grids)
    width = 2 * PAD + sum(size for _, size, _ in grids) + GAP * (len(grids) - 1)
    height = 2 * PAD + tallest + LABEL_H

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}"'
        f' width="{width}" height="{height}" role="img">',
        "<title>Maximal-determinant Hadamard records of orders 81, 109 and 117</title>",
        f'<rect width="{width}" height="{height}" fill="{theme["bg"]}"/>',
    ]
    x = PAD
    for matrix, size, label in grids:
        y = PAD + (tallest - size) // 2  # centre the grids vertically
        out.append(f'<rect x="{x}" y="{y}" width="{size}" height="{size}"'
                   f' fill="{theme["faint"]}"/>')
        out.append(f'<path d="{filled_path(matrix, x, y)}"'
                   f' fill="{theme["filled"]}"/>')
        out.append(
            f'<text x="{x + size // 2}" y="{PAD + tallest + 30}"'
            f' text-anchor="middle" font-size="16" font-weight="600"'
            f' fill="{theme["text"]}"'
            f' font-family="Inter, -apple-system, \'Segoe UI\', Roboto,'
            f' Helvetica, Arial, sans-serif">{label}</text>'
        )
        x += size + GAP
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        path = ASSETS / f"hero-{name}.svg"
        path.write_text(render(theme))
        print(f"wrote {path.relative_to(Path(__file__).parent)}")


if __name__ == "__main__":
    main()
