"""pp_fix_cmyk_jpeg.py - repair print PDFs whose CMYK images are Adobe-inverted JPEGs relying on /Decode [1 0 ...].
Acrobat/Foxit honour /Decode, Illustrator's PDF import does not -> image opens as a colour negative.
Fix: decode each CMYK DCT image to its true ink values, re-embed lossless (Flate), drop /Decode.
Also strips empty BT/ET text blocks that reference a font that isn't in the resources (poppler 'Unknown font tag F1').
Vectors, page boxes and ink values are untouched.  Usage: python3 pp_fix_cmyk_jpeg.py in.pdf out.pdf"""
import sys, io, zlib, base64, pikepdf
from PIL import Image


def _flate_png_predict(im):
    """Lossless Flate with PNG row predictors (per row: Sub or Up, whichever is smaller). Same pixels, ~30-50% smaller."""
    import numpy as np
    a = np.asarray(im, dtype=np.uint8); h, w, c = a.shape; a16 = a.astype(np.int16)
    sub = a16.copy(); sub[:, 1:] -= a16[:, :-1]
    up = a16.copy(); up[1:] -= a16[:-1]
    sub &= 0xFF; up &= 0xFF
    cost = lambda x: np.minimum(x, 256 - x).reshape(h, -1).sum(1)
    use_up = cost(up) < cost(sub)
    rows = np.where(use_up[:, None, None], up, sub).astype(np.uint8).reshape(h, w * c)
    tag = np.where(use_up, 2, 1).astype(np.uint8)[:, None]
    data = zlib.compress(np.hstack([tag, rows]).tobytes(), 9)
    return data, pikepdf.Dictionary(Predictor=15, Colors=c, BitsPerComponent=8, Columns=w)

def fix_image(obj):
    if obj.get('/Subtype') != '/Image' or obj.get('/ColorSpace') != '/DeviceCMYK': return False
    f = obj.get('/Filter'); filters = [str(x) for x in (f if isinstance(f, pikepdf.Array) else [f])] if f is not None else []
    if '/DCTDecode' not in filters: return False
    jpg = obj.read_raw_bytes()
    for flt in filters[:filters.index('/DCTDecode')]:          # undo the text/zip wrappers in front of the JPEG
        if flt in ('/ASCII85Decode', '/A85'):
            body = b''.join(jpg.split()); body = body[2:] if body.startswith(b'<~') else body
            jpg = base64.a85decode(body[:-2] if body.endswith(b'~>') else body)
        elif flt in ('/FlateDecode', '/Fl'): jpg = zlib.decompress(jpg)
        else: raise SystemExit(f'unsupported filter {flt}')
    im = Image.open(io.BytesIO(jpg)); im.load()
    assert im.mode == 'CMYK', im.mode
    dec = obj.get('/Decode')
    inverted_decode = dec is not None and [float(x) for x in dec] == [1, 0] * 4
    adobe = b'Adobe' in jpg[:4096]
    # Pillow un-inverts Adobe CMYK JPEGs on read, giving raw = 255 - stored. The PDF's /Decode [1 0..] does the same
    # inversion for PDF viewers, so true ink = Pillow's value when both are present. Any other combo -> refuse.
    if not (inverted_decode and adobe):
        raise SystemExit(f'unexpected combo decode={dec} adobe={adobe}; not touching')
    for k in ('/Decode', '/DecodeParms'):
        if k in obj: del obj[k]
    data, parms = _flate_png_predict(im)
    obj.write(data, filter=pikepdf.Name('/FlateDecode'), decode_parms=parms)
    obj.Width, obj.Height, obj.BitsPerComponent = im.width, im.height, 8
    obj.ColorSpace = pikepdf.Name('/DeviceCMYK')
    return True

def strip_dead_text(pdf, page):
    fonts = page.Resources.get('/Font') if '/Resources' in page else None
    if fonts:  return 0
    ops = pikepdf.parse_content_stream(page); keep = []; intext = False; dropped = 0
    for operands, op in ops:
        o = str(op)
        if o == 'BT': intext = True; dropped += 1; continue
        if o == 'ET': intext = False; continue
        if intext: continue
        keep.append((operands, op))
    if dropped: page.Contents = pdf.make_stream(pikepdf.unparse_content_stream(keep))
    return dropped

def main(src, dst):
    pdf = pikepdf.open(src); n_img = n_txt = 0
    for obj in pdf.objects:
        if isinstance(obj, pikepdf.Stream) and fix_image(obj): n_img += 1
    for page in pdf.pages: n_txt += strip_dead_text(pdf, page)
    pdf.docinfo['/Producer'] = 'Peppermint Plate Room (CMYK image repair v1)'
    pdf.save(dst, compress_streams=True)
    print(f'{src.split("/")[-1]}: {n_img} CMYK image(s) re-embedded lossless, {n_txt} dead text block(s) removed')

if __name__ == '__main__': main(sys.argv[1], sys.argv[2])


# ---------------------------------------------------------------------------------------------------------------
# Writer for NEW raster plates. Use this instead of Pillow `im.save('x.pdf')`, img2pdf on a CMYK JPEG, or
# ReportLab drawImage of a CMYK JPEG (all three produce the inverted-JPEG + /Decode trap above).
def cmyk_image_to_pdf(im, pdf_path, trim_w_in, trim_h_in, bleed_in, icc_bytes=None, condition='FOGRA39'):
    """im: PIL CMYK image that already covers trim + bleed. Writes a 1-page PDF: lossless Flate DeviceCMYK image,
    no /Decode, MediaBox = BleedBox = trim+bleed, TrimBox inset by bleed, optional OutputIntent with embedded ICC."""
    assert im.mode == 'CMYK'
    W, H = (trim_w_in + 2 * bleed_in) * 72, (trim_h_in + 2 * bleed_in) * 72; b = bleed_in * 72
    pdf = pikepdf.new()
    data, parms = _flate_png_predict(im)
    img = pdf.make_stream(data, DecodeParms=parms, Type=pikepdf.Name.XObject, Subtype=pikepdf.Name.Image,
                          Width=im.width, Height=im.height, ColorSpace=pikepdf.Name.DeviceCMYK, BitsPerComponent=8,
                          Filter=pikepdf.Name.FlateDecode)
    content = pdf.make_stream(f'q {W:.4f} 0 0 {H:.4f} 0 0 cm /Im0 Do Q'.encode())
    page = pikepdf.Dictionary(Type=pikepdf.Name.Page, MediaBox=[0, 0, W, H], BleedBox=[0, 0, W, H],
                              TrimBox=[b, b, W - b, H - b], Resources=pikepdf.Dictionary(XObject=pikepdf.Dictionary(Im0=img)),
                              Contents=content)
    pdf.pages.append(pikepdf.Page(page))
    if icc_bytes:
        prof = pdf.make_stream(icc_bytes, N=4)
        pdf.Root.OutputIntents = pikepdf.Array([pikepdf.Dictionary(Type=pikepdf.Name.OutputIntent, S=pikepdf.Name.GTS_PDFX,
            OutputConditionIdentifier=condition, DestOutputProfile=prof)])
    pdf.docinfo['/Producer'] = 'Peppermint Plate Room (cmyk_image_to_pdf v1)'
    pdf.save(pdf_path, compress_streams=True)
    return pdf_path
