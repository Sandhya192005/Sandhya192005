"""Generate an animated SVG banner: Code -> AI -> Cloud deploy pipeline."""
import sys

W, H = 1200, 440
T = 9  # seconds, master loop

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

out = []
a = out.append

a(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Sandhya R. Software Developer, DevOps Engineer, AI Engineer. Pipeline: code, AI neural network, AWS VPC deployment with public and private subnets, EC2, internet gateway, NAT gateway and RDS.">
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
         ("03", "DEPLOY", "#34d399", "")]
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

# --- card 3: deploy — AWS VPC architecture ---
x = xs[2]
VX, VY, VW, VH = x + 74, CY + 40, 246, 134         # VPC box
SY, SH, SW = VY + 20, 108, 104                     # subnets
PX, QX = VX + 14, VX + 130                         # public / private subnet x
PC, QC = PX + SW / 2, QX + SW / 2                  # column centres
R1, R2 = SY + 33, SY + 67                          # row centres (box rows)
GX = x + 24                                        # internet globe centre x

# captions cycling in the card header (replace static subtitle)
caps = [("internet → IGW → EC2 → RDS", "#facc15", 0.0, 2.8),
        ("200 OK ← response via IGW", "#34d399", 2.9, 4.8),
        ("private EC2 → NAT GW → internet", "#c084fc", 5.0, 8.6)]
for txt, col, s, e in caps:
    a(f'''<text class="mono" x="{x+CW-16}" y="{CY+28}" fill="{col}" font-size="10.5" text-anchor="end" opacity="0">{txt}
  <animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;{s/T:.3f};{(s+0.15)/T:.3f};{(e-0.15)/T:.3f};{e/T:.3f};1"/></text>''')

# VPC + subnets
a(f'''<g class="mono">
  <rect x="{VX}" y="{VY}" width="{VW}" height="{VH}" rx="8" fill="#0d1a33" stroke="#a78bfa" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="{VX+8}" y="{VY+13}" fill="#c4b5fd" font-size="9.5" font-weight="700">VPC <tspan fill="#64748b" font-weight="400">10.0.0.0/16</tspan></text>
  <text x="{VX+VW-8}" y="{VY+13}" fill="#475569" font-size="9" text-anchor="end">ap-south-1a</text>
  <rect x="{PX}" y="{SY}" width="{SW}" height="{SH}" rx="6" fill="#0c2420" fill-opacity="0.55" stroke="#34d399" stroke-opacity="0.7"/>
  <text x="{PX+6}" y="{SY+12}" fill="#34d399" font-size="8.5" font-weight="700">PUBLIC <tspan fill="#64748b" font-weight="400">10.0.1.0/24</tspan></text>
  <text x="{PC}" y="{SY+SH-8}" fill="#4b6b63" font-size="8.5" text-anchor="middle">0.0.0.0/0 → igw</text>
  <rect x="{QX}" y="{SY}" width="{SW}" height="{SH}" rx="6" fill="#0c1a36" fill-opacity="0.55" stroke="#60a5fa" stroke-opacity="0.7"/>
  <text x="{QX+6}" y="{SY+12}" fill="#60a5fa" font-size="8.5" font-weight="700">PRIVATE <tspan fill="#64748b" font-weight="400">10.0.2.0/24</tspan></text>
  <text x="{QC}" y="{SY+SH-8}" fill="#4b5b7b" font-size="8.5" text-anchor="middle">0.0.0.0/0 → nat</text>
</g>''')

# paths
req = f"M{GX+11} {R1} H{QC} V{R2-10}"
resp = f"M{QC} {R2-10} V{R1} H{GX+11}"
out_ = f"M{QX+20} {R1+13} V{R2} H{VX+8} V{R1+10} V{R1} H{GX+11}"

# static links (under boxes)
a(f'''<g fill="none" stroke-width="1.5">
  <path d="{req}" stroke="#26375c"/>
  <path class="flow" d="{req}" stroke="#facc15" stroke-opacity="0.45"/>
  <path d="M{QX+20} {R1+13} V{R2} H{VX+8} V{R1+10}" stroke="#26375c"/>
  <path class="flow" d="M{QX+20} {R1+13} V{R2} H{VX+8} V{R1+10}" stroke="#c084fc" stroke-opacity="0.5"/>
</g>''')

