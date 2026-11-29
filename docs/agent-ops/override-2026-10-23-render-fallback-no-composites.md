# Override 2026-10-23 ~20:15 UTC (Austin, Cowork): never ship stand-in renders; Higgsfield → our own Google key → re-shoot

Austin: "Anybody who got less than stellar renderings ... whenever the Higgsfield turned off and Nano Banana Pro was not accessible anymore, should get new renders now sent to them." / "We have Google Nano Banana Pro directly piped in via API in Lovable. So if Higgsfield, for whatever reason, ran out of credits, we should intuitively switch to our direct API." / On Soner (QR-2026-1570): "please don't hold on the quote ... I know he hasn't sent artwork, but that doesn't mean we can't send him a preliminary quote."

## Rules (every agent and Cowork chat that renders)
1. **Render route order:**
   1. Higgsfield `nano_banana_pro` (2K = 2 credits, about $0.10).
   2. If the Higgsfield balance is under 50 credits, or a job fails for credits or an outage: our own Google key, through the Ops Bus `render.nbp` (RENDER-DIRECT-1; 2K about $0.134 per image, capped at 150 images or $30 a day).
   3. Until `render.nbp` is live: ElevenLabs `gemini-3-pro-image` (the same Google model) with our renders as references, not prompt-only.
   Local composites (flats pasted onto an AI backdrop) are a draft step only. They are never the final image, unless all three routes are down.
2. **Best recipe (tested 23 Oct):** build the exact flats locally, composite them onto the plinth, then run Nano Banana Pro on that composite with a "re-photograph this exact scene, keep every word, make the materials real" prompt. QA every word at full resolution. NB Pro still changes small phone numbers and URLs sometimes (QR-1585 macro, QR-1581, 1549, 1563): retry stricter, crop the contact lines out of the macro, or skip.
3. **Low balance is an alarm, not a fallback.** If Higgsfield is under 200 credits at the start of a run, say so in the run report and push once to Austin. Never let the balance hit zero quietly. The 22 Oct run-out went unnoticed for 29 hours.
4. **Re-shoot rule:** if a quote went out with stand-in images, send real renders as soon as a route is back. Skip a thread when it is paid, held, or the customer is waiting on an answer; that answer comes first, with the new photos attached.
5. **No artwork never blocks a price** (v2.6 restated). Austin's specs from a call are enough: price them, render from the public logo or wordmark, and ask for the files after the prices.

## Applied 23 Oct
- Soner @ Cleantiful (QR-1570): preliminary quote sent (msg 76d92b9a), 32pt double vs 48pt triple black uncoated, white foil + deboss logo, back flat white or matte silver.
- Re-shoot sweep, 32 quotes checked:
  - **17 got new Nano Banana Pro photos.** 14 were emailed. 3 were posted to the portal only: Bridget QR-1550 (her email address is suppressed), and Manon QR-1547 and Frau Michel QR-1571 (the translation step holds non-English agent emails).
  - **15 were skipped:**
    - 9 had the customer waiting on an answer: 1541, 1411, 1553, 1559, 1557, 1561, 1444, 1569, 1560.
    - 4 failed QA after retries: 1549, 1581, 1563, 1562.
    - 2 were already photographic: 1477, 1554.
  - Also untouched: 2 held by Austin's Cowork chats (1573, 1578) and 4 paid (1587, 1572, 1575, 1542).
- RENDER-DIRECT-1 (`claude/ai-spend/lovable-prompt-RENDER-DIRECT-1.md`) is queued for the 24 Oct 06:00 UTC window.
