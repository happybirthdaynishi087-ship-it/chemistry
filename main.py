import streamlit as st
import math

st.set_page_config(
    page_title="Ibuprofen · Stereochemistry Explorer",
    page_icon="⚗️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@300;400;600&family=Playfair+Display:ital,wght@0,700;1,400&family=Inter:wght@300;400;500&display=swap');

:root {
    --bg:      #0d0d0f;
    --surface: #16161a;
    --surface2:#1e1e24;
    --border:  #2a2a35;
    --text:    #e8e6e0;
    --muted:   #6b6b7a;
    --rust:    #e05c4a;
    --teal:    #3eb89a;
    --gold:    #c9a84c;
    --cream:   #f0ebe0;
}

html, body,
[data-testid="stAppViewContainer"],
[data-testid="stApp"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Inter', sans-serif;
}
[data-testid="stHeader"] { background: transparent !important; }
[data-testid="stSidebar"] { background: var(--surface) !important; }
section[data-testid="stMain"] > div { background: transparent !important; }
[data-testid="stVerticalBlock"] > div { background: transparent !important; }
[data-testid="column"] { background: transparent !important; }
h1,h2,h3,h4 { font-family: 'Playfair Display', serif; color: var(--cream) !important; }

/* tabs */
[data-testid="stTabs"] { background: transparent !important; }
button[data-baseweb="tab"] {
    background: var(--surface) !important;
    color: var(--muted) !important;
    border: 1px solid var(--border) !important;
    border-radius: 4px 4px 0 0 !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: .8rem !important;
}
button[data-baseweb="tab"][aria-selected="true"] {
    color: var(--gold) !important;
    border-bottom: 2px solid var(--gold) !important;
    background: var(--surface2) !important;
}
[data-testid="stTabPanel"] {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 0 4px 4px 4px !important;
    padding: 1rem !important;
}

/* radio */
[data-testid="stRadio"] label { color: var(--text) !important; font-size:.82rem !important; }

/* horizontal rule */
hr { border-color: var(--border) !important; }

.card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1rem;
}
.card-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.1rem;
    color: var(--cream);
    margin: 0 0 .9rem;
    padding-bottom: .4rem;
    border-bottom: 1.5px solid var(--gold);
}

.hero {
    background: linear-gradient(135deg, #12121a 0%, #1a0e0e 100%);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 2rem 2.4rem;
    margin-bottom: 1.4rem;
    position: relative;
    overflow: hidden;
}
.hero::after {
    content: '';
    position: absolute;
    top: -80px; right: -80px;
    width: 240px; height: 240px;
    border-radius: 50%;
    background: var(--rust);
    opacity: .06;
    pointer-events: none;
}
.hero-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: .72rem;
    color: var(--gold);
    letter-spacing: .14em;
    margin: 0 0 .5rem;
}
.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 2.6rem;
    font-weight: 700;
    color: var(--cream);
    margin: 0 0 .3rem;
    line-height: 1.1;
}
.hero-iupac { color: var(--muted); font-size: .88rem; margin: 0 0 .7rem; }
.hero-smiles {
    font-family: 'IBM Plex Mono', monospace;
    font-size: .75rem;
    color: #555;
    word-break: break-all;
}
.hero-smiles span { color: var(--gold); }

.stat-box {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 1.1rem;
    text-align: center;
}
.stat-num {
    font-family: 'Playfair Display', serif;
    font-size: 2.4rem;
    color: var(--rust);
    line-height: 1;
    font-weight: 700;
}
.stat-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: .65rem;
    letter-spacing: .12em;
    color: var(--muted);
    margin-top: .25rem;
    text-transform: uppercase;
}

.smiles-box {
    background: #090909;
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 1rem 1.3rem;
    font-family: 'IBM Plex Mono', monospace;
    font-size: .78rem;
    line-height: 1.9;
    color: #555;
    word-break: break-all;
}

.step-row {
    display: flex;
    gap: .8rem;
    align-items: baseline;
    padding: .55rem 0;
    border-bottom: 1px solid var(--border);
    font-size: .86rem;
    color: var(--text);
}
.step-row:last-child { border-bottom: none; }
.step-tag {
    font-family: 'IBM Plex Mono', monospace;
    font-size: .72rem;
    font-weight: 600;
    min-width: 52px;
    letter-spacing: .04em;
}

