"""Jemm case study (rewrite, 21 Oct 2026): UV print couldn't reach their neon green on black PVC,
so we matched it to PANTONE 3385 C and screen printed it as a spot colour on white-core PVC.
Replaces the 14 Oct paper-NFC draft (row slug jemm-bright-green-nfc-paper-business-cards), which told the wrong story.
Austin approved the film 21 Oct; published 21 Oct."""
import json
B = 'https://pexqdvjkvkjgivtauffe.supabase.co/storage/v1/object/public/ai-visualizer/portfolio/case-studies/jemm-neon-green-nfc-pvc/'
SLUG = 'jemm-neon-green-nfc-business-cards-on-black-pvc'
A = 1.791

decisions = [
    dict(n=1, label='Find out why their paper cards looked brighter',
         wanted='The same bright mint green as the paper cards Jemm already had, on black plastic NFC cards.',
         constraint='Our first run was UV printed on 30 pt black PVC. UV builds every colour from CMYK dots, and a neon mint sits outside what CMYK can reach. On black plastic there is also no white sheet under the ink to light it up, so the green came back flat next to their paper cards.',
         chose='Stop building the green from dots. Treat it as its own ink.'),
    dict(n=2, label='Match a chip, not a screen',
         wanted='One exact target for the green that everyone could hold in their hand.',
         constraint='A screen can’t show a neon green, so a file colour alone was never going to be the target.',
         chose='We put the Pantone solid guide next to the green Jemm wanted. PANTONE 3385 C matched; 3375 C beside it was paler. 3385 C became the target, mixed as a neon spot ink.'),
    dict(n=3, label='Screen print the green as a spot colour',
         wanted='A green that sits on top of the black and stays bright.',
         constraint='Ink printed straight onto black plastic always reads darker, however bright it is in the can.',
         chose='White-core PVC: the black is screen printed first, the logo areas are left open, and the neon green is screened straight onto the white core underneath, one spot colour per pass.'),
    dict(n=4, label='Check the sheet before cutting',
         wanted='No surprises once 38 cards were cut and encoded.',
         constraint='Spot inks can shift a little between the tin, the press and lamination.',
         chose='The printed sheet was checked against the 3375 C and 3385 C chips before the cards were cut and the NFC chips were written.'),
]


def prose(d):
    return dict(kind='prose', heading=d['label'], body=['Wanted: ' + d['wanted'], 'Constraint: ' + d['constraint'], 'We chose: ' + d['chose']])


sections = [
    dict(kind='prose', heading='A green that has to glow', body=[
        'Jemm builds voice-first AI that runs on your own device. Their brand is black with one colour: a bright mint green. They wanted NFC business cards in black plastic, 19 names across their US and EU teams, with the green as bright as on the paper cards they already had.',
        'The first run, UV printed on black PVC, didn’t get there. So we matched the green to a Pantone chip and screen printed it as a neon spot colour instead.']),
    dict(kind='video', src=B + 'film_16x9.mp4', poster=B + 'film_poster.jpg', aspect=1.7778, well='#0a0a0a', sound=True,
         duration='PT42S', uploadDate='2026-10-21',
         alt='Two matte black NFC business cards with a bright mint green Jemm logo on dark stone, the opening shot of the film',
         caption='Neon green on black PVC: from a flat UV print to a Pantone 3385 C spot colour, screen printed. Card, press and tap scenes made with AI; the proof photo is real.',
         description='A 42-second case-study film: why UV print couldn’t reach Jemm’s neon green on black PVC, matching it by eye to PANTONE 3385 C, screen printing it as a spot colour on white-core PVC, checking the printed sheet against the chip, and tapping the finished NFC card.'),
    dict(kind='image', src=B + 'hero-cards-1600.webp', aspect=A, well='#0a0a0a',
         alt='Two matte black PVC NFC business cards with the Jemm gem logo in bright mint green'),
    prose(decisions[0]),
    dict(kind='image', src=B + 'uv-vs-spot-1600.webp', aspect=A, well='#0a0a0a',
         alt='Two black business cards side by side: a vivid mint green logo on the left, the same logo in a flat, muted green on the right'),
    prose(decisions[1]),
    dict(kind='image', src=B + 'proof-sheet-real-1600.webp', aspect=2.2222, well='#0a0a0a',
         alt='Real photo: a printed sheet of black Jemm cards with mint green logos, checked against the PANTONE 3375 C and 3385 C chips'),
    dict(kind='image', src=B + 'swatch-match-1600.webp', aspect=A, well='#0a0a0a',
         alt='A hand holding the Pantone guide with 3375 C and 3385 C against a printed sheet of Jemm cards'),
    prose(decisions[2]),
    dict(kind='image', src=B + 'screen-press-1600.webp', aspect=A, well='#0a0a0a',
         alt='A flatbed screen printing press, its squeegee pushing mint green ink across the screen over a sheet of black cards'),
    dict(kind='image', src=B + 'squeegee-macro-1600.webp', aspect=A, well='#0a0a0a',
         alt='Macro of a yellow squeegee pushing a bead of mint green ink across the mesh over a printed Jemm logo'),
    prose(decisions[3]),
    dict(kind='image', src=B + 'nfc-tap-1600.webp', aspect=A, well='#0a0a0a',
         alt='A phone tapping the black Jemm NFC card, its screen lighting up mint green'),
    dict(kind='prose', heading='How we made the film', body=[
        'The cards, the press and the tap are made with AI from Jemm’s real artwork and real screen presses. The proof photo is real: the printed sheet next to the Pantone chips.']),
    dict(kind='prose', heading='Need a colour CMYK can’t reach?', body=[
        'Neon greens, hot pinks, bright oranges and true brand blues often sit outside CMYK. On plastic, metal or dark stock, a Pantone spot colour by screen gets you there. Send us your brand colour, or a card you love, and we’ll match it to a chip.'],
         links=[dict(href='/nfc-business-cards', label='NFC business cards'),
                dict(href='/business-cards/plastic', label='Plastic business cards'),
                dict(href='/samples', label='Order a sample pack'),
                dict(href='/custom-quote?product=nfc-business-cards&source=case-study:' + SLUG, label='Start a quote'),
                dict(href='/book', label='Book a design consultation')]),
]

