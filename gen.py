"""Generates every animated SVG in assets/. Run: python3 gen.py"""
from pathlib import Path

import json

ROOT = Path(__file__).parent
DATA = json.loads((ROOT / "data.json").read_text())  # all words and numbers of the page live there
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)

FONT = """.f{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}
    .m{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}"""
BOT = "#d97757"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(name, w, h, label, style, body):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">\n'
        f"  <style>\n    {FONT}\n    {style}\n  </style>\n{body}\n</svg>\n"
    )


def frame(w, h, r=14):
    return f'  <rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{r}" fill="#0d1117" stroke="#30363d"/>'


# ---------------------------------------------------------------- hero
svg("hero.svg", 850, 300, "Omar - Senior AI Engineer. Building large B2B SaaS since 2020, AI-native since 2022.", """
    .fade{opacity:0;animation:in .8s ease forwards}
    .d1{animation-delay:1.4s}.d2{animation-delay:1.9s}.d3{animation-delay:2.4s}.d4{animation-delay:2.9s}
    @keyframes in{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
    .orb1{animation:drift 14s ease-in-out infinite}.orb2{animation:drift 18s ease-in-out infinite reverse}
    @keyframes drift{0%,100%{transform:translate(0,0)}50%{transform:translate(-60px,30px)}}
    .cur{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}
    .hop{animation:hop 2.4s ease-in-out infinite}@keyframes hop{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
    .eyes{animation:eye 4s infinite;transform-box:fill-box;transform-origin:center}@keyframes eye{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.1)}}
    .legA{animation:leg .5s steps(1) infinite}.legB{animation:leg .5s steps(1) infinite .25s}@keyframes leg{50%{transform:translateY(-3px)}}
    .spark{animation:spark 2.4s ease-in-out infinite}@keyframes spark{0%,100%{opacity:0;transform:translateY(4px)}40%{opacity:1;transform:translateY(-8px)}}
""", f"""
  <defs>
    <linearGradient id="txt" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#d97757"/><stop offset=".5" stop-color="#22d3ee"/><stop offset="1" stop-color="#7c5cff"/>
    </linearGradient>
    <radialGradient id="oa"><stop offset="0" stop-color="#7c5cff" stop-opacity=".5"/><stop offset="1" stop-color="#7c5cff" stop-opacity="0"/></radialGradient>
    <radialGradient id="ob"><stop offset="0" stop-color="#d97757" stop-opacity=".35"/><stop offset="1" stop-color="#d97757" stop-opacity="0"/></radialGradient>
    <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="#fff" stroke-opacity=".04"/></pattern>
    <clipPath id="c"><rect width="850" height="300" rx="18"/></clipPath>
    <clipPath id="type"><rect x="48" y="86" width="0" height="80"><animate attributeName="width" values="0;620;620" keyTimes="0;.3;1" dur="6s" fill="freeze"/></rect></clipPath>
  </defs>
  <g clip-path="url(#c)">
    <rect width="850" height="300" fill="#0b0f19"/>
    <rect width="850" height="300" fill="url(#grid)"/>
    <circle class="orb1" cx="720" cy="40" r="230" fill="url(#oa)"/>
    <circle class="orb2" cx="640" cy="320" r="200" fill="url(#ob)"/>
    <rect x=".5" y=".5" width="849" height="299" rx="18" fill="none" stroke="#30363d"/>
    <text x="50" y="66" class="m" font-size="15" fill="#8b949e">~/omar <tspan fill="#3fb950">$</tspan> whoami</text>
    <g clip-path="url(#type)"><text x="48" y="140" class="f" font-size="58" font-weight="800" fill="url(#txt)" letter-spacing="-1.5">Senior AI Engineer</text></g>
    <text x="50" y="186" class="f fade d1" font-size="20" fill="#e6edf3">Building large <tspan font-weight="700">B2B SaaS</tspan> since <tspan fill="#22d3ee" font-weight="700">2020</tspan>. First by hand, now with AI agents.</text>
    <text x="50" y="218" class="f fade d2" font-size="16" fill="#8b949e">CSE background · full stack · AI-native since 2022</text>
    <g class="fade d2">
      <rect x="552" y="30" width="264" height="132" rx="14" fill="#0d1117" fill-opacity=".78" stroke="#30363d"/>
      <text x="570" y="54" class="f" font-size="10.5" font-weight="700" fill="#8b949e" letter-spacing="1.6">I OWN IT END TO END</text>
      <line x1="574" y1="76" x2="574" y2="145" stroke="#30363d" stroke-width="1.5"/>
      <circle cx="574" cy="76" r="4" fill="#0d1117" stroke="#d97757" stroke-width="2"/><circle cx="574" cy="76" r="4" fill="#d97757"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;0.00;0.08;0.30;1" dur="6s" repeatCount="indefinite"/></circle>
      <text x="590" y="80.5" class="f" font-size="13.5" font-weight="700" fill="#e6edf3">Design</text><text x="646" y="80.5" class="f" font-size="12.5" fill="#8b949e">architecture, data, APIs</text>
      <circle cx="574" cy="99" r="4" fill="#0d1117" stroke="#e3b341" stroke-width="2"/><circle cx="574" cy="99" r="4" fill="#e3b341"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;0.22;0.30;0.52;1" dur="6s" repeatCount="indefinite"/></circle>
      <text x="590" y="103.5" class="f" font-size="13.5" font-weight="700" fill="#e6edf3">Build</text><text x="646" y="103.5" class="f" font-size="12.5" fill="#8b949e">agents, tools, MCP</text>
      <circle cx="574" cy="122" r="4" fill="#0d1117" stroke="#22d3ee" stroke-width="2"/><circle cx="574" cy="122" r="4" fill="#22d3ee"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;0.44;0.52;0.74;1" dur="6s" repeatCount="indefinite"/></circle>
      <text x="590" y="126.5" class="f" font-size="13.5" font-weight="700" fill="#e6edf3">Prove</text><text x="646" y="126.5" class="f" font-size="12.5" fill="#8b949e">evals + regression gates</text>
      <circle cx="574" cy="145" r="4" fill="#0d1117" stroke="#7c5cff" stroke-width="2"/><circle cx="574" cy="145" r="4" fill="#7c5cff"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;0.66;0.74;0.96;1" dur="6s" repeatCount="indefinite"/></circle>
      <text x="590" y="149.5" class="f" font-size="13.5" font-weight="700" fill="#e6edf3">Run</text><text x="646" y="149.5" class="f" font-size="12.5" fill="#8b949e">cost, speed, security</text>
    </g>
    <g class="fade d3">
      <rect x="50" y="242" width="172" height="30" rx="15" fill="#0d1117" stroke="#238636"/>
      <circle cx="69" cy="257" r="5" fill="#3fb950"><animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite"/></circle>
      <text x="142" y="261.5" text-anchor="middle" class="f" font-size="13" fill="#3fb950" font-weight="600">open to great work</text>
    </g>
    <g class="fade d4">
      <rect x="234" y="242" width="216" height="30" rx="15" fill="#0d1117" stroke="#30363d"/>
      <text x="342" y="261.5" text-anchor="middle" class="f" font-size="13" fill="#8b949e">systems · agents · products</text>
    </g>
  </g>""")

