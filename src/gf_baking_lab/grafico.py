"""Deterministic SVG chart generated from the demo data."""
from .core import demo_bars


def grafico_svg():
    bars = demo_bars()
    top = max([b[1] for b in bars] + [1])
    h = 90 + len(bars) * 54
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {h}" font-family="sans-serif">',
        f'<rect width="760" height="{h}" fill="#0b0f17"/>',
        '<text x="36" y="44" font-size="24" font-weight="bold" fill="#e8edf5">ara1958 · Gluten-Free Baking Lab</text>',
    ]
    for i, (label, value, unit) in enumerate(bars):
        y = 76 + i * 54
        width = max(2.0, value / top * 430)
        out.append(f'<text x="36" y="{y}" font-size="15" fill="#9fb0c7">{label}</text>')
        out.append(f'<rect x="36" y="{y + 8}" width="{width:.1f}" height="20" rx="10" fill="#22d3ee"/>')
        out.append(f'<text x="{48 + width:.1f}" y="{y + 24}" font-size="15" font-weight="bold" fill="#e8edf5">{value:g} {unit}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
