"""Drawing primitives shared by the separations, the assembly drawing and the customer proof."""
import math
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from geom import bulge_poly

pdfmetrics.registerFont(TTFont("Sans", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("Sans-B", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Cond", "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed.ttf"))

RED = (0.85, 0.0, 0.1)
GREEN = (0.0, 0.55, 0.2)
BLUE = (0.1, 0.35, 0.8)
GREY = (0.45, 0.45, 0.45)
BLACK = (0, 0, 0)


class View:
    """Maps part millimetres to page points: page = origin + s * part."""
    def __init__(self, c, ox, oy, s=1.0):
        self.c, self.ox, self.oy, self.s = c, ox, oy, s

    def P(self, x, y):
        return (self.ox + x * self.s) * mm, (self.oy + y * self.s) * mm

    def poly(self, pts, closed=True, stroke=BLACK, width=0.5, fill=None, dash=None):
        c = self.c
        c.saveState()
        c.setStrokeColorRGB(*stroke)
        c.setLineWidth(width)
        if dash:
            c.setDash(*dash)
        p = c.beginPath()
        x, y = self.P(*pts[0])
        p.moveTo(x, y)
        for q in pts[1:]:
            p.lineTo(*self.P(*q))
        if closed:
            p.close()
        if fill is not None:
            c.setFillColorRGB(*fill)
            c.drawPath(p, stroke=1 if stroke is not None else 0, fill=1)
        else:
            c.drawPath(p, stroke=1, fill=0)
        c.restoreState()

    def bpoly(self, verts, **kw):
        self.poly(bulge_poly(verts), closed=True, **kw)

    def circle(self, cxy, r, stroke=BLACK, width=0.5, fill=None, dash=None):
        c = self.c
        c.saveState()
        if stroke is not None:
            c.setStrokeColorRGB(*stroke)
        c.setLineWidth(width)
        if dash:
            c.setDash(*dash)
        x, y = self.P(*cxy)
        if fill is not None:
            c.setFillColorRGB(*fill)
        c.circle(x, y, r * self.s * mm, stroke=1 if stroke is not None else 0, fill=1 if fill is not None else 0)
        c.restoreState()

    def line(self, a, b, stroke=BLACK, width=0.3, dash=None):
        c = self.c
        c.saveState()
        c.setStrokeColorRGB(*stroke)
        c.setLineWidth(width)
        if dash:
            c.setDash(*dash)
        c.line(*self.P(*a), *self.P(*b))
        c.restoreState()

    def rect(self, x, y, w, h, **kw):
        self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], **kw)

    def shape(self, geom, stroke=RED, width=0.5, fill=None, dash=None):
        polys = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
        for g in polys:
            self.poly(list(g.exterior.coords), stroke=stroke, width=width, fill=fill, dash=dash)
            for hole in g.interiors:
                self.poly(list(hole.coords), stroke=stroke, width=width, dash=dash)

    def text(self, x, y, s, size=7, font="Sans", color=BLACK, anchor="l", rot=0):
        c = self.c
        c.saveState()
        c.setFillColorRGB(*color)
        c.setFont(font, size)
        px, py = self.P(x, y)
        c.translate(px, py)
        if rot:
            c.rotate(rot)
        if anchor == "c":
            c.drawCentredString(0, 0, s)
        elif anchor == "r":
            c.drawRightString(0, 0, s)
        else:
            c.drawString(0, 0, s)
        c.restoreState()

    # ---------------- dimensions ----------------
    def _arrow(self, tip, ang, size=1.6):
        c = self.c
        x, y = self.P(*tip)
        a1, a2 = ang + math.radians(160), ang - math.radians(160)
        sz = size * mm
        p = c.beginPath()
        p.moveTo(x, y)
        p.lineTo(x + sz * math.cos(a1), y + sz * math.sin(a1))
        p.lineTo(x + sz * math.cos(a2), y + sz * math.sin(a2))
        p.close()
        c.saveState()
        c.setFillColorRGB(*BLUE)
        c.setStrokeColorRGB(*BLUE)
        c.drawPath(p, fill=1, stroke=0)
        c.restoreState()

    def dim_h(self, x0, x1, y, at, label, size=6.5):
        """Horizontal dimension between part x0..x1, extension lines from part y to dimension line at `at`."""
        self.line((x0, y), (x0, at + (1.5 / self.s if at > y else -1.5 / self.s)), stroke=BLUE, width=0.2)
        self.line((x1, y), (x1, at + (1.5 / self.s if at > y else -1.5 / self.s)), stroke=BLUE, width=0.2)
        self.line((x0, at), (x1, at), stroke=BLUE, width=0.25)
        self._arrow((x0, at), math.pi)
        self._arrow((x1, at), 0)
        self.text((x0 + x1) / 2, at + 0.8 / self.s, label, size=size, color=BLUE, anchor="c", font="Cond")

    def dim_v(self, y0, y1, x, at, label, size=6.5):
        self.line((x, y0), (at + (1.5 / self.s if at > x else -1.5 / self.s), y0), stroke=BLUE, width=0.2)
        self.line((x, y1), (at + (1.5 / self.s if at > x else -1.5 / self.s), y1), stroke=BLUE, width=0.2)
        self.line((at, y0), (at, y1), stroke=BLUE, width=0.25)
        self._arrow((at, y0), -math.pi / 2)
        self._arrow((at, y1), math.pi / 2)
        self.text(at - 0.8 / self.s, (y0 + y1) / 2, label, size=size, color=BLUE, anchor="c", font="Cond", rot=90)

    def leader(self, frm, to, label, size=6.5, color=BLUE, anchor="l"):
        self.line(frm, to, stroke=color, width=0.25)
        self.c.saveState()
        self.c.setFillColorRGB(*color)
        x, y = self.P(*frm)
        self.c.circle(x, y, 0.5 * mm, stroke=0, fill=1)
        self.c.restoreState()
        self.text(to[0] + (0.8 / self.s if anchor == "l" else -0.8 / self.s), to[1] - 0.8 / self.s, label,
                  size=size, color=color, anchor=anchor, font="Cond")


def wordmark_paths(c, wm, x, y, width_mm, fill=BLACK):
    """Draw the traced wordmark with its left-bottom at page mm (x, y), width width_mm."""
    X0, Y0, X1, Y1 = wm["bbox"]
    s = width_mm / (X1 - X0)
    def P(px, py):  # bitmap y down -> page y up
        return (x + (px - X0) * s) * mm, (y + (Y1 - py) * s) * mm
    p = c.beginPath()
    for cv in wm["curves"]:
        p.moveTo(*P(*cv["start"]))
        for g in cv["segs"]:
            if g[0] == "L":
                p.lineTo(*P(*g[1]))
                p.lineTo(*P(*g[2]))
            else:
                p.curveTo(*P(*g[1]), *P(*g[2]), *P(*g[3]))
        p.close()
    c.saveState()
    c.setFillColorRGB(*fill)
    c.drawPath(p, stroke=0, fill=1, fillMode=0)  # even-odd
    c.restoreState()
    return (X1 - X0) * s, (Y1 - Y0) * s
