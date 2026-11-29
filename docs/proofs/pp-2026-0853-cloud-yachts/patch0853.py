"""PP-2026-0853 records update (Cowork for Austin, 19 Oct 2026): foil code Matte Silver 123M.
Art unchanged. 1) proof v3 records copy with 123M in specs + finish-map captions.
2) Production Key v03 re-typeset with the foil code. 3) foil mask plates renamed ..._HF-MATTE-SILVER-123M_v03 (content streams byte-identical)."""
import numpy as np, pikepdf, hashlib, shutil
from PIL import Image, ImageDraw, ImageFont
I='/usr/share/fonts/opentype/inter/Inter-'
def F(w,s): return ImageFont.truetype(I+w+'.otf', s)
def fit(text, w_target, weight='Regular'):
    best=None
    for s10 in range(200,600):
        s=s10/10; f=F(weight,s); b=f.getbbox(text); d=abs((b[2]-b[0])-w_target)
        if best is None or d<best[0]: best=(d,s)
    return best[1]
D='dl/'; O='out/'
# ---------- 1. proof v3 records copy ----------
im=Image.open(D+'proof_v3.jpg').convert('RGB'); a=np.array(im); d=ImageDraw.Draw(im)
BG=(244,243,239); INK=(22,21,18); MUTE=(94,92,87)
# calibrate on existing lines
s_body=fit('Rich black; everything in matte silver foil', 2747-2183+1)
s_cap=fit('Front: matte silver foil', None or 0) if False else None
fb=F('Regular', s_body)
def put(x, ytop, ybot, old_w_end, text, font, col):
    d.rectangle((x-4, ytop-6, max(old_w_end, x+font.getbbox(text)[2])+8, ybot+8), fill=BG)
    # align ink top: find bbox top offset
    b=font.getbbox(text); d.text((x-b[0], ytop-b[1]), text, font=font, fill=col)
put(2183,1449,1477,2879,'the photo; logo, line and tagline in Matte Silver 123M foil',fb,INK)
put(2183,1493,1521,2747,'Rich black; everything in Matte Silver 123M foil',fb,INK)
put(2183,1537,1565,2603,'Matte Silver 123M foil, all four edges',fb,INK)
# captions: measure each caption separately
def cap_extent(x0,x1):
    g=a[1663:1693,x0:x1].mean(2); cols=np.where((g<200).sum(0)>0)[0]+x0; return cols.min(), cols.max()
