"""Generates the self-hosted animated SVGs used by README.md.

Run: python scripts/gen_assets.py
"""
import math
import pathlib
import random

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)
random.seed(7)

FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "Segoe UI,system-ui,-apple-system,Helvetica,Arial,sans-serif"
BG, CY, VI, MG, FG, DIM = "#0a0e14", "#00d2ff", "#8b5cf6", "#f472b6", "#e6edf3", "#7d8590"

DEFS = f"""<defs>
<linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{CY}"/><stop offset=".55" stop-color="{VI}"/><stop offset="1" stop-color="{MG}"/></linearGradient>
<radialGradient id="bgl" cx=".25" cy=".2" r="1"><stop offset="0" stop-color="#0c2a3d"/><stop offset=".6" stop-color="{BG}"/></radialGradient>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>"""


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img">{DEFS}{body}</svg>')


def hero():
    W, H = 1200, 440
    b = [f'<rect width="{W}" height="{H}" fill="url(#bgl)"/>']
    for x in range(0, W, 40):
        b.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="#fff" stroke-opacity=".03"/>')
    for y in range(0, H, 40):
        b.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#fff" stroke-opacity=".03"/>')
    layers = [4, 7, 8, 7, 4]
    xs = [690 + i * 120 for i in range(len(layers))]
    pts = []
    for li, n in enumerate(layers):
        top = H / 2 - (n - 1) * 25
        pts.append([(xs[li], top + k * 50) for k in range(n)])
    for li in range(len(pts) - 1):
        for (x1, y1) in pts[li]:
            for (x2, y2) in pts[li + 1]:
                b.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{CY}" stroke-opacity=".07"/>')
                if random.random() < .09:
                    d = 2 + random.random() * 3
                    c = random.choice([CY, VI, MG])
                    b.append(f'<circle r="2.4" fill="{c}" filter="url(#glow)"><animateMotion dur="{d:.2f}s" '
                             f'begin="{random.random()*3:.2f}s" repeatCount="indefinite" path="M{x1},{y1} L{x2},{y2}"/></circle>')
    for layer in pts:
        for (x, y) in layer:
            d = 2 + random.random() * 2
            b.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{BG}" stroke="url(#g)" stroke-width="1.6">'
                     f'<animate attributeName="r" values="5;8;5" dur="{d:.1f}s" begin="{random.random()*2:.1f}s" repeatCount="indefinite"/></circle>')
    b.append(f'<text x="70" y="120" font-family="{FONT}" font-size="15" fill="{CY}" letter-spacing="4">// MECHANISTIC INTERPRETABILITY x ML SYSTEMS</text>')
    b.append(f'<text x="68" y="205" font-family="{SANS}" font-size="74" font-weight="800" fill="url(#g)">Himanshu</text>')
    b.append(f'<text x="68" y="282" font-family="{SANS}" font-size="74" font-weight="800" fill="{FG}">Ranjan</text>')
    lines = ["opening the black box, one circuit at a time",
             "speech AI researcher @ Samsung PRISM",
             "building ML systems that are rigorous and shippable",
             "why does the network do what it does?"]
    n = len(lines)
    T = 4 * n
    for i, t in enumerate(lines):
        a, c = i / n, (i + 1) / n
        e = .02
        if i == 0:
            kt, kv = f"0;{c-e:.3f};{c:.3f};1", "1;1;0;0"
        elif i == n - 1:
            kt, kv = f"0;{a:.3f};{a+e:.3f};1", "0;0;1;1"
        else:
            kt, kv = f"0;{a:.3f};{a+e:.3f};{c-e:.3f};{c:.3f};1", "0;0;1;1;0;0"
        b.append(f'<text x="70" y="335" font-family="{FONT}" font-size="20" fill="{FG}" opacity="0">{t}'
                 f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" keyTimes="{kt}" values="{kv}"/></text>')
    b.append(f'<rect x="70" y="360" width="150" height="3" rx="1.5" fill="url(#g)">'
             f'<animate attributeName="width" values="40;260;40" dur="6s" repeatCount="indefinite"/></rect>')
    b.append(f'<text x="70" y="400" font-family="{FONT}" font-size="13" fill="{DIM}">B.E. AI &amp; DS - MSRIT Bangalore - 9.4 CGPA - Bangalore, India</text>')
    return svg(W, H, "".join(b))


def interp():
    W, H = 1200, 470
    b = [f'<rect width="{W}" height="{H}" rx="18" fill="#0d1219" stroke="#fff" stroke-opacity=".08"/>']

    def title(x, t, sub):
        b.append(f'<text x="{x}" y="46" font-family="{FONT}" font-size="14" fill="{CY}" letter-spacing="2">{t}</text>')
        b.append(f'<text x="{x}" y="68" font-family="{SANS}" font-size="13" fill="{DIM}">{sub}</text>')

    # panel 1: induction-head attention pattern
    title(40, "01 - ATTENTION PATTERNS", "an induction head attends to the token after a previous match")
    n, cs, ox, oy = 12, 26, 50, 100
    toks = "A B C D E F A B C D E F".split()
    for i in range(n):
        for j in range(n):
            if j > i:
                v = 0
            elif i >= 6 and j == i - 5:
                v = 1.0
            elif j == 0:
                v = .22
            else:
                v = random.random() * .13
            col = CY if v > .5 else VI
            op = .06 + v * .9
            anim = ""
            if v > .5:
                anim = (f'<animate attributeName="fill-opacity" values="{op:.2f};0.35;{op:.2f}" '
                        f'dur="2.4s" begin="{i*.12:.2f}s" repeatCount="indefinite"/>')
            b.append(f'<rect x="{ox+j*cs}" y="{oy+i*cs}" width="{cs-2}" height="{cs-2}" rx="3" fill="{col}" fill-opacity="{op:.2f}">{anim}</rect>')
    for i, t in enumerate(toks):
        b.append(f'<text x="{ox+i*cs+11}" y="{oy-6}" font-family="{FONT}" font-size="10" fill="{DIM}" text-anchor="middle">{t}</text>')
        b.append(f'<text x="{ox-8}" y="{oy+i*cs+17}" font-family="{FONT}" font-size="10" fill="{DIM}" text-anchor="end">{t}</text>')
    b.append(f'<text x="{ox}" y="{oy+n*cs+24}" font-family="{FONT}" font-size="11" fill="{DIM}">[A][B] ... [A] -&gt; predicts [B]</text>')

    # panel 2: residual stream
    title(420, "02 - RESIDUAL STREAM", "layers read from and write to a shared bus")
    sx = 540
    b.append(f'<line x1="{sx}" y1="110" x2="{sx}" y2="400" stroke="#7aa2ff" stroke-width="3" stroke-opacity=".8"/>')
    b.append(f'<circle r="5" fill="#fff" filter="url(#glow)"><animateMotion dur="3s" repeatCount="indefinite" path="M{sx},400 L{sx},110"/></circle>')
    b.append(f'<text x="{sx}" y="422" font-family="{FONT}" font-size="11" fill="{FG}" text-anchor="middle">embed</text>')
    b.append(f'<text x="{sx}" y="100" font-family="{FONT}" font-size="11" fill="{FG}" text-anchor="middle">unembed -&gt; logits</text>')
    for k in range(3):
        y = 340 - k * 82
        for side, lab, c in ((1, "Attn", CY), (-1, "MLP", MG)):
            bx = sx + 38 if side == 1 else sx - 38 - 64
            begin = (2 - k) * .6 + (0 if side == 1 else .3)
            b.append(f'<rect x="{bx}" y="{y-14}" width="64" height="28" rx="7" fill="{c}" fill-opacity=".12" stroke="{c}">'
                     f'<animate attributeName="fill-opacity" values=".08;.4;.08" dur="3s" begin="{begin:.1f}s" repeatCount="indefinite"/></rect>')
            b.append(f'<text x="{bx+32}" y="{y+4}" font-family="{FONT}" font-size="11" fill="{c}" text-anchor="middle">{lab} L{k}</text>')
            x1, x2 = (sx + 3, bx) if side == 1 else (sx - 3, bx + 64)
            b.append(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{c}" stroke-opacity=".6"/>')

    # panel 3: superposition
    title(800, "03 - SUPERPOSITION", "more features than dimensions: polysemantic neurons")
    cx, cy, R = 960, 245, 100
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#fff" stroke-opacity=".08" stroke-dasharray="3 5"/>')
    b.append(f'<line x1="{cx-R-20}" y1="{cy}" x2="{cx+R+20}" y2="{cy}" stroke="#fff" stroke-opacity=".08"/>'
             f'<line x1="{cx}" y1="{cy-R-20}" x2="{cx}" y2="{cy+R+20}" stroke="#fff" stroke-opacity=".08"/>')
    cols = [CY, VI, MG, "#34d399", "#fbbf24"]
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        b.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{cols[k]}" stroke-width="2.4" filter="url(#glow)">'
                 f'<animate attributeName="stroke-opacity" values=".35;1;.35" dur="3.5s" begin="{k*.7:.1f}s" repeatCount="indefinite"/></line>')
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{cols[k]}"/>')
        b.append(f'<text x="{cx+(R+18)*math.cos(a):.1f}" y="{cy+(R+18)*math.sin(a)+4:.1f}" font-family="{FONT}" font-size="11" fill="{cols[k]}" text-anchor="middle">f{k+1}</text>')
    b.append(f'<text x="{cx}" y="{cy+R+52}" font-family="{FONT}" font-size="11" fill="{DIM}" text-anchor="middle">5 features packed into 2 dimensions</text>')
    b.append(f'<text x="{W/2}" y="{H-18}" font-family="{FONT}" font-size="12" fill="{DIM}" text-anchor="middle">the question I keep coming back to: what is the network computing, and can I prove it?</text>')
    return svg(W, H, "".join(b))


def metrics():
    W, H = 1200, 400
    b = [f'<rect width="{W}" height="{H}" rx="18" fill="#0d1219" stroke="#fff" stroke-opacity=".08"/>']
    b.append(f'<text x="40" y="46" font-family="{FONT}" font-size="14" fill="{CY}" letter-spacing="2">SAMSUNG PRISM - SPEECH EMOTION RECOGNITION - RESULTS</text>')
    b.append(f'<text x="40" y="68" font-family="{SANS}" font-size="13" fill="{DIM}">3,908 utterances - 8 speakers - Leave-One-Speaker-Out evaluation</text>')
    rows = [("Direct 4-class baseline", 55.35, DIM, "55.35%"),
            ("Hierarchical arousal-valence", 78.74, "url(#g)", "78.74%  (+23.39 pp)"),
            ("Random split (speaker leakage)", 82.0, MG, "82.0%  inflated"),
            ("LOSO (zero leakage)", 53.6, CY, "53.6%  honest"),
            ("Arousal accuracy (LOSO)", 88.96, VI, "88.96%"),
            ("Valence accuracy (LOSO)", 78.71, VI, "78.71%")]
    x0, bw = 330, 600
    for i, (lab, v, fill, txt) in enumerate(rows):
        y = 105 + i * 44
        b.append(f'<text x="{x0-14}" y="{y+17}" font-family="{FONT}" font-size="13" fill="{FG}" text-anchor="end">{lab}</text>')
        b.append(f'<rect x="{x0}" y="{y}" width="{bw}" height="24" rx="6" fill="#fff" fill-opacity=".05"/>')
        w = bw * v / 100
        b.append(f'<rect x="{x0}" y="{y}" height="24" rx="6" fill="{fill}" fill-opacity=".9" width="0">'
                 f'<animate attributeName="width" from="0" to="{w:.1f}" dur="1.4s" begin="{i*.15:.2f}s" fill="freeze" '
                 f'calcMode="spline" keySplines=".2 .8 .2 1" keyTimes="0;1"/></rect>')
        b.append(f'<text x="{x0+bw+16}" y="{y+17}" font-family="{FONT}" font-size="13" fill="{FG}">{txt}</text>')
    b.append(f'<text x="40" y="{H-22}" font-family="{FONT}" font-size="12" fill="{DIM}">+4.41 pp from 88-d eGeMAPS + 768-d wav2vec2 - +2.41 pp from HMM smoothing - wake word: 96% recall @ 4% FPR, 29 ms</text>')
    return svg(W, H, "".join(b))


def divider():
    W, H = 1200, 30
    b = [f'<line x1="0" y1="15" x2="{W}" y2="15" stroke="#fff" stroke-opacity=".08"/>',
         '<rect y="13" width="240" height="4" rx="2" fill="url(#g)" filter="url(#glow)">'
         f'<animate attributeName="x" values="-240;{W}" dur="5s" repeatCount="indefinite"/></rect>']
    return svg(W, H, "".join(b))


for name, fn in (("hero", hero), ("interp", interp), ("metrics", metrics), ("divider", divider)):
    (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8")
    print("wrote", name)
