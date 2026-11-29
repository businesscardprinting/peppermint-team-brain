# Vendor release and vendor proof policy (Austin, 8 Oct 2026; §6 added 9 Oct)
Wins over older playbooks. Build: `claude/vendor-release/lovable-prompt-VENDOR-NOTIFY-1.md`. Related: `proof-and-quality-promise.md` 1a (no colour pulls), `override-2026-10-07-vendor-alerts-and-team-engine.md`.

## 1. Trigger: paid + files ready = vendor alerted within minutes, automatically
- Release fires on its own, with no human click, when all of these are true:
  - the order is paid and the proof is approved;
  - exactly one portal vendor is assigned per item;
  - the Print files card is complete: every expected plate has a current version, there is no open File Clinic ticket, no held prepress review and no release hold.
- It fires from whichever lands last (payment, assignment, plates current), plus a 5-minute sweep as a backstop. Target: the vendor's email arrives within 5 minutes.
- One alert per package version. New current plates after a release mean a new version plus a "Use vNN, discard vMM" alert. Never two vendors on the same item.
- Channel: email now (info@mail.printpeppermint.com, reply-to info@) plus the portal bell. WhatsApp is added when the comms hub is live; email stays the record.
- Web-keyed vendors (4over, Axiom) get no email. Francis gets a "Ready to key in" task with the zip, and checks the vendor's online proof preview before approving it there. **See §6: these orders are not submitted until the vendor job number exists.**
- Drive is closed. Vendors get files only through the portal (`/vendor/order/PP-…`) and the signed zip link. Never Drive links, raw storage URLs, or source files beyond the plates.

## 2. Say who made each file
- Every release labels each file:
  - "Automated prepress" when `made_by` is `agent:*`, `cowork` or empty;
  - "Designer" when it is `designer:*`;
  - "Customer file, checked by us" when it is the customer's own print-ready file.
- If any file is automated, the email and job page carry: "These files were prepared by our automated prepress system. Please check them carefully before making plates; if anything looks wrong or strange, tell us and we'll fix it right away."

## 3. Vendor pre-plate check (transition period)
- **Scope:** packages with at least one automated-prepress file. Skip designer-only packages, exact reorders of a clean earlier run, and web-keyed vendors.
- **Ask:** before making plates, dies or film, the vendor sends a screenshot or PDF of their imposed file or plate film, by portal upload or email reply. This is a file check only, never a colour pull or strike-off (proof policy 1a still stands).
- **Timers:**
  - The vendor sends it within 24 h (8 h on expedite).
  - Our prepress agent compares it with the approved proof and replies GO or FIX, target 2 h.
  - If we haven't objected 12 h after receipt (4 h on expedite), they go ahead. It's a timer, not a gate.
- **No check within 24 h:** one vendor nudge plus a Needs-you stall card. The vendor may still proceed.
- **Sunset, per vendor:** after 30 clean automated releases in a row (no FIX, no file-caused reprint), admin asks Austin to switch the check off for that vendor. Any file-caused reprint switches it back on. Track the reprint cause on every reprint.
- Our own pre-release QC (Pressman check, vector cleanup such as broken lines) stays first. The vendor check is the second pair of eyes.

## 4. What the vendor email contains
- Order PP-…, package version, ship-by/in-hand date, priority flag.
- A spec block from `final_specs`: size, stock, quantity and names, processes per side, finishing, edges, bleed.
- A file list: name, side/process, who made it.
- "Open job" (`/vendor/order/PP-…`) and "Download all (.zip)" (signed for at least 14 days; the portal re-signs on click).
- The disclaimer and pre-plate check block when sections 2 and 3 apply, plus a "Got it" ask.
- Never: customer name, email, phone or address; prices or costs; other vendors; Drive links.

## 5. Acks
The vendor taps "Got it" per version. Admin shows "Released, not acked > 24 h"; one nudge, then Needs-you.

## 6. Web-keyed vendors (4over, Axiom): not submitted until the vendor confirms (Austin, 9 Oct 2026)
"You got to be careful giving an ETA if we haven't actually paid, submitted, uploaded artwork… then it's technically not submitted. It looks like it's submitted, and the client thinks it's submitted and scheduled." Found 9 Oct: on 0733, 0782, 0785, 0762 and 0787 the Orders Autopilot assigned 4over, set the order to production and told the customer "production today/tomorrow" (plus a ship window on 0733, 0782, 0785) 1–2 days before anything was keyed at 4over.
1. **Submitted means a vendor job number exists:** a 4over FYI / order confirmation on the order thread, Francis's "Submitted" note with the job #, or `orders.vendor_job_number`. Assigning the vendor, publishing the package or moving the status is not submission.
2. **Before the job #:** agents may assign the vendor and publish the package. They never tell the customer "in production", "goes to print today/tomorrow" or any ship window, and never set `ship_window_start/end` or `estimated_ship_date`. Allowed line on approval: "Approved, thank you. I'll post your ship window here as soon as it's on the press calendar."
3. **After the job #:** set the window from the vendor's completion date plus transit, then tell the customer in the same run.
4. **Francis keys every 4over order by hand until Austin confirms the 4over API credentials are live.** Agents never key, pay, upload or change shipping at 4over themselves, apart from emailing 4over support on Francis's or Austin's behalf.
5. **Francis has no Gmail access.** Every agent email to a vendor about an order cc's Francis and leaves an internal note on the order (subject + Gmail thread id + what was asked or agreed, incl. any charge). Vendor support replies get the same note.
6. **Clock:** no job # 4 h into Francis's shift after assignment → Taskmaster task to Francis; 24 h → Needs you (first name @ company, order, pick, default). If a promise already went out, the thread owner sends the honest update the moment the window can't hold.