c1=cap_extent(140,740); c3=cap_extent(1340,1900)
s_cap=fit('Front: matte silver foil', c1[1]-c1[0]+1); fc=F('Regular', s_cap)
put(c1[0],1663,1692,c1[1],'Front: Matte Silver 123M foil',fc,MUTE)
put(c3[0],1663,1692,c3[1],'Back: Matte Silver 123M foil',fc,MUTE)
# footer: right aligned "Proof v3 · 18 Oct 2026" at x end 3145
s_ft=fit('Proof v3  ·  18 Oct 2026', 3145-2803+1); ff=F('Regular', s_ft)
t='Proof v3  ·  18 Oct 2026  ·  foil code added 19 Oct'; b=ff.getbbox(t)
d.rectangle((2795,2425,3150,2462),fill=BG); d.text((3145-b[2], 2433-b[1]), t, font=ff, fill=MUTE)
im.save(O+'PP-2026-0853_proof_v3_records_foil-123M.jpg', quality=93)
print('proof sizes', s_body, s_cap, s_ft)
# ---------- 2. Production Key ----------
k=Image.open('key_raw.png').convert('RGB'); kd=ImageDraw.Draw(k); WH=(255,255,255); K=(18,18,18)
ka=np.array(k)
# header subtitle (right aligned, ends 2427, rows 199-227)
sub_old='500 business cards  ·  goes with proof v3'
g=ka[199:228,1700:2430].mean(2); subcol=tuple(int(v) for v in ka[199:228,1700:2430].reshape(-1,3)[g.reshape(-1).argmin()])
s_sub=fit(sub_old, 2427-1846+1); fs=F('Regular', s_sub)
t='500 business cards  ·  goes with proof v3  ·  foil code added 19 Oct'; b=fs.getbbox(t)
kd.rectangle((1200,192,2440,234),fill=WH); kd.text((2427-b[2],199-b[1]),t,font=fs,fill=subcol)
kd.rectangle((100,262,2450,3120),fill=WH)
s_b=fit('Stock 32pt soft touch (velvet laminate) both sides', 773-122+1); fbk=F('Regular', s_b)
s_h=fit('Job', 189-122+1, 'SemiBold'); fh=F('SemiBold', s_h)
HL=[
('h','Job'),
('b','Size 3.5 × 2 in trim, 1/8 in rounded corners ("slightly rounded", assumed), bleed 1/16 in, TrimBox on every plate'),
('b','Stock 32pt soft touch (velvet laminate) both sides'),
('b','Front: CMYK photo + gloss spot UV on the photo (water + yacht; 0.5 mm gap around foil) + Matte Silver 123M hot foil (logo, rule, tagline)'),
('b','Back: rich black flood C60 M40 Y40 K100 + Matte Silver 123M hot foil (everything incl. QR tile)'),
('b','Edges: Matte Silver 123M foil, all four edges.  Quantity 500.  In-hand date: none given (no hard date).'),
('h','Foil'),
('b','MATTE SILVER 123M (our swatch card). One foil for the whole job: front, back and all four edges.'),
('b','Not bright silver 120. If 123M is not on the shelf, tell us before you order a roll; do not substitute.'),
('h','Plates (press order)'),
('b','FRONT_1-CMYK_v03 · = v02 (photo 346 ppi, scaled 97% about the bow + 3 pt right; yacht inside safe)'),
('b','FRONT_2-HF-MATTE-SILVER-123M_v03 · = v02 K100 mask (renamed 19 Oct with the foil code; art unchanged)'),
('b','FRONT_3-SPOT-UV_v03 · = v02 K100 mask (water + yacht, halo around foil)'),
('b','BACK_1-CMYK-RICH-BLACK_v03 · flood, unchanged since v01'),
('b','BACK_2-HF-MATTE-SILVER-123M_v03 · = v01 back (v1 sizes, vCard QR) + v02 phone-with-waves icon at 1/1.1 (renamed 19 Oct; art unchanged)'),
('h','QR code'),
('b','vCard 3.0: Aaron Granoff · Cloud Yachts · In-House Counsel & Licensed Yacht Broker · [phone removed] ·'),
('b','aaron@cloudyachts.ai · https://cloudyachts.ai/team/aaron-granoff    (same data as v01)'),
('b','Version 11 ECC M, 61 modules, module 0.325 mm, 3-module quiet zone, foil tile 21.8 mm (as v01)'),
('b','Normal polarity: foil tile, dark modules knocked out to the rich black. Decoded exact (zxing) from plate (600 dpi) and proof render.'),
('h','PAY-ATTENTION'),
('b','• QR in Matte Silver 123M foil, dense vCard (0.325 mm modules, 3-module quiet zone): phone-scan a finished card (iPhone + Android) before shipping'),
('b','• Customer chose the contact-card QR over the v2 link QR (18 Oct): keep it'),
('b','• Cloud icon ripple bars/gaps ~0.08-0.15 mm (his logo): fatten at plate if needed'),
('b','• Back title 5.8 pt caps in foil; | separators ~0.13 mm'),
('b','• Foil code confirmed by Austin 19 Oct: Matte Silver 123M.  FRONT_1 TAC peak ~303%, no ICC/OutputIntent'),
('b','• Approved proof v3 JPG SHA-256 1e536b02a3f1d3f95fb6e1d5c07ba645...  (records copy with the foil code: proof_v3_records_foil-123M.jpg)'),
]
y=291; prev=None
for kind,t in HL:
    if kind=='h':
        if prev is not None: y+=36
        f=fh; b=f.getbbox(t); kd.text((122-b[0],y-b[1]),t,font=f,fill=K); y+=64
    else:
        f=fbk; b=f.getbbox('S'); kd.text((122-f.getbbox(t)[0],y-b[1]),t,font=f,fill=K); y+=50
        assert 122+f.getbbox(t)[2] < 2440, t
    prev=kind
k.save(O+'key_v03_123M.png')
pdf=pikepdf.new(); 
from io import BytesIO
# build key PDF via PIL then set metadata with pikepdf
k.save(O+'_key.pdf', resolution=300)
with pikepdf.open(O+'_key.pdf') as p:
    p.docinfo['/Title']='PP-2026-0853 PRODUCTION KEY v03 (foil Matte Silver 123M)'; p.docinfo['/Author']='Peppermint Prepress'
    p.save(O+'PP-2026-0853_PRODUCTION-KEY_v03.pdf')
import os; os.remove(O+'_key.pdf')
# ---------- 3. foil plates renamed ----------
for side in ('FRONT_2','BACK_2'):
    src=D+f'PP-2026-0853_{side}-HF-MATTE-SILVER_v03.pdf'; dst=O+f'PP-2026-0853_{side}-HF-MATTE-SILVER-123M_v03.pdf'
    with pikepdf.open(src) as p:
        p.docinfo['/Title']=f'PP-2026-0853 {side}-HF-MATTE-SILVER-123M v03'
        p.docinfo['/Subject']='Hot foil mask K100. Foil: Matte Silver 123M'
        p.save(dst)
    with pikepdf.open(src) as a1, pikepdf.open(dst) as b1:
        sa=b''.join(c.read_bytes() for c in a1.pages[0].Contents) if isinstance(a1.pages[0].Contents, pikepdf.Array) else a1.pages[0].Contents.read_bytes()
        sb=b''.join(c.read_bytes() for c in b1.pages[0].Contents) if isinstance(b1.pages[0].Contents, pikepdf.Array) else b1.pages[0].Contents.read_bytes()
        print(side,'content identical:', sa==sb, hashlib.sha256(sa).hexdigest()[:16], 'boxes', list(b1.pages[0].TrimBox), list(b1.pages[0].MediaBox))
for f in ('FRONT_1-CMYK','FRONT_3-SPOT-UV','BACK_1-CMYK-RICH-BLACK'):
    shutil.copy(D+f'PP-2026-0853_{f}_v03.pdf', O)
