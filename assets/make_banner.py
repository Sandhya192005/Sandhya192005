"""Generate an animated SVG banner: Code -> AI -> Cloud deploy pipeline."""
import sys

W, H = 1200, 440
T = 9  # seconds, master loop

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

out = []
a = out.append

a(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Sandhya R. Software Developer, DevOps Engineer, AI Engineer. Pipeline: code, AI neural network, cloud deployment.">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#070d1a"/><stop offset="0.6" stop-color="#0b1730"/><stop offset="1" stop-color="#0f1f3d"/>
  </linearGradient>
  <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#facc15"/><stop offset="1" stop-color="#f97316"/>
  </linearGradient>
  <linearGradient id="pipe" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#60a5fa"/><stop offset="0.5" stop-color="#22d3ee"/><stop offset="1" stop-color="#34d399"/>
  </linearGradient>
  <radialGradient id="glow" cx="0.85" cy="0.1" r="0.6">
    <stop offset="0" stop-color="#3b82f6" stop-opacity="0.20"/><stop offset="1" stop-color="#3b82f6" stop-opacity="0"/>
  </radialGradient>
  <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#1e2d4d"/></pattern>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  <clipPath id="marq"><rect x="24" y="384" width="{W-48}" height="40"/></clipPath>
  <linearGradient id="fadeL" x1="0" x2="1"><stop offset="0" stop-color="#0c1934"/><stop offset="1" stop-color="#0c1934" stop-opacity="0"/></linearGradient>
  <linearGradient id="fadeR" x1="0" x2="1"><stop offset="0" stop-color="#0e1d3a" stop-opacity="0"/><stop offset="1" stop-color="#0e1d3a"/></linearGradient>
  <style>
    .sans {{ font-family: -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: Consolas, 'SF Mono', 'Courier New', monospace; }}
    .flow {{ stroke-dasharray: 3 9; animation: dash 1.2s linear infinite; }}
    @keyframes dash {{ to {{ stroke-dashoffset: -24; }} }}
    .pulse {{ animation: pulse 1.8s ease-in-out infinite; }}
    @keyframes pulse {{ 0%,100% {{ opacity: .25; }} 50% {{ opacity: 1; }} }}
    .blink {{ animation: blink 1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .flow, .pulse, .blink {{ animation: none; }} }}
  </style>
</defs>
<g clip-path="url(#frame)">
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<rect width="{W}" height="{H}" fill="url(#dots)" opacity="0.7"/>
<rect width="{W}" height="{H}" fill="url(#glow)"/>
<rect x="0" y="0" width="6" height="{H}" fill="url(#accent)"/>
''')

# ---------- header ----------
a('''<g class="sans">
  <text x="56" y="62" fill="#94a3b8" font-size="14" letter-spacing="4" font-weight="600">HELLO, I'M</text>
  <text x="56" y="114" fill="#f8fafc" font-size="50" font-weight="800">Sandhya R</text>
  <rect x="58" y="128" width="110" height="3" rx="1.5" fill="url(#accent)"/>
  <text x="56" y="160" fill="url(#accent)" font-size="21" font-weight="700">Software Developer · DevOps Engineer · AI Engineer</text>
</g>
''')

# header right: mini terminal with lines appearing sequentially
tx, ty, tw, th = 770, 36, 386, 118
a(f'''<g class="mono">
  <rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="10" fill="#0a1428" stroke="#26375c"/>
  <circle cx="{tx+16}" cy="{ty+14}" r="4" fill="#f87171"/><circle cx="{tx+30}" cy="{ty+14}" r="4" fill="#facc15"/><circle cx="{tx+44}" cy="{ty+14}" r="4" fill="#34d399"/>
  <text x="{tx+tw-14}" y="{ty+18}" fill="#475569" font-size="11" text-anchor="end">ci/cd · github actions</text>
''')
term = [
    ('<tspan fill="#34d399">$</tspan> git push origin main', 0.3),
    ('<tspan fill="#60a5fa">▶</tspan> pytest · playwright  <tspan fill="#34d399">✓ passed</tspan>', 1.6),
    ('<tspan fill="#22d3ee">▶</tspan> docker build · terraform apply <tspan fill="#34d399">✓</tspan>', 3.4),
    ('<tspan fill="#facc15">▶</tspan> kubectl rollout · <tspan fill="#34d399">service live ●</tspan>', 6.4),
]
for i, (txt, start) in enumerate(term):
    s = start / T
    a(f'''  <text x="{tx+16}" y="{ty+44+i*20}" fill="#cbd5e1" font-size="12.5" opacity="0">{txt}
    <animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;{s:.3f};{s+0.02:.3f};0.95;1"/></text>''')
a('</g>\n')

# ---------- pipeline cards ----------
CY, CH, CW = 186, 182, 334
xs = [56, 433, 810]
cards = [("01", "CODE", "#60a5fa", "software engineering"),
         ("02", "AI", "#22d3ee", "neural network"),
         ("03", "DEPLOY", "#34d399", "cloud · kubernetes")]
for (num, name, col, sub), x in zip(cards, xs):
    a(f'''<g>
  <rect x="{x}" y="{CY}" width="{CW}" height="{CH}" rx="14" fill="#0b162d" stroke="#1e2d4d"/>
  <rect x="{x+14}" y="{CY}" width="{CW-28}" height="3" rx="1.5" fill="{col}" opacity="0.8"/>
  <text class="mono" x="{x+18}" y="{CY+28}" fill="{col}" font-size="12" font-weight="700" letter-spacing="2">{num}  {name}</text>
  <text class="sans" x="{x+CW-18}" y="{CY+28}" fill="#64748b" font-size="12" text-anchor="end">{sub}</text>
</g>
''')

# connectors with flowing packets
for x0, c0, c1 in [(xs[0]+CW, "#60a5fa", "#22d3ee"), (xs[1]+CW, "#22d3ee", "#34d399")]:
    x1 = x0 + (xs[1]-xs[0]-CW)
    y = CY + CH/2
    a(f'''<g>
  <line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#26375c" stroke-width="2"/>
  <line class="flow" x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{c1}" stroke-width="2"/>
  <path d="M{x1-8} {y-5} L{x1-1} {y} L{x1-8} {y+5}" fill="none" stroke="{c1}" stroke-width="2"/>
  <circle r="4" fill="{c0}"><animateMotion dur="1.5s" repeatCount="indefinite" path="M{x0} {y} L{x1-6} {y}"/></circle>
</g>
''')

# --- card 1: typed code ---
x = xs[0]
code = [
    ('<tspan fill="#c084fc">@app</tspan>.post(<tspan fill="#fbbf24">"/predict"</tspan>)', 22),
    ('<tspan fill="#c084fc">async def</tspan> <tspan fill="#60a5fa">predict</tspan>(img):', 24),
    ('    hit = <tspan fill="#f87171">redis</tspan>.get(key)  <tspan fill="#475569"># cache</tspan>', 34),
    ('    out = <tspan fill="#22d3ee">model</tspan>(img)', 19),
    ('    <tspan fill="#c084fc">return</tspan> {<tspan fill="#fbbf24">"kcal"</tspan>: out}', 24),
    ('<tspan fill="#34d399">$</tspan> pytest -q  <tspan fill="#34d399">✓ 114 passed</tspan>', 25),
]
CHW = 7.25  # approx px per char at 13px mono
for i, (txt, n) in enumerate(code):
    y = CY + 56 + i * 21
    start = 0.2 + i * 0.55
    full = n * CHW + 6
    s, e = start / T, (start + 0.45) / T
    a(f'''<clipPath id="ty{i}"><rect x="{x+18}" y="{y-14}" width="0" height="20">
  <animate attributeName="width" dur="{T}s" repeatCount="indefinite" values="0;0;{full:.0f};{full:.0f};0" keyTimes="0;{s:.3f};{e:.3f};0.95;1"/></rect></clipPath>
<text class="mono" x="{x+18}" y="{y}" fill="#cbd5e1" font-size="13" clip-path="url(#ty{i})" xml:space="preserve">{txt}</text>''')
# line numbers gutter + blinking cursor
a(f'<rect class="blink" x="{x+18+25*CHW+8:.0f}" y="{CY+56+5*21-12}" width="7" height="14" fill="#34d399"/>\n')

# --- card 2: neural network ---
x = xs[1]
layers = [3, 4, 4, 2]
lx = [x + 46, x + 126, x + 206, x + 286]
cy = CY + 102
sp = 27
nodes = [[(lx[l], cy + (j - (n - 1) / 2) * sp) for j in range(n)] for l, n in enumerate(layers)]
a('<g>')
for l in range(len(layers) - 1):
    for (x0, y0) in nodes[l]:
        for (x1, y1) in nodes[l + 1]:
            a(f'<line x1="{x0}" y1="{y0:.1f}" x2="{x1}" y2="{y1:.1f}" stroke="#1b3354" stroke-width="1"/>')
            a(f'<line class="flow" style="animation-delay:{-l*0.4:.1f}s" x1="{x0}" y1="{y0:.1f}" x2="{x1}" y2="{y1:.1f}" stroke="#22d3ee" stroke-opacity="0.55" stroke-width="1"/>')
for l, layer in enumerate(nodes):
    for j, (nx, ny) in enumerate(layer):
        a(f'<circle cx="{nx}" cy="{ny:.1f}" r="8" fill="#0b162d" stroke="#22d3ee" stroke-width="1.5"/>')
        a(f'<circle class="pulse" style="animation-delay:{l*0.35+j*0.12:.2f}s" cx="{nx}" cy="{ny:.1f}" r="4" fill="#22d3ee"/>')
a('</g>')
labels = ["input", "conv · cnn", "lstm · rnn", "llm"]
for l, t in enumerate(labels):
    a(f'<text class="mono" x="{lx[l]}" y="{CY+48}" fill="#475569" font-size="10.5" text-anchor="middle">{t}</text>')

# --- card 3: deploy ---
x = xs[2]
# cloud icon
cxp, cyp = x + 70, CY + 66
a(f'''<g>
  <path d="M{cxp-30} {cyp+12} a14 14 0 0 1 2 -27 a20 20 0 0 1 38 -6 a15 15 0 0 1 20 14 a10 10 0 0 1 -2 19 z" fill="#0f2a3a" stroke="#34d399" stroke-width="1.5"/>
  <text class="mono" x="{cxp+2}" y="{cyp+3}" fill="#34d399" font-size="11" text-anchor="middle" font-weight="700">AWS</text>
  <text class="mono" x="{x+120}" y="{CY+56}" fill="#94a3b8" font-size="11">EC2 · S3 · RDS · VPC</text>
  <text class="mono" x="{x+120}" y="{CY+73}" fill="#475569" font-size="11">nginx → api → postgres</text>
</g>''')
# k8s cluster frame
kx, ky, kw, kh = x + 16, CY + 90, CW - 32, 56
a(f'<rect x="{kx}" y="{ky}" width="{kw}" height="{kh}" rx="8" fill="none" stroke="#26375c" stroke-dasharray="4 4"/>')
a(f'<text class="mono" x="{kx+kw}" y="{ky-5}" fill="#475569" font-size="10" text-anchor="end">k8s cluster</text>')
pods = [("api", 2.2), ("worker", 3.0), ("celery", 3.8)]
for i, (nm, t) in enumerate(pods):
    px = kx + 10 + i * 76
    s = t / T
    a(f'''<g>
  <rect x="{px}" y="{ky+10}" width="68" height="36" rx="6" fill="#0f1f3d" stroke="#2b4470"/>
  <text class="mono" x="{px+10}" y="{ky+25}" fill="#93c5fd" font-size="10">docker</text>
  <text class="mono" x="{px+10}" y="{ky+39}" fill="#cbd5e1" font-size="11">{nm}</text>
  <circle cx="{px+57}" cy="{ky+21}" r="4" fill="#facc15">
    <animate attributeName="fill" dur="{T}s" repeatCount="indefinite" values="#facc15;#facc15;#34d399;#34d399;#facc15" keyTimes="0;{s:.3f};{s+0.01:.3f};0.95;1"/></circle>
</g>''')
# redis cache cylinder
rx_ = kx + 10 + 3 * 76 + 6
a(f'''<g>
  <path d="M{rx_} {ky+16} v22 a24 6 0 0 0 48 0 v-22" fill="#2a1414" stroke="#f87171" stroke-width="1.3"/>
  <ellipse cx="{rx_+24}" cy="{ky+16}" rx="24" ry="6" fill="#3a1717" stroke="#f87171" stroke-width="1.3"/>
  <text class="mono" x="{rx_+24}" y="{ky+38}" fill="#fca5a5" font-size="10" text-anchor="middle">redis</text>
</g>''')
# rollout progress bar
by = CY + 160
bw = CW - 32
a(f'''<rect x="{x+16}" y="{by}" width="{bw}" height="6" rx="3" fill="#13213d"/>
<rect x="{x+16}" y="{by}" width="0" height="6" rx="3" fill="url(#pipe)">
  <animate attributeName="width" dur="{T}s" repeatCount="indefinite" values="0;0;{bw};{bw};0" keyTimes="0;{2.0/T:.3f};{6.2/T:.3f};0.95;1"/></rect>
<text class="mono" x="{x+16}" y="{by-6}" fill="#64748b" font-size="10.5">rollout</text>
<text class="mono" x="{x+CW-16}" y="{by-6}" fill="#34d399" font-size="10.5" text-anchor="end" opacity="0">3/3 ready · live ✓
  <animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;{6.3/T:.3f};{6.4/T:.3f};0.95;1"/></text>''')

# ---------- marquee of tools ----------
tools = [
    ("Python", "#60a5fa"), ("FastAPI", "#34d399"), ("Django", "#34d399"), ("REST APIs", "#34d399"),
    ("Docker", "#60a5fa"), ("Kubernetes", "#60a5fa"), ("Terraform", "#c084fc"), ("AWS", "#facc15"),
    ("Nginx", "#34d399"), ("Jenkins", "#f87171"), ("GitHub Actions", "#cbd5e1"),
    ("Redis", "#f87171"), ("Cache", "#f87171"), ("Celery", "#34d399"), ("PostgreSQL", "#60a5fa"), ("MongoDB", "#34d399"),
    ("Machine Learning", "#22d3ee"), ("Deep Learning", "#22d3ee"), ("CNN", "#22d3ee"), ("RNN", "#22d3ee"),
    ("PyTorch", "#f97316"), ("TensorFlow", "#f97316"), ("scikit-learn", "#f97316"),
    ("LLM", "#c084fc"), ("RAG", "#c084fc"), ("LangChain", "#c084fc"), ("Ollama", "#c084fc"), ("Hugging Face", "#facc15"),
    ("PySpark", "#f97316"), ("Databricks", "#f87171"),
    ("pytest", "#facc15"), ("Playwright", "#34d399"), ("React", "#22d3ee"), ("TypeScript", "#60a5fa"), ("n8n", "#f87171"),
]
cw = 7.0
gap = 10
chips = []
pos = 0
for name, col in tools:
    w = len(name) * cw + 30
    chips.append((pos, w, name, col))
    pos += w + gap
total = pos
my = 390
a(f'<g clip-path="url(#marq)"><g class="mono" font-size="12">')
a(f'<animateTransform attributeName="transform" type="translate" from="24 0" to="{24-total:.0f} 0" dur="40s" repeatCount="indefinite"/>')
for rep in (0, 1):
    for (p, w, name, col) in chips:
        px = p + rep * total
        a(f'<g transform="translate({px:.0f} {my})"><rect width="{w:.0f}" height="26" rx="13" fill="#111d36" stroke="#26375c"/>'
          f'<circle cx="12" cy="13" r="3" fill="{col}"/><text x="{w/2+5:.0f}" y="17.5" fill="#cbd5e1" text-anchor="middle">{esc(name)}</text></g>')
a('</g></g>')
a(f'<rect x="24" y="384" width="60" height="40" fill="url(#fadeL)"/><rect x="{W-84}" y="384" width="60" height="40" fill="url(#fadeR)"/>')

a(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="#1e2d4d"/>')
a('</g></svg>\n')

with open(sys.argv[1], "w", encoding="utf-8") as f:
    f.write("\n".join(out))
print("ok", sys.argv[1])
