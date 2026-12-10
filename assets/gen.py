"""Generate the profile graphics into this folder.

Run from anywhere:  python assets/gen.py
Edit the data below (PRs, projects, stack) and re-run to update the images.
Logos come from the simple-icons package (CC0) on jsDelivr.
"""
import pathlib, re, urllib.request

OUT = pathlib.Path(__file__).parent
ICONS = "https://cdn.jsdelivr.net/npm/simple-icons@{1}/icons/{0}.svg"
# AWS and Azure logos were dropped from newer simple-icons releases, so they come from older ones
OLD = {"amazonwebservices": "14.0.0", "microsoftazure": "11.0.0", "linkedin": "13.0.0"}


def icon(slug):
    svg_text = urllib.request.urlopen(ICONS.format(slug, OLD.get(slug, "16.40.0"))).read().decode()
    return re.search(r'<path d="([^"]+)"', svg_text).group(1)

STYLE = """
<style>
  .bg{fill:#fbfaf8;stroke:#e7e3dc} .tile{fill:#f3efe9} .dot{fill:#e7e3dc}
  .fg{fill:#1c1917} .mu{fill:#78716c} .ac{fill:#ea580c} .acs{stroke:#ea580c} .on{fill:#fff}
  .cell{fill:#ea580c} .empty{fill:#efebe5} .chip{fill:none;stroke:#d6d3d1}
  @media (prefers-color-scheme: dark){
    .bg{fill:#0d1117;stroke:#30363d} .tile{fill:#161b22} .dot{fill:#21262d}
    .fg{fill:#e6edf3} .mu{fill:#8b949e} .ac{fill:#fb923c} .acs{stroke:#fb923c} .on{fill:#0d1117}
    .cell{fill:#fb923c} .empty{fill:#161b22} .chip{stroke:#30363d}
  }
  text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
  .sans{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif}
  .pop{opacity:0;animation:f .5s ease-out forwards}
  @keyframes f{to{opacity:1}}
  @media (prefers-reduced-motion: reduce){.pop{opacity:1;animation:none}}
</style>"""


