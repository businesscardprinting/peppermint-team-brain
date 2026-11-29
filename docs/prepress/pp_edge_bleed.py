# pp_edge_bleed.py · vector edge-stretch bleed for a one-page plate PDF (Orders Autopilot run 272, 19 Oct 2026)
# Use when order.publish_print_package refuses a plate with NO_BLEED ("art stops at the cut") and the
# page already has bleed space (MediaBox > TrimBox) but the art ends at the trim.
# What it does: draws the original page once as a Form XObject clipped to the TrimBox (pixel-identical
# inside the trim), and fills each bleed strip + corner with the 0.5 pt strip just inside that trim edge,
# stretched outward. Every stroke/flood that reaches the trim continues to the sheet edge. Vectors stay
# vectors; images stay as they were. Strips tuck 0.25 pt under the trim art so no seam can show at the cut
# (poppler may still draw an anti-alias hairline at the trim on screen; pdfium and RIPs do not).
# Check after: render both at 300 dpi and diff inside the trim (must be 0).
# Usage: python3 -I pp_edge_bleed.py in.pdf out.pdf   (first used: PP-2026-0840 FRONT_2-SPOT-UV + BACK_1-CMYK v02)
import sys
from pikepdf import Pdf, Name, Dictionary, Array

src, dst = sys.argv[1], sys.argv[2]
pdf = Pdf.open(src)
page = pdf.pages[0]
mb = [float(x) for x in page.MediaBox]
x0, y0, x1, y1 = [float(x) for x in page.TrimBox]
W, H = mb[2], mb[3]
c = page.obj.get('/Contents')
data = b'\n'.join(x.read_bytes() for x in c) if isinstance(c, Array) else c.read_bytes()
form = pdf.make_stream(data)
form.Type = Name.XObject; form.Subtype = Name.Form; form.BBox = Array(mb)
form.Resources = page.obj.get('/Resources')
page.obj.Resources = Dictionary(XObject=Dictionary(Fm0=form))
ops = []
def draw(clip, mat):
    cx0, cy0, cx1, cy1 = clip
    ops.append(f"q {cx0} {cy0} {cx1-cx0} {cy1-cy0} re W n {' '.join(str(v) for v in mat)} cm /Fm0 Do Q")
bleed = max(x0 - mb[0], y0 - mb[1], W - x1, H - y1)
k = bleed / 0.5
e = 0.25
L = (-k, 0, 0, 1, x0*(1+k), 0); R = (-k, 0, 0, 1, x1*(1+k), 0)
B = (1, 0, 0, -k, 0, y0*(1+k)); T = (1, 0, 0, -k, 0, y1*(1+k))
draw((mb[0], y0, x0+e, y1), L); draw((x1-e, y0, W, y1), R); draw((x0, mb[1], x1, y0+e), B); draw((x0, y1-e, x1, H), T)
draw((mb[0], mb[1], x0+e, y0+e), (-k, 0, 0, -k, x0*(1+k), y0*(1+k))); draw((x1-e, mb[1], W, y0+e), (-k, 0, 0, -k, x1*(1+k), y0*(1+k)))
draw((mb[0], y1-e, x0+e, H), (-k, 0, 0, -k, x0*(1+k), y1*(1+k))); draw((x1-e, y1-e, W, H), (-k, 0, 0, -k, x1*(1+k), y1*(1+k)))
draw((x0, y0, x1, y1), (1, 0, 0, 1, 0, 0))  # trim art last, on top
page.Contents = pdf.make_stream("\n".join(ops).encode())
page.BleedBox = Array(mb)
pdf.save(dst)
print('ok', dst)
