# Layout proof sheet (2D) for a 2-sided business card, built for QR-2026-1322 (Corinne @ Altar'd), 2026-10-07.
# Inputs: front/back PDFs rasterized at 600 dpi with 0.125in bleed (pdftoppm -r 600 -png), logo SVGs lifted from the live site header
# (brand/peppermint-logo-dark.svg, brand/peppermint-mark.svg; same art as claude/brand/pp_brand.py). Set D to your work folder; edit labels, specs, QR callout coords.
import io, cairosvg
from PIL import Image, ImageDraw, ImageFont
D='/tmp/claude-0/-home-claude/682c86b0-df3a-599e-9163-58323ffb7413/scratchpad/'
def logo(h, f='brand/peppermint-logo-dark.svg'):
    return Image.open(io.BytesIO(cairosvg.svg2png(url=D+f, output_height=h))).convert('RGBA')
F='/usr/share/fonts/opentype/inter/'
fb=lambda s: ImageFont.truetype(F+'Inter-SemiBold.otf', s)
fr=lambda s: ImageFont.truetype(F+'Inter-Regular.otf', s)
INK=(32,30,30); MUTE=(110,104,98); LINE=(205,200,194); CORAL=(255,77,94)
W,H=3300,2100
sh=Image.new('RGB',(W,H),(250,248,245)); d=ImageDraw.Draw(sh)
L,R=150,W-150
lg=logo(64); sh.paste(lg,(L,110),lg)
d.text((R,112),'LAYOUT PROOF v1  ·  QR-2026-1322',font=fb(44),fill=INK,anchor='ra')
d.text((R,174),"Altar'd Weddings & Design  ·  Corinne Keller  ·  7 Oct 2026",font=fr(34),fill=MUTE,anchor='ra')
d.line((L,250,R,250),fill=LINE,width=3)
# cards at 1.0in = 380px? card 3.5in -> 1330 px (380 px/in)
S=405
def face(path):
    im=Image.open(D+path).convert('RGB'); w,h=im.size; b=int(0.125*600)
    im=im.crop((b,b,w-b,h-b)); return im.resize((int(3.5*S),int(2*S)),Image.LANCZOS)
fx=L; fy=420; bx=L+int(3.5*S)+165; by=fy
for (img,x,y,lab,sub) in [(face('cor/f-1.png'),fx,fy,'FRONT','Logo letterpressed in PMS 4975 C · deep impression'),(face('cor/b-1.png'),bx,by,'BACK','Contact block + QR letterpressed in PMS 4975 C')]:
    d.text((x,y-110),lab,font=fb(40),fill=INK)
    d.text((x,y-58),sub,font=fr(30),fill=MUTE)
    # shadow + card
    sh.paste((232,228,222),(x+10,y+12,x+img.width+10,y+img.height+12))
    sh.paste(img,(x,y))
    d.rectangle((x,y,x+img.width-1,y+img.height-1),outline=(150,145,140),width=2)
    # safe zone 1/8in dashed
    s=int(0.125*S)
    for xx in range(x+s,x+img.width-s,24): d.line((xx,y+s,xx+10,y+s),fill=(150,190,230),width=2); d.line((xx,y+img.height-s,xx+10,y+img.height-s),fill=(150,190,230),width=2)
    for yy in range(y+s,y+img.height-s,24): d.line((x+s,yy,x+s,yy+10),fill=(150,190,230),width=2); d.line((x+img.width-s,yy,x+img.width-s,yy+10),fill=(150,190,230),width=2)
    d.text((x,y+img.height+30) if x==fx else (x,y+img.height+80),'3.5 x 2 in  ·  square corners  ·  shown at about 1.35x',font=fr(26),fill=MUTE)
# QR callout on back: QR at px 1797..2030 of 2250 (incl bleed 75) -> trimmed coords
qx0=(1797-75)/2100*int(3.5*S)+bx; qx1=(2030-75)/2100*int(3.5*S)+bx; qy0=(909-75)/1200*int(2*S)+by; qy1=(1142-75)/1200*int(2*S)+by
d.rectangle((qx0-8,qy0-8,qx1+8,qy1+8),outline=CORAL,width=4)
tx=qx0-40; ty=by+int(2*S)+30
d.line(((qx0+qx1)/2,qy1+8,(qx0+qx1)/2,ty-4),fill=CORAL,width=3)
d.text((qx1+8,ty),'QR is 0.39 in (10 mm). Suggest ~0.5 in so the squares stay open under a deep bite. Your call.',font=fb(26),fill=CORAL,anchor='ra')
# spec panel
py=fy+int(2*S)+200
d.line((L,py-40,R,py-40),fill=LINE,width=3)
specs=[('Paper','48pt bright white 100% cotton, two sheets mounted together so the front bite never shows on the back'),
('Ink','One colour, PMS 4975 C (deep oxblood), hand-mixed, front and back'),
('Print','Letterpress, deep impression both sides'),
('Finish','Square corners. No foil, no edge colour, no die cut'),
('Quantity','250 · 500 · 1,000  (quote QR-2026-1322)'),
('Turnaround','About 3 weeks from approval of the digital proof')]
col2=L+330
for i,(k,v) in enumerate(specs):
    y=py+i*62; d.text((L,y),k,font=fb(32),fill=INK); d.text((col2,y),v,font=fr(32),fill=INK)
# colour note box
cy=py; cxL=L+1950; d.rounded_rectangle((cxL,cy-10,R,cy+360),radius=18,fill=(244,239,236),outline=LINE,width=2)
d.rounded_rectangle((cxL+30,cy+20,cxL+150,cy+140),radius=10,fill=(100,26,33))
d.text((cxL+175,cy+28),'About your red',font=fb(32),fill=INK)
d.text((cxL+175,cy+74),'PMS 4975 C (screen preview)',font=fr(26),fill=MUTE)
note=['"C" is the coated swatch. On cotton the ink','soaks in and reads like the 4975 U swatch:','softer and a touch lighter. Pick from a','physical U book if you have one, or we','hand-pick it on your cotton after you order.']
for i,t in enumerate(note): d.text((cxL+30,cy+165+i*38),t,font=fr(27),fill=INK)
# footer
fyy=H-150; d.line((L,fyy-30,R,fyy-30),fill=LINE,width=2)
d.text((L,fyy-5),'Layout check only. Screen colours are not the printed ink. Built from your files exactly as sent; the digital proof comes after checkout.',font=fr(26),fill=MUTE)
mk=logo(30,'brand/peppermint-mark.svg'); sh.paste(mk,(L,fyy+50),mk)
d.text((L+50,fyy+65),'Peppermint  ·  printpeppermint.com',font=fr(26),fill=MUTE,anchor='lm')
sh.save(D+'cor/Altard_layout_proof_v1.jpg',quality=92)
sh.save(D+'cor/Altard_layout_proof_v1.pdf',resolution=300)
print('ok')
