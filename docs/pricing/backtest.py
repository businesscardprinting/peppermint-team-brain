# Peppermint pricing backtest (weekly calibration). Inputs in cwd: orders.json, quotes.json (query results, see claude/pricing/calibration-runbook.md), bands.csv (product_key,qty,comp_median from claude/competitors/market-bands-2026-10.csv). Run: python3 backtest.py
import json, re, math, statistics as st, collections, csv, io

orders = json.load(open('orders.json'))['rows']
quotes = json.load(open('quotes.json'))['rows']

NONCARD = r'(note ?card|notecard|invitation|postcard|folder|label|sticker|box|envelope|letterhead|menu|tag|coaster|flyer|brochure|5x7|4x6|a2|a7|booklet|packag|sleeve|bag|banner|poster|bookmark|place card|stationery)'
def family(t):
    t = t.lower()
    if re.search(r'(metal|steel|nfc|pvc|plastic|acrylic|wood|clear)', t): return None
    if re.search(NONCARD, t): return 'noncard'
    if re.search(r'letterpress', t): return 'letterpress'
    if re.search(r'raised (gold |silver |rose gold |holographic |copper )?foil|quick ship|\bqs\b|sleek', t): return 'raised_foil'
    if re.search(r'foil', t): return 'hot_foil'
    if re.search(r'(emboss|deboss)', t): return 'emboss'
    if re.search(r'spot ?uv', t): return 'raised_spot_uv'
    if re.search(r'(edge ?paint|painted edge|edge colou?r)', t): return 'painted_edge'
    if re.search(r'(32 ?pt|48 ?pt|duplex|triplex|cotton|thick)', t): return 'thick_32pt'
    if re.search(r'soft ?touch|suede', t): return 'soft_touch'
    if re.search(r'(16 ?pt|14 ?pt|silk|matte|gloss|business card)', t): return 'std_16pt'
    return None

def two_sides(t):
    return bool(re.search(r'(2 sides|both sides|two sides|f\s?\+\s?b|front and back|front & back|1 side each)', t))

def qty_from(t, q):
    if q and q >= 50: return q
    m = re.findall(r'qty[:\s]*([0-9,]{2,6})', t)
    if m: return int(m[0].replace(',', ''))
    return None

def bucket(q):
    if q is None: return None
    if q <= 150: return 100
    if q <= 375: return 250
    if q <= 750: return 500
    if q <= 1500: return 1000
    return None

# ---------- market bands (median by family x qty) ----------
bands = {}
for r in csv.DictReader(open('bands.csv')):
    if r['comp_median']:
        bands[(r['product_key'], int(r['qty']))] = float(r['comp_median'])
BANDMAP = {'hot_foil': 'hot_foil', 'letterpress': 'letterpress', 'raised_foil': 'raised_foil',
           'raised_spot_uv': 'raised_spot_uv', 'painted_edge': 'painted_edge', 'thick_32pt': 'thick_32pt',
           'soft_touch': 'soft_touch', 'std_16pt': 'std_16pt', 'emboss': 'thick_32pt'}
def interp(points, q):
    pts = sorted(points.items())
    if not pts: return None
    if q <= pts[0][0]:
        return pts[0][1] * (q / pts[0][0]) ** 0.5
    if q >= pts[-1][0]:
        return pts[-1][1] * (q / pts[-1][0]) ** 0.6
    for (q1, v1), (q2, v2) in zip(pts, pts[1:]):
        if q1 <= q <= q2:
            w = (math.log(q) - math.log(q1)) / (math.log(q2) - math.log(q1))
            return math.exp(math.log(v1) + w * (math.log(v2) - math.log(v1)))
def market(fam, q):
    k = BANDMAP.get(fam)
    if not k: return None
    pts = {qq: v for (kk, qq), v in bands.items() if kk == k}
    return interp(pts, q) if pts else None

