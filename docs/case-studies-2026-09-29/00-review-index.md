# Case study batch from consultation calls: review index (2026-09-29)

**Moved to Google Drive, 17 Oct 2026 (manual housekeeping):** all 22 prompt and notes files from this folder are in Drive folder 07 case studies (`10CWzjM2Bfbgfk9VuFltaBKESkrJK7gdG`), md5-verified, named `case-studies-2026-09-29__<file>`. This index stays here because it holds the decisions. To read a file: Google Drive `download_file_content` with its id. To restore one: `project_write` it back to its old path. Log: `claude/housekeeping/index-2026-10-17.md`.

| study | prompt id | notes id |
|---|---|---|
| legacy-of-the-gun-reprint-black-board-silver-foil | `1whNrZJjPlAAo6XMZpITXsRCcXUc2x16L` | `1MimzJZJIgJwMh9wxKZtEw4KhSvpNO0oF` |
| rockwell-building-systems-blue-duplex-deboss | `1_vl4joMkER7LriSBZWw04VAy4X-HXpCj` | `1yQ234rZBbqwzpMby8712fssaxXFWleGB` |
| nunn-folded-announcement-letterpress-matte-gold-emboss | `1pcW67lWQBU8BlFQQ60_R0LLpgr9JCIap` | `16aUCInQ2f1sEpJiMEuU7kRgjrB66Pi4z` |
| hansi-rodriguez-wedding-suite-new-blue-die-cut | `1NWpyskYGiVsr4pAszolmVMQLL_cEFqY9` | `1dLDY7FBwcHxx5AfrBeTC_u8CHNHfZHOo` |
| futhark-studios-stainless-mirror-red-edge-reprint | `1Gus81N1vWLMhxq3UpWZD86dl0RqsYnZe` | `1TTEy5-MJxX59X0bkMv_9s_KGQ9ITuVBM` |
| eosys-seven-questions-rigid-box-paperboard-tray | `1oa0mcMplIlXj3lvtLsYbhz_uJeH85nLQ` | `1TdFU8-XKxF8ojyAcTlHVAQMkc9OlihXI` |
| azurium-raised-silver-foil-soft-touch | `1l0g8lppIN8tEMsaLtv48vxywIQk4E4qv` | `1KEe2o14nJMUc4TddJmzXftSKEUFLN_jy` |
| tubee-plum-cotton-duplex-blind-deboss-letterpress | `1hDn8IbA8_-jbx4ZoJnIvG9fnY6KE0Ikt` | `144ySz7vYChdOtvul6WUdVDgTzFJR6Wxa` |
| tackett-group-raised-spot-uv-soft-touch | `1LUiHfecZInwPb7VBzWzDCQEyeSQAfw5B` | `1uH0eeDxA66ODen7cZJ0tMFHRYjW9amJK` |
| stefano-losi-atelier-reprint-blind-deboss-to-pms-2955 | `1UJiPnuNLMocLe4r0mQpV4j6IT4XJz514` | `1alLiOp3GYScJumxAAJ0E5xhEaI6rsXFe` |
| sarrah-sayami-wedding-suite-foil-rebuild | `1C__CyH8Z4s02FOKAzCn4BcMUiiIKJyKV` | `1fSVieqPtH6Ud-KgaFmkMO-ach2IPKXRt` |


Eleven case studies, built from the June–August Google Meet consultations plus the order records, Drive notes and the clients' own sites. Each one has a paste-ready Lovable prompt (`<slug>-lovable-prompt.md`) and a notes file (`notes-<slug>.md`) in this folder. The notes file holds the research dossier, sources and the fact-check log.

All eleven are set to `publishedAt: null`. They are drafts that only render at `/case-studies/<slug>?preview=1`, and they won't go live on a site-wide publish. To take one live, set its date after the client says yes.

Ten of the 21 transcript files were empty stubs with no conversation: Andrew Rivera, Ella Flashman ×2, Erik S, Freddie Ephraim, Luke Messineo, Marti Horwitz, Roberta Spatari, Tin Jun Chiu, and Ben Tackett 16:59.

Images: about 150 generations in total, including retries. Higgsfield went from 625 to 321 credits.

Every study rehosts one mark-free `studio-seed` image (or a named role) for the Studio image-seed feature. The plan for that feature is in `studio-seed-plan-mode-prompt.md`.

## The studies and what you need to decide

**1. Legacy of the Gun (Eric Olson)** — `legacy-of-the-gun-reprint-black-board-silver-foil`

The story: three runs, from a photo card on white soft-touch to black four-ply board with matte silver foil.

