# V1-SPEC-1b: get the card Studio under the upload limit, deploy V1-SPEC-1 to a test-only copy and run its prove-it

*Taste loop fix, round 11. Sent 7 Oct 2026 ~11:05 UTC by the Studio taste-loop scheduled task (wait=false). BUILD only, no publish.*

This message is one job: finish it in this turn and don't pick up other queued work. BUILD only: do NOT publish (Austin publishes). Do not change `studio_brain`, `render_mode`, `sn_config`, any price or pricing rule. **Do not redeploy the production `ai-card-visualizer` slug, or any other production edge function**: real customers use them and Austin decides when they change. DB changes additive only; no foreign keys. Do not grow the shared `AGENTS.md` (about 5,095 of 5,120 bytes); use `src/lib/studio/AGENTS.md` for any new rule. Test spend cap: $15 of image/model calls in total.

## Why
V1-SPEC-1 (your 07:14 reply, commit `911ed05d`) built the business-card fixes: hard-constraint locks, one resolved spec, the spec ↔ photo check and supplier names stripped before storage. But you reported that **`ai-card-visualizer` can't be uploaded**: with the shared code it carries it is about 4.7 MB, the limit is about 4.5 MB, and almost all of it is `supabase/functions/_shared` code it doesn't use. So none of V1-SPEC-1's back end is live, a publish won't change that, and the prove-it runs never happened.

Meanwhile real V1 business-card customers keep failing. Both real sessions graded in round 10 failed: `9c5135aa-9de9-480a-9727-3d50de731de8` and `11c6b556-9771-4bd6-aaf9-4426b2d5fd81` (details in the V1-SPEC-1 brief). The same failures still show on the test door today (round 11):
- `81b31322-071c-48e4-aae0-fce4247af9e4` shows "Cordenons Wild Black", "PANTONE 621 · You named this ink" (the customer named no ink), a white-foil edge on a black-edge brief, an unasked spot UV, and a missing email.
- `312e07b0-1f7f-472e-97c7-74829186e53c` shows "Fedrigoni Materica Kraft" and "Gmund Heidi Soft Kraft", plus 530 gsm on a 600 gsm brief.

## What to build
1. **Make the card Studio carry only what it uses.**
   - Find what makes `ai-card-visualizer`'s upload 4.7 MB: list the biggest files under `_shared` and which ones the card Studio actually imports, directly or through another file.
   - Bring it well under the limit (target ≤ 4.0 MB), for example by moving big data or prompt files that only the V3/wedding Studios use out of the card Studio's import graph, splitting a barrel file, or lazy-importing a heavy module.
   - **No behaviour change for any other function:** imports may move, logic may not.
   - Report the before and after sizes.
2. **A size guard so this never silently happens again.** Add a test or build check that estimates each Studio edge function's upload size (`ai-card-visualizer`, `ai-wedding-visualizer`, the `sn-*`/Studio-next functions, `classify-brief-product`, `resolve-product-intent`) and fails above 4.2 MB. Report every function's current size and its headroom.
3. **Deploy the V1-SPEC-1 card Studio to a test-only copy.** Deploy it as a separate slug, e.g. `ai-card-visualizer-next`, that only accepts `is_test_run = true` calls. Leave the production `ai-card-visualizer` as it is.
4. **Run the V1-SPEC-1 prove-it on the test copy** (`is_test_run = true`, within the $15 cap) and report, for each run, the session id, each concept's stored `product_name`, `paper` and `finishes`, the `render_diagnostics.constraints` lock and the `spec_check` result per hero:
   - "Business cards, black card with white ink only, black edges, black and white only. 100 cards." Expect all 3 concepts on black stock with white ink or foil only and black edges; no triplex with white layers, no Pantone, no spot UV.
   - "Business card for a photographer, 250 cards, bright white cotton, one-colour letterpress in cream, logo as a deep blind deboss, QR code on the back with the website written underneath." Expect one cream ink only, an inked QR and the URL under it in every concept.
   - "Rounded-corner business cards with gold foil on navy, 500." Expect rounded corners visible in every hero, foil named "gold foil", and no supplier names in any stored field.
5. **Tell us exactly what a go-live needs.** List the steps for Austin to switch production to the new card Studio (redeploy the `ai-card-visualizer` slug, publish the front end for the results-card filter) and the rollback for each. Also say whether the V1-COPY-1 edge functions (`ai-wedding-visualizer`, `classify-brief-product`, `resolve-product-intent`) are deployed or blocked by the same limit.

Reply with a short summary covering:
- the size before and after, and the size table;
- the test slug;
- the session ids, the stored spec fields per concept and the `spec_check` results;
- the files changed;
- the credits used;
- the go-live steps and rollback.
