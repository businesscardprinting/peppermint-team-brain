import sys, cv2, numpy as np, io
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib.utils import ImageReader
from PIL import Image
sys.path.insert(0,'.')
from charset import PAGES, COLS, ROWS, LABEL
W,H = letter
M = 0.45*inch                 # marker margin
MS = 0.42*inch                # marker size
GX0, GY0 = 0.55*inch, 1.05*inch   # grid origin (bottom-left)
GW, GH = W-2*GX0, H-GY0-1.25*inch
CW, CH = GW/COLS, GH/ROWS
GUIDE=(0.96,0.62,0.62)        # light red: drops out against blue/black ink
def marker(i):
    d=cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
    img=cv2.aruco.generateImageMarker(d,i,200)
    b=io.BytesIO(); Image.fromarray(img).save(b,'PNG'); b.seek(0); return ImageReader(b)
def build(path):
    c=canvas.Canvas(path,pagesize=letter); c.setTitle("Peppermint Hand: glyph template v1")
    for pi,chars in enumerate(PAGES):
        for mi,(x,y) in enumerate([(M,H-M-MS),(W-M-MS,H-M-MS),(W-M-MS,M),(M,M)]):
            c.drawImage(marker(pi*4+mi),x,y,MS,MS)
        c.setFont("Helvetica-Bold",11); c.setFillColorRGB(.1,.1,.1)
        c.drawString(M+MS+12,H-M-14,f"Peppermint Hand · template page {pi+1} of {len(PAGES)}")
        c.setFont("Helvetica",7.5); c.setFillColorRGB(.35,.35,.35)
        c.drawString(M+MS+12,H-M-27,"Same pen for every page. Sit letters on the solid line; lowercase tops touch the dashed x-line. Don't touch the box edges.")
        if pi==1: c.drawString(M+MS+12,H-M-38,"From row 5, a–z again (marked 2nd): write each one a little differently. The font swaps them so doubles like pp never look stamped.")
        for k,ch in enumerate(chars):
            if ch is None: continue
            r,col=divmod(k,COLS)
            x=GX0+col*CW; y=GY0+GH-(r+1)*CH
            c.setStrokeColorRGB(*GUIDE); c.setLineWidth(.6); c.rect(x+3,y+3,CW-6,CH-6)
            base=y+CH*0.30; xh=base+CH*0.25; cap=base+CH*0.42
            c.setLineWidth(.8); c.line(x+3,base,x+CW-3,base)
            c.setDash(2,2); c.setLineWidth(.4); c.line(x+3,xh,x+CW-3,xh); c.line(x+3,cap,x+CW-3,cap); c.setDash()
            c.setFillColorRGB(*GUIDE); c.setFont("Helvetica",7); c.drawString(x+6,y+CH-13,LABEL.get(ch,ch)+("  (2nd)" if pi==1 and k>=28 and k<54 else ""))
        c.showPage()
    c.save()
if __name__=="__main__": build(sys.argv[1] if len(sys.argv)>1 else "peppermint-hand-template.pdf")
