# QR-2026-2085 · Lori Sharp @ Admarc (SunPumper cards) · status

Updated 17 Nov 2026 17:15 UTC by Cowork.

## State
- **Quote live, waiting on payment.**
  - Option 1, recommended (her pick): flat spot UV, 500 Mike + 500 Jonathan, **$385**.
  - Option 2: raised spot UV, 500 Mike + 250 Jonathan, **$385**.
  - Both include 10% off (Austin-approved: her first email went to the old Zendesk address and sat).
  - Flat spot UV is 500 minimum per name (Austin rule, `override-2026-11-17-flat-uv-min-and-inbox-leads.md`).
- **She texted "Flat"** at 16:07 UTC (Google Voice, [phone removed], ticket ST-261116-083, Austin texting her). Phone is saved on the quote.
- **Still open:** spot UV on the front logo (proof v1) or the back badge (like SP-16613). Asked in both messages.

## Sent
- 16:13 UTC: quote.send ($405 / $425 version, superseded).
- 16:25 UTC: proof v1 on the thread (UV on the front logo).
- ~16:45 UTC: correction + 10% off, from info@ Gmail in her thread (msg 1a1ea7a567e5e989), mirrored to the quote thread. The Ops Bus money guard blocks "% off", so it went by Gmail per the 3 Nov override.

## Spec of record (SP-16613, Nov 2025, trade printer job J5708234043)
- 16pt C2S + velvet (soft touch) lamination, 4/4, flat spot UV on the **back**, 1000/set, $72.05/set + $16 ship.
- Her new files: 3 PDFs (Mike front, Jonathan front, shared back), CMYK + PMS 186 C spots, **no UV layer**. Build the UV mask from the approved proof.

## Cost / margin
- Flat: 500-run soft-touch flat UV $57.95/set (`16PT-BCSUDSPUVFR` front or `…BK` back). Landed ≈ $162 for both. At $385 that's ≈2.4x (amber, Austin-approved discount).
- Raised: `16PT-BCSUDSPRUVFR`, landed ≈ $140 for 500 + 250. At $385 that's ≈2.7x.

## Next
- On payment: confirm UV side → order 2 sets × 500 at the trade printer with the matching SKU → UV mask from the approved proof → proof approval → press.
- Remove the `inbox_sender_rules` admarc.com allow row once INBOX-LEAD-GUARD-1 is published.

## Root cause and fixes
- 11 Nov email went to the old Zendesk address → source=zendesk → never quote-detected.
- 12–13 Nov emails filed as system mail by the "dmarc" contains-rule (a**dmarc**.com).
- The quote detector itself had been nearly silent since 8 Nov. 21 other missed leads were brought in as QR-2026-2087 to 2107.
- The send language check crashed on `quote_messages.sender_type`.
- All covered by INBOX-LEAD-GUARD-1 (sent 17:05 UTC, needs publish).
- Phone: the site shows (214) 702-8404 (Google Voice, texts work; she reached us by text). She said the number she called was disconnected. Check the Google Business Profile and old listings for a stale number.
