# PP-2026-0639 · Nikola Keavy @ Brain Co. · 26 hybrid metal NFC cards · NFC not reading

Updated 24 Nov 2026 ~07:30 UTC (CARD-0 chat). Earlier: 23 Nov ~18:00 UTC (Cowork, Austin chat). Internal only. **Austin owns this customer thread.**

## Problem
- 17 Nov: Nikola emailed Austin's check-in thread (Gmail 1a11a6ce9b15cdd9): the team can't get the cards working. That email sat unanswered.
- 19 Nov: she booked a call. Bailey missed it (MAYDAY email).
- 23 Nov: on live chat (Francis, then Austin) she reported that taps on several iPhones do nothing. Cards ordered pre-loaded. She hopes to fix it without shipping back, because the cards are already handed out. She also said "we ordered 50 cards".

## Findings (DB, Stripe, thread)
- Order: 26 cards, $395, paid 3 Sep (Stripe pi_3UBcXtCaJKTmQmTU0EeGcfD4 succeeded). The 52-card offer (26 × 2 at $995, 2 Sep) was withdrawn the next day. Her only other order is the $8 kit PP-2026-0506.
- Spec (proof v4): NTAG215, metal-backed antenna, encoded & locked, variable NFC encoding. Proof shows 25 names.
- 31 Aug she asked whether a tap would add a contact on iPhone AND Android. On 1 Sep Austin offered **vCard** pre-programming; the iPhone question was never answered.
- 14–16 Sep: her data sheet went to CLF. 21 Sep CLF said everything except the title was encoded, and implied the chips could be wiped and rewritten.
- No tap-test video on file (30 Sep / 1 Oct media show the finish only).
- **Likely cause:** vCard MIME records. Without an app, iPhone background reading only acts on URL records (Apple Core NFC docs). Not yet confirmed.
- **Risk:** the spec says "encoded & locked". If CLF really locked them, a rewrite is impossible → free replacement (already offered).

## Done 23 Nov
- CLF investigation PDF for Michael (ZH with EN below, 9 pp): spec, timeline, causes A/B/C, tests, remedy (free remake if blank/wrong/untested; quote a URL-record remake if correctly vCard). Austin to send.
- Email from Austin to nikola@brain.co (info@, thread 1a11a6ce9b15cdd9, msg 1a2097bcd5b0af66). It explains the iPhone/vCard cause and owns the miss. It asks for an Android tap or an NFC Tools screenshot. It offers free hosted contact pages (Brain Co. as first beta), a rewrite with links if the chips are writable, or **free replacement cards if they're locked**. Nothing ships back. It corrects 50 → 26 cards at $395 and offers a call tomorrow 8–11am PT.
- Internal order note 89c49fb1.

## Done 24 Nov (CARD-0 chat)
- Austin approved the permanent chip address **`printpeppermint.com/t/{code}`** (6-char opaque code, 302 to the card page). Rule: `claude/agent-ops/override-2026-11-24-nfc-url-records-permanent-t-links.md`.
- CARD-0 sent to Lovable (build only), queued behind KIT-25-1. See the send log for 24 Nov.
- Draft rewrite guide for her team (Docs, internal until Austin sends): https://claude.ai/artifact/MLfyHHbMBoRVhTsuczBmU7 (NFC Tools steps for iPhone/Android, test, don't lock, what to do if read-only; the per-person links table is filled after publish).

## Next
1. Her test result → writable or locked.
2. CARD-0 built → Austin publishes → check Cloudflare (no HTML edge cache, no bot challenge on `/t/*` `/c/*`) → tap-test the seeded test profile on a blank tag with iPhone + Android.
3. Import her 25 people via /admin/card-pages (sheet in info@, sent to CLF 14–16 Sep). **Include titles.** Get the Brain Co. logo (SVG). One screenshot to Nikola for her OK.
4. If writable: fill the links table in the guide; Austin sends it (or does a call). If locked: remake 26 with URL records to `/t/` links, every card tapped on iPhone + Android on video. Vendor is Austin's call (policy: high-profile reprints never to CLF).
5. Close the 50-vs-26 point if she raises it again.
