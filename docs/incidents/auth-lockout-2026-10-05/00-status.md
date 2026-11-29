# Incident: customers signed out when opening their order (AUTH-LOCKOUT-1)

**Opened:** 6 Oct 2026 ~00:15 Berlin (5 Oct 22:15 UTC), Cowork, from Austin's texts with Chad Montgomery (PP-2026-0726).
**Severity:** P0. From ~15:30 UTC on 5 Oct, every signed-in customer who opened an order or quote page was signed out on all devices.
**Status:** contained at 22:24 UTC (DB). Permanent fix built at 22:41 UTC; **front-end half waits for Austin's publish.** DB check 6 Oct morning: zero sign-in loops for any customer since 22:24 UTC.

## Impact (customer_login_events bursts, 5 Oct UTC)
| Customer | Sign-ins | Window | Told it's fixed? |
|---|---|---|---|
| Chad Montgomery (PP-2026-0726) | 46 | 21:06–22:01 | ✅ email 22:45 UTC (thread 1a10e0ab5a9d6da3) |
| Jonathan Jens Beiningsson (jonathan@sts.is, PP-2026-0683 sample kit, Iceland) | 18 | 21:35–22:11 | ✅ 6 Oct, order thread + email (cmd 6ab5a014), bundled with his $50 shipping pay link (amendment #2 `6bfe7da2`) |
| Kory Cooper (cooperstonesolutions.com) | 7 | 21:19–21:58 | not yet (Austin decides) |
| Lindsey Saletta (lcsleadershipsolutions.com) | 8 | 15:33–15:45 | not yet |
| Rey Velez (tbtes.net) | 8 | 17:57–18:04 | not yet |

## Root cause (confirmed)
1. COMP-KIT-1's migration (live on save) added `orders.comp_quote_id → quote_requests(id)`. A second FK between the same two tables makes the PostgREST embed `quote_requests(...)` from `orders` ambiguous (PGRST201). The published order page uses that embed, so it failed. Lovable confirmed the same error on another two-FK pair, and 200 on the order lookup after the drop.
2. `ProjectDetail.tsx` called `signOut()` (global scope) whenever the order failed to load, then redirected to login and back to the same order: a loop that wiped all of the customer's sessions.
3. Recovery dead ends: code boxes fixed at 6 digits (customer received 8); `mint_access_grant` overwrote the token, so every new email killed older "Track your order" links; the dead-link page ignored a signed-in owner.

## Fix
- **Live (DB, 22:24 UTC):** FK dropped and schema reloaded. Lovable added a validation trigger in its place. Never re-add the FK.
- **AUTH-LOCKOUT-1 (`umsg_01m472smjwf8cvf3e3vaty51d0`), built 22:41 UTC:**
  - **Live on save:** multi-token job links (196 carried over; older links survive newer emails, tested); lockout alarm (Needs you, once per customer per hour, flags open live chat); hourly canary schedule.
  - **After publish:** no sign-out on load errors (calm error / "not on this account" states); local-scope sign-out everywhere; 6–8 digit code boxes; dead-link page sends a signed-in owner to their order and offers a fresh-link form; canary runs. Magic-link email with the code also needs the auth-email-hook deployed.
  - **Not done:** post-publish canary hook (none exists); red tile (alerts panel removed); anonymous dead-link hits can't be matched; already-replaced links can't be revived; no signed-in click-through yet.
- ⚠️ **The canary fails hourly until Austin publishes**, so expect "order page check failed" Needs-you items. Ignore them until publish, or treat any after publish as real.

## Prevention (rules written)
- Standing override 2026-10-06 (`claude/agent-ops/standing-overrides.md`, top block).
- Lovable project rules file: never add a second FK without hinting embeds; no sign-out as an error handler.
- Vitest guards: unhinted multi-FK embeds and automatic `signOut(` fail the build.

## Why Chad says "not seeing any results" (DB check, 6 Oct ~01:00 Berlin)
The lockout was the last straw, not the cause. His job never touched the autonomous pipeline:
- QR-2026-1186 came in via the quote form 28 Sep 19:06 UTC; quoted by hand 29 Sep 13:13 (~18 h). No Studio/nano session, no agent_commands on the quote or order, ever.
- He asked for **gold foil** and **cotton stock** at the outset; the quote said **copper** on 16pt off-white uncoated. He had to ask for gold twice (29 Sep, 2 Oct). Envelopes / flap return address never answered.
- He paid $595 on 29 Sep (cards only, the $95 vectorize add-on was not bought, so his AI raster mark is still not vectorised).
- 7 days in `proofing`, no proof, no designer assigned (`assigned_designer_id` null). Only human posts: "designer will prepare your proof shortly" (30 Sep) and "Everton will prepare… Gold and Antique" (3 Oct). Nothing since.
- Paid before 1 Oct, so the Proof desk files it as **legacy To proof** (IA-1 audit lists 0726 past SLA). The Orders Autopilot works new orders, so this one fell between the old human flow and the new agent flow.

## PP-2026-0683 Jonathan (Iceland sample kit), closed out 6 Oct (Austin: "handle all of this")
- History: Francis quoted $84 DHL (22 Sep) → Austin honoured the chat's €24, amendment #1 $27.50 **paid 30 Sep** → Bailey asked 5 Oct 10:10 UTC for an extra $50 (with $50 credit on his first order) → Jonathan agreed 21:47 UTC and asked for a link + delivery time, then hit the lockout.
- 6 Oct: `order.amend` (cmd `6ab5a014`, dry run `a07cfe6c` clean) → amendment #2 `6bfe7da2-a498-420f-8700-30bad4f18b6c`, $50, persistent link `https://www.printpeppermint.com/pay/amendment?id=6bfe7da2-a498-420f-8700-30bad4f18b6c` (verified: opens a live $50 Stripe checkout for jonathan@sts.is, no VAT). Same message told him the sign-out bug is fixed, kit ships within 1 business day of payment with tracking the same day, tracked delivery usually 3–7 business days, and the $50 credit stands.
- Internal note to @Bailey (cmd `e6f20fd6`): ship on Paid, post tracking; if kits aren't in hand, say so today.
- **Open:** the $50 first-order credit is only recorded (amendment admin_note + thread). A Stripe coupon (like NATALIE15) was blocked by the permission check; Austin (or a session he approves) creates `JONATHAN50`, $50 off, once, restricted to jonathan@sts.is, and logs it in `admin_coupons`.
- Webhook marks the amendment paid → Bailey ships → tracking on the thread.

## Open / next
1. **Austin: publish** (ships AUTH-LOCKOUT-1 plus the ~15 queued jobs). After publish: open one real order as the test customer, then confirm the canary goes green.
2. Austin decides whether Kory, Lindsey and Rey get a short "that was a bug on our side, it's fixed, please sign in again" note. **Default:** Orders Autopilot sends it on each order thread at its next run unless Austin says no by 09:00 Berlin, 6 Oct.
3. **PP-2026-0726 proof is 7 days late** (see section above): vectorise his mark (comp the $95), proof gold + antique gold on a cotton option, answer envelopes. Same-day.
4. Sweep the other legacy To-proof orders (0504, 0645, 0708, 0716, 0725, 0729, RPP-0551, RPP-0565) into the Orders Autopilot so none sit unowned.
5. COMP-KIT-1 test orders PP-2026-0763/0764 still show `production`; cancel them (carried over).
6. Verify the Auth email OTP length in Lovable Cloud → Auth settings (Lovable couldn't read it). The boxes accept 6–8 either way.
7. JONATHAN50 coupon (see 0683 section).

## Log
- 22:15 UTC: diagnosis started (SMS + live chat screenshots from Austin).
- 22:24 UTC: FK dropped, schema reloaded.
- 22:26 UTC: AUTH-LOCKOUT-1 sent.
- 22:41 UTC: AUTH-LOCKOUT-1 done (preview).
- 22:45 UTC: retry email to Chad from info@; internal note on PP-2026-0726.
- ~23:00 UTC: Cowork traced Chad's frustration to the proof gap (section above).
- 6 Oct morning: Jonathan (0683) told it's fixed + $50 pay link sent; Bailey briefed. No loops since 22:24 UTC.