# ---------- old benchmark landed (studio-benchmark-pricing-65-margin rows) ----------
BENCH = {
 'hot_foil_1': {250: 150, 500: 200, 1000: 300},
 'hot_foil_2': {250: 190, 500: 250, 1000: 390},
 'letterpress': {250: 170, 500: 240, 1000: 360},
 'emboss': {250: 170, 500: 240, 1000: 370},
 'raised_spot_uv': {250: 195, 500: 255, 1000: 380},
 'painted_edge': {250: 140, 500: 190, 1000: 280},
 'thick_32pt': {250: 125, 500: 165, 1000: 245},
 'soft_touch': {250: 125, 500: 165, 1000: 245},
}
def bench(fam, t, q):
    key = fam
    if fam == 'hot_foil': key = 'hot_foil_2' if two_sides(t) else 'hot_foil_1'
    b = BENCH.get(key)
    return interp(b, q) if b else None

# ---------- build Hank order dataset ----------
O = []
for r in orders:
    t = r['t'] or ''
    fam = family(t)
    q = qty_from(t, r['q'])
    sell = float(r['sell'] or 0)
    if not fam or not q or sell <= 0 or r['nl'] != 1: continue
    landed = r['p'] + r['s'] + 30
    O.append(dict(o=r['o'], fam=fam, q=q, b=bucket(q), landed=landed, sell=sell, t=t))
print('usable single-set Hank orders:', len(O), collections.Counter(x['fam'] for x in O))

def hank_curve(fam, exclude=None, data=None):
    data = data or O
    g = collections.defaultdict(list)
    for x in data:
        if x['fam'] == fam and x['o'] != exclude and x['b']:
            g[x['b']].append(x['landed'])
    return {b: st.median(v) for b, v in g.items() if len(v) >= 1}

def hank_pred(fam, q, exclude=None):
    c = hank_curve(fam, exclude)
    return interp(c, q) if c else None

def summarize(errs):
    a = [abs(e) for e in errs]
    return dict(n=len(errs), median_abs_err=f"{100*st.median(a):.0f}%", bias=f"{100*st.median(errs):+.0f}%",
                within_25pct=f"{100*sum(1 for e in a if e<=0.25)/len(a):.0f}%")

# ---------- TEST A: which predicts Hank's real cost better? ----------
eH, eB = [], []
for x in O:
    if x['fam'] not in BENCH and not x['fam'].startswith('hot_foil'): continue
    h = hank_pred(x['fam'], x['q'], exclude=x['o'])
    b = bench(x['fam'], x['t'], x['q'])
    if h and b:
        eH.append(h / x['landed'] - 1); eB.append(b / x['landed'] - 1)
print('\nTEST A — predicting real Hank landed cost (same orders, leave-one-out)')
print(' Hank-history:', summarize(eH))
print(' Old benchmark:', summarize(eB))

# ---------- TEST C: which predicts the price customers actually paid? ----------
rows = []
for x in O:
    m = market(x['fam'], x['q']); h = hank_pred(x['fam'], x['q'], exclude=x['o'])
    if m and h: rows.append((x, m, h))
kM = st.median([x['sell'] / m for x, m, h in rows])
kH = st.median([x['sell'] / h for x, m, h in rows])
errM = [math.exp(abs(math.log(kM * m / x['sell']))) - 1 for x, m, h in rows]
errH = [math.exp(abs(math.log(kH * h / x['sell']))) - 1 for x, m, h in rows]
mix = [math.exp(abs(math.log(math.sqrt(kM * m * kH * h) / x['sell']))) - 1 for x, m, h in rows]
print(f'\nTEST C — predicting the price customers actually PAID ({len(rows)} paid Hank orders)')
print(f' typical paid price = {kM:.2f}x market median  |  {kH:.2f}x Hank landed')
for name, e in [('market comps x k', errM), ('Hank cost x k', errH), ('blend (geo mean)', mix)]:
    print(f'  {name:18s} median miss {100*st.median(e):.0f}%   within 25%: {100*sum(1 for v in e if v<=0.25)/len(e):.0f}%')