# ---------------------------------------------------------------- stats
S = DATA["stats"]
plus = lambda n, step=100: f"{n // step * step:,}+"   # 4262 -> "4,200+": never claim more than the real number
stats = [(str(S["codebases"]), "#d97757", "private B2B SaaS codebases"), (plus(S["private_commits"]), "#3fb950", "commits in private repos"),
         (plus(S["contributions_last_year"]), "#22d3ee", "contributions last year"), (str(S["since"]), "#e3b341", "shipping production code")]
body = [frame(850, 110), '  <g stroke="#21262d">' + "".join(f'<line x1="{212.5+212.5*i}" y1="22" x2="{212.5+212.5*i}" y2="88"/>' for i in range(3)) + "</g>", '  <g class="f" text-anchor="middle">']
for i, (n, c, l) in enumerate(stats):
    x = 106.25 + 212.5 * i
    body.append(f'    <g class="s" style="animation-delay:{.1+.2*i:.1f}s"><text x="{x}" y="56" class="n" fill="{c}">{n}</text><text x="{x}" y="82" class="l">{l}</text></g>')
body.append("  </g>")
svg("stats.svg", 850, 110, "6 private B2B SaaS codebases, 4,000+ commits, 3,300+ contributions last year, shipping since 2020", """
    .n{font-size:30px;font-weight:800}.l{font-size:13px;fill:#8b949e}
    .s{opacity:0;animation:pop .6s ease forwards}
    @keyframes pop{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
""", "\n".join(body))

# ---------------------------------------------------------------- Claude Code at work (how I work with AI)
import re as _re