faq = [
    dict(q='Why does neon green look dull on UV-printed plastic cards?', a='UV and digital printers build colour from CMYK dots, and bright neon greens, pinks and oranges sit outside CMYK. On black plastic there is also no white under the ink. A Pantone spot ink, screen printed, gets much closer.'),
    dict(q='What Pantone is a bright mint green?', a='For Jemm we matched PANTONE 3385 C by eye; 3375 C is a paler neighbour. Always match against a physical chip, not a screen.'),
    dict(q='Can you print a bright colour on black PVC cards?', a='Yes. Use a white-core card, screen print the black, leave the logo open, and screen the spot colour straight onto the white core. Printed directly on black plastic, even bright ink reads darker.'),
    dict(q='Is screen printing better than UV printing for business cards?', a='For one or two bold spot colours, yes: screen printing lays down a thick, opaque layer of a mixed Pantone ink. UV is better for photos and gradients.'),
    dict(q='Do NFC business cards work through printed PVC?', a='Yes. The NFC chip sits inside the card, so ink and lamination on top don’t affect the tap. Each card can open its owner’s own page, and the chip can be reprogrammed later.'),
    dict(q='Why did their paper cards look brighter than plastic?', a='A white paper sheet reflects light back through the ink. Black PVC has nothing white underneath, so the same green looks flatter unless it’s printed on a white core.'),
]

row = dict(
    slug=SLUG,
    title='Neon green on black PVC NFC business cards: matching Pantone 3385 C for Jemm',
    display_title='Neon green, on black plastic: Jemm’s NFC business cards',
    constraint_line='UV print couldn’t reach Jemm’s neon mint green on black PVC, so we matched it to PANTONE 3385 C and screen printed it as a spot colour.',
    client_name='Jemm',
    client_url='https://jemm.ai',
    product_family='business-cards',
    hero_image=B + 'hero-cards-1600.webp', hero_well='#0a0a0a', hero_aspect=A, hero_fit='contain',
    summary='NFC business cards for Jemm, a voice-first AI company: 38 matte black PVC cards for 19 people across their US and EU teams. The first run was UV printed, and the brand’s neon mint green came back flat next to their paper cards. We matched the green by eye to PANTONE 3385 C and screen printed it as a neon spot colour on white-core PVC, with the black screened first and the NFC chip inside every card.',
    cluster='story:jemm-neon-green-pvc',
    published_at='2026-10-21',
    sections=sections, decisions=decisions, swaps=[],
    spec_items=['38 cards: 19 names × 2, two logo backs (Jemm US and Jemmtec EU)',
                'CR80 PVC, white core, matte, rounded corners',
                'Black screen printed; logo green PANTONE 3385 C as a neon spot ink, screen printed onto the white core',
                'NTAG215 NFC chip inside each card, left unlocked so Jemm can rewrite the link any time',
                'Printed sheet checked against the Pantone chips before cutting and encoding'],
    paper_ids=[], foil_ids=[], ink_ids=[], cmyk_ids=[],
    technique_ids=['nfc', 'screen-print', 'silkscreen', 'spot-color', 'two-color', 'rounded-corner'],
    studio_recipe=dict(product='nfc-business-cards', foilIds=[], inkIds=[], techniqueIds=['nfc', 'screen-print', 'spot-color']),
    keywords=['neon green business cards', 'NFC business cards', 'black PVC business cards', 'plastic NFC business cards', 'Pantone 3385 C',
              'spot color on plastic cards', 'screen printed business cards', 'UV print vs screen print', 'fluorescent ink business cards', 'AI company business cards'],
    faq=faq,
    seo_title='Neon Green NFC Business Cards on Black PVC | Peppermint',
    seo_description='Why UV print couldn’t reach Jemm’s neon green on black plastic, and how a Pantone 3385 C spot colour, screen printed, got there.',
    is_concept=False,
    idea='When CMYK can’t reach the colour, stop building it from dots and print the colour itself.',
    is_featured=False, allow_layout_reference=False,
)


def lit(c, v):
    if v is None: return 'null'
    if isinstance(v, bool): return 'true' if v else 'false'
    if isinstance(v, (int, float)): return str(v)
    if c == 'keywords': return "ARRAY[" + ','.join("'" + x.replace("'", "''") + "'" for x in v) + "]::text[]"
    if isinstance(v, (list, dict)): return "'" + json.dumps(v, ensure_ascii=False).replace("'", "''") + "'::jsonb"
    return "'" + str(v).replace("'", "''") + "'"


cols = list(row.keys())
sql = f"insert into case_studies ({','.join(cols)}, validation_passed, validated_at) values ({','.join(lit(c, row[c]) for c in cols)}, true, now()) returning id, slug;"
open('/tmp/jm2/cs_insert.sql', 'w').write(sql)
print(len(sql), len(row['seo_title']), len(row['seo_description']))