.badge {
    display: inline-block;
    font-family: 'IBM Plex Mono', monospace;
    font-size: .68rem;
    font-weight: 600;
    padding: .2rem .55rem;
    border-radius: 3px;
    letter-spacing: .06em;
}
.badge-r  { background: rgba(224,92,74,.15);  color: #e05c4a; border: 1px solid rgba(224,92,74,.4); }
.badge-s  { background: rgba(62,184,154,.12); color: #3eb89a; border: 1px solid rgba(62,184,154,.35); }
.badge-g  { background: rgba(201,168,76,.12); color: #c9a84c; border: 1px solid rgba(201,168,76,.35); }

table.ptable { width:100%; border-collapse:collapse; font-size:.82rem; }
table.ptable th {
    text-align:left; padding:.4rem .5rem;
    color: var(--muted); font-family:'IBM Plex Mono',monospace;
    font-size:.68rem; letter-spacing:.08em;
    border-bottom: 1px solid var(--border);
    font-weight:400;
    background: transparent;
}
table.ptable td {
    padding:.45rem .5rem;
    border-bottom:1px solid var(--border);
    color: var(--text);
    vertical-align: middle;
    background: transparent;
}
table.ptable tr:last-child td { border-bottom: none; }

.footer-strip {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 1rem 1.6rem;
    display: flex;
    flex-wrap: wrap;
    gap: 2rem;
    align-items: center;
    margin-top: .5rem;
}
.footer-item-label {
    font-family:'IBM Plex Mono',monospace;
    font-size:.62rem; color: var(--muted);
    letter-spacing:.1em; text-transform:uppercase;
}
.footer-item-val {
    color: var(--cream);
    font-size:.88rem; margin-top:.15rem;
    font-family:'IBM Plex Mono',monospace;
}
.note { font-size:.75rem; color: var(--muted); font-style:italic; margin-top:.4rem; }
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
#  SVG DRAWING FUNCTIONS
# ══════════════════════════════════════════════════════════════

RUST  = "#e05c4a"
TEAL  = "#3eb89a"
GOLD  = "#c9a84c"
BG    = "#16161a"
BORD  = "#2a2a35"
FG    = "#c8c4bc"
DIM   = "#4a4a5a"
C_COL = "#5a5a6e"
O_COL = "#e05c4a"
ME_COL= "#3a3a50"


def svg_line(x1, y1, x2, y2, col=FG, w=1.8, dash=""):
    d = f'stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" '
            f'x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{col}" stroke-width="{w}" stroke-linecap="round" {d}/>')


def svg_text(x, y, txt, col=FG, sz=12, anchor="middle", bold=False):
    fw = "bold" if bold else "normal"
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
            f'font-size="{sz}" fill="{col}" font-weight="{fw}" '
            f'font-family="IBM Plex Mono,monospace">{txt}</text>')


def draw_2d(enantiomer="R"):
    ac = RUST if enantiomer == "R" else TEAL
    W, H = 560, 300

    # Benzene ring: flat-top hexagon, centre (265, 148), r=48
    cx, cy, r = 265, 148, 48
    verts = []
    for i in range(6):
        a = math.pi / 3 * i - math.pi / 6
        verts.append((cx + r * math.cos(a), cy + r * math.sin(a)))

    def V(i): return verts[i % 6]

    # Attachment: vertex 3 (left) = isobutyl, vertex 0 (right) = chiral centre
    left_pt  = V(3)
    right_pt = V(0)

    # isobutyl chain going left
    ch2   = (left_pt[0] - 48, left_pt[1])
    ch    = (ch2[0] - 38, ch2[1])
    me_t  = (ch[0] - 20, ch[1] - 32)
    me_b  = (ch[0] - 20, ch[1] + 32)

    # chiral centre right of ring
    cs    = (right_pt[0] + 48, right_pt[1])
    me_up = (cs[0] + 20, cs[1] - 38)

    # COOH
    cc    = (cs[0] + 46, cs[1])
    ok    = (cc[0] + 28, cc[1] - 24)
    ooh   = (cc[0] + 28, cc[1] + 24)

    els = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" '
           f'style="width:100%;background:{BG};border-radius:6px;border:1px solid {BORD};">']

    # Ring bonds + aromatic doubles (inner offset)
    double_idx = {0, 2, 4}
    for i in range(6):
        a, b = V(i), V((i+1) % 6)
        els.append(svg_line(*a, *b, FG, 2.0))
        if i in double_idx:
            # vector toward centre → offset inward by 5px
            mx = (a[0]+b[0])/2 - cx
            my = (a[1]+b[1])/2 - cy
            nm = math.hypot(mx, my) or 1
            ox, oy = mx/nm*5, my/nm*5
            # shorten inner line slightly
            frac = 0.72
            ax2 = (a[0]+b[0])/2 + (a[0]-(a[0]+b[0])/2)*frac - ox
            ay2 = (a[1]+b[1])/2 + (a[1]-(a[1]+b[1])/2)*frac - oy
            bx2 = (a[0]+b[0])/2 + (b[0]-(a[0]+b[0])/2)*frac - ox
            by2 = (a[1]+b[1])/2 + (b[1]-(a[1]+b[1])/2)*frac - oy
            els.append(svg_line(ax2, ay2, bx2, by2, GOLD, 1.3))

    # Chain bonds
    els.append(svg_line(*left_pt, *ch2, FG, 1.8))
    els.append(svg_line(*ch2, *ch, FG, 1.8))
    els.append(svg_line(*ch, *me_t, FG, 1.6))
    els.append(svg_line(*ch, *me_b, FG, 1.6))
    els.append(svg_line(*right_pt, *cs, FG, 1.8))
    els.append(svg_line(*cs, *cc, FG, 1.8))

    # C=O double bond
    dx = ok[0]-cc[0]; dy = ok[1]-cc[1]
    ln = math.hypot(dx, dy) or 1
    px, py = -dy/ln*3, dx/ln*3
    els.append(svg_line(cc[0]+px, cc[1]+py, ok[0]+px, ok[1]+py, FG, 2.0))
    els.append(svg_line(cc[0]-px, cc[1]-py, ok[0]-px, ok[1]-py, FG, 1.2))
    els.append(svg_line(*cc, *ooh, FG, 1.8))

    # Wedge / dash for chiral methyl
    if enantiomer == "R":
        tx, ty = me_up
        bx1, by1 = cs[0]-4, cs[1]+3
        bx2, by2 = cs[0]+4, cs[1]-3
        els.append(f'<polygon points="{bx1:.1f},{by1:.1f} {bx2:.1f},{by2:.1f} '
                   f'{tx:.1f},{ty:.1f}" fill="{ac}" opacity=".9"/>')
    else:
        els.append(svg_line(*cs, *me_up, ac, 2.2, "5 3.5"))

    # Atom labels
    els.append(svg_text(ch2[0], ch2[1]-10, "CH₂", DIM, 10))
    els.append(svg_text(ch[0]-2, ch[1]-10, "CH", DIM, 10))
    els.append(svg_text(me_t[0]-2, me_t[1]-6, "CH₃", FG, 11))
    els.append(svg_text(me_b[0]-2, me_b[1]+14, "CH₃", FG, 11))
    els.append(svg_text(me_up[0]+2, me_up[1]-7, "CH₃", ac, 11))
    els.append(svg_text(ok[0]+18, ok[1]+5, "O", FG, 12))
    els.append(svg_text(ooh[0]+20, ooh[1]+5, "OH", FG, 12))

    # Chiral centre highlight + label
    els.append(f'<circle cx="{cs[0]:.1f}" cy="{cs[1]:.1f}" r="12" fill="{ac}" opacity=".18"/>')
    els.append(svg_text(cs[0], cs[1]+5, "C*", ac, 13, "middle", True))

    # Config badge
    els.append(f'<rect x="12" y="10" width="40" height="26" rx="4" fill="{ac}" opacity=".15"/>')
    els.append(svg_text(32, 27, f"({enantiomer})", ac, 13, "middle", True))

    # Bond legend
    lx, ly = 12, H-14
    if enantiomer == "R":
        els.append(f'<polygon points="{lx},{ly} {lx+4},{ly-5} {lx+24},{ly-11}" fill="{ac}" opacity=".9"/>')
        els.append(svg_text(lx+30, ly-3, "= front (wedge) → R", ac, 9, "start"))
    else:
        els.append(svg_line(lx, ly, lx+24, ly-11, ac, 2.0, "5 3.5"))
        els.append(svg_text(lx+30, ly-3, "= behind (dash) → S", ac, 9, "start"))

    # Footer note
    els.append(svg_text(W-10, H-6, "C₁₃H₁₈O₂ · MW 206.28 g/mol", DIM, 9, "end"))
    els.append("</svg>")
    return "\n".join(els)