def rich(s, hi="#e6edf3"):
    """**word** -> bright bold tspan; *word* -> italic accent tspan."""
    s = esc(s)
    s = _re.sub(r"\*\*(.+?)\*\*", rf'<tspan font-weight="700" fill="{hi}">\1</tspan>', s)
    return _re.sub(r"\*(.+?)\*", r'<tspan font-style="italic" fill="#f0a27f">\1</tspan>', s)


CYCLE = 14  # one full agent run, seconds
PX = lambda t: round(t / CYCLE * 100, 1)  # second -> keyframe percent


def px(u, c, r, w=1, h=1, fill=BOT):
    return f'<rect x="{c*u:g}" y="{r*u:g}" width="{w*u:g}" height="{h*u:g}" fill="{fill}"/>'


def clawd(u):
    """Pixel crab copied frame by frame from the Claude app: 3/4 view typing on a laptop, a turn, then the front view."""
    C, D, EYE, GREY = "#d66a4b", "#b9573d", "#141414", "#8b8f96"
    lap = lambda d: f'<path d="{d}" fill="none" stroke="{GREY}" stroke-width="{u*.38:g}" stroke-linejoin="miter"/>'
    P = lambda *pts: "M" + "L".join(f"{x*u:g} {y*u:g}" for x, y in pts)
    legs = lambda xs, top: "".join(px(u, x, top, .8, 1.5, C) for x in xs)
    feet = "".join(px(u, x - .45, 6, .45, .5, C) for x in (.8, 2.4, 5.4, 7))
    side = (
        lap(P((-5.6, 3.5), (-3.7, 5.9), (-.9, 5.9)))                      # open laptop, seen from the side
        + legs((.8, 2.4, 5.4, 7), 5) + feet
        + px(u, 0, 0, 8, 5, C) + px(u, 6, 0, 2, 5, D)                       # body + shaded side
        + f'<g class="ta">{px(u, -1.4, 2.9, 1.4, 1.1, C)}{px(u, -2, 3.9, 2, 1.1, C)}</g>'      # arm reaching out
        + f'<g class="tb">{px(u, -1, 2.9, 1, .8, C)}{px(u, -1.6, 3.6, 1.6, 1.4, C)}</g>'       # arm pulled back
        + px(u, 0, 1.6, 1, 1, EYE) + px(u, 4, 1.6, 1, 1, EYE)
    )
    turn = (lap(P((-3.9, 6.8), (-1.1, 6.8)))                                # laptop closed
            + legs((1, 2.75, 4.45, 6.2), 5.5)
            + px(u, 0, .4, 8, 5.1, C) + px(u, -1, 3, 1, 2, C) + px(u, 8, 1.5, 1.8, 2, C)
            + px(u, 1.6, 1.8, 1, 1, EYE) + px(u, 6.3, 1.8, 1, 1, EYE))
    front = (legs((1, 2.75, 4.45, 6.2), 5.5)
             + px(u, 0, 0, 8, 5.5, C) + px(u, -2, 1.5, 2, 2, C) + px(u, 8, 1.5, 2, 2, C)
             + f'<g class="blink">{px(u, 1.2, 1, 1, 1, EYE)}{px(u, 6, 1, 1, 1, EYE)}</g>')
    return (f'<g class="cside"><g transform="translate(0,{.5*u:g})">{side}</g></g><g class="cturn">{turn}</g>'
            f'<g class="cfront"><g class="chop">{front}</g></g>')


def ball(r=22):
    """White ball mascot sitting on an edge, eyes low on the face: it looks down at what is below it."""
    e = r / 22
    return f'''<defs>
    <radialGradient id="gb" cx=".38" cy=".3" r=".8"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#f1f1f1"/><stop offset=".85" stop-color="#cfcfcf"/><stop offset="1" stop-color="#a3a3a3"/></radialGradient>
    <radialGradient id="gsh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000" stop-opacity=".55"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
  </defs>
  <ellipse cx="0" cy="{r+.5}" rx="{r*.8:g}" ry="2.5" fill="url(#gsh)"/>
  <g class="gbob"><g class="gtilt">
    <circle cx="0" cy="0" r="{r}" fill="url(#gb)"/>
    <g class="glook"><g class="gblink">
      <rect x="{-10.5*e:g}" y="{2*e:g}" width="{4*e:g}" height="{9.5*e:g}" rx="{2*e:g}" fill="#0b0b0b" transform="rotate(8 {-8.5*e:g} {6.7*e:g})"/>
      <rect x="{-2.5*e:g}" y="{3*e:g}" width="{4*e:g}" height="{9.5*e:g}" rx="{2*e:g}" fill="#0b0b0b" transform="rotate(8 {-.5*e:g} {7.7*e:g})"/>
    </g></g>
  </g></g>'''


