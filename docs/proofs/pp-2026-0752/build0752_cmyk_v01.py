#!/usr/bin/env python3
"""PP-2026-0752 Daniel Bitran (17 x 22 in art print) · FRONT_1-CMYK_v01 press plate, in register with
FRONT_2-METALLIC-GOLD-K100_v01 (Orders Autopilot run 78, 2026-10-06).

Deterministic: same inputs -> same file. Rebuild on approval and send to the vendor (the full-res PDF is
~35 MB, over the agent upload limit, so only a 173 ppi review copy lives on the order).

Inputs (all on the order):
  daniel.jpg  = Source files 1789579951329-6ybqcj.jpg (5967 x 7780 px, sRGB, 600 dpi tag)
  crpc3.icc   = GRACoL2013UNC_CRPC3.icc (https://registry.color.org/profile-registry/profiles/GRACoL2013UNC_CRPC3.icc)
Geometry: Aurora's 3 mm mask = his file minus 41 px top/bottom (5967 x 7698 @ 346 ppi); the gold v01 PDF is that
canvas minus 19 px per side (1/16 in bleed, PREPRESS-LAW 4.5) = 5929 x 7660 px on a 1233.104656 x 1593.115478 pt
page, TrimBox inset 4.5 pt. So the CMYK crop is (19, 60, 5948, 7720). Shift search +-3 px: best overlap at 0,0.
Colour: sRGB -> CRPC3 relative colorimetric + BPC, no grade (faithful: his painting as painted). TAC max 255%.
Usage: python3 build0752_cmyk_v01.py <dir with daniel.jpg + crpc3.icc> [jpeg_quality=85]
"""
import io, sys, numpy as np, img2pdf, pikepdf
from PIL import Image, ImageCms
Image.MAX_IMAGE_PIXELS = None
d = sys.argv[1]; q = int(sys.argv[2]) if len(sys.argv) > 2 else 85
W, H = 1233.104656, 1593.115478
src = Image.open(f'{d}/daniel.jpg'); src.load()
crop = src.crop((19, 60, 5967 - 19, 7780 - 60)).convert('RGB')
xf = ImageCms.buildTransform(ImageCms.ImageCmsProfile(io.BytesIO(src.info['icc_profile'])),
                             ImageCms.getOpenProfile(f'{d}/crpc3.icc'), 'RGB', 'CMYK',
                             renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC,
                             flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)
cm = ImageCms.applyTransform(crop, xf)
tac = (np.asarray(cm).astype(np.float32) / 2.55).sum(-1)
print('TAC max %.1f  p99.9 %.1f' % (tac.max(), np.percentile(tac, 99.9)))
cm.save(f'{d}/cmyk.jpg', quality=q, dpi=(346, 346))
lay = img2pdf.get_layout_fun((W, H), ((img2pdf.ImgSize.abs, W), (img2pdf.ImgSize.abs, H)), fit=img2pdf.FitMode.exact)
open(f'{d}/tmp.pdf', 'wb').write(img2pdf.convert(f'{d}/cmyk.jpg', layout_fun=lay))
p = pikepdf.open(f'{d}/tmp.pdf'); pg = p.pages[0]
pg.obj.BleedBox = pikepdf.Array([0, 0, W, H]); pg.obj.TrimBox = pikepdf.Array([4.5, 4.5, W - 4.5, H - 4.5])
p.Root.OutputIntents = pikepdf.Array([pikepdf.Dictionary(
    Type=pikepdf.Name.OutputIntent, S=pikepdf.Name.GTS_PDFX, OutputConditionIdentifier='CGATS21-2-CRPC3',
    OutputCondition='GRACoL 2013 Uncoated (CRPC3)', RegistryName='http://www.color.org', Info='GRACoL 2013 Uncoated (CRPC3)')])
p.docinfo['/Title'] = 'PP-2026-0752_FRONT_1-CMYK_v01'
p.save(f'{d}/PP-2026-0752_FRONT_1-CMYK_v01.pdf')
print('written', f'{d}/PP-2026-0752_FRONT_1-CMYK_v01.pdf')
