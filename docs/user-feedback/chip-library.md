# Feedback chip library v1: touchpoints, chips and what each one triggers

Owner: Feedback Lead. Seed data for the `feedback_reasons` catalog (UF-1). Charter: `claude/user-feedback/charter.md`.

**Severity:** `info` = counted, no action · `act` = owning department replies or adjusts within the SLA · `hot` = act within 60 min, Router chases · `red` = MAYDAY path, Austin or Bailey within 15 min.
**Polarity:** shown after 👍 (up), after 👎 (down), or under either (any). Customers see the label; agents see the code.
**Rule for every `act`+ chip:** the reply goes in the quote or order thread (so it's recorded in the admin), in the department's normal voice and authority. The thank-you state tells the customer what happens next, honestly; it never promises a discount.

---

## 1. Quote (customer quote page, portal and public link; also each option card)
Prompt: **"How does this quote land?"** · placed under the price block, never next to the Pay button.

| Code | Label | Pol. | Sev. | Route | What happens |
|---|---|---|---|---|---|
| `q_fair` | Fair price | up | info | Estimating | Logged to the pricing casebook stats |
| `q_clear` | Clear and easy | up | info | Estimating | — |
| `q_love_rec` | Love the recommendation | up | info | Estimating | Credits the recommended option |
| `q_lower_than_expected` | Better price than I expected | up | info | Estimating | **Underpricing signal.** Casebook entry; never raise this customer's price |
| `q_over_budget` | Over my budget | down | hot | Estimating (Closer) | Re-spec to a leaner option and/or closing discount within authority (≤15%, at or above floor). Ask the budget once if unknown |
| `q_too_cheap` | Seems too cheap for what I want | down | act | Estimating (Closer) | Reassurance: name the craft, offer the $8 sample pack or a render; optionally offer the premium upgrade line |
| `q_specs_off` | Not the specs I asked for | down | hot | Estimating | Re-read the brief and files, send a revised quote, say what changed |
| `q_missed_something` | You missed something I asked for | down | hot | Estimating | Same as above; comment field opens by default |
| `q_confusing` | Hard to follow | down | act | Estimating | Plain-language recap in 3 lines + offer a 10-min call |
| `q_not_pictured` | Not what I pictured | down | act | Estimating (Art Director) | Ask one question about the look; send a render if none was sent |
| `q_timeline` | Timeline won't work | down | act | Estimating | Honest dates, Quick Ship or rush options, never a guaranteed date without Austin |
| `q_see_samples` | I'd like to see samples first | any | act | Estimating | Sample pack offer ($8, free for tier A); render if none |
| `q_still_deciding` | Still deciding | any | info | Follow-up Rep | Softens the next follow-up; no extra message |
| `q_off` | Something feels off | down | red | Austin | MAYDAY path; comment field opens by default |

## 2. Studio (concept cards and renders) · UF-1b
Prompt: **"Is this getting closer?"** · on each concept card and under each render. Pairs are steering controls: the chosen side goes into the next round's brief.

| Code | Label | Pol. | Sev. | What happens |
|---|---|---|---|---|
| `s_inspiring` | Inspiring | up | info | Exemplar for the taste loop |
| `s_would_buy` | I'd buy this | up | act | Nudge to "Get a quote" on this concept; tier check by Estimating |
| `s_great_type` | Love the type | up | info | Taste exemplar |
| `s_too_safe` / `s_too_wild` | Too safe / Too wild | down | info | Steer: bolder / calmer next round |
| `s_too_busy` / `s_too_bare` | Too busy / Too bare | down | info | Steer: simplify / add richness |
| `s_not_my_style` | Not my style | down | info | Ask one style question next round |
| `s_off_brand` | Doesn't feel like my brand | down | info | Steer: lean on their logo, colours, references |
| `s_colours` | Wrong colours | down | info | Steer: palette swap |
| `s_words_wrong` | Words or details are wrong | down | hot | **Truth failure.** Fix in-session; Taste Trainer logs it; 2+ in a week → fix prompt |
| `s_boring` | Boring | down | info | Steer: more daring concept family |
| `s_too_pricey` | Looks out of my budget | down | info | Steer: simpler finishes; show the price band |
| `s_off` | Something feels off | down | red | Hide the render for that session, Austin notified |

## 3. Renders sent with quotes (Higgsfield editorial renders)
Prompt: **"Is this how you pictured it?"**

| Code | Label | Pol. | Sev. | What happens |
|---|---|---|---|---|
| `r_yes` | That's it | up | info | Exemplar |
| `r_colours` | Colours look off | down | act | Art Director re-renders or explains how the real finish reads |
| `r_finish` | The finish looks wrong | down | act | Same; check the production rules |
| `r_not_brand` | Not my brand | down | act | Re-render from their own art |
| `r_looks_fake` | Doesn't look real | down | info | Taste signal for the render prompt |

## 4. Our messages (customer portal threads; later one-click links in reply emails, UF-2)
Prompt: **"Did this help?"** · only on our replies, never on automated status mails or follow-ups.

| Code | Label | Pol. | Sev. | What happens |
|---|---|---|---|---|
| `m_answered` | Answered my question | up | info | Voice exemplar |
| `m_not_answered` | Didn't answer my question | down | hot | Owner re-answers; comment opens by default |
| `m_too_long` | Too long | down | info | Voice guide signal |
| `m_felt_canned` | Felt like a template | down | info | Voice guide signal |
| `m_need_person` | I'd like to talk to a person | any | red | Austin or Bailey task; booking link sent |

## 5. Proofs · UF-2
Approve and "request changes" stay as they are. Two additions:
- **Request changes → reason chips** (fills the empty revision-reason field): Typo or wording · Colours · Layout or spacing · Finish placement (foil, emboss…) · Size or cut · Logo quality · Other. Routes to Prepress Desk; counts for Tom Everton / Aurora authority dimensions.
- **After approval → "How was proofing?"**: Quick and clear (up) · Too many rounds · Changes I didn't ask for (act) · Hard to see the details (info, proof template signal).

## 6. Delivery check-in · UF-2 (merged with the Client Notes review request, one email not two)
Prompt: **"How did it turn out?"**
- Up: Even better than I hoped · Exactly right → continues into the review request.
- Down: Not what I expected · **Quality issue** (red: Order Concierge + Austin, reprint path, photos requested) · Arrived late (act) · Damaged in shipping (red).
- A down tap **pauses** the public review request for that order until the issue is handled.

## 7. Checkout and cart · UF-3
Prompt on exit from cart or quote checkout: **"What stopped you?"** (single tap, no thumbs): Price · Shipping cost · Timeline · Not sure about the quality · Need to ask someone · Just looking. `Price` and `Not sure about the quality` on an open quote route to Estimating as `act`.

## 8. Inspiration wall, AI estimator, key pages · UF-3
- Inspiration recipe pages: "Want something like this?" (up → Studio deeplink) · Not for me (info).
- AI estimator answers: Helpful · Wrong price · Didn't understand me (act → Estimating).
- Storefront product pages: one quiet "Was this page useful?" with Couldn't find the price · Missing info · Confusing options (info → SEO/landing-page push).

## 9. Staff side (admin; UF-1)
Thumbs on every agent-authored item in quote and order pages and the Agent Console: messages, prices, renders/proofs, vendor packages. Thumbs-down opens the dimension's chips plus "What it should be" (the correction: the right price, the better wording, the fixed file).

| Dimension | Down chips |
|---|---|
| Pricing | Too high · Too low · Wrong spec priced · Missed a cost |
| Communication | Wrong tone · Too long · Missed a question · Firewall slip |
| Customer burden | Asked them to do work we should do · Too many questions |
| Design creativity | Generic · Off-brand · Not our house look |
| Design precision / files | Wrong text · Misaligned · Bad file setup · Wrong size/bleed |
| Vendor handoff | Missing spec · Leaked customer data · Wrong vendor |

Console "Reject" and "Send back" write a staff feedback row too, so nothing is entered twice.