TX, TY = 330, 84  # terminal top-left
cc = [  # (second, kind, name, text)
    (2.2, "tool", "Read", "src/billing/webhooks.ts"),
    (2.9, "out", "", "Read 214 lines"),
    (3.9, "tool", "Update", "src/billing/webhooks.ts"),
    (4.6, "diff", "", "+42 −8  retries, signature check, idempotency"),
    (5.8, "tool", "Bash", "bun test billing"),
    (6.6, "ok", "", "128 pass · 0 fail"),
    (8.2, "rev", "Review", "evals + security"),
    (9.2, "ok", "", "0 blocking issues · 2 notes fixed"),
    (10.2, "tool", "Bash", "gh pr create"),
    (10.8, "ok", "", "PR opened · Omar approves and ships"),
]
rows, y, KF = [], TY + 92, []
for t, kind, name, text in cc:
    i, p = len(KF), PX(t)
    KF.append(f".l{i}{{opacity:0;animation:l{i} {CYCLE}s infinite}}@keyframes l{i}{{0%,{p}%{{opacity:0}}{p+.5}%,95%{{opacity:1}}97%,100%{{opacity:0}}}}")
    if kind in ("tool", "rev"):
        dot = "#e6edf3" if kind == "rev" else "#3fb950"
        rows.append(f'<g class="l{i}"><text x="{TX+22}" y="{y}" fill="{dot}">⏺</text>'
                    f'<text x="{TX+40}" y="{y}" fill="#e6edf3" font-weight="700">{name}<tspan font-weight="400" fill="#8b949e">({esc(text)})</tspan></text></g>')
    else:
        col = {"out": "#8b949e", "diff": "#d2a8ff", "ok": "#3fb950"}[kind]
        rows.append(f'<g class="l{i}"><text x="{TX+40}" y="{y}" fill="#6e7681">⎿</text><text x="{TX+58}" y="{y}" fill="{col}">{esc(text)}</text></g>')
    y += 19
