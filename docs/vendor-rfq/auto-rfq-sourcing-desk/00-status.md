# Auto-RFQ + Sourcing Desk · kickoff (review before any Lovable send)

Written 24 Nov 2026 (Cowork, call-prep chat), from Austin's voice note on Julia Dean's job (QR-2026-2201/2203).
This extends the 18 Nov vision (`claude/vendor-rfq/bid-board-vision-2026-11-18.md`) and the RFQ → PO lane (`claude/vendor-rfq/rfq-to-po/00-status.md`). That lane still owns award → PO. This doc owns what happens before the award: fan-out, replies, comparison and the pre-call brief.
**Nothing has been sent to Lovable.** Austin asked to look at mockups first. Mockups (Design canvas, 4 artboards, sample numbers): https://claude.ai/artifact/NtmoSGGJhF17XawUQWPapv
1. Staff compare drawer (sea/air toggle)
2. Vendor portal on a phone (EN/中文)
3. Pre-call brief
4. Intake → auto-RFQ strip

## What Austin asked for (24 Nov)
- **Fan-out on every request.** Every quote request (form, AI Studio, email) fires RFQs to 3–5 vendors automatically and lands on the RFQ sheet / Ops Grid.
- **An easy reply path for vendors.** A dedicated RFQ inbox or a portal, not replies scattered across info@ and WhatsApp.
- **A sourcing-manager agent team (Opus)** reads the replies and builds landed cost plus talking points, so they're ready before the customer call.
- **Boat vs air on every bid.** Sea is about 8 weeks, air about 4. Both are always quoted.
- **AI comparison across vendors per project.**
- Mockups first, then kickoff.

## Where we are today (live DB, 24 Nov 13:00 UTC)
| Thing | Number | Meaning |
|---|---|---|
| Vendor quote requests | 854 total, 204 in the last 7 days | Volume is real: about 30 a day |
| ...with a vendor answer recorded | 61 (7%) | Answers live in Gmail and WhatsApp, not the system |
| RFQ rounds / recipients | 67 / 537 | Round tables exist (VENDOR-HUB-1) |
| ...recipients with a landed number | 11 | No comparison is possible today |
| Quote requests, last 7 days | 158 | About 23 a day; maybe 1 in 3 needs a factory price |
| Vendor directory | 452 vendors | Big enough to fan out from |
| Bids / PO tables | none | RFQ-BIDS-1 and PO-1 are written, never sent |
| `vendor.request_quote` | **broken since 19 Nov** | `operator does not exist: timestamp with time zone * integer`, so every agent RFQ fails. Today's 7 RFQs went by hand from Gmail. |

Built but not published: RFQ-SHEET-1 (Ops Grid Quotes tab). Never sent: RFQ-DESK-1 (retired into RFQ-BIDS-1), RFQ-BIDS-1, PO-1.

## The design in one picture
```
Quote request (form · Studio · email · ticket)
   │  spec card auto-built (product, size, stock, print, finishes, qty tiers, ship-to, need-by, rasters)
   ▼
Spec gate ── incomplete? → estimator fills gaps (Needs you), no RFQ yet
   │ complete
   ▼
Match 3–5 vendors (capability tags × region × MOQ × win-rate × speed)
   │  auto-send for allow-listed categories · draft + one tap for the rest · new vendors = Austin only
   ▼
RFQ round PP-XXX-YYYY-MM  →  email from rfq@ (EN + 中文) with a reply token + portal magic link
   ▼
Replies land in rfq@ / portal  →  Haiku parser → structured bids (tier × freight: SEA / AIR · tooling · samples · lead time)
   ▼
Sourcing Analyst (Sonnet; Opus on big jobs) → landed cost per bid, at Peppermint's sell price
   │  comparison: cheapest · fastest · best value · risk flags · questions to ask the vendor
   ▼
Pre-call brief on the quote + the call prep page  ·  v2 price suggestion (Needs you to approve)
   ▼
Award → PO (RFQ → PO lane)
```

## The five pieces

