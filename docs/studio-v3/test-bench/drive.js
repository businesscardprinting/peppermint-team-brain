// Peppermint Studio test bench driver. Usage: node drive.js <tag> <briefsJsonFile>
// Talks to the live Studio through the test door like a customer, captures Photo + Flat proof + page text.
// R24: never answer identity chips ("Is this you?" etc.) — a "No" inside one is skipped.
const { chromium } = require('playwright');
const fs = require('fs');
const [,, tag, briefFile] = process.argv;
const cfg = JSON.parse(fs.readFileSync(briefFile, 'utf8')).find(b => b.tag === tag);
const KEY = process.env.STUDIO_KEY;
const IDENTITY = /(is (this|that) you|are you\b|is this your (company|business|brand)|returning customer|signed in as)/i;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 1800 } });
  const t0 = Date.now(); const log = m => console.log(`[${tag} ${Math.round((Date.now()-t0)/1000)}s] ${m}`);
  await p.goto(`https://www.printpeppermint.com/studio?k=${KEY}`, { waitUntil: 'networkidle', timeout: 60000 });
  await p.waitForTimeout(2000);
  const ta = p.locator('[data-testid="studio-composer"] textarea').first();
  await ta.fill(cfg.brief); await ta.press('Enter');
  const clicked = new Set(); let lastClick = 0; let state = ''; const prefs = cfg.prefs || [];
  while (Date.now() - t0 < 9 * 60 * 1000) {
    await p.waitForTimeout(3000);
    state = await p.evaluate(() => [...document.querySelectorAll('[data-state]')].map(e => e.getAttribute('data-state')).join(','));
    const renders = await p.evaluate(() => [...document.querySelectorAll('img')].filter(i => /\/renders\//.test(i.src)).length);
    if ((/photo|fallback/.test(state) || renders > 0) && Date.now() - t0 > 60000) { log('state ' + state + ' renders ' + renders + ', letting extra views finish'); await p.waitForTimeout(75000);
      // keep the page open (max 7 more min) so we can see whether server-resumed views ever reach the page
      const tWait = Date.now(); let n = renders;
      while (Date.now() - tWait < 7 * 60 * 1000) { n = await p.evaluate(() => new Set([...document.querySelectorAll('img')].filter(i => /\/renders\//.test(i.src)).map(i => i.src.split('?')[0])).size); if (n >= 4) break; await p.waitForTimeout(15000); }
      log('distinct render images on page: ' + n + ' after ' + Math.round((Date.now() - t0) / 1000) + 's'); break; }
    for (const bt of await p.$$('button:visible')) {
      const txt = ((await bt.innerText()) || '').trim().replace(/^\d+\s*\n\s*/, '');
      const repeatable = /^(You decide|Decide for me|Done)$/i.test(txt);
      if (!txt || (clicked.has(txt) && !repeatable)) continue;
      if (prefs.includes(txt) || /^(You decide|Decide for me|Done|Accept|No)$/i.test(txt)) {
        if (repeatable && Date.now() - lastClick < 2500) continue;
        if (/^No$/i.test(txt)) {
          const ctx = await bt.evaluate(el => { let n = el; for (let i = 0; i < 4 && n.parentElement; i++) n = n.parentElement; return (n.innerText || '').slice(0, 400); }).catch(() => '');
          if (IDENTITY.test(ctx)) { log('skip identity chip: ' + ctx.replace(/\s+/g, ' ').slice(0, 80)); clicked.add(txt); continue; }
        }
        try { await bt.click({ timeout: 2000 }); lastClick = Date.now(); clicked.add(txt); log('click ' + txt); await p.waitForTimeout(800); } catch (e) {}
      }
    }
  }
  log('final state ' + state);
  await p.screenshot({ path: `out/${tag}-page-photo.png`, fullPage: true });
  const flat = p.getByRole('button', { name: 'Flat proof' }).first();
  if (await flat.count()) { await flat.click(); await p.waitForTimeout(4000); await p.screenshot({ path: `out/${tag}-page-flat.png`, fullPage: true }); }
  fs.writeFileSync(`out/${tag}-text.txt`, await p.evaluate(() => document.body.innerText));
  fs.writeFileSync(`out/${tag}-meta.json`, JSON.stringify({ tag, brief: cfg.brief, state, startedAt: new Date(t0).toISOString(), secs: Math.round((Date.now()-t0)/1000) }));
  await b.close();
})();
