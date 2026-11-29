# Policy: comped sample kits

Owner: Austin. Set 2026-10-05 (Cowork, on Hanne Vastveit @ Pacific Advisory, QR-2026-1272). **Widened 2026-10-13 (§0). Per-person, not per-quote, 2026-10-17 (§0a). No monthly cap, booked as marketing expense, 2026-10-20 (§00).** Applies to every team that talks to prospects or customers: the Estimating Department and Quote Closer (main users), the Orders Autopilot, live chat, the Agent Quote Desk, Instagram/DM, and humans (Bailey, Francis).

## 00. 2026-10-20: no monthly cap. Comp whatever it takes to close; track it as marketing expense (Austin, Cowork, on Paula @ Davis Glass, QR-2026-1486)
> "I'll comp as many packs as it takes if we close the orders, if we close the deals. That's the prerequisite... It's not 'we can't do more than 10 a month.' ... Please remove that limit. We can be tracking it, and we should... it's a business expense. It's a marketing expense... It should be coming off of our bottom line."

1. **No monthly limit of any size.** This replaces the 50/month budget in §0.4 and the 10/month code cap. Never park or Ask over a count.
2. **The test is the deal, not the count:** send a kit when it helps close a real open quote (the person is engaged and feel or material is the open question). Austin or Bailey saying so on a call or thread is always enough.
3. **Track every kit as a marketing expense:** $0 revenue, with the cost (kit contents + fulfillment + postage) booked under marketing (`marketing_comped_kit` in the order cost ledger), never as COGS of a sale. `v_comped_kits` keeps reporting kits, cost and 90-day conversions weekly. Tracking is for knowing, not for blocking.
4. **Code:** COMP-KIT-2 (sent to Lovable 20 Oct, build only, Austin publishes) removes the cap, makes the 12-month rule per recipient and an info line only, and adds the expense ledger line. Until it's live, an agent command that parks on the cap is approved as Austin (`approve_agent_command` as owner, see §0a.4). That's not an Ask.
5. The skin-in-the-game ask for the address (§2) still applies when **we** offer. When Austin promised the kit on a call, use the address on their card or in their signature and say so in the log.

## 0a. 2026-10-17: one kit per PERSON, so a designer and their client can both get one (Austin, Cowork, on Bailey Mullens + Derek Trimm @ Workday, QR-2026-1390)
> "There doesn't need to be this comp thing blocked. In this case, it was valid because I comped one, but if there are two, because it's important (it's the designer and his client), I don't mind sending two, especially if it's a big-ass opportunity like this one."

1. **The 12-month limit is per person (recipient), not per quote.** When the requester and their end client / decision-maker on the same quote each ask, both get a kit. Don't block, don't park it as an Ask.
2. **Cap per quote:** up to 2 comped kits per quote without asking (requester + one decision-maker). A third or more on the same quote is an Ask.
3. **Ship the decision-maker's kit first** when they say theirs is more urgent.
4. **Known gap (code, until COMP-KIT-2):** `order.comp_sample_kit` checks the 12-month rule against the *quote's* email/company, so the second recipient on a quote gets blocked or parked as "already comped". Workaround: re-issue the command for the second person and approve it as Austin (`approve_agent_command`, owner) — first done 17 Oct, PP-2026-0848 (cmd `c556e939`); again 19 Oct for PP-2026-0866 (Davis Glass, parked on the old 10/month cap).

## 0. 2026-10-13: the free kit is now a closing tool for every open quote (Austin, Cowork)
> "Another tool might be: 'Hey, can I offer you a free sample pack?' and get them to give us their address. Then you can create a sample pack order at $0, and Handy gets the address and starts their process. ... that's so much money sitting there that we have to really attack it and turn it into a real order."