### 1. Spec card + spec gate (no AI to run it; uses the existing quote JSON)
- Every quote option gets a normalised spec card. The fields are the bid-board ones plus **freight modes wanted** (default: SEA and AIR for any China or overseas vendor; ground only for US vendors).
- **Gate:** auto-RFQ fires only when the card has size, qty tiers, material, print method, ship-to country and at least one raster.
  - An incomplete card becomes a "Spec gap" chip on the quote, and the estimator fills it in.
  - Why: a vague RFQ wastes vendor goodwill, and they stop replying.

### 2. Fan-out (SQL + rules, $0 AI)
- Pick 3–5 vendors from `vendor_directory`. Score = capability match × region fit × MOQ fit × reply speed × win rate (once we have awards) − "asked twice this week" fatigue.
- **Auto-send** for allow-listed categories once the gate passes. Proposed list: rigid boxes, folding cartons, mailers, metal badges/pins, labels/stickers, NFC/plastic/metal cards, acrylic.
- **Draft-and-tap** for everything else, and for any job over $3k landed.
- **Never** auto-RFQ: new vendors (Austin only), source files (rasters only), customer names or emails, our sell price.
- **Cap:** at most 12 vendor emails per vendor per week, merged into a daily digest once the portal exists.
- Round code: `PP-<CAP>-YYYY-MM` (what I used today: PP-JKC / JKB / JKS-2026-11).

### 3. Reply path: rfq@ inbox first, portal second
- **Now (cheap, works with WhatsApp-style vendors):**
  - A dedicated mailbox, `rfq@printpeppermint.com` (Google Workspace alias or group, so no new seat).
  - Every RFQ is sent from it with Reply-To `rfq+<round>.<recipient-token>@printpeppermint.com`. The reply maps to the exact vendor and round with no guessing.
  - A Gmail watcher (the same bridge as the vendor-invoice inbox) files each reply on the recipient row, with attachments.
  - info@ stays clean.
- **Next: vendor portal (VENDOR-BID-1).**
  - One magic link per vendor, phone-first, EN / 中文.
  - Rows per open job: price per tier, tooling, sample cost, **SEA total + days**, **AIR total + days**, can/can't, question, file.
  - "Submit all" sends everything at once; vendors can also paste a CSV.
  - Every email still carries the link, so a vendor can answer either way.
- WhatsApp vendors (Hank, Bogdan): Francis pastes the reply into the round, and the parser handles it the same way.

