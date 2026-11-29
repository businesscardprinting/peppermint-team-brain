# KICKOFF · Card Pages fast-track (CARD-0) · Brain Co. as first beta

Written 23 Nov 2026 (Cowork, Austin chat). Owner lane: **Business Accounts / Peppermint Teams** (`claude/business-accounts/00-status.md`). This kickoff pulls the card page (planned as CARD-1, after PORTAL-0 to 4) forward as a small standalone first build. It does not start a parallel lane. The Phase 2 plan (Docs artifact `CsDgLX2qLu3WVkezWFP6RP`, tab "Phase 2 plan (3 Nov)") stays the master spec for the full product.

## Why now
- **PP-2026-0639, Brain Co. (Nikola).** 26 hybrid metal NFC cards for their execs. The chips were loaded with **vCard records**. On 23 Nov her team tapped them on several iPhones and nothing happened.
- **The cause (likely, being confirmed with her):** without an app, an iPhone reacts only to a chip that holds a **URL record**. It ignores vCard records completely. Android shows "add contact". She asked on 31 Aug whether it would work on both, and nobody flagged the iPhone gap.
- **The lesson:** a contact card on the chip is the wrong product. The chip must hold a link, and the link must open a page that saves the contact. This is exactly why Popl, Blinq, V1CE, HiHello, Linq, Mobilo and Lemontaps all run hosted pages. It is also their subscription business.
- **The decision already on file (12 Nov, Austin):** encode NFC cards with Peppermint's own forwarding links, so the destination can change later. Not built yet.

## What to build first (CARD-0, about one Lovable job)
1. **Public card page** at the permanent address `printpeppermint.com/c/{slug}`.
   - Shows photo (optional), name, title, company, phone, email, website, up to 4 links.
   - Big **Save contact** button that returns a `.vcf` file (`text/vcard; charset=utf-8`, `Content-Disposition: attachment; filename="{name}.vcf"`). iPhone Safari opens it as a contact card with "Create New Contact". Android Chrome imports it.
   - Secondary buttons: Call, Email, Share.
   - One theme per company (Brain Co.: black, their logo). Mobile-first; must load in about 1 s on 4G.
   - `noindex`; slug not guessable from the name alone (e.g. `dan-ashton-7k2f`).
2. **Redirect layer.** The chip holds a short permanent URL that we can repoint later without touching the card. Either the page URL itself or `/t/{code}` → 302 to the current destination. Pick one and never change the pattern. That pattern is the promise "your card's link never dies".
3. **Data.** Two new tables, both additive:
   - `card_profiles`: id, slug, short_code, company, order_id, person fields (json), theme, status, created_by, updated_at.
   - `card_taps`: profile_id, ts, source (nfc / qr / direct), user agent class. No raw IP; hash it if anything is kept.
4. **Admin (staff only, v0).**
   - Import profiles from a CSV or Google Sheet (we have Brain Co.'s sheet in info@).
   - Edit, preview, deactivate.
   - Export the list of URLs for the vendor encoding sheet.
   - Show the tap count per profile.
5. **No runtime AI.** Server code only; zero tokens per tap (rule 10).

## Infrastructure checks (rule 11)
- Cloudflare: `/c/*` and `/t/*` must not be served from the 30-min HTML edge cache, or an edit won't show. Bypass or purge on save.
- Bot shield must not challenge a phone opening a card page. Test on a real iPhone over mobile data, not just wifi.
- The Phase 2 plan mentions a card-page edge renderer as a Cloudflare Worker. For CARD-0, a Lovable route is fine. Move to a Worker only if speed demands it.

## Acceptance tests
- An iPhone XS or newer, locked screen off, unlocked phone: tap a URL-encoded test card → notification → page opens → Save contact → the contact is created with the correct title.
- Same on an Android phone.
- A QR code printed from the same URL works.
- Edit the title in admin → the page shows the change within a minute.
- The page passes the firewall check: no vendor, cost or location.

## Brain Co. beta (first customer)
1. **Wait for Nikola's test** (Android tap, or a NFC Tools screenshot on iPhone showing the record type and "Writable").
2. Build 25 profiles from her sheet. **Include the title** (it didn't fit on the chip). Her OK on the page look first: one screenshot.
3. **If the chips are writable:** walk her team through rewriting with NFC Tools on iPhone (Write → Add a record → URL), or do it on a call. About a minute per card.
4. **If they're locked:** remake 26 with URL records. Remake vendor is Austin's call (CLF is finish-only; high-profile reprints never go to CLF). Every card is tap-tested on iPhone + Android with video before it ships.
5. Free for Brain Co. Ask her for feedback after two weeks: taps, saves, anything that annoyed her team.

## New standing rule to write (once Austin says yes)
- Every NFC order is encoded with a **URL record** pointing at our redirect, never a vCard record.
- Vendor packets say "URL record, one per card, test on iPhone and Android". Update NFC-SPEC, `production-rules`, the vendor RFQ templates and the quote option text ("tap opens your contact page; works on iPhone and Android").
- Quote replies stop offering "vCard pre-programming". Offer the contact page instead.

## Later phases (from the Phase 2 plan; not in CARD-0)
- Customer self-edit through a magic link; team admin (Peppermint Teams).
- Backfill: free card pages for past NFC customers (Jemm, YourColor, others) who want to repoint.
- Teams Plus subscription: analytics, lead capture ("share your contact back"), CRM export, offboarding. The Phase 2 recommendation is a **free page with every print/NFC order, plus a flat yearly Teams Plus price per company**.
  - Benchmarks on file: Brandly Business Plus $99/yr per company, 50 seats, then $2/seat/yr. Digital-card apps run $4–6 a seat a month.
  - The price bands ($299 / $799 / $1,999 suggested) are Austin's to set.
- **Competitor and partner sweep, deferred.** Austin remembers card-page companies that asked us to make their cards (something like "Lemon Taps" or "Brulo"), plus a card with a three-finger die-cut that unlocks something when laid on a phone screen. Search info@ Gmail, contacts and the Zendesk archive. State the research budget first (rule 12).

## Decisions Austin owns
1. **The permanent address pattern** (`printpeppermint.com/c/{slug}` and/or `/t/{code}`). Once it's on a chip, it can't change. Austin's yes on this message unlocks CARD-0.
2. Send CARD-0 to Lovable now (build only, publish stays Austin's)? Default if silent: write the prompt and hold it.
3. Who pays a Brain Co. remake if the chips are locked.
4. When the vCard-to-URL rule becomes a standing override.

## Done when
- CARD-0 is built and published, Brain Co.'s 25 pages are live and approved, and their cards open on iPhone.
- The URL-record rule is in `standing-overrides.md` and the vendor templates.
- `claude/business-accounts/00-status.md` records what shipped. (The project was full on 23 Nov; make room before writing.)