Decide:
- Should the public refund promise stay in?
- Hold until run 3 arrives straight.
- Confirm the matte silver and white foils named in the prompt.
- Was run 1 digital?

**2. Stefano Losi Atelier** — `stefano-losi-atelier-reprint-blind-deboss-to-pms-2955`

The story: the ".com" we added to his handle, and why a hairline blind deboss read too quiet on 48pt cotton.

Decide:
- The reprint order line still says "blind deboss, back". Confirm it was actually printed inked in 2955 U.
- Confirm "no charge".
- You recommended keeping the blind deboss back in June, when he asked about ink. Keep or soften the line where we own that?

**3. Azurium (Giang Hoang)** — `azurium-raised-silver-foil-soft-touch`

The story: an upgrade from raised clear to raised silver foil in time for the conference.

Decide:
- Her criticism of our proofing is in the study. Ask her before it goes live.
- Keep "no extra charge"?
- Should we add a `soft_touch_20pt` paper row? Without one, Open in Studio carries no paper.

**4. Futhark Studios (Alex Saytiev)** — `futhark-studios-stainless-mirror-red-edge-reprint`

The story: 50 more stainless mirror cards, and why painted steel edges flake. The red is a thin rim on the face; the cut edge is bare steel. Seven images were regenerated to match.

Decide:
- Consent for the "what went wrong on our side" section (no tracking sent, slow replies).
- Did the 16 Sep DHL parcel arrive?
- Was the rim anodized or coated?
- Is the steel 0.5 or 0.8 mm?

**5. TuBee (Francisca Amaral, for Dr. Banafsheh Azizi)** — `tubee-plum-cotton-duplex-blind-deboss-letterpress`

The story: re-specifying a duplex deboss card against a much smaller budget.

Decide:
- Consent from both Francisca and Dr. Azizi (her name appears in an image).
- Keep "That is on us" about not photographing the cards before dispatch?
- Which mill made the plum paper?
- Is the cotton pearl or cream?

**6. Tackett Group (Ben Tackett)** — `tackett-group-raised-spot-uv-soft-touch`

The story: a photo card with raised spot UV on soft-touch, inside the budget he named. The folders were quoted but not ordered.

Decide:
- Consent for the headshot and his old card. It carries Monument Realty and other marks.
- clientUrl: tackettgroup.com still shows placeholder text.
- Did proof 1 leave the phone number flat? It's inferred, and owned as our miss.

**7. Rockwell Building Systems (Kari Robinson)** — `rockwell-building-systems-blue-duplex-deboss`

The story: a generated concept rebuilt for press, with the house debossed at one depth, blue-through paper, and the QR code in the spot blue. It did not order; they're holding for a rebrand, which the public copy doesn't mention.

Decide:
- Publish during their rebrand, or ask in the open ticket?
- Is the back 2 PMS spot or 1 blue letterpress?
- Was edge paint ever priced?

**8. EOSYS (Holly Hixson)** — `eosys-seven-questions-rigid-box-paperboard-tray`

The story: eight one-off rigid boxes with paperboard trays instead of foam. Paid, and in proofing.

Decide:
- Hold until the executive mailing has gone out.
- The card stock isn't confirmed.
- How is the black made?
- Is the tray build settled?
- The two spare boxes aren't in the qty-8 order.

**9. Kellianne Nunn** — `nunn-folded-announcement-letterpress-matte-gold-emboss`

The story: a folded cotton announcement with letterpress, matte gold foil chosen over PMS 871, and a blind emboss.

Decide:
- The `concept-outside` image shows the wedding date. Get consent or crop it.
- Did the fold move at proof? That decides where the emboss's mirror image lands.
- Is the 1938 Heidelberg ours?

**10. Hansi Rodríguez** — `hansi-rodriguez-wedding-suite-new-blue-die-cut`

The story: a 25-piece letterpress suite with a Colorplan New Blue die-cut jacket. It was quoted and not printed with us, and the study says so.

Decide:
- Consent for a study of a quote that didn't convert.
- The images use a stand-in motif because her files are in private storage.
- Is "700g cotton duplex" our 32pt or 48pt? Once we know, we can tag it.

**11. Sarrah Sayami** — `sarrah-sayami-wedding-suite-foil-rebuild`

The story: a suite drafted as a picture, rebuilt as vector for matte gold foil. It's quoted, with no order.

Decide:
- Consent.
- The QR code: on the call you said foil, sized up. The copy says we recommend ink, per the house rule.
- Which papers are Twilight and Olive? Neither has a registry row.

## Sending order once the Lovable agent is free

Send one study per message and wait for each reply. Check the rehost table and any id that didn't resolve before sending the next. Then send the Studio seed prompt with plan_mode on.