byfam = collections.defaultdict(list)
for x, m, h in rows: byfam[x['fam']].append((x['sell'] / m, x['sell'] / h))
print(' paid price by family (median x market, x Hank landed, n):')
for f, v in sorted(byfam.items()):
    print(f'   {f:15s} {st.median(a for a,_ in v):.2f}x mkt  {st.median(b for _,b in v):.2f}x cost  n={len(v)}')

# ---------- TEST B: which signal separates won vs lost quotes? ----------
def auc(pos, neg):
    # probability a random won quote has a LOWER ratio than a random lost one
    s = 0; n = 0
    for p in pos:
        for q_ in neg:
            n += 1; s += 1 if p < q_ else 0.5 if p == q_ else 0
    return s / n if n else float('nan')

Q = []
for r in quotes:
    if not r['tiers']: continue
    t = r['t'] or ''
    fam = family(t)
    if not fam or fam == 'noncard': continue
    tiers = []
    for p in r['tiers'].split(','):
        try:
            a, b = p.split(':'); tiers.append((int(float(a)), float(b)))
        except Exception: pass
    tiers = [x for x in tiers if 50 <= x[0] <= 1500 and x[1] > 0]
    if not tiers: continue
    qq, price = min(tiers, key=lambda x: abs(math.log(x[0] / 250)))
    m = market(fam, qq); h = hank_pred(fam, qq)
    if not m or not h: continue
    Q.append(dict(n=r['n'], fam=fam, q=qq, price=price, rm=price / m, rh=price / h, won=r['paid'], nopt=r['nopt'], lr=r['lr']))
won = [x for x in Q if x['won']]; lost = [x for x in Q if not x['won']]
print(f'\nTEST B — won vs lost quotes, Mar–Sep 2026 ({len(Q)} card quotes: {len(won)} paid, {len(lost)} not)')
print(f'  AUC price/market : {auc([x["rm"] for x in won],[x["rm"] for x in lost]):.2f}')
print(f'  AUC price/Hank cost: {auc([x["rh"] for x in won],[x["rh"] for x in lost]):.2f}   (0.50 = coin flip)')
def bucketize(key, edges):
    out = []
    for lo, hi in edges:
        s = [x for x in Q if lo <= x[key] < hi]
        if s: out.append(f'{lo:.1f}-{hi:.1f}x: {100*sum(x["won"] for x in s)/len(s):.0f}% win (n={len(s)})')
    return out
print('  win rate by price ÷ market median:'); [print('   ', l) for l in bucketize('rm', [(0,1.0),(1.0,1.3),(1.3,1.6),(1.6,2.0),(2.0,3.0),(3.0,99)])]
print('  win rate by price ÷ Hank landed:');   [print('   ', l) for l in bucketize('rh', [(0,2.0),(2.0,2.5),(2.5,3.0),(3.0,3.5),(3.5,4.5),(4.5,99)])]
print('  margin of won quotes: median', f"{st.median(x['rh'] for x in won):.2f}x Hank landed;", 'lost', f"{st.median(x['rh'] for x in lost):.2f}x")
json.dump(dict(Q=Q), open('q_scored.json', 'w'))

