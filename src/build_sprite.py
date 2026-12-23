#!/usr/bin/env python3
"""Black-and-white hand-inked icon sprite for the seafood platter page.
Original drawings: loose ink outlines with a small deterministic wobble.
Output: sprite.svgfrag (symbols) and sheet.html (contact sheet)."""
import math, random, re

INK = "#111111"
_seed = [0]

def jit(d, amp, seed):
    r = random.Random(seed)
    return re.sub(r'-?\d+\.?\d*', lambda m: f"{float(m.group()) + (r.random() - .5) * 2 * amp:.1f}", d)

def nxt():
    _seed[0] += 1
    return _seed[0]

def P(d, fill="#fff", w=2.8, amp=.6, second=True):
    """Closed or open shape: white fill, thick wobbly outline, optional thin second pass (brush feel)."""
    s0 = nxt()
    s = f'<path d="{jit(d, amp, s0)}" fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    if second:
        s += f'<path d="{jit(d, amp * 1.4, s0 + 977)}" fill="none" stroke="{INK}" stroke-width="{w * .4:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    return s

def L(d, w=2.2, amp=.5):
    return f'<path d="{jit(d, amp, nxt())}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

def tube(d, outer, inner, dash=None, amp=.6):
    dj = jit(d, amp, nxt())
    s = f'<path d="{dj}" fill="none" stroke="{INK}" stroke-width="{outer}" stroke-linecap="round" stroke-linejoin="round"/>'
    s += f'<path d="{dj}" fill="none" stroke="#fff" stroke-width="{inner}" stroke-linecap="round" stroke-linejoin="round"/>'
    if dash:
        s += f'<path d="{dj}" fill="none" stroke="{INK}" stroke-width="{inner}" stroke-dasharray="{dash}"/>'
    return s

def dot(x, y, r=1.7):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .9:.2f}" fill="{INK}"/>'

def ell(cx, cy, rx, ry, rot=0):
    k = .5523
    pts = [(rx, 0), (rx, k * ry), (k * rx, ry), (0, ry), (-k * rx, ry), (-rx, k * ry), (-rx, 0),
           (-rx, -k * ry), (-k * rx, -ry), (0, -ry), (k * rx, -ry), (rx, -k * ry), (rx, 0)]
    a = math.radians(rot)
    ca, sa = math.cos(a), math.sin(a)
    q = [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]
    f = lambda p: f"{p[0]:.1f} {p[1]:.1f}"
    d = f"M{f(q[0])} "
    for i in range(1, 13, 3):
        d += f"C{f(q[i])} {f(q[i+1])} {f(q[i+2])} "
    return d + "Z"

def rrect(cx, cy, w, h, r):
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    k = r * .45
    f = lambda a, b: f"{a:.1f} {b:.1f}"
    return (f"M{f(x0 + r, y0)} L{f(x1 - r, y0)} C{f(x1 - k, y0)} {f(x1, y0 + k)} {f(x1, y0 + r)} "
            f"L{f(x1, y1 - r)} C{f(x1, y1 - k)} {f(x1 - k, y1)} {f(x1 - r, y1)} "
            f"L{f(x0 + r, y1)} C{f(x0 + k, y1)} {f(x0, y1 - k)} {f(x0, y1 - r)} "
            f"L{f(x0, y0 + r)} C{f(x0, y0 + k)} {f(x0 + k, y0)} {f(x0 + r, y0)} Z")

def mirror(d):
    """Mirror an absolute path around x=32 (x -> 64 - x). Works for M/L/C with x,y pairs."""
    toks = re.findall(r'[MLCZ]|-?\d+\.?\d*', d)
    out, i, nums = [], 0, []
    for t in toks:
        if t in "MLCZ":
            out.append(t)
            nums = []
        else:
            nums.append(float(t))
            if len(nums) % 2 == 1:
                out.append(f"{64 - float(t):.1f}")
            else:
                out.append(f"{float(t):.1f}")
    s = ""
    for t in out:
        s += (t + " ") if t not in "MLCZ" else t
    return s.strip()

sym = {}

