# Override · 24 Nov 2026 · NFC chips hold a URL record to printpeppermint.com/t/{code}. Never a vCard.

Austin, 23–24 Nov 2026 (Brain Co. PP-2026-0639 fix, CARD-0 chat). Wins over older playbooks, NFC-SPEC, quote templates and vendor RFQ templates.

## The rule
1. **Permanent chip address, frozen forever:** `https://printpeppermint.com/t/{code}`. `{code}` = 6 chars from `23456789abcdefghjkmnpqrstuvwxyz`, random, never reused, never derived from a name. `/t/` 302-redirects to the card page `/c/{slug}` or to any destination we set later. Never change the path or the code format. It's printed on physical chips and QR codes. QR codes use the same link plus `?s=q`.
2. **Every NFC order is encoded with ONE URL record pointing at that link.** Never a vCard/MIME record on the chip. Reason: iPhones ignore on-chip vCards without an app, and Android-only success isn't acceptable.
3. **Vendor packets say:** "URL record (NDEF URI), one unique URL per card from our encoding sheet, chip left UNLOCKED unless we say otherwise, tap-test every card on iPhone AND Android, video of card 1 before the run." The encoding sheet comes from /admin/card-pages → Export CSV.
4. **Quotes and replies stop offering "vCard pre-programming".** Offer instead: "Tap opens your own contact page with a Save contact button. Works on iPhone and Android, and we can update it anytime." The page is free with every NFC order. Teams Plus pricing is Austin's call, not set yet.
5. A customer who insists on their own URL gets it **behind our /t/ link** (as the redirect destination), not written raw onto the chip, unless Austin approves an exception.

## Still to update (owner: Business Accounts lane, after CARD-0 publishes)
- NFC-SPEC, `production-rules`, vendor RFQ templates, quote option text, site copy that still says "URL or vCard build" (NFC hub/product pages, guides). That's a separate Lovable copy job.

## Not decided yet
- Who pays a Brain Co. remake if the chips turn out locked (Austin).