def svg(w, h, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{esc(label)}">{STYLE}'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="14" class="bg"/>{body}</svg>')


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def chips(x, y, items):
    """Outlined pills in a row; the first one can be highlighted by prefixing '*'."""
    out = []
    for t in items:
        hot = t.startswith("*")
        t = t.lstrip("*")
        w = len(t) * 7.4 + 22
        out.append(f'<rect x="{x}" y="{y - 16}" width="{w:.0f}" height="24" rx="12" class="{"ac" if hot else "chip"}"/>'
                   f'<text x="{x + 11}" y="{y}" font-size="12.5" class="{"on" if hot else "fg"}">{esc(t)}</text>')
        x += w + 8
    return "".join(out)


def dots(x0, y0, cols, rows, step=16):
    return "".join(f'<circle cx="{x0 + c * step}" cy="{y0 + r * step}" r="1.6" class="dot"/>'
                   for r in range(rows) for c in range(cols))


# ---------- header
stats = [("23", "merged PRs"), ("11", "OSS projects"), ("1st", "UniHack 2026")]
tiles = "".join(
    f'<g class="pop" style="animation-delay:{.15 + i * .15:.2f}s">'
    f'<rect x="{560 + i * 136}" y="58" width="124" height="104" rx="10" class="tile"/>'
    f'<text x="{576 + i * 136}" y="112" font-size="34" font-weight="700" class="{"ac" if i == 2 else "fg"}">{n}</text>'
    f'<text x="{576 + i * 136}" y="140" font-size="11.5" class="mu sans">{t}</text></g>'
    for i, (n, t) in enumerate(stats))
(OUT / "header.svg").write_text(svg(1000, 220,
    "Viranshul Panchal, AI/ML Engineer and Software Engineer, B.Tech CSE at Ahmedabad University. 23 merged upstream PRs, 11 open-source projects, winner of UniHack 2026.",
    dots(560, 26, 25, 2) + dots(560, 182, 25, 2) +
    '<text x="48" y="68" font-size="15" class="ac">~/viranshul</text>'
    '<text x="46" y="118" font-size="40" font-weight="700" class="fg">Viranshul Panchal</text>'
    '<text x="48" y="154" font-size="19" class="mu sans">AI/ML Engineer · Software Engineer</text>'
    '<text x="48" y="184" font-size="13.5" class="mu">B.Tech CSE · Ahmedabad University · India</text>' + tiles), encoding="utf-8")

# ---------- project cards (one image each, so each card links to its repo)
projects = [  # file, width, tag, title, description lines, chips, big mark on the right (wide card only)
    ("veritas", 1000, "UNIHACK 2026 · WINNER", "Veritas",
     ["Grounded product intelligence for industrial commerce.", "Every attribute cites its source, or it doesn't ship."],
     ["*🏆 Winner", "99.7% precision", "0 unverifiable citations", "303 tests"], "1st"),
    ("twine", 492, "NEBIUS × NVIDIA AI HACKATHON", "Twine",
     ["AI agents have the first chat with your match,", "in your voice, then judge compatibility."],
     ["NVIDIA Nemotron", "multi-agent", "live"], None),
    ("airlock", 492, "VULTR AGENT RUSH", "Airlock",
     ["Accounts-payable agent that opens every", "invoice in a disposable gVisor sandbox."],
     ["*22/22 attacks caught", "0% false positives"], None),
    ("pauseline", 492, "PAYPAL AI HACKATHON", "Pauseline",
     ["Spots scam pressure in English and Hindi and", "holds the payment until family approves."],
     ["on-device ML", "PayPal API", "live"], None),
    ("terrascan", 492, "RESEARCH", "TerraScan",
     ["Does a land-use model trained on Europe work", "in India? Satellite domain shift, measured."],
     ["*45% → 68% accuracy", "runs in browser"], None),
]
for f, w, tag, title, lines, chip_list, mark in projects:
    body = (f'<rect x="28" y="26" width="4" height="150" rx="2" class="ac"/>'
            f'<text x="48" y="46" font-size="11.5" letter-spacing="1" class="ac">{esc(tag)}</text>'
            f'<text x="47" y="84" font-size="30" font-weight="700" class="fg">{title}</text>'
            + "".join(f'<text x="48" y="{112 + i * 21}" font-size="14.5" class="mu sans">{esc(t)}</text>'
                      for i, t in enumerate(lines))
            + chips(48, 176, chip_list))
    if mark:
        body += dots(712, 30, 15, 9, 17) + (
            f'<text x="840" y="128" font-size="72" font-weight="700" text-anchor="middle" class="ac">{mark}</text>'
            f'<text x="840" y="156" font-size="13" text-anchor="middle" class="mu">place · team beyonders</text>')
    else:
        body += f'<g transform="translate({w - 40},46)"><path d="M-8 -6 L0 0 L-8 6" fill="none" class="acs" stroke-width="2"/></g>'
    (OUT / f"p-{f}.svg").write_text(svg(w, 204, f"{title}: {' '.join(lines)}", body), encoding="utf-8")

# ---------- open source: one square per merged PR
prs = [("kornia", 6), ("sympy", 4), ("apache/beam", 3), ("keras", 2), ("arviz-stats", 2), ("pytorch", 1),
       ("pydantic", 1), ("docling", 1), ("supervision", 1), ("anomalib", 1), ("sktime", 1)]
total = sum(n for _, n in prs)
MAX, CELL, GAP, ROW, TOP, PER_COL = 6, 20, 6, 30, 92, 6
rows = []
for i, (name, n) in enumerate(prs):
    y, dx = TOP + (i % PER_COL) * ROW, 0 if i < PER_COL else 470
    cells = "".join(f'<rect x="{dx + 250 + j * (CELL + GAP)}" y="{y - 15}" width="{CELL}" height="{CELL}" rx="4" '
                    f'class="{"cell" if j < n else "empty"}"/>' for j in range(MAX))
    rows.append(f'<g class="pop" style="animation-delay:{.1 + i * .08:.2f}s">'
                f'<text x="{dx + 230}" y="{y}" font-size="15" text-anchor="end" class="fg">{name}</text>{cells}'
                f'<text x="{dx + 250 + MAX * (CELL + GAP) + 8}" y="{y}" font-size="13" class="mu">{n}</text></g>')
H = TOP + PER_COL * ROW + 34
(OUT / "oss.svg").write_text(svg(1000, H, f"{total} merged pull requests across {len(prs)} open-source projects.",
    '<text x="48" y="44" font-size="14" class="ac">$ git log --author=viranshul --merged upstream</text>'
    f'<text x="952" y="44" font-size="13" text-anchor="end" class="mu">{total} PRs · {len(prs)} projects</text>'
    + "".join(rows) +
    f'<text x="952" y="{H - 22}" font-size="12" text-anchor="end" class="mu">one square = one merged PR</text>'),
    encoding="utf-8")

# ---------- tech stack: brand-coloured logos on tiles; None = use the text colour (logo is black)
stack = [
    ("AI / ML", [("pytorch", "PyTorch", "EE4C2C"), ("tensorflow", "TensorFlow", "FF6F00"), ("keras", "Keras", "D00000"),
                 ("scikitlearn", "scikit-learn", "F7931E"), ("huggingface", "Hugging Face", "FFD21E"),
                 ("langchain", "LangChain", None), ("ollama", "Ollama", None), ("onnx", "ONNX", "005CED"),
                 ("opencv", "OpenCV", "5C3EE8"), ("nvidia", "NVIDIA", "76B900")]),
    ("LANGUAGES", [("python", "Python", "3776AB"), ("typescript", "TypeScript", "3178C6"),
                   ("javascript", "JavaScript", "F7DF1E"), ("cplusplus", "C++", "00599C"),
                   ("openjdk", "Java", "ED8B00"), ("rust", "Rust", None)]),
    ("BACKEND & WEB", [("fastapi", "FastAPI", "009688"), ("flask", "Flask", None), ("nodedotjs", "Node.js", "5FA04E"),
                       ("react", "React", "61DAFB"), ("nextdotjs", "Next.js", None), ("postgresql", "PostgreSQL", "4169E1"),
                       ("redis", "Redis", "FF4438"), ("mongodb", "MongoDB", "47A248")]),
    ("CLOUD & DEVOPS", [("amazonwebservices", "AWS", "FF9900"), ("googlecloud", "Google Cloud", "4285F4"),
                        ("microsoftazure", "Azure", "0078D4"), ("docker", "Docker", "2496ED"),
                        ("kubernetes", "Kubernetes", "326CE5"), ("githubactions", "Actions", "2088FF"),
                        ("vercel", "Vercel", None), ("linux", "Linux", "FCC624"), ("git", "Git", "F05032")]),
]
TW, TG, SEC = 82, 8, 130
parts, n = [], 0
for s, (label, items) in enumerate(stack):
    y0 = 30 + s * SEC
    parts.append(f'<text x="48" y="{y0 + 20}" font-size="11.5" letter-spacing="1" class="ac">{esc(label)}</text>')
    for i, (slug, name, color) in enumerate(items):
        path = icon(slug)
        x, y = 48 + i * (TW + TG), y0 + 34
        fill = f'fill="#{color}"' if color else 'class="fg"'
        parts.append(f'<g class="pop" style="animation-delay:{.05 + n * .03:.2f}s">'
                     f'<rect x="{x}" y="{y}" width="{TW}" height="{TW}" rx="12" class="tile"/>'
                     f'<path d="{path}" {fill} transform="translate({x + TW / 2 - 15},{y + 16}) scale(1.25)"/>'
                     f'<text x="{x + TW / 2}" y="{y + 70}" font-size="11" text-anchor="middle" class="fg sans">{name}</text></g>')
        n += 1
(OUT / "stack.svg").write_text(svg(1000, 30 + len(stack) * SEC + 10,
    "Tech stack: " + "; ".join(f"{l}: " + ", ".join(i[1] for i in items) for l, items in stack), "".join(parts)),
    encoding="utf-8")

# ---------- contact buttons (one image each so each one links)
for f, slug, label, color in [("linkedin", "linkedin", "LinkedIn", "0A66C2"), ("email", "gmail", "Email", "EA4335"),
                              ("huggingface", "huggingface", "Hugging Face", "FFD21E")]:
    (OUT / f"c-{f}.svg").write_text(svg(220, 56, label,
        f'<path d="{icon(slug)}" fill="#{color}" transform="translate(22,16) scale(1)"/>'
        f'<text x="58" y="33" font-size="15" class="fg sans">{label}</text>'
        '<path d="M192 22 L198 28 L192 34" fill="none" class="acs" stroke-width="2"/>'), encoding="utf-8")
print("ok")