# ------------------------------------------------------------- Huîtres
sym["huitres"] = "".join([
    P("M32 4 C38 4 42 9 45 16 C50 25 57 33 55 44 C53 55 43 61 31 60 C18 59 8 53 9 42 C10 33 18 27 22 18 C25 11 27 4 32 4 Z", w=3.2),
    L("M13 46 C16 54 25 58.5 33 59", 1.8), L("M50 44 C48 52 42 57 35 59", 1.8), L("M21 22 C18 29 13 33 12 40", 1.8),
    L("M36 8 L38 12 M44 20 L41 22 M52 36 L48 36 M52 48 L48 46", 1.6),
    P("M32 11 C36 11 39 15 41 21 C45 28 49 35 48 43 C46 51 40 54 31 53.5 C22 53 15.5 48.5 16 42 C17 36 22 31 25 24 C27 17 28 11 32 11 Z", w=1.9, second=False),
    P("M31 21 C37 21 42 29 43 37 C44 45 38 49.5 31 48.5 C24 47.5 20 43.5 21 37.5 C22 30 26 21 31 21 Z", w=2.3),
    L("M24 40 C25 45 29 47 33 47", 2.2), L("M28 30 C30 28 33 28 35 30", 1.6), L("M27 36 C30 34 34 34 37 36", 1.6),
])

# ------------------------------------------------------------- Crevettes
shrimp = "M38 15 C53 17 58 35 47 45 C39 52 27 51 21 43"
sym["crevettes"] = "".join([
    L("M45 11 C50 4 56 3 61 6", 1.6), L("M49 15 C55 12 60 15 61 21", 1.6),
    P("M22 42 C16 40 11 35 9 29 C15 29 20 32 24 37 Z", w=2.2),
    P("M22 44 C15 47 10 46 6 43 C11 40 16 39 21 40 Z", w=2.2),
    P("M24 47 C21 53 17 56 12 56 C13 51 16 47 21 45 Z", w=2.2),
    tube(shrimp, 13.5, 9.5, "1.5 5.6"),
    P("M40 7 L51 12 L43 18 Z", w=2.2), dot(42.5, 15, 1.8),
    L("M32 52 L30 58 M39 50 L39 57 M46 46 L50 52", 1.9),
])

# ------------------------------------------------------------- Langoustines
sym["langoustines"] = "".join([
    L("M36 12 C34 6 36 3 40 1.5", 1.5), L("M40 13 C43 7 46 5 50 4.5", 1.5),
    tube("M33 17 C27 14 21 12 14 10", 7.5, 4.2), L("M14 10 L8 6.5 M14 10 L8.5 13.5", 2),
    tube("M42 17 C47 14 52 12 56 10.5", 7.5, 4.2), L("M56 10.5 L60.5 6.5 M56 10.5 L60.5 14.5", 2),
    tube("M38 24 C40 34 35 43 27 51", 15, 11, "1.6 4.9"),
    P(ell(37, 19, 7.5, 9.5), w=2.6),
    dot(34.2, 15.5, 1.5), dot(40.5, 15.5, 1.5),
    P("M22 50 C17 53 16 58 19 61 L25 56 L27 61.5 C32 60 32 54 29 50 Z", w=2.2),
])

# ------------------------------------------------------------- Demi-homard
sym["homard"] = "".join([
    L("M28 18 C24 11 18 7 10 6 M36 18 C40 11 46 7 54 6", 1.6),
    L("M24 31 L16 34 M24 36 L15 40 M40 31 L48 34 M40 36 L49 40", 2),
    tube("M26 27 L16 24", 8, 4.5), tube("M38 27 L48 24", 8, 4.5),
    P(ell(11.5, 15, 8, 11.5, -18), w=2.5), L("M8.5 5 L11.5 15", 2), L("M6 14 L9 15 M7 19 L10 19", 1.4),
    P(ell(52.5, 15, 8, 11.5, 18), w=2.5), L("M55.5 5 L52.5 15", 2), L("M58 14 L55 15 M57 19 L54 19", 1.4),
    P("M25 49 L21 57 L27 60 L32 55 L37 60 L43 57 L39 49 Z", w=2.4),
    P("M24 38 L40 38 L39 43.5 L25 43.5 Z", w=2.3), P("M25 43.5 L39 43.5 L38 49.5 L26 49.5 Z", w=2.3),
    P(ell(32, 27, 9.5, 12.5), w=2.8), L("M32 17 L32 36", 1.5), L("M27 25 L30 26 M37 25 L34 26 M27 31 L30 31 M37 31 L34 31", 1.3),
    dot(28.5, 16.5, 1.6), dot(35.5, 16.5, 1.6),
])