# ---------- TEST A2: multi-technique builds — stacked benchmark vs Hank history ----------
FOILC = r'(gold|silver|copper|rose gold|white|black|holographic|holo|champagne|bronze|red|blue|green|pink|pigment)[^|,;]{0,25}foil'
def stacked(x):
    t, q = x['t'], x['q']
    fam = x['fam']
    if fam not in ('hot_foil', 'letterpress', 'emboss'): return None, 0
    base = bench(fam if fam != 'emboss' else 'emboss', t, q)
    if base is None: return None, 0
    k = {250: 0, 500: 1, 1000: 2}
    i = min(k.values(), key=lambda v: abs(math.log(q / [250, 500, 1000][v])))
    adds = 0; n = 0
    nfoil = len(set(m.group(1) for m in re.finditer(FOILC, t)))
    if fam == 'hot_foil' and nfoil >= 2: adds += [40, 65, 100][i] * (nfoil - 1); n += 1
    if fam != 'emboss' and re.search(r'(emboss|deboss)', t): adds += [57, 85, 120][i]; n += 1
    if fam == 'letterpress' and re.search('foil', t): adds += [40, 65, 100][i]; n += 1
    if re.search(r'(edge ?paint|painted edge|gilded|edge foil|gilding)', t): adds += [40, 60, 90][i]; n += 1
    if re.search(r'spot ?uv', t): adds += [50, 75, 110][i]; n += 1
    est = base + adds
    if re.search(r'(duplex|triplex)', t): est *= 1.3; n += 1
    return est, n
eS, eH2 = [], []
for x in O:
    s, n = stacked(x)
    if s is None or n < 1: continue
    h = hank_pred(x['fam'], x['q'], exclude=x['o'])
    if not h: continue
    eS.append(s / x['landed'] - 1); eH2.append(h / x['landed'] - 1)
print(f'\nTEST A2 — multi-technique builds (2+ processes), predicting real Hank landed')
print(' Stacked benchmark (skill add-on rules):', summarize(eS))
print(' Hank-history family median:          ', summarize(eH2))

# ---------- TEST D: expected gross profit per quote sent, by markup band ----------
print('\nTEST D — expected gross profit per quote SENT (win rate x (price - est. Hank landed))')
for key, edges, lab in [('rh', [(0,2.0),(2.0,2.5),(2.5,3.0),(3.0,3.5),(3.5,4.5),(4.5,99)], 'x Hank landed'),
                        ('rm', [(0,1.0),(1.0,1.3),(1.3,1.6),(1.6,2.0),(2.0,3.0),(3.0,99)], 'x market')]:
    print(f'  by price {lab}:')
    for lo, hi in edges:
        s = [x for x in Q if lo <= x[key] < hi]
        if not s: continue
        ep = st.mean([(x['price'] - x['price'] / x['rh']) * (1 if x['won'] else 0) for x in s])
        print(f'    {lo:.1f}-{hi:.1f}: win {100*sum(x["won"] for x in s)/len(s):.0f}%  avg price ${st.median(x["price"] for x in s):.0f}  expected GP/quote ${ep:.0f}  (n={len(s)})')

# ---------- TEST E: customer segment (needs 'dom' in quotes.json rows) ----------
PERSONAL = re.compile(r'^(gmail|yahoo|hotmail|icloud|outlook|aol|msn|me|mac|live|myyahoo|protonmail|gmx|aim|usa|cox|earthlink|comcast|passmail)\.(com|net|de|at)$')
dom = {r['n']: (r.get('dom') or '') for r in quotes}
if any(dom.values()):
    def seg(d):
        if PERSONAL.match(d) or d in ('privaterelay.appleid.com', 'use.startmail.com', 'kc.rr.com'): return 'personal email'
        if re.search(r'\.(gov|edu|org)$', d): return 'org/edu/gov'
        return 'company domain'
    print('\nTEST E — win rate and GP per quote by customer segment x markup band')
    for s_ in ('personal email', 'company domain'):
        print(f'  {s_}:')
        for lo, hi in [(0, 2.5), (2.5, 3.0), (3.0, 3.5), (3.5, 99)]:
            s = [x for x in Q if seg(dom.get(x['n'], '')) == s_ and lo <= x['rh'] < hi]
            if not s: continue
            ep = st.mean([(x['price'] - x['price'] / x['rh']) * (1 if x['won'] else 0) for x in s])
            print(f'    {lo:.1f}-{hi:.1f}x: win {100*sum(x["won"] for x in s)/len(s):.0f}%  GP/quote ${ep:.0f}  (n={len(s)})')
