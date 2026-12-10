"""Generate the profile SVGs (header + open-source grid) into the repo's assets/ folder."""
import math, random, sys, pathlib

out = pathlib.Path(sys.argv[1])
out.mkdir(exist_ok=True)

STYLE = """
<style>
  .bg{fill:#fbfaf8;stroke:#e7e3dc}
  .fg{fill:#1c1917} .mu{fill:#78716c} .ac{fill:#ea580c}
  .ln{stroke:#d6d3d1} .cv{stroke:#ea580c} .raw{stroke:#ea580c;opacity:.22}
  .cell{fill:#ea580c} .empty{fill:#efebe5}
  @media (prefers-color-scheme: dark){
    .bg{fill:#0d1117;stroke:#30363d}
    .fg{fill:#e6edf3} .mu{fill:#8b949e} .ac{fill:#fb923c}
    .ln{stroke:#30363d} .cv{stroke:#fb923c} .raw{stroke:#fb923c;opacity:.25}
    .cell{fill:#fb923c} .empty{fill:#161b22}
  }
  text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
  .sans{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif}
  .draw{stroke-dasharray:1;stroke-dashoffset:1;animation:d 2.4s ease-out .2s forwards}
  .pop{opacity:0;animation:f .5s ease-out forwards}
  @keyframes d{to{stroke-dashoffset:0}}
  @keyframes f{to{opacity:1}}
  @media (prefers-reduced-motion: reduce){.draw{stroke-dashoffset:0;animation:none}.pop{opacity:1;animation:none}}
</style>"""

# ---------- header: name on the left, a training-loss curve with milestones on the right
X0, X1, Y0, Y1 = 570, 945, 62, 190
def y_at(x):
    t = (x - X0) / (X1 - X0)
    return Y0 + (Y1 - Y0) * (1 - math.exp(-3.2 * t)) / (1 - math.exp(-3.2))

random.seed(7)
smooth = " ".join(f"{x},{y_at(x):.1f}" for x in range(X0, X1 + 1, 5))
raw = " ".join(f"{x},{y_at(x) + random.uniform(-9, 9) * (1 - .6 * (x - X0) / (X1 - X0)):.1f}" for x in range(X0, X1 + 1, 8))

milestones = [  # x on the curve, label, label anchor, delay
    (640, "first hackathon", "start", 1.0),
    (740, "first upstream PR", "start", 1.5),
    (900, "★ UniHack 2026 win", "end", 2.2),
]
marks = []
for x, label, anchor, delay in milestones:
    y = y_at(x)
    lx = x + 8 if anchor == "start" else 945
    marks.append(
        f'<g class="pop" style="animation-delay:{delay}s">'
        f'<circle cx="{x}" cy="{y:.1f}" r="4.5" class="ac"/>'
        f'<text x="{lx}" y="{y - 14:.1f}" text-anchor="{anchor}" font-size="12.5" class="fg">{label}</text></g>')

header = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 260" width="1000" height="260" role="img" aria-label="Viranshul, AI/ML Engineer and Software Engineer. Winner of UniHack 2026, 23 merged upstream pull requests.">{STYLE}
<rect x=".5" y=".5" width="999" height="259" rx="14" class="bg"/>
<text x="48" y="70" font-size="15" class="ac">~/viranshul</text>
<text x="46" y="124" font-size="46" font-weight="700" class="fg">Viranshul</text>
<text x="48" y="160" font-size="19" class="mu sans">AI/ML Engineer · Software Engineer</text>
<text x="48" y="214" font-size="14" class="fg">★ UniHack 2026 winner  ·  23 merged upstream PRs</text>
<line x1="560" y1="44" x2="560" y2="210" class="ln" stroke-width="1"/>
<line x1="560" y1="210" x2="955" y2="210" class="ln" stroke-width="1"/>
<text x="566" y="40" font-size="11" class="mu">loss</text>
<text x="955" y="230" font-size="11" text-anchor="end" class="mu">2025 → 2026</text>
<polyline points="{raw}" fill="none" class="raw" stroke-width="1.5"/>
<polyline points="{smooth}" fill="none" class="cv draw" stroke-width="2.5" stroke-linecap="round" pathLength="1"/>
{"".join(marks)}
</svg>'''
(out / "header.svg").write_text(header, encoding="utf-8")

# ---------- open source: one square per merged PR, like the contribution graph
prs = [("kornia", 6), ("sympy", 4), ("apache/beam", 3), ("keras", 2), ("arviz-stats", 2), ("pytorch", 1),
       ("pydantic", 1), ("docling", 1), ("supervision", 1), ("anomalib", 1), ("sktime", 1)]
assert sum(n for _, n in prs) == 23
MAX, CELL, GAP, ROW, TOP = 6, 20, 6, 30, 92
rows = []
PER_COL = 6
for i, (name, n) in enumerate(prs):
    y = TOP + (i % PER_COL) * ROW
    dx = 0 if i < PER_COL else 470
    cells = "".join(
        f'<rect x="{dx + 250 + j * (CELL + GAP)}" y="{y - 15}" width="{CELL}" height="{CELL}" rx="4" class="{"cell" if j < n else "empty"}"/>'
        for j in range(MAX))
    rows.append(f'<g class="pop" style="animation-delay:{.1 + i * .08:.2f}s">'
                f'<text x="{dx + 230}" y="{y}" font-size="15" text-anchor="end" class="fg">{name}</text>{cells}'
                f'<text x="{dx + 250 + MAX * (CELL + GAP) + 8}" y="{y}" font-size="13" class="mu">{n}</text></g>')
H = TOP + PER_COL * ROW + 34
oss = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {H}" width="1000" height="{H}" role="img" aria-label="23 merged pull requests: Kornia 6, SymPy 4, Apache Beam 3, Keras 2, ArviZ 2, PyTorch, Pydantic, Docling, Supervision, Anomalib and sktime 1 each.">{STYLE}
<rect x=".5" y=".5" width="999" height="{H - 1}" rx="14" class="bg"/>
<text x="48" y="44" font-size="14" class="ac">$ git log --author=viranshul --merged upstream</text>
<text x="952" y="44" font-size="13" text-anchor="end" class="mu">23 PRs · 11 projects</text>
{"".join(rows)}
<text x="952" y="{H - 22}" font-size="12" text-anchor="end" class="mu">one square = one merged PR</text>
</svg>'''
(out / "oss.svg").write_text(oss, encoding="utf-8")
print("ok", H)