# ------------------------------------------------------------- Langouste (longues antennes, pas de pinces)
leg_l = "M22 26 L10 22 L6 29 M22 30 L9 33 L7 40 M22 34 L12 41 L10 48 M23 38 L15 46 L14 54"
sym["langouste"] = "".join([
    L(leg_l, 2), L(mirror(leg_l), 2),
    L("M27 20 C20 12 12 8 4 3", 3.2), L("M37 20 C44 12 52 8 60 3", 3.2),
    L("M29 17 C27 10 28 5 26 1", 2), L("M35 17 C37 10 36 5 38 1", 2),
    P("M26 41 L38 41 L37 46 L27 46 Z", w=2.3), P("M27 46 L37 46 L36.5 51 L27.5 51 Z", w=2.3), P("M27.5 51 L36.5 51 L36 55 L28 55 Z", w=2.3),
    P("M28 55 L22 62 L29 62.5 L32 58 L35 62.5 L42 62 L36 55 Z", w=2.3),
    P(ell(32, 29, 10.5, 13.5), w=2.9),
    P("M27 18 L25 11 L30 16 Z", w=1.8), P("M37 18 L39 11 L34 16 Z", w=1.8),
    dot(29, 24), dot(35, 24), dot(32, 30), dot(28, 35), dot(36, 35), dot(32, 21, 1.4),
])

# ------------------------------------------------------------- Crabe
legs = [(14, 36, 5, 33, 3, 41), (14, 42, 5, 42, 5, 50), (17, 47, 10, 52, 10, 59)]
def crab_legs(side):
    s = ""
    for (x0, y0, x1, y1, x2, y2) in legs:
        if side == "R":
            x0, x1, x2 = 64 - x0, 64 - x1, 64 - x2
        s += tube(f"M{x0} {y0} L{x1} {y1} L{x2} {y2}", 5.4, 2.6)
    return s
def crab_claw(side):
    X = (lambda x: x) if side == "L" else (lambda x: 64 - x)
    rot = -24 if side == "L" else 24
    return (tube(f"M{X(21)} 32 L{X(13)} 22", 8, 4.5) + P(ell(X(11), 14, 7.8, 10, rot), w=2.6) + L(f"M{X(8)} 5 L{X(11.5)} 14", 2))
sym["crabe"] = "".join([
    crab_legs("L"), crab_legs("R"), crab_claw("L"), crab_claw("R"),
    f'<path d="{jit(ell(32, 39, 24.5, 18), .5, nxt())}" fill="#fff" stroke="{INK}" stroke-width="5" stroke-dasharray="3.2 2.6" stroke-linecap="round"/>',
    P(ell(32, 39, 22, 16), w=3),
    L("M18 36 C22 30 28 29 32 29 C36 29 42 30 46 36", 1.8), L("M22 47 C27 50 37 50 42 47", 1.8),
    L("M26 38 C29 36 31 40 34 38 C36 37 38 38 40 37", 1.6), L("M24 42 C27 40 29 43 32 42", 1.4),
    L("M28 24 L27 20 M36 24 L37 20", 2), dot(27, 19.5, 2), dot(37, 19.5, 2),
])

# ------------------------------------------------------------- Tataki de thon (tranches saisies : bord épais)
def slice_tataki(angle, k):
    inner = L(f"M{29 + k} 18 L{35 + k} 20 M{28 + k} 25 L{36 + k} 26 M{29 + k} 33 L{35 + k} 34", 1.3)
    return (f'<g transform="rotate({angle} 32 62)">' + P(rrect(32, 32, 15, 38, 5), w=3.8) +
            P(rrect(32, 32, 8.5, 31, 3), w=1.2, second=False, fill="none") + inner + dot(30.5 + k * .3, 22, 1.1) + dot(34, 30, 1.1) + dot(31, 38, 1.1) + '</g>')
