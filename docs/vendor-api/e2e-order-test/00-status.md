# E2E-ORDER-1 · first fully agent-run 4over order (test customer → quote → pay → proof → 4over → tracking → customer notice)

**Owner:** Cowork, Austin chat "4over API" · opened Sat 24 Oct 2026 · status: **builds done 24 Oct 10:55; waiting for Austin's publish**

## The order
- **Product:** 100 × 2×3.5 business cards, 16pt matte/dull, full colour both sides. 4over product `91efff4d-de64-410a-8794-fc547022a7f2`, the same one as the 18 Oct API test. Cost ≈ $8.25 + $10 ground + tax.
- **Customer (simulated by Cowork):** the built-in test login `customer@printpeppermint.com` ("E2E Test", Peppermint Test Co.). It's flagged by `is_test_identity`, so it stays out of revenue stats.
  - The 4over job is still a **real** job (`vendor_api_jobs.is_test` = false, real Visa 7557) because it's created with kind `order`, not `test`.
- **Ship to:** Handy Bindery, 23170 Giaoma Ct, Clinton Township MI 48036 (validated: ground $10). Nicole receives the cards there.
- **Artwork:** a simple Peppermint "API test card E2E-001" front/back, made by the prepress agent from the customer's brief. That tests prepress too.

## The 12 steps and who does each
| # | Step | Who / how | Status |
|---|---|---|---|
| 1 | Customer fills the quote form | Cowork as the customer: POST `functions/v1/submit-quote` (same call as /custom-quote), test email | ready |
| 2 | Quote generated (with NB Pro render) | Quote Autopilot (scheduled Cowork task) | ready; check it doesn't skip test identities |
| 3 | Customer asks a follow-up; agent answers | Cowork as customer: POST `/api/public/quote-addition` (access token). The Quote Autopilot reply step answers (the Reply Responder has been off since 23 Oct) | ready |
| 4 | Customer pays → live order | **Austin pays the quote with his card** on the pay link (real Stripe path → webhook → order) | needs Austin (2 min) |
| 5–6 | Prepress makes the proof + print-ready file | Orders Autopilot / prepress agents: `proof.upload` → (after approval) `package.build_draft` + `package.publish` | ready |
| 7 | Customer approves the proof in the portal | Cowork drives the built-in browser signed in as the test customer (`approve_proof`) | needs Austin to sign in once as customer@ |
| 8 | Package uploaded + sent to 4over | **BRIDGE-AUTO-1** ops actions `vendor_job.draft/quote/upload/submit`, policy-gated (`auto_submit`, ≤ $50 a job for agents) | **built 24 Oct 10:55; needs publish** |
| 9 | 4over "FYI proof" | None needed: we send `skip_conformation: true`, so 4over sends no preview email. If a job still lands in "Awaiting Preview Approval", the status check flags "needs us". | done |
| 10 | 4over production | 4over (~4 business days) | n/a |
| 11 | Pull UPS tracking | poll cron 1799 every 2 h (`/orders/{job}/status` + `/tracking`) + BRIDGE-AUTO-1's read 20 min after submit | ready after publish |
| 12 | Tracking into the order → customer shipping email | `markShipped` → `shipments` + `notify-order-status`. BRIDGE-AUTO-1 makes sure test-identity orders still notify. | ready after publish |

## Builds this needs (24 Oct window)
- **ADDRESS-GUARD-1:** no silent `[]` shipping; address validation + safe auto-correction; Needs-you on unverified addresses; canary + 4over-down alerts; fixed reference ZIPs.
- **BRIDGE-AUTO-1:** agent actions + submit policy + notify for test-identity orders.
- **QS-PRICE-RULE-2:** unrelated price raise, the same publish.
- Then **Austin publishes.**

## Switches (money gate, Austin)
- `vendor_api_settings.auto_submit = true`, `auto_submit_max_job_cents = 5000`, for this test. Austin, 24 Oct: "I'd like to see it in a completely agent-forward, automated way… I don't mind paying."
- Flip it back off after the test unless Austin keeps it.

## Watch-outs
- The Quote Autopilot / Orders Autopilot may skip `is_test_identity` customers. If so, that's a finding: we add an E2E exemption for this one quote rather than faking the step.
- The customer emails go to customer@printpeppermint.com. Test-account guards stop inbound loops (`addressesHitTestAccount`).
- Firewall: no vendor names in anything the "customer" sees.

## Results log
(fill in as each step completes: time, ids, what broke, fix)
- **24 Oct 06:25:** E2E-PREP-0877 dropped. Austin: Francis already submitted Soundtoys 0877 by hand, so use a made-up cheap order instead.
- **24 Oct 07:01:** QS-PRICE-RULE-2 built (unrelated price raise, same publish).
- **24 Oct 10:33:** the E2E-PREP-0877 run (06:35) left a draft job + package on 0877. Both removed by SQL; nothing was charged. Its useful findings:
  - `/requirements/products` needs a `products` array
  - `/files` returns `pdf_uuid`
  - bleed now comes from the vendor requirement
  - all 8 files passed preflight; product 0877 cost $46.57, ground $20.53
- **24 Oct 10:31:** ADDRESS-GUARD-1 started after a 3.5 h queue stall. BRIDGE-AUTO-1 is queued behind it. Result check at 12:40 UTC (`trig_0186cRYmzGV4b1yH47Jgvouk`).
- **Next:** Austin publishes → turn on `auto_submit` (≤ $50) → step 1 (Cowork submits the test quote).
- **24 Oct 10:47:** **ADDRESS-GUARD-1 built.**
  - `resolveShipTo` (exact / safe correction / ADDRESS_UNVERIFIED / NO_SHIPPING_OPTIONS, 24 h cache)
  - panel buttons: Use this address / Edit / Ship as entered
  - submit guard
  - background check on paid orders → Needs-you + Telegram
  - weekly canary, 4over-down alert (8 s timeouts, read-only retries)
  - reference ZIPs fixed; 18 tests
  - **One older Telegram alert test fails** (untouched area); look at it later.
- **24 Oct 10:55:** **BRIDGE-AUTO-1 built.**
  - ops actions `vendor_job.draft/quote/upload/submit/status` (`src/lib/vendor-bridge/auto.ts`, `ops.server.ts`), policy-gated submit → Needs-you on any failed check
  - settings `auto_submit_max_job_cents`, `auto_submit_products` (migration applied)
  - shipped → shipments + notify; test-identity orders notify
  - 28 tests, 247 pass, build passes
  - Only tested against a mocked 4over: **the E2E run is the first real test.**
  - Its migration also locked the `_bak_quote_notes_20261024` backup table (security finding closed).
- **24 Oct 10:56:** the duplicate ADDRESS-GUARD-1 RESEND ran as a no-op.
- **Next:** Austin publishes → set `auto_submit=true`, `auto_submit_max_job_cents=5000` → step 1.
