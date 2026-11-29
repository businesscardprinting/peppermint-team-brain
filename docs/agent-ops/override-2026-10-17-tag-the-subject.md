# Override 2026-10-17: tag the subject of every case-study and homage post (Austin)

Austin, Cowork, 17 Oct 2026: Jay Kos is now following Peppermint and tagging us after the jaykos-1 posts (the IG Reel tagged @jaykosdesign). "If you are [tagging], keep it up. It's working."

Same day, about the doublet tag: "Make sure the @doublet is also obviously an homage because we actually haven't printed for him either."

Read this with `claude/agent-ops/standing-overrides.md`. It applies to every chat and scheduled task that writes social copy or case-study pages.

## The rule
1. **Every case-study or design-exploration post tags its subject's official account** wherever the platform supports it. On Instagram the tag goes in the caption, and also as a collaborator/user tag when the poster supports it.
   - **Real clients:** always tag them (e.g. @jaykosdesign).
   - **Homages to living designers or artists:** tag the verified official account.
     - Done for @__doublet__ (dbl-1) and @alejandro.jodorowsky (jodo-1).
2. **A tagged homage must read as unofficial at a glance.** Next to the tag, say "unofficial homage" plus "we haven't worked with them / not a client project / not commissioned by them".
   - Example: "Every technique is real. The tags are not: this is our unofficial homage to @__doublet__. We haven't worked with doublet and they didn't commission this."
   - On the case-study page:
     - `client_name` = "Unofficial homage to <name>" (it renders as the client link);
     - `concept_label` = "Unofficial homage · Not a client project";
     - the summary says so too.
   - Never word an homage so it could pass as a real job.
3. **Verify the handle** first (official or verified account; no fan accounts) and record it in the case study's 00-status.md.
4. **No tag** when:
   - the subject is a private individual;
   - the client hasn't consented to being featured;
   - the account belongs to a company that is (or could be) one of our vendors; the firewall still applies.
5. **The page links out to them as well** (website + social), as the Jay Kos and doublet pages do.
6. **Engagement:**
   - When a tagged subject follows, tags or reposts us, log it in that case study's 00-status.md ("Results").
   - Reply from @printpeppermint with a short thank-you in Austin's voice. Replying to their comment counts as a customer-facing message, so the one-voice protocol applies.

## Applied 17 Oct
- **dbl-1 (doublet):**
  - Updated: IG, TikTok (Buffer post 6ad3be3fae173d6e00cbcd28), YouTube Short and film, Pinterest video pin and image pins, and the case-study page.
  - Not updated: the Facebook post scheduled natively (1644593742446250_1761951095940104). The API refused to edit it ("no permission to edit content"), and agents don't delete posts, so Austin edits the text in Meta Business Suite before 18 Oct 13:30 UTC.
- **jodo-1 (Jodorowsky):**
  - Updated: the IG caption and the case-study labels.
  - Not updated: the Facebook copy already says "homage… not affiliated… couple is fictional".

## Evidence
- jaykos-1: IG Reel https://www.instagram.com/reel/DembvwvGd8i/ (17 Oct 15:30 UTC), caption "Real client project for @jaykosdesign". Jay Kos followed and tagged Peppermint the same day.