This **replaces the §1 "back pocket" limits** (tier A / $1,000+ / say-so only, never in follow-ups) for open quotes:
1. **Who:** anyone with an open, unpaid quote who hasn't ordered and hasn't had a comped kit from us in the last 12 months (per person, §0a). Follow-ups, Gmail nudges and replies may offer it. Still never in site copy, ads, live-chat greetings or to people with no quote.
2. **Skin in the game stays:** they reply with their mailing address. No address, no kit. Don't chase the address more than once.
3. **Process (COMP-KIT-1 is live; comped kits PP-2026-0797, 0799, 0805, 0808 went through it):** the admin quote page button "Send free sample kit" or the agent command `order.comp_sample_kit {quote_id, name, address, reason}` → a $0 order with `source='comped'`, the reason and the quote link, routed to the hub like a paid kit, with the portal invite and tracking emails. Never a side email to the hub. Log `🎁 Comped sample kit sent · PP-… · reason · by` on the quote.
4. ~~Budget: up to 50 comped kits a month.~~ **Superseded 20 Oct by §00: no monthly cap.** People who already bought the $8 kit don't get a free one; ask them what they thought of it instead.
5. **Accountability:** `v_comped_kits` conversion within 90 days, reported weekly by the pricing calibration. If fewer than ~1 in 8 comped kits turn into an order over a quarter, tell Austin (information, not a brake).
6. First wave: the 13 Oct Gmail blast to 79 stale quotes offered the kit (log: `claude/estimating-dept/blast-2026-10-13.md`).

---

> (2026-10-05) "You can offer her a free sample kit... use that as a loss leader for any pretty high-profile customer... see if they got skin in the game, and maybe get them to have skin in the game... we just ask for their address, tell them we'll mail one for free... You should still process it in the Lovable site... a coupon code or a button that denotes that it was comped, so we have a record of it and get them used to our portal. When we post tracking, they can get the notification... Just as long as we don't waste it, offer it to the whole world, start adding costs, and not get any return for it."

## 1. Who gets one (the "back pocket" rule, 2026-10-05; for open quotes superseded by §0 and §00)
Offer a free Studio Sample Kit only when at least one is true:
- **Tier A** on the Opportunity Score (charter §7, score ≥ 70): high-profile, influential, likely to spread the word or reorder (realtors with big books, luxury brands, agencies, recognisable names).
- An engaged prospect on a quote whose recommended option is **$1,000+**, and paper/finish feel is the open question.
- Austin or Bailey says so on the thread.

Never: in templates, site copy, ads, live-chat greetings, or to people without a quote. Never more than **one comped kit per person in 12 months** unless it helps close (per person, not per company or quote: §0a, §00). The paid $8 kit stays the normal answer for people with no quote.

## 2. "Skin in the game"
- The offer asks for one small act: **reply with your best mailing address** (and, where natural, a 15-minute call). No address, no kit. That reply is the engagement signal.
- Phrase it as a courtesy, never a bribe: "I'd like to send you our sample kit, on us. Just reply with the best mailing address."
- Don't chase the address more than once. If they never send it, the offer simply lapses.

## 3. How it's processed (always through the platform)
- Use the admin quote page button **"Send free sample kit"** or the agent command `order.comp_sample_kit {quote_id, name, address, reason}`. It creates a $0 order marked comped (reason + approver + quote link), routes to the fulfillment hub like a paid kit, sends the normal confirmation ("Your sample kit is on us"), invites them to the portal, and they get tracking notifications.
- If the command fails: don't email the hub directly. Create a one-use 100% `admin_coupons` code restricted to their email and send them the /samples link with the code, or post an Ask in Needs you. Log every comp as an internal note on the quote: `🎁 Comped sample kit offered/sent · reason · by`.
- Cost to us is about **$13 per US kit** (hub $5 + USPS ~$8; international ~$30) plus the kit contents. Booked as marketing expense (§00.3).

## 4. Accountability
- `v_comped_kits` (COMP-KIT-1) tracks each comp and whether the person ordered within 90 days. The weekly pricing calibration adds one line: comped kits this week, cost, conversions.

## 5. First use
- Hanne Vastveit (Pacific Advisory, SF luxury realtor; partner Justin Fichelson), QR-2026-1272: kit offered 3 Oct and again 5 Oct 15:37 UTC. When she replies with an address, comp it per §3 and log it.