sym["tataki"] = "".join([slice_tataki(a, k) for a, k in [(-30, 0), (-11, 1), (9, -1), (28, 0)]]) + L("M8 60 C16 57 24 61 32 59 C40 57 48 61 56 58", 1.8)

# ------------------------------------------------------------- Sashimis de saumon
def slice_sashimi(cx, cy, rot):
    return (f'<g transform="translate({cx} {cy}) rotate({rot})">' + P(rrect(0, 0, 38, 15, 6), w=2.6) +
            L("M-14 3 C-10 -3 -6 3 -2 -3", 1.5) + L("M-5 5 C-1 -1 3 5 7 -1", 1.5) + L("M5 5 C8 1 11 5 15 0", 1.5) + '</g>')
sym["sashimi"] = "".join([
    slice_sashimi(28, 14, -6), slice_sashimi(33, 28, 5), slice_sashimi(28, 42, -4),
    P("M44 52 C42 47 47 44 51 46 C56 45 60 49 57 53 C58 58 52 60 49 58 C45 60 41 56 44 52 Z", w=2.2),
    L("M47 51 C49 49 52 49 54 51", 1.2),
    P("M50 12 C47 6 53 2 58 4 C60 9 56 14 50 12 Z", w=2), L("M52 10 L57 6", 1.3),
])

# ------------------------------------------------------------- Ceviche de sériole (coupe, dés de poisson, citron vert, herbes)
def cube(cx, cy, rot):
    return (f'<g transform="rotate({rot} {cx} {cy})">' + P(rrect(cx, cy, 8.5, 8.5, 2), w=2, second=False) +
            L(f"M{cx - 2} {cy - 1} L{cx + 2} {cy - 2.5} M{cx - 2.5} {cy + 2} L{cx + 1.5} {cy + 1}", 1) + '</g>')
cubes = "".join(cube(x, y, r) for x, y, r in [(24, 15, -12), (33, 11, 8), (41, 15, -6), (18, 22, 10), (27, 22, -8), (36, 21, 14), (45, 22, -10), (22, 28, 6), (32, 28, -12), (42, 28, 8)])
sym["ceviche"] = "".join([
    P("M8 28 C8 44 20 50 32 50 C44 50 56 44 56 28 Z", w=3),
    L("M13 38 C20 43 44 43 51 38", 1.6), dot(26, 46, 1), dot(38, 47, 1), dot(21, 41, .9),
    L("M32 50 L32 57", 3.2), P(ell(32, 59, 13, 3.2), w=2.4),
    P(ell(32, 28, 24, 5.5), w=2.6),
    cubes,
    f'<path d="{jit("M20 17 C18 11 22 8 26 9 C26 13 24 17 20 17 Z", .4, nxt())}" fill="{INK}"/>',
    f'<path d="{jit("M38 11 C37 6 42 4 46 6 C45 10 42 12 38 11 Z", .4, nxt())}" fill="{INK}"/>',
    L("M26 18 C29 14 32 15 33 19", 1.8), L("M38 25 C41 21 44 22 46 26", 1.8),
    L("M8 28 C14 35 50 35 56 28", 2.6),
    P("M44 27 C44 16 62 16 62 27 Z", w=2.3), L("M53 27 L47 20 M53 27 L53 18 M53 27 L59 20", 1.3),
])

# ------------------------------------------------------------- Caviar (boîte ouverte, perles, cuillère)
pearls = ""
r = random.Random(4)
y = 36.0
row = 0
while y < 46:
    x = 17.0 + (2.7 if row % 2 else 0)
    while x < 47:
        if ((x - 32) / 17.5) ** 2 + ((y - 40.5) / 6.5) ** 2 < 1:
            solid = r.random() < .3
            pearls += (f'<ellipse cx="{x + r.random() - .5:.1f}" cy="{y + r.random() - .5:.1f}" rx="2.3" ry="2.1" '
                       f'fill="{INK if solid else "#fff"}" stroke="{INK}" stroke-width="1.2"/>')
        x += 5.4
    y += 4.4
    row += 1
