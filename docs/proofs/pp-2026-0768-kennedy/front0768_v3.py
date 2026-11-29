#!/usr/bin/env python3
"""PP-2026-0768 FRONT deboss, v03 = v02 (build0768_v2.py front section, verbatim) with ONLY the Rotunda
stretched vertically from its base line. Centerlines are transformed, then re-stroked at the same
0.55 mm (so line weight is unchanged by the stretch). Everything that is not a 'rot-*' stroke is untouched.
ROT_MODE: 'none' (reproduce v02) | 'uniform' (y' = YB - s*(YB - y)) | 'piece' (columns + dome take the stretch)."""
import math, os, numpy as np
from shapely.geometry import LineString, Polygon, box
from shapely.ops import unary_union

W, H = 88.9, 50.8
BL = 25.4 / 16
CX = W / 2
L = 0.55
MINGAP = 0.50
SAFE = 3.2
CL = SAFE + L / 2 + 0.06

F_, YH, HC = 50.0, 40.88, 2.12
XP = 30.0
def P3(x, y, z): return (CX + F_ * x / z, YH + F_ * (HC - y) / z)
def z_at(xs): return F_ * XP / (CX - xs)

def build(mode='none', s=1.0):
    strokes = []; center = []
    def S(tag, pts, mirror=True): (strokes if mirror else center).append((tag, [tuple(map(float, p)) for p in pts]))
    Z1, Z2 = 42.0, z_at(17.0)
    Z3, Z4 = z_at(26.2), z_at(30.5)
    zc = z_at(CL)
    S('ground', [P3(-XP, 0, zc), P3(-XP, 0, Z4)])
    S('terrace-base', [P3(-XP, 0, Z4), (CX, P3(-XP, 0, Z4)[1])])
    pod = 1.25; ent = [12.0, 13.3, 14.6]; apex_h = 20.5
    S('np-podium', [P3(-XP, pod, Z1), P3(-XP, pod, Z2)])
    S('np-podium-end', [P3(-XP, 0, Z1), P3(-XP, pod, Z1)])
    for y in ent: S('np-ent', [P3(-XP, y, Z1), P3(-XP, y, Z2)])
    for zz in (Z1, Z2): S('np-ent-end', [P3(-XP, ent[0], zz), P3(-XP, ent[-1], zz)])
    zm = 2 / (1 / Z1 + 1 / Z2)
    APEX = P3(-XP, apex_h, zm)
    S('np-ped', [P3(-XP, ent[-1], Z1), APEX, P3(-XP, ent[-1], Z2)])
    for y in ent: S('np-side', [(CL, P3(-XP, y, Z1)[1]), P3(-XP, y, Z1)])
    S('np-ridge', [(CL, APEX[1]), APEX])
    cxs = np.linspace(9.75, 16.25, 4)
    for c in cxs:
        z = z_at(c); yb = P3(-XP, pod, z)[1]; yt = P3(-XP, ent[0], z)[1]
        hw = 0.55
        S('np-col', [(c - hw, yb), (c - hw, yt)]); S('np-col', [(c + hw, yb), (c + hw, yt)])
        S('np-cap', [(c - hw, yt + 1.1), (c + hw, yt + 1.1)])
    cy = [7.3, 9.2]
    for y in cy: S('nc-roof', [P3(-XP, y, z_at(CL)), P3(-XP, y, z_at(9.75 - 0.55))])
    for z in (37.6, 39.8):
        xs = P3(-XP, 0, z)[0]
        if xs > CL + 0.3: S('nc-col', [P3(-XP, 0, z), P3(-XP, cy[0], z)])
    for y in cy: S('mc-roof', [P3(-XP, y, z_at(16.25 + 0.55)), P3(-XP, y, z_at(26.75))])
    last = 17.0; z = Z2 + 1.6
    while z < Z3 - 0.8:
        xs = P3(-XP, 0, z)[0]
        if xs - last >= 1.25 and xs <= 26.2 - 1.25:
            S('mc-col', [P3(-XP, 0, z), P3(-XP, cy[0], z)]); last = xs
        z += 2.6
    ent2 = [12.0, 14.6]
    for y in ent2: S('sp-ent', [P3(-XP, y, Z3), P3(-XP, y, Z4)])
    for zz in (Z3, Z4): S('sp-ent-end', [P3(-XP, ent2[0], zz), P3(-XP, ent2[-1], zz)])
    zm2 = 2 / (1 / Z3 + 1 / Z4)
    APEX2 = P3(-XP, apex_h, zm2)
    S('sp-ped', [P3(-XP, ent2[-1], Z3), APEX2, P3(-XP, ent2[-1], Z4)])
    for c in np.linspace(26.75, 29.95, 4):
        z = z_at(c); S('sp-col', [P3(-XP, 0, z), P3(-XP, ent2[0], z)])
    xl = 22.6
    for y in ent2: S('sp-side', [(xl, P3(-XP, y, Z3)[1]), P3(-XP, y, Z3)])
    S('sp-ridge', [(xl + 2.2, APEX2[1]), APEX2])
    S('sp-gable', [(xl, P3(-XP, ent2[-1], Z3)[1]), (xl + 2.2, APEX2[1])])
    S('sp-end', [(xl, P3(-XP, ent2[0], Z3)[1]), (xl, P3(-XP, ent2[-1], Z3)[1])])
    yb_base = P3(-XP, 0, Z4)[1]
    RT, RB = 38.75, 39.95
    DR = 6.6
    S('bal-rail', [(30.5, RT), (CX - DR, RT)]); S('bal-rail', [(30.5, RB), (CX - DR, RB)])
    x = 31.55
    while x < CX - DR - 0.9:
        S('bal', [(x, RT), (x, RB)]); x += 1.2
    zl0 = F_ * HC / (43.05 - YH); zl1 = F_ * HC / (H - SAFE - L / 2 - 0.1 - YH)
    S('lawn', [P3(-9.2, 0, zl0), P3(-9.2, 0, zl1)])

    # ---- Rotunda (v02 geometry, verbatim)
    def arc(cx, cy, rx, ry, a0, a1, n=60):
        return [(cx + rx * math.cos(t), cy - ry * math.sin(t)) for t in np.linspace(a0, a1, n)]
    rot_s, rot_c = [], []
    def R(tag, pts, mirror=True): (rot_s if mirror else rot_c).append((tag, [tuple(map(float, p)) for p in pts]))
    DT = 32.6
    R('rot-drum', [(CX - DR, DT), (CX - DR, RT)])
    PB, PAPX, PHW = 34.0, 31.45, 5.05
    t = (DT - PAPX) / (PB - PAPX)
    R('rot-drumtop', [(CX - DR, DT), (CX - PHW * t, DT)])
    RX, RY = 6.2, 4.2
    xo = 1.8
    a_o = math.acos(xo / RX)
    R('rot-dome', arc(CX, DT, RX, RY, math.pi, math.pi - a_o + 0.0001, 50))
    yo = DT - RY * math.sin(a_o)
    R('rot-oculus', [(CX - xo, yo), (CX + xo, yo)], False)
    R('rot-oculus', arc(CX, yo, xo, 1.15, math.pi, 0, 40), False)
    ring_y = 30.25
    xr = RX * math.sqrt(1 - ((DT - ring_y) / RY) ** 2)
    R('rot-ring', [(CX + u, ring_y - 0.22 * (1 - (u / xr) ** 2)) for u in np.linspace(-xr + 2.0, xr - 2.0, 30)], False)
    R('rot-ped', [(CX - PHW, PB), (CX, PAPX), (CX + PHW, PB)], False)
    R('rot-ent', [(CX - PHW, PB), (CX + PHW, PB)], False)
    R('rot-ent', [(CX - PHW + 0.2, PB + 1.3), (CX + PHW - 0.2, PB + 1.3)], False)
    R('rot-ent-end', [(CX - PHW + 0.2, PB), (CX - PHW + 0.2, PB + 1.3)])
    FL = 39.55
    for u in (0.65, 1.95, 3.25, 4.55):
        R('rot-col', [(CX - u, PB + 1.3), (CX - u, FL)])
    R('rot-step', [(CX - 5.0, FL), (CX + 5.0, FL)], False)
    R('rot-step', [(CX - 5.45, FL + 1.15), (CX + 5.45, FL + 1.15)], False)
    R('rot-step-side', [(CX - 5.0, FL), (CX - 5.9, yb_base)])

    YB = yb_base
    if mode == 'uniform':
        fy = lambda y: YB - s * (YB - y)
    elif mode == 'piece':
        # knots (v02 y -> v03 y), from the base up: steps fixed, columns take most of the stretch,
        # entablature + pediment + drum translate, dome/oculus stretched.
        top = yo - 1.15
        H0 = YB - top; dH = (s - 1) * H0
        dcol = 0.62 * dH                                   # columns
        ddome = dH - dcol                                  # dome + oculus
        k = [(YB, YB), (FL, FL), (PB + 1.3, PB + 1.3 - dcol), (DT, DT - dcol), (top, top - dcol - ddome)]
        ks = sorted(k)
        xs_, ys_ = [a for a, b in ks], [b for a, b in ks]
        fy = lambda y: float(np.interp(y, xs_, ys_, left=y - (dH), right=y))
    else:
        fy = lambda y: y
    def tf(tag, pts):
        out = [(x, fy(y)) for x, y in pts]
        if tag == 'rot-drum':                   # the drum still lands on the terrace rail
            out[-1] = (out[-1][0], RT)
        if tag == 'rot-step-side':              # base never moves
            out[-1] = pts[-1]
        return out
    for tag, pts in rot_s: S(tag, tf(tag, pts))
    for tag, pts in rot_c: S(tag, tf(tag, pts), False)

    def mirror(pts): return [(W - x, y) for x, y in pts]
    FRONT = []
    for tag, pts in strokes:
        FRONT.append((tag, pts)); FRONT.append((tag, mirror(pts)))
    FRONT += center
    return FRONT, dict(YB=YB, RT=RT, DT=DT, FL=FL, PB=PB, top=yo - 1.15, fy=fy, APEX2=APEX2, APEX=APEX)