# internet globe
a(f'''<g>
  <circle cx="{GX}" cy="{R1}" r="11" fill="#0b162d" stroke="#94a3b8" stroke-width="1.3"/>
  <ellipse cx="{GX}" cy="{R1}" rx="5" ry="11" fill="none" stroke="#94a3b8" stroke-width="1"/>
  <line x1="{GX-11}" y1="{R1}" x2="{GX+11}" y2="{R1}" stroke="#94a3b8" stroke-width="1"/>
  <text class="mono" x="{GX}" y="{R1+24}" fill="#94a3b8" font-size="9" text-anchor="middle">internet</text>
  <text class="mono" x="{GX}" y="{R1+35}" fill="#475569" font-size="8.5" text-anchor="middle">users</text>
</g>''')

def box(cx, cy, tag, tagcol, name, w=80, h=26):
    bx, by = cx - w / 2, cy - h / 2
    a(f'''<g class="mono">
  <rect x="{bx}" y="{by}" width="{w}" height="{h}" rx="5" fill="#0f1f3d" stroke="{tagcol}" stroke-opacity="0.8"/>
  <rect x="{bx+5}" y="{by+6}" width="{len(tag)*6+8}" height="14" rx="3" fill="{tagcol}" fill-opacity="0.18"/>
  <text x="{bx+9}" y="{by+16.5}" fill="{tagcol}" font-size="9" font-weight="700">{tag}</text>
  <text x="{bx+len(tag)*6+18}" y="{by+17}" fill="#cbd5e1" font-size="10">{name}</text>
</g>''')

# IGW sits on the VPC border
a(f'''<g class="mono">
  <rect x="{VX-17}" y="{R1-10}" width="34" height="20" rx="4" fill="#1a1433" stroke="#c084fc" stroke-width="1.3"/>
  <text x="{VX}" y="{R1+3.5}" fill="#e9d5ff" font-size="9" font-weight="700" text-anchor="middle">IGW</text>
</g>''')
box(PC, R1, "EC2", "#f97316", "nginx")
box(PC, R2, "NAT", "#c084fc", "gateway")
box(QC, R1, "EC2", "#f97316", "api")
# RDS cylinder
a(f'''<g class="mono">
  <path d="M{QC-26} {R2-8} v16 a26 6 0 0 0 52 0 v-16" fill="#0f1f3d" stroke="#60a5fa" stroke-width="1.2"/>
  <ellipse cx="{QC}" cy="{R2-8}" rx="26" ry="6" fill="#13284d" stroke="#60a5fa" stroke-width="1.2"/>
  <text x="{QC}" y="{R2+10}" fill="#93c5fd" font-size="9.5" text-anchor="middle" font-weight="700">RDS <tspan fill="#cbd5e1" font-weight="400">pg</tspan></text>
</g>''')
# running indicators on EC2s
for cx_ in (PC, QC):
    a(f'<circle class="pulse" cx="{cx_+33}" cy="{R1-6}" r="2.5" fill="#34d399"/>')

# packets: request, response, outbound-via-NAT
for path, col, s, e in [(req, "#facc15", 0.4, 2.6), (resp, "#34d399", 3.0, 4.6), (out_, "#c084fc", 5.2, 8.2)]:
    k0, k1 = s / T, e / T
    a(f'''<circle r="4" fill="{col}" opacity="0">
  <animateMotion dur="{T}s" repeatCount="indefinite" calcMode="linear" path="{path}" keyPoints="0;0;1;1" keyTimes="0;{k0:.3f};{k1:.3f};1"/>
  <animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;{k0:.3f};{k0+0.005:.3f};{k1:.3f};{k1+0.005:.3f};1"/></circle>''')

# ---------- marquee of tools ----------
tools = [
    ("Python", "#60a5fa"), ("FastAPI", "#34d399"), ("Django", "#34d399"), ("REST APIs", "#34d399"),
    ("Docker", "#60a5fa"), ("Kubernetes", "#60a5fa"), ("Terraform", "#c084fc"), ("AWS", "#facc15"), ("VPC", "#c084fc"), ("EC2", "#f97316"),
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