spin = "".join(f'<text class="sp" style="animation-delay:{i*.15:.2f}s" x="{TX+22}" y="{y+6}" fill="#d97757">{c}</text>' for i, c in enumerate("·✢✳✶✻✽"))
H = y + 30
s_turn, s_front, s_rev, s_ok, s_pr = PX(10.8), PX(11.1), PX(8.2), PX(9.2), PX(11.3)
U = 5
left = [
    ("I **design the system** first:", 0), ("*specs, rules and guardrails.*", 1),
    ("**Agents** write the code.", 3), ("*I can write it by hand too.*", 4), ("**Tests and evals** gate every change.", 5), ("**I own** cost, security and what ships.", 6),
]
svg("agent.svg", 850, H, "How I work with AI: I design the system, agents write the code, tests and evals gate every change, I review and own what ships.", f"""
    {"".join(KF)}
    .cside{{animation:cs {CYCLE}s steps(1) infinite}}@keyframes cs{{0%{{opacity:1}}{s_turn}%,100%{{opacity:0}}}}
    .cturn{{opacity:0;animation:ct {CYCLE}s steps(1) infinite}}@keyframes ct{{0%{{opacity:0}}{s_turn}%{{opacity:1}}{s_front}%,100%{{opacity:0}}}}
    .cfront{{opacity:0;animation:cf {CYCLE}s steps(1) infinite}}@keyframes cf{{0%{{opacity:0}}{s_front}%,97%{{opacity:1}}100%{{opacity:0}}}}
    .ta{{animation:ta .5s steps(1) infinite}}@keyframes ta{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}
    .tb{{opacity:0;animation:tb .5s steps(1) infinite}}@keyframes tb{{0%,49%{{opacity:0}}50%,100%{{opacity:1}}}}
    .blink{{transform-box:fill-box;transform-origin:center;animation:bl 3.2s infinite}}@keyframes bl{{0%,86%,100%{{transform:scaleY(1)}}90%{{transform:scaleY(.15)}}}}
    .chop{{animation:hop {CYCLE}s ease-out infinite}}@keyframes hop{{0%,{s_pr}%{{transform:translateY(0)}}{s_pr+2}%{{transform:translateY(-8px)}}{s_pr+4.5}%,{s_pr+9}%{{transform:translateY(0)}}{s_pr+11}%{{transform:translateY(-4px)}}{s_pr+13}%,100%{{transform:translateY(0)}}}}
    .sp{{opacity:0;animation:sp .9s steps(1) infinite}}@keyframes sp{{0%,16%{{opacity:1}}17%,100%{{opacity:0}}}}
""", f"""{frame(850, H)}
  <text x="38" y="60" class="f" font-size="12.5" font-weight="700" fill="#d97757" letter-spacing="1.8">HOW I WORK WITH AI</text>
  <text x="38" y="100" class="f" font-size="26" font-weight="800" fill="#e6edf3">Agents do the typing.</text>
  <text x="38" y="133" class="f" font-size="26" font-weight="800" fill="#d97757">I own the system.</text>
  {"".join(f'<text x="38" y="{176+r*22}" class="f" font-size="14.5" fill="#8b949e">{rich(t)}</text>' for t, r in left)}
  <rect x="{TX}" y="{TY}" width="490" height="{H-TY-18}" rx="10" fill="#141414" stroke="#3a3a3a"/>
  <g class="m" font-size="12.5">
    <circle cx="{TX+20}" cy="{TY+20}" r="5" fill="#f85149"/><circle cx="{TX+36}" cy="{TY+20}" r="5" fill="#d29922"/><circle cx="{TX+52}" cy="{TY+20}" r="5" fill="#3fb950"/>
    <text x="{TX+72}" y="{TY+24}" font-size="11" fill="#6e7681"><tspan fill="#d97757">claude code</tspan> · ~/platform</text>
    <line x1="{TX}" y1="{TY+36}" x2="{TX+490}" y2="{TY+36}" stroke="#2a2a2a"/>
    <text x="{TX+22}" y="{TY+62}" fill="#8b949e">&gt;</text>
    <svg x="{TX+38}" y="{TY+48}" width="420" height="20"><clipPath id="tc"><rect width="0" height="20"><animate attributeName="width" values="0;330;330;0" keyTimes="0;.13;.97;1" dur="{CYCLE}s" repeatCount="indefinite"/></rect></clipPath>
      <text clip-path="url(#tc)" x="0" y="14" fill="#e6edf3">add billing webhooks with retries + tests</text></svg>
    <line x1="{TX+16}" y1="{TY+74}" x2="{TX+474}" y2="{TY+74}" stroke="#2a2a2a"/>
    {"".join(rows)}
    {spin}
    <text x="{TX+40}" y="{y+6}" fill="#d97757">Shipping… <tspan fill="#6e7681">(esc to interrupt)</tspan></text>
  </g>
  <g transform="translate({TX+410},{TY-7*U})">{clawd(U)}</g>
""")

# ---------------------------------------------------------------- currently building
steps = [esc(x) for x in DATA["building_steps"]]
st = "".join(
    f'<g class="step" style="animation-delay:{i*2}s"><text x="490" y="{92+i*26}" fill="#22d3ee">›</text><text x="508" y="{92+i*26}" fill="#e6edf3">{s}</text>'
    f'<text class="tick" style="animation-delay:{i*2}s" x="780" y="{92+i*26}" fill="#3fb950">●</text></g>' for i, s in enumerate(steps))
