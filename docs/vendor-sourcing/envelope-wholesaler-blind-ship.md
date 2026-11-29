# Envelope wholesaler with blind drop-ship (initiative)

Opened 2 Nov 2026 on Austin's request during the Reach Security re-quote: "kick it off here so I don't forget."

## Goal
An envelope source we can order from programmatically (API, MCP or at least a reliable email/EDI flow) that blind drop-ships, either straight to the customer or to the print vendor for kitting, in white, natural, linen, pearl and **black** A2/A7/A9 sizes.

## Findings (2 Nov research)
None of the envelope suppliers we checked has a public ordering API or MCP. Ranked by fit:
1. **Envelope Superstore trade account.** Blind shipping is automatic on trade accounts. Register at envelopesuperstore.com/register?ws=true, or call 1-[phone removed]. Broad colours, black included.
2. **LCI Paper wholesale.** No minimums, and they are already our Gmund sample source. Apply at lcipaper.com/lci-wholesale-application/.
3. **PaperPapers.** Strong on black (BASIS Black A7), with a Blind Ship add-on.
4. **4over blank envelopes through our existing API.** White 70 lb, linen, natural and pearl only, with no black. This is what the Reach quote uses today. A7 70 lb white costs $31 per 500 and $56 per 1,000.

## Next steps
- Austin: approve opening a trade account at #1 and/or #2 (new vendor = Austin's gate).
- Then: a Lovable `vendor_envelope_catalog` table, with a manual price sheet to start, plus an order-by-email template that Ops Bus can send, until a supplier offers an API.
- First use case: black A7/A9 envelopes for Reach Security's Celebration card (QR-2026-1579).

## Status
Logged, not started. Owner: Austin to approve the accounts.
