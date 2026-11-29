# Margin program · 00-status (opened Sun 15 Nov 2026, Cowork, Austin chat; updated 16 Nov ~09:40 UTC)

Trigger: PP-2026-1096 (Evan, 500 pocket folders) sold at $745 against a real cost of $747.75 (0.96x). Austin: "mission critical for the financial health and overall stability of our organization."

**16 Nov reality check:** the program's parked SQL + saved code broke the quote page and quote sends (15 Nov ~12:00 → 16 Nov 08:30). Fixed; see `claude/incidents/quote-page-down-2026-11-15/00-status.md`. New laws that govern everything below: `override-2026-11-16-money-path-stability.md` and `override-2026-11-16-schema-first-law.md`. Austin (16 Nov ~09:20): still wants margin changes, "but NOT if it is going to break my whole site". So from here: **one change at a time, publish + canary green before the next.**

## The rule (written)
- `claude/agent-ops/override-2026-11-15-real-cost-market-floor-call-first.md` (**v3**): 2.5x true landed from every source; padded freight; vendor tax inside landed; never below market; call-first at $2,000+ / estimated non-card / heavy without solid cost. **Ladders: Custom follows 2.5x true landed; Quick Ship / Standard stay on the 17 Oct rule** (Austin 15 Nov: "Custom only"; Quick Ship is the cheaper, fast door, by design since Oct).
- `override-2026-11-15-way-off-price-amendment.md`: paid orders under 1.5x → apology amendment at 2x, normal 3.3x shown, pay / store credit / refund.
- Closer card §7 (2.5x floor), §2.15 call-first, §9 reads all `override-2026-1*` files. Memory `topics/pricing.md` updated (incl. Custom-only).

## Where each build stands (16 Nov ~09:40 UTC)
| Job | State |
|---|---|
| PRICE-BOOK-ALL-1 (+ rpc fixes) | **Live.** 9,195/9,200 partner products priced. |
| PRICE-BOOK-ALL-1b | **Live** (migration 0725): monthly syncs, 1st Sunday. `vendor-catalog-continue` still runs every 2 min (check if still needed). |
| MARGIN-GUARD-2 core | **Installed, enforcement OFF.** Triggers disabled; order-paid snapshot passive; no auto call_first. |
| MARGIN-GUARD-2b / activation | **Parked, Austin-only.** Not before the "non-card" classifier stops flagging business cards. |
| STABILIZE-1 (other chat) | **Built, clean** (`docs/stabilize-1-report.md`): migrations 0726–0728, hourly money canary (first run 6/6), zero new schema drift, front-end fixes. Needs publish. |
| CUSTOM-LADDER-1 | **Built, clean** (`docs/custom-ladder-1-report.md`): Custom painted edge $410/$520/$700, Custom letterpress 250 $700/$720 (code + DB rows live, 5 audit rows); Standard/Quick Ship unchanged; QR-2059 200 + Stripe reached; canary passed; 0 new drift. Needs publish for the code side. |
| INVOICE-RECON-1 / CAPTURE-1 | **Code built, SQL not applied.** Deliberately HELD until Austin has published and the canary is green after publish (one change at a time). Then: remaining recon/capture SQL + crons, Hank 9.5 allocation (28/28 lines → 14 orders), PP-2026-0305 check, money-path check at the end. Admin-only. |
| Gmail capture | Needs Austin to connect Google Mail in Lovable: https://lovable.dev/connectors/google_mail/connect?workspace=xNqqGVCFtsu9ZVA6SH5J |
| Weekly agent sweep | `trig_01BNeBcpnUzfK5QUX8xEHFuz`, Sun 19:47 UTC, Sonnet (~$2–3.50/month). |

- Audit of the last 30 days: `claude/pricing/margin-audit-2026-11-15.md`.
- **PP-2026-1096:** amendment sent 15 Nov 12:28 UTC; waiting on Evan's pick. `claude/orders/pp-2026-1096-riecke/00-status.md`.

## Open for Austin
1. **Publish now** (STABILIZE-1, SCHEMA-DRIFT-GUARD-1, CUSTOM-LADDER-1, plus REORDER-ZERO-1 / ADMIN-THREAD-FIX-1 from the admin-bugs chat; all report clean). Then check Agents → Health after the next :17 canary run.
2. Connect Google Mail in Lovable (link above).
3. Where do Hank's invoices arrive?
4. Later, separately: margin enforcement on (after the classifier fix).

## Next step
After Austin publishes and the canary is green: send the INVOICE-RECON-1 / CAPTURE-1 apply (admin-only, money-path check at the end). Watch Evan's reply.