CLIPBOX = box(CL, CL, W - CL, H - CL)
def outline(strk):
    geoms = []
    for tag, pts in strk:
        ls = LineString(pts).intersection(CLIPBOX)
        if ls.is_empty: continue
        geoms.append(ls.buffer(L / 2, cap_style=1, join_style=1, quad_segs=8))
    return unary_union(geoms)

def poly_to_svg_d(g):
    polys = [g] if isinstance(g, Polygon) else list(g.geoms)
    d = []
    for p in polys:
        for ring in [p.exterior] + list(p.interiors):
            c = list(ring.coords)
            d.append('M' + 'L'.join(f'{x:.4f},{y:.4f}' for x, y in c[:-1]) + 'Z')
    return ' '.join(d)

def page(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W+2*BL:.4f}mm" height="{H+2*BL:.4f}mm" '
            f'viewBox="{-BL:.4f} {-BL:.4f} {W+2*BL:.4f} {H+2*BL:.4f}">{body}</svg>')
def plate_svg(G): return page(f'<path d="{poly_to_svg_d(G)}" fill="#000000" fill-rule="evenodd"/>')

if __name__ == '__main__':
    F2, info = build('none')
    s = plate_svg(outline(F2))
    ref = open('dl/PP-2026-0768_FRONT_2-DEBOSS-BLIND_v02.svg').read()
    print('v02 reproduced byte-identical:', s == ref, len(s), len(ref))
    print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in info.items() if k != 'fy'})