def draw_3d(enantiomer="R"):
    ac = RUST if enantiomer == "R" else TEAL
    W, H = 560, 310

    def iso(x, y, z, sx=36, ox=210, oy=168):
        ang = math.pi / 6
        px = ox + sx * (x * math.cos(ang) - z * math.cos(ang))
        py = oy + sx * (-y * 0.85 + (x + z) * 0.28)
        return round(px, 1), round(py, 1)

    # Benzene ring in xz plane
    R2 = 1.40
    ring3 = [(R2*math.cos(math.pi/3*i - math.pi/6), 0, R2*math.sin(math.pi/3*i - math.pi/6))
             for i in range(6)]
    ring = [iso(*p) for p in ring3]

    # isobutyl
    ch2 = iso(-2.8, 0.0, -0.3)
    ch  = iso(-4.3, 0.0,  0.3)
    me1 = iso(-5.3, 1.1, -0.1)
    me2 = iso(-5.3,-1.1,  0.5)

    # chiral centre
    cs = iso(2.85, 0, 0.35)

    # methyl on chiral
    me_c = iso(3.6, 1.3, -0.2) if enantiomer == "R" else iso(3.6, -1.3, -0.2)

    # COOH
    cc   = iso(4.5, 0,  0.35)
    ok   = iso(5.5, 0.9, 0.2)
    ooh  = iso(5.5,-0.9, 0.8)

    els = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" '
           f'style="width:100%;background:{BG};border-radius:6px;border:1px solid {BORD};">']

    def bond(a, b, col=C_COL, w=2.2, dash=""):
        d = f'stroke-dasharray="{dash}"' if dash else ""
        return (f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" '
                f'stroke="{col}" stroke-width="{w}" stroke-linecap="round" {d}/>')

    def atom(p, r2, col, lbl="", lsz=8):
        s = (f'<circle cx="{p[0]}" cy="{p[1]}" r="{r2}" fill="{col}" '
             f'stroke="#0a0a0c" stroke-width="1.5"/>')
        if lbl:
            s += (f'<text x="{p[0]}" y="{p[1]+lsz*0.4:.1f}" text-anchor="middle" '
                  f'font-size="{lsz}" fill="white" font-weight="bold" '
                  f'font-family="IBM Plex Mono,monospace">{lbl}</text>')
        return s

    # ring bonds
    for i in range(6):
        els.append(bond(ring[i], ring[(i+1)%6], C_COL, 2.2))

    # aromatic double (rough, alternate rings)
    for i in [0, 2, 4]:
        a, b = ring[i], ring[(i+1)%6]
        mx = (a[0]+b[0])/2; my = (a[1]+b[1])/2
        rcx = sum(p[0] for p in ring)/6
        rcy = sum(p[1] for p in ring)/6
        dx = mx-rcx; dy = my-rcy
        ln = math.hypot(dx,dy) or 1
        ox, oy = dx/ln*4, dy/ln*4
        frac = 0.7
        ax2 = mx+(a[0]-mx)*frac-ox; ay2 = my+(a[1]-my)*frac-oy
        bx2 = mx+(b[0]-mx)*frac-ox; by2 = my+(b[1]-my)*frac-oy
        els.append(f'<line x1="{ax2:.1f}" y1="{ay2:.1f}" x2="{bx2:.1f}" y2="{by2:.1f}" '
                   f'stroke="{GOLD}" stroke-width="1.2" opacity=".6" stroke-linecap="round"/>')

    # chain / substituent bonds
    els.append(bond(ring[3], ch2, C_COL, 2.0))
    els.append(bond(ch2, ch,  C_COL, 2.0))
    els.append(bond(ch, me1, C_COL, 1.6))
    els.append(bond(ch, me2, C_COL, 1.6))
    els.append(bond(ring[0], cs, C_COL, 2.0))
    els.append(bond(cs, cc, C_COL, 2.0))

    # C=O
    dx2 = ok[0]-cc[0]; dy2 = ok[1]-cc[1]
    ln2 = math.hypot(dx2,dy2) or 1
    px2, py2 = -dy2/ln2*2.5, dx2/ln2*2.5
    els.append(bond(cc, ok, O_COL, 3.0))
    els.append(f'<line x1="{cc[0]+px2:.1f}" y1="{cc[1]+py2:.1f}" '
               f'x2="{ok[0]+px2:.1f}" y2="{ok[1]+py2:.1f}" '
               f'stroke="{O_COL}" stroke-width="1.2" opacity=".4" stroke-linecap="round"/>')
    els.append(bond(cc, ooh, O_COL, 1.8))

    # chiral methyl bond
    if enantiomer == "R":
        tx, ty = me_c
        bx1, by1 = cs[0]-3, cs[1]+3
        bx2, by2 = cs[0]+3, cs[1]-3
        els.append(f'<polygon points="{bx1},{by1} {bx2},{by2} {tx},{ty}" fill="{ac}" opacity=".9"/>')
    else:
        els.append(bond(cs, me_c, ac, 2.2, "6 4"))

    # atoms (drawn on top)
    for p in ring:
        els.append(atom(p, 8, C_COL, "C", 7))

    els.append(atom(ch2,  8, C_COL))
    els.append(atom(ch,   9, C_COL, "CH", 7))
    els.append(atom(me1, 10, ME_COL, "Me", 7))
    els.append(atom(me2, 10, ME_COL, "Me", 7))
    els.append(atom(cs,  14, ac, "C*", 9))
    els.append(atom(me_c,10, ME_COL, "Me", 7))
    els.append(atom(cc,   9, C_COL))
    els.append(atom(ok,  11, O_COL, "O", 8))
    els.append(atom(ooh, 11, O_COL, "OH", 7))

    # config badge
    els.append(f'<rect x="12" y="10" width="40" height="26" rx="4" fill="{ac}" opacity=".18"/>')
    els.append(f'<text x="32" y="27" text-anchor="middle" font-size="13" fill="{ac}" '
               f'font-weight="bold" font-family="IBM Plex Mono,monospace">({enantiomer})</text>')

    # legend
    lx, ly = 12, H-14
    items = [(C_COL,"C"), (O_COL,"O"), (ME_COL,"Me"), (ac,"C* chiral")]
    ox2 = lx
    for col, lbl in items:
        els.append(f'<circle cx="{ox2+5}" cy="{ly-4}" r="5" fill="{col}" stroke="#0a0a0c" stroke-width="1"/>')
        els.append(f'<text x="{ox2+14}" y="{ly}" font-size="8.5" fill="#6b6b7a" '
                   f'font-family="IBM Plex Mono,monospace">{lbl}</text>')
        ox2 += len(lbl)*7 + 22

    if enantiomer == "R":
        els.append(f'<polygon points="{ox2},{ly} {ox2+4},{ly-5} {ox2+22},{ly-11}" fill="{ac}" opacity=".9"/>')
        els.append(f'<text x="{ox2+28}" y="{ly}" font-size="8.5" fill="{ac}" font-family="IBM Plex Mono,monospace">wedge (front)</text>')
    else:
        els.append(f'<line x1="{ox2}" y1="{ly}" x2="{ox2+22}" y2="{ly-11}" stroke="{ac}" stroke-width="2" stroke-dasharray="5 3"/>')
        els.append(f'<text x="{ox2+28}" y="{ly}" font-size="8.5" fill="{ac}" font-family="IBM Plex Mono,monospace">dash (behind)</text>')

    # 3D axis hint
    els.append(f'<text x="{W-10}" y="{H-6}" text-anchor="end" font-size="9" fill="{DIM}" '
               f'font-family="IBM Plex Mono,monospace">isometric 3D projection</text>')

    els.append("</svg>")
    return "\n".join(els)