svg("building.svg", 850, 300, "Currently building: AI App Builder", """
    .ring{transform-origin:58px 46px;animation:ring 1.8s ease-out infinite}
    @keyframes ring{0%{transform:scale(.6);opacity:.9}100%{transform:scale(2.6);opacity:0}}
    .step{opacity:.28;animation:step 10s infinite}@keyframes step{0%,18%{opacity:1}22%,100%{opacity:.28}}
    .tick{opacity:0;animation:tick 10s infinite}@keyframes tick{0%,18%{opacity:1}22%,100%{opacity:0}}
    .border{stroke-dasharray:140 1860;animation:run 6s linear infinite}@keyframes run{to{stroke-dashoffset:-2000}}
    .glook{animation:gl 12s cubic-bezier(.6,0,.3,1) infinite}
    @keyframes gl{0%,14%{transform:translate(0,0)}17%,28%{transform:translate(-3.4px,.4px)}31%,40%{transform:translate(-.6px,.6px)}43%,54%{transform:translate(-4.6px,-2.6px)}57%,66%{transform:translate(-1px,-3px)}69%,78%{transform:translate(2.4px,.6px)}81%,88%{transform:translate(-2.4px,.6px)}91%,100%{transform:translate(0,0)}}
    .gtilt{transform-box:fill-box;transform-origin:50% 100%;animation:gt 12s cubic-bezier(.6,0,.3,1) infinite}
    @keyframes gt{0%,14%{transform:rotate(-3deg)}17%,40%{transform:rotate(-1deg)}43%,60%{transform:rotate(4deg)}63%,74%{transform:rotate(0)}77%,86%{transform:rotate(-4deg)}90%,100%{transform:rotate(-3deg)}}
    .gblink{transform-box:fill-box;transform-origin:center;animation:gbl 4.3s infinite}@keyframes gbl{0%,91%,100%{transform:scaleY(1)}94%{transform:scaleY(.1)}}
    .gbob{transform-box:fill-box;transform-origin:50% 100%;animation:gbob 3.4s ease-in-out infinite}@keyframes gbob{0%,100%{transform:scale(1)}50%{transform:scale(1.02,.97)}}
""", f"""  <defs>
    <linearGradient id="bd" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3fb950"/><stop offset=".5" stop-color="#22d3ee"/><stop offset="1" stop-color="#7c5cff"/></linearGradient>
    <linearGradient id="sh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".2"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
    <clipPath id="c"><rect width="850" height="300" rx="16"/></clipPath><clipPath id="bar"><rect x="40" y="204" width="380" height="8" rx="4"/></clipPath>
  </defs>
  <g clip-path="url(#c)">
    <rect width="850" height="300" fill="#0d1117"/>
    <rect x=".5" y=".5" width="849" height="299" rx="16" fill="none" stroke="#30363d"/>
    <rect x=".5" y=".5" width="849" height="299" rx="16" fill="none" stroke="url(#bd)" stroke-width="2" class="border" pathLength="2000"/>
    <g transform="translate(0,26)">
    <circle class="ring" cx="58" cy="46" r="7" fill="none" stroke="#3fb950" stroke-width="2"/><circle cx="58" cy="46" r="6" fill="#3fb950"/>
    <text x="76" y="51" class="f" font-size="13" font-weight="700" fill="#3fb950" letter-spacing="1.5">LIVE · CURRENTLY BUILDING</text>
    <text x="40" y="98" class="f" font-size="34" font-weight="800" fill="#e6edf3" letter-spacing="-.5">AI App Builder</text>
    <text x="40" y="128" class="f" font-size="15" fill="#8b949e">Describe an app in plain words. A team of AI agents plans it,</text>
    <text x="40" y="149" class="f" font-size="15" fill="#8b949e">writes the code, checks it, and publishes a real working app,</text>
    <text x="40" y="170" class="f" font-size="15" fill="#8b949e">with its own data, payments and MCP access.</text>
    <text x="40" y="196" class="m" font-size="12" fill="#6e7681">lead engineer · agents + MCP tools + eval gates</text>
    <rect x="40" y="204" width="380" height="8" rx="4" fill="#21262d"/>
    <g clip-path="url(#bar)">
      <rect x="40" y="204" width="300" height="8" fill="url(#bd)"><animate attributeName="width" values="250;330;250" dur="5s" repeatCount="indefinite"/></rect>
      <rect x="-120" y="204" width="120" height="8" fill="url(#sh)"><animate attributeName="x" values="-120;440" dur="2.2s" repeatCount="indefinite"/></rect>
    </g>
    </g>
    <g transform="translate(0,62)">
    <rect x="470" y="34" width="346" height="182" rx="12" fill="#010409" stroke="#30363d"/>
    <circle cx="490" cy="54" r="5" fill="#f85149"/><circle cx="506" cy="54" r="5" fill="#d29922"/><circle cx="522" cy="54" r="5" fill="#3fb950"/>
    <text x="548" y="58" class="m" font-size="11" fill="#6e7681">agent run</text>
    <g class="m" font-size="13">{st}</g>
    </g>
    <g transform="translate(784,80)">{ball(16)}</g>
  </g>""")