sym["caviar"] = "".join([
    P(ell(44, 18, 15, 9, -22), w=2.6), P(ell(44, 18, 10.5, 5.8, -22), w=1.3, second=False),
    P("M8 40 C8 51 18 57 32 57 C46 57 56 51 56 40 Z", w=3),
    L("M14 48 C20 53 28 54 36 53", 1.6),
    P(ell(32, 40, 24, 10), w=2.8), P(ell(32, 40.5, 19, 7.5), w=1.5, second=False),
    pearls,
    L("M5 9 L21 25", 3), P(ell(24, 28, 5.4, 3.4, 40), w=2.3),
])

# ------------------------------------------------------------- Sauces (ramequins)
def ramekin(surface):
    return "".join([
        P("M11 30 L15 54 C15 58 22 59 32 59 C42 59 49 58 49 54 L53 30 Z", w=3),
        L("M20 36 L22 54 M27 38 L28 57 M37 38 L36 57 M44 36 L42 54", 1.7),
        P(ell(32, 30, 21, 6.5), w=2.6), P(ell(32, 30, 16.5, 4.4), w=1.4, second=False),
        surface,
    ])
aioli_dots = "".join(dot(x, y, 1.1) for x, y in [(24, 30), (28, 31.5), (33, 29), (37, 31.5), (41, 30), (30, 28.5), (35, 32)])
garlic = "".join([
    P("M44 22 C40 16 44 11 49 10 C54 11 57 16 54 22 C52 25 46 25 44 22 Z", w=2.3), L("M49 10 L48 5", 1.8),
    L("M49 11 C47 15 47 19 48 24", 1.3), L("M49 11 C52 15 52 19 51 24", 1.3),
])
sym["aioli"] = ramekin(aioli_dots) + garlic
mayo_swirl = "".join([
    P("M19 30 C19 21 26 16 32 15 C38 16 45 21 45 30 C40 33 24 33 19 30 Z", w=2.2),
    L("M24 28 C28 25 36 25 40 28", 1.6), L("M26 23 C29 21 35 21 38 23", 1.6), L("M32 15 L34 11", 2),
])
sym["mayo"] = ramekin(mayo_swirl)

# ------------------------------------------------------------- Citron (décor du plateau)
seg = ""
for i in range(8):
    a = 2 * math.pi * i / 8 + math.pi / 8
    seg += f"M32 32 L{32 + 17 * math.cos(a):.1f} {32 + 17 * math.sin(a):.1f} "
sym["citron"] = "".join([
    P(ell(32, 32, 26, 26), w=3), P(ell(32, 32, 20.5, 20.5), w=1.3, second=False), L(seg, 1.6), dot(32, 32, 2.2),
    dot(24, 22, 1.1), dot(41, 24, 1.1), dot(40, 41, 1.1), dot(23, 40, 1.1),
])

def sprite():
    out = ""
    for k, v in sym.items():
        out += f'<symbol id="i-{k}" viewBox="0 0 64 64">{v}</symbol>\n'
    return out

if __name__ == "__main__":
    sp = sprite()
    open("sprite.svgfrag", "w").write(sp)
    cells = ""
    for k in sym:
        cells += (f'<div style="display:inline-block;margin:8px;text-align:center;font:12px sans-serif"><svg width="170" height="170" style="background:#fff;border:1px solid #ddd">'
                  f'<use href="#i-{k}" width="170" height="170"/></svg><br>{k}<br><svg width="52" height="52" style="background:#fff"><use href="#i-{k}" width="52" height="52"/></svg></div>')
    html = f'<!doctype html><meta charset=utf-8><body style="background:#eee;margin:0"><svg width="0" height="0" style="position:absolute"><defs>{sp}</defs></svg>{cells}'
    open("sheet.html", "w").write(html)
    print("ok", len(sym), len(sp))