### 4. Bids, landed cost, air vs sea (RFQ-BIDS-1, amended)
- `vendor_rfq_offers`: one row per vendor × tier × freight mode. It holds unit price, tooling, sample, freight, duty estimate, lead time to door and currency/FX. Landed USD is computed.
- **Air vs sea:** both are stored. The comparison shows two columns per vendor. The customer quote can show both as delivery options, e.g. "Standard (~8 weeks)" and "Express (~4 weeks)", priced with the same multiplier on each landed cost.
- Badges: cheapest landed · fastest to door · best value (price × speed × vendor score) · ⚠ flags. Flags cover a missing tier, a tooling surprise, MOQ above our qty, a quote expiring before the need-by date, or a lead time that misses the event.
- Sell price and margin chip: owner-only, at the category multiplier (2.5× default, the pricing rules stay Austin's).

### 5. Sourcing Analyst + pre-call brief (the agent team)
- **Parser (Haiku):** one call per reply turns free text, PDFs or Excel into offer rows, then asks a clarifying question in the vendor's language when a number is missing.
- **Analyst (Sonnet default; Opus when the job is $1.5k+, packaging, or has 4+ bids):** runs when a round has 2+ priced bids, and again when a new bid lands. It writes:
  1. a comparison table plus a one-line pick;
  2. landed cost and suggested sell price for each tier, sea and air;
  3. **talking points for the call**: what drives cost, what to trade down, what to upsell, timeline truth (sea vs air vs the event date) and risks;
  4. questions back to vendors ("confirm magnet strength", "tray mould included?").
- **Pre-call brief:** auto-attached to the consultation 2 h before the call. It shows on the quote page and is pulled into the call-prep page we built today.
- **Hard gates stay human:**
  - The analyst never awards, never contacts the customer, never changes prices.
  - It **proposes** v2 pricing as a Needs-you card.
  - New vendors stay Austin-only.

## Cost (AI cost discipline: say it before building)
Assumptions:
- About 8 auto-RFQ rounds a day.
- 4 replies per round, so about 32 replies a day.
- 6 pre-call briefs a day.
- Anthropic list prices: Haiku about $1/M input; Sonnet about $3/M in and $15/M out; Opus about $15/M in and $75/M out.

| Job | Model | Per run | Runs/day | $/day | $/month |
|---|---|---|---|---|---|
| Reply parser | Haiku | ~$0.01 | 32 | $0.32 | ~$10 |
| Analyst, normal jobs | Sonnet | ~$0.10 | 10 | $1.00 | ~$30 |
| Analyst, big jobs | Opus | ~$0.55 | 3 | $1.65 | ~$50 |
| Pre-call brief | Sonnet | ~$0.05 | 6 | $0.30 | ~$9 |
| Fan-out, matching, alarms | SQL | $0 | | $0 | $0 |
| **Total** | | | | **~$3.3** | **~$100** |

- All-Opus would be about $10/day (~$300/month). Recommend the mix above.
- Hard cap: $8/day in `agent_settings`. Over the cap, the system falls back to Sonnet and posts a Needs-you note.
- Runs on our own Anthropic key, with Lovable AI as a capped backup only.

## Build order (each one is a Lovable prompt; nothing sent yet)
0. **RFQ-FIX-0 (P0, tiny):** fix `vendor.request_quote` (the `timestamptz * integer` error since 19 Nov; the likely culprit is a reply-by/stale-at calc in `src/lib/ops/vendor.server.ts` or a grid-state migration). Add a regression test. Without this, nothing below works.
1. **RFQ-INBOX-1:** rfq@ mailbox, reply tokens, Gmail watcher → recipient rows, attachments stored. Austin creates the alias, which takes 2 minutes in Google Admin.
2. **RFQ-BIDS-1 (amended):** offers table with sea/air, landed calc, compare drawer in the Ops Grid Quotes tab, badges, flags. This is already written; it gets the freight-mode column added.
3. **AUTO-RFQ-1:** spec card + gate + matcher + auto-send allow-list + weekly cap, firing on all four intake doors.
4. **SOURCING-1:** parser + analyst + pre-call brief + v2 Needs-you card, with model routing and a daily cap.
5. **VENDOR-BID-1:** portal magic link, bulk entry, CSV, EN/中文, daily digest.
6. Then the RFQ → PO lane: PO-1 and PO-2.

Steps 0–2 are worth doing this week; 3–5 after Thanksgiving. RFQ-SHEET-1 still needs Austin's publish (Lovable publish is Austin-only).

## Decisions for Austin (my pick, and the default if you're silent by Mon 30 Nov 12:00 Berlin)
| # | Decision | Pick / default |
|---|---|---|
| A1 | Reply path | rfq@ mailbox first, portal second (pieces 3 and 5) |
| A2 | Auto-send allow-list | The categories in piece 2. Everything else is draft-and-tap |
| A3 | Vendors per round | 4 (3 minimum, 5 for packaging) |
| A4 | Air + sea on every overseas RFQ | Yes, always both |
| A5 | Show both freight options to customers | Yes, as "Standard ~8 wk" and "Express ~4 wk" on quotes with overseas production |
| A6 | Analyst model | Sonnet default, Opus for $1.5k+ / packaging / 4+ bids; $8/day cap |
| A7 | Who sees the analyst brief | Austin + Bailey + Francis. Never vendors or customers |

## Firewall (unchanged)
- Vendors see the spec, rasters, quantities, ship region and dates. Never the customer, the sell price or other bids.
- Customers see none of: vendor names, costs, freight routes or production location.
- "Standard / Express" is the customer word. "Sea / air" stays internal.

## Log
- 24 Nov 13:00 UTC: kickoff + mockups written. Nothing has been sent to Lovable.
- RFQs for Julia's job went out by hand today, as the live example:
  - PP-JKC-2026-11 chest RFQ to 4 packaging vendors;
  - PP-JKB-2026-11 badge RFQ to 2 vendors;
  - PP-JKS-2026-11 sticker RFQ to 1 vendor.
  - Replies due Thu 26 Nov. Logged on QR-2201 and QR-2203.
- Next step: Austin reviews the mockups and answers A1–A7, or the defaults stand Mon 30 Nov. Then send RFQ-FIX-0 and RFQ-INBOX-1 in the 06:00 UTC window, and log them in the send log.