# ---------------------------------------------------------------- what I have built
cards = [(esc(c["title"]), c["color"], c["lines"], esc(c["tag"])) for c in DATA["built"]]
cb = []
for i, (t, c, d, k) in enumerate(cards):
    x, y = (i % 2) * 431, (i // 2) * 136
    desc = "".join(f'<text x="22" y="{63+j*20}" class="f d">{rich(l)}</text>' for j, l in enumerate(d))
    cb.append(f'''  <g transform="translate({x},{y})"><g class="card" style="animation-delay:{.1+i*.12:.2f}s">
    <rect x=".5" y=".5" width="418" height="123" rx="12" fill="#0d1117" stroke="#30363d"/>
    <rect class="glow" style="animation-delay:{i*.7:.1f}s" x="18" y="0" width="383" height="2" fill="{c}"/>
    <circle cx="27" cy="32" r="5" fill="{c}"/><text x="42" y="37.5" class="f t">{t}</text>{desc}
    <text x="22" y="107" class="m k" fill="{c}">{k}</text>
  </g></g>''')
svg("built.svg", 850, (len(cards) + 1) // 2 * 136 - 12, "What I have built: B2B SaaS platform, funnel builder, AI funnel builder, AI app builder engine, workflow automation, MCP servers, payments and security, infra and quality", """
    .card{opacity:0;animation:up .7s ease forwards}
    @keyframes up{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
    .glow{animation:glow 6s ease-in-out infinite}@keyframes glow{0%,100%{opacity:.3}50%{opacity:1}}
    .t{font-size:17px;font-weight:700;fill:#e6edf3}.d{font-size:13.5px;fill:#8b949e}.k{font-size:11.5px}
""", "\n".join(cb))

# ---------------------------------------------------------------- journey
nodes = [(n["year"], esc(n["title"]), [esc(l) for l in n["lines"]]) for n in DATA["journey"]]
jb = [frame(850, 214), '  <text x="38" y="46" class="f" font-size="13" font-weight="700" fill="#22d3ee" letter-spacing="1.5">MY AI JOURNEY · EVERY WAVE, ON DAY ONE</text>',
      '  <line x1="85" y1="100" x2="765" y2="100" stroke="#21262d" stroke-width="4" stroke-linecap="round"/>',
      '  <line class="prog" x1="85" y1="100" x2="765" y2="100" stroke="url(#jg)" stroke-width="4" stroke-linecap="round" pathLength="100"/>']
for i, (yr, t, d) in enumerate(nodes):
    x = 85 + i * 136
    last = i == len(nodes) - 1
    jb.append(f'  <g class="node" style="animation-delay:{.3+i*.45:.2f}s">'
              + (f'<circle class="pulse" cx="{x}" cy="100" r="9" fill="none" stroke="#d97757" stroke-width="2"/>' if last else "")
              + f'<circle cx="{x}" cy="100" r="8" fill="#0d1117" stroke="{"#d97757" if last else "#22d3ee"}" stroke-width="3"/>'
              f'<text x="{x}" y="78" text-anchor="middle" class="m" font-size="13" fill="{"#d97757" if last else "#8b949e"}">{yr}</text>'
              f'<text x="{x}" y="136" text-anchor="middle" class="f" font-size="15" font-weight="700" fill="#e6edf3">{t}</text>'
              + "".join(f'<text x="{x}" y="{158+j*18}" text-anchor="middle" class="f" font-size="12.5" fill="#8b949e">{l}</text>' for j, l in enumerate(d))
              + "</g>")
svg("journey.svg", 850, 214, "AI journey: 2020 pre-AI B2B apps, 2022 LLM APIs, 2023 RAG, 2024 agents, 2025 MCP, 2026 coding agents", """
    .prog{stroke-dasharray:100;stroke-dashoffset:100;animation:prog 3s ease forwards .2s}@keyframes prog{to{stroke-dashoffset:0}}
    .node{opacity:0;animation:in .5s ease forwards}@keyframes in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
    .pulse{transform-box:fill-box;transform-origin:center;animation:pulse 1.8s ease-out infinite}@keyframes pulse{0%{transform:scale(1);opacity:.9}100%{transform:scale(2.4);opacity:0}}
""", '  <defs><linearGradient id="jg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#22d3ee"/><stop offset="1" stop-color="#d97757"/></linearGradient></defs>\n' + "\n".join(jb))

# ---------------------------------------------------------------- foundations
fnd = [(esc(f["title"]), [esc(l) for l in f["lines"]]) for f in DATA["foundations"]]
fb = [frame(850, 168),
      '  <text x="38" y="46" class="f" font-size="12.5" font-weight="700" fill="#79c0ff" letter-spacing="1.5">CSE FOUNDATIONS · I KNOW WHAT RUNS UNDER THE CODE</text>',
      '  <text x="812" y="46" text-anchor="end" class="m" font-size="12" fill="#6e7681">+ more</text>',
      '  <g stroke="#21262d">' + "".join(f'<line x1="{38+155*i-14:g}" y1="74" x2="{38+155*i-14:g}" y2="140"/>' for i in range(1, 5)) + "</g>"]
for i, (t, d) in enumerate(fnd):
    x = 38 + i * 155
    fb.append(f'  <g class="fc" style="animation-delay:{.1+i*.12:.2f}s">'
              f'<text x="{x}" y="84" class="m" font-size="11.5" fill="#79c0ff">0{i+1}</text>'
              f'<text x="{x}" y="107" class="f" font-size="15" font-weight="700" fill="#e6edf3">{t}</text>'
              + "".join(f'<text x="{x}" y="{127+j*17}" class="f" font-size="12" fill="#8b949e">{l}</text>' for j, l in enumerate(d)) + "</g>")
svg("foundations.svg", 850, 168, "CSE foundations: how computers work, networking, algorithms, databases, system design, and more", """
    .fc{opacity:0;animation:in .6s ease forwards}@keyframes in{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
""", "\n".join(fb))

# ---------------------------------------------------------------- stack
rows = [(r["label"], r["color"], r["items"]) for r in DATA["stack"]]
# label widths measured in the browser at 12.5px (system UI font); 8% spare for other fonts
PILL_W = {"Claude Code":75.4,"Claude API":64,"OpenAI":43.3,"Gemini":40.6,"Groq":28.8,"MCP":27.7,"RAG":25.4,"LangChain":62.2,"AI SDK":40.4,"Evals":30.4,"React":33.5,"Next.js":40.4,"TypeScript":63.3,"JavaScript":61.4,"Redux":36.5,"React Native":74.2,"TanStack Query":92.7,"Tailwind":47.2,"Node.js":44.6,"Express":46.1,"Bun":22.7,"Python":41.3,"FastAPI":44.1,"Go":16.6,"PHP":25.1,"REST APIs":60.9,"PostgreSQL":69.8,"MySQL":42.2,"MongoDB":57.6,"Supabase":57.8,"Redis":32.3,"Drizzle ORM":72.6,"AWS":27.7,"GitHub Actions":88.2,"Caddy":37.8,"Linux":31.1,"Playwright":61.2,"Vitest":33.9,"Tool calling":70}
sb, y = [], 24
for i, (label, col, items) in enumerate(rows):
    sb.append(f'<g class="row" style="animation-delay:{.1+i*.15:.2f}s"><text x="30" y="{y+20}" class="f lab" fill="{col}">{label}</text>')
    x = 116
    for j, it in enumerate(items):
        w = round(PILL_W.get(it, len(it) * 7.2) * 1.08) + 26 + 14  # measured text + dot + right padding
        if x + w > 836:
            x, y = 116, y + 38
        sb.append(f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="15" fill="#161b22" stroke="#30363d"/>'
                  f'<circle class="dot" style="animation-delay:{(i*10+j)*.2:.1f}s" cx="{x+14}" cy="{y+15}" r="3.5" fill="{col}"/>'
                  f'<text x="{x+26}" y="{y+19.5}" class="f pill">{esc(it)}</text>')
        x += w + 8
    sb.append(f'<rect x="{x}" y="{y}" width="74" height="30" rx="15" fill="none" stroke="#30363d" stroke-dasharray="3 3"/>'
              f'<text x="{x+37}" y="{y+19.5}" text-anchor="middle" class="f" font-size="12.5" fill="#8b949e">+ more</text>')
    x += 74
    assert x < 840, (label, x)
    sb.append("</g>")
    y += 44
svg("stack.svg", 850, y + 10, "Stack: AI, frontend, backend, data, infra", """
    .lab{font-size:13px;font-weight:700;letter-spacing:1px}.pill{font-size:12.5px;fill:#e6edf3}
    .row{opacity:0;animation:in .7s ease forwards}@keyframes in{from{opacity:0;transform:translateX(-12px)}to{opacity:1;transform:none}}
    .dot{animation:pulse 8s ease-in-out infinite}@keyframes pulse{0%,100%{opacity:.4}6%{opacity:1}12%{opacity:.4}}
""", frame(850, y + 10) + "\n" + "".join(sb))

print("ok")
