from partner_test_sheets import *

img = Image.new('RGB', (W, 4000), 'white')
y = header(img, 'Overview', 'How we would work together', 'Small jobs every day, one consolidated export every two weeks.')
d = ImageDraw.Draw(img)

# ---- flow ----
steps = [
    ('1', 'Orders every day', 'Our clients order on printpeppermint.com. Most jobs are 100 to 1,000 pieces, often several designs (names) per order.'),
    ('2', 'You produce', 'We send print-ready files and a clear job sheet with a visual. You print, finish and pack each job on its own, labelled with our job number.'),
    ('3', 'Ship every 2 weeks', 'Every two weeks everything finished goes into one consolidated shipment, Lahore to our warehouse in Detroit (DHL Express or similar).'),
    ('4', 'We rebox + deliver', 'In Detroit we check quality, rebox and ship to each client. No retail packaging or branding needed from you.'),
]
bw, gap = 520, 40
x = 90
by = y + 20
for i, (n, t, s) in enumerate(steps):
    d.rounded_rectangle((x, by, x + bw, by + 470), radius=28, fill=(250, 246, 244), outline=(240, 220, 222), width=3)
    marker(d, x + 60, by + 64, n, r=34)
    d.text((x + 115, by + 40), t, font=sans(36, 700), fill=INK)
    para(d, x + 40, by + 130, s, sans(30), bw - 80)
    if i < 3:
        ax = x + bw + 6
        d.polygon([(ax, by + 215), (ax + 36, by + 235), (ax, by + 255)], fill=CORAL)
    x += bw + gap
y = by + 470 + 70

# ---- what we sell ----
y = section(img, y, 'What we sell (paper is the core)')
groups = [
    ('Business cards', ['Soft-touch + raised UV / raised foil', 'Thick cotton 300–600 gsm', 'Letterpress', 'Hot foil: gold, rose gold, silver, copper, holo, colours',
                        'Emboss / blind deboss', 'Painted + foil edges', 'Duplex / triplex up to ~1,200 gsm', 'Coloured papers (Colorplan type)']),
    ('Stationery', ['Letterhead + envelopes', 'Notecards', 'Wedding invitations + suites', 'Hang tags', 'Stickers + seals']),
    ('Packaging', ['Rigid boxes', 'Folding cartons', 'Sleeves + belly bands']),
    ('Other cards', ['Plastic (PVC)', 'NFC (paper, plastic, metal)', 'Metal', 'Wood']),
]
cx = 90
colw = [820, 500, 400, 460]
top = y
for (g, items), cw in zip(groups, colw):
    d.text((cx, top), g, font=sans(36, 700), fill=INK)
    yy = top + 70
    for it in items:
        tw = d.textlength(it, font=sans(28))
        if tw + 40 > cw - 30:
            lines = wrap(d, it, sans(28), cw - 70)
        else:
            lines = [it]
        h = 50 + 36 * (len(lines) - 1)
        wmax = max(d.textlength(l, font=sans(28)) for l in lines)
        d.rounded_rectangle((cx, yy, cx + wmax + 40, yy + h), radius=24, fill=(244, 244, 247))
        for k, l in enumerate(lines):
            d.text((cx + 20, yy + 8 + 36 * k), l, font=sans(28), fill=INK)
        yy += h + 14
    cx += cw + 20
    y = max(y, yy)
y += 50

# ---- the 5 test specs ----
y = section(img, y, 'The 5 test specs (one sheet each, attached)')
files = ['PV-T1_soft-touch_raised-UV.png', 'PV-T2_cotton_foil_deboss.png', 'PV-T3_letterpress_cotton_painted-edges.png',
         'PV-T4_black-triplex_foil_foil-edges.png', 'PV-T5_stationery_letterhead_envelopes.png']
names = ['T1  Soft-touch + raised UV', 'T2  Cotton + foil + deboss', 'T3  Letterpress 48pt + painted edges', 'T4  Black triplex + foil + foil edges', 'T5  Letterhead + envelopes']
tw_ = 420
tx = 90
for f, nm in zip(files, names):
    src = Image.open(f)
    if 'T5' in f:
        crop = src.crop((120, 470, 2300, 1560))
    else:
        crop = src.crop((140, 520, 1180, 1120))
    th = int(tw_ * crop.size[1] / crop.size[0])
    crop = crop.resize((tw_, th), Image.LANCZOS)
    img.paste(crop, (tx, y))
    para(d, tx, y + th + 16, nm, sans(28, 600), tw_)
    tx += tw_ + 30
y += 300 + 120
y = para(d, 90, y, 'Quote what you can. If a spec is outside what you do in-house, tell us which part and why; that is useful too. Once we have your numbers we pick one spec as a paid test order and judge it on quality, price, turnaround and communication, all four equally.', sans(32), W - 180) + 20
finish(img, y, 'PV-00_overview_how-we-work.png')