# ══════════════════════════════════════════════════════════════
#  PAGE
# ══════════════════════════════════════════════════════════════

st.markdown("""
<div class="hero">
  <p class="hero-label">⚗️ STEREOCHEMISTRY EXPLORER · NSAID SERIES</p>
  <p class="hero-title">Ibuprofen</p>
  <p class="hero-iupac">(RS)-2-(4-(2-methylpropyl)phenyl)propanoic acid</p>
  <p class="hero-smiles">SMILES:&nbsp;<span>CC(C)Cc1ccc(cc1)[C@@H](C)C(=O)O</span></p>
</div>
""", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)
for col, num, label in zip(
    [c1,c2,c3,c4],
    ["1","2","1","206.28"],
    ["CHIRAL CENTRE","STEREOISOMERS","ENANTIOMERIC PAIR","MW (g/mol)"]
):
    with col:
        st.markdown(f'<div class="stat-box"><div class="stat-num">{num}</div>'
                    f'<div class="stat-label">{label}</div></div>',
                    unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

left_col, right_col = st.columns([5, 6], gap="large")

with left_col:
    st.markdown("""<div class="card">
      <div class="card-title">SMILES Notation</div>
      <div class="smiles-box">
        <span style="color:#3a3a4e">// racemic mixture</span><br>
        <span style="color:#888">CC(C)Cc1ccc(cc1)</span><span style="color:#e05c4a">[C@@H]</span><span style="color:#888">(C)C(=O)O</span><br><br>
        <span style="color:#3a3a4e">// (R)-enantiomer</span><br>
        <span style="color:#888">CC(C)Cc1ccc(cc1)</span><span style="color:#e05c4a">[C@@H]</span><span style="color:#888">(C)C(=O)O</span><br><br>
        <span style="color:#3a3a4e">// (S)-enantiomer</span><br>
        <span style="color:#888">CC(C)Cc1ccc(cc1)</span><span style="color:#3eb89a">[C@H]</span><span style="color:#888">(C)C(=O)O</span>
      </div>
    </div>""", unsafe_allow_html=True)

    st.markdown("""<div class="card">
      <div class="card-title">R/S Configuration Rules</div>
      <div class="step-row">
        <span class="step-tag" style="color:#e05c4a">Step 1</span>
        <span>Identify chiral carbon C* — bonded to 4 different groups</span>
      </div>
      <div class="step-row">
        <span class="step-tag" style="color:#c9a84c">Step 2</span>
        <span>Assign CIP priority by atomic number: –COOH &gt; –Ar &gt; –CH₃ &gt; –H</span>
      </div>
      <div class="step-row">
        <span class="step-tag" style="color:#3eb89a">Step 3</span>
        <span>Orient so lowest priority (H) points <b>away</b> from viewer</span>
      </div>
      <div class="step-row">
        <span class="step-tag" style="color:#6b6b7a">Step 4</span>
        <span>Trace 1→2→3: <b>clockwise = R</b>, anticlockwise = S</span>
      </div>
    </div>""", unsafe_allow_html=True)

    st.markdown("""<div class="card">
      <div class="card-title">Priority Order at C*</div>
      <table class="ptable">
        <tr><th>Priority</th><th>Group</th><th>Why</th></tr>
        <tr>
          <td><span class="badge badge-r">1st</span></td>
          <td>–COOH</td>
          <td style="color:#6b6b7a;font-size:.78rem">O directly bonded (Z=8)</td>
        </tr>
        <tr>
          <td><span class="badge badge-g">2nd</span></td>
          <td>–C₆H₄– (aryl)</td>
          <td style="color:#6b6b7a;font-size:.78rem">3×C at first shell (Z=6)</td>
        </tr>
        <tr>
          <td><span class="badge badge-s">3rd</span></td>
          <td>–CH₃</td>
          <td style="color:#6b6b7a;font-size:.78rem">1×C, fewer neighbours</td>
        </tr>
        <tr>
          <td><span style="font-family:'IBM Plex Mono',monospace;font-size:.68rem;color:#6b6b7a">4th</span></td>
          <td>–H</td>
          <td style="color:#6b6b7a;font-size:.78rem">lowest Z=1</td>
        </tr>
      </table>
    </div>""", unsafe_allow_html=True)

with right_col:
    tab2d, tab3d = st.tabs(["⬡  2D Structural", "◉  3D Isometric"])

    with tab2d:
        en2 = st.radio("Enantiomer", ["R", "S", "Both"],
                       horizontal=True, key="en2d")
        if en2 == "Both":
            ra, rb = st.columns(2)
            with ra:
                st.markdown(draw_2d("R"), unsafe_allow_html=True)
                st.markdown('<div style="text-align:center;margin-top:.4rem">'
                            '<span class="badge badge-r">(R) Inactive in vivo</span></div>',
                            unsafe_allow_html=True)
            with rb:
                st.markdown(draw_2d("S"), unsafe_allow_html=True)
                st.markdown('<div style="text-align:center;margin-top:.4rem">'
                            '<span class="badge badge-s">(S) Active · COX inhibitor</span></div>',
                            unsafe_allow_html=True)
        else:
            st.markdown(draw_2d(en2), unsafe_allow_html=True)
            if en2 == "R":
                st.markdown('<div style="text-align:center;margin-top:.5rem">'
                            '<span class="badge badge-r">(R) · Inactive — racemised in vivo to S</span></div>',
                            unsafe_allow_html=True)
            else:
                st.markdown('<div style="text-align:center;margin-top:.5rem">'
                            '<span class="badge badge-s">(S) · Active — inhibits COX-1 &amp; COX-2</span></div>',
                            unsafe_allow_html=True)

    with tab3d:
        en3 = st.radio("Enantiomer", ["R", "S", "Both"],
                       horizontal=True, key="en3d")
        if en3 == "Both":
            ra, rb = st.columns(2)
            with ra:
                st.markdown(draw_3d("R"), unsafe_allow_html=True)
            with rb:
                st.markdown(draw_3d("S"), unsafe_allow_html=True)
        else:
            st.markdown(draw_3d(en3), unsafe_allow_html=True)

# ── Stereoisomer explainer ──────────────────────────────────────────────
st.markdown("---")
st.markdown('<p style="font-family:\'Playfair Display\',serif;font-size:1.35rem;'
            'font-weight:700;color:#e8e6e0;margin-bottom:.8rem">'
            'Stereoisomer Count &amp; Pharmacology</p>',
            unsafe_allow_html=True)

e1, e2, e3 = st.columns(3)
with e1:
    st.markdown("""<div class="card">
      <div class="card-title" style="font-size:1rem">2ⁿ Rule</div>
      <p style="font-size:.85rem;color:#b0aca4">Max stereoisomers = <b>2ⁿ</b>, where <i>n</i> = chiral centres.</p>
      <p style="font-size:1.7rem;font-family:'Playfair Display',serif;color:#e05c4a;margin:.4rem 0">2¹ = 2</p>
      <p style="font-size:.82rem;color:#6b6b7a">One enantiomeric pair — (R) and (S). No diastereomers, no meso forms.</p>
    </div>""", unsafe_allow_html=True)

with e2:
    st.markdown("""<div class="card">
      <div class="card-title" style="font-size:1rem">(R)-Ibuprofen</div>
      <span class="badge badge-r">CIP: R · clockwise</span>
      <p style="font-size:.82rem;margin-top:.7rem;color:#b0aca4">Priorities 1→2→3 trace <b>clockwise</b> with H away.</p>
      <p style="font-size:.82rem;margin-top:.4rem;color:#b0aca4">Biologically <b>inactive</b>, but α-methylacyl-CoA racemase converts it to active S form <i>in vivo</i>.</p>
      <p class="note">Optical rotation: dextrorotatory (+)</p>
    </div>""", unsafe_allow_html=True)

with e3:
    st.markdown("""<div class="card">
      <div class="card-title" style="font-size:1rem">(S)-Ibuprofen</div>
      <span class="badge badge-s">CIP: S · anticlockwise</span>
      <p style="font-size:.82rem;margin-top:.7rem;color:#b0aca4">Priorities 1→2→3 trace <b>anticlockwise</b> with H away.</p>
      <p style="font-size:.82rem;margin-top:.4rem;color:#b0aca4">Pharmacologically <b>active</b> — inhibits COX-1 and COX-2, reducing prostaglandin synthesis.</p>
      <p class="note">Optical rotation: laevorotatory (−)</p>
    </div>""", unsafe_allow_html=True)

# footer
st.markdown("""
<div class="footer-strip">
  <div><div class="footer-item-label">Formula</div>
       <div class="footer-item-val">C₁₃H₁₈O₂</div></div>
  <div><div class="footer-item-label">MW</div>
       <div class="footer-item-val">206.28 g/mol</div></div>
  <div><div class="footer-item-label">CAS (racemate)</div>
       <div class="footer-item-val" style="color:#c9a84c">15687-27-1</div></div>
  <div><div class="footer-item-label">Drug class</div>
       <div class="footer-item-val">NSAID · Propionic acid</div></div>
  <div><div class="footer-item-label">Optical rotation</div>
       <div class="footer-item-val">(R): + &nbsp;|&nbsp; (S): −</div></div>
  <div><div class="footer-item-label">Market form</div>
       <div class="footer-item-val">Racemic (50:50 R:S)</div></div>
</div>
<p class="note" style="text-align:center;margin-top:.6rem">
  All structures rendered in pure SVG — no RDKit, no external APIs or links.
</p>
""", unsafe_allow_html=True)
