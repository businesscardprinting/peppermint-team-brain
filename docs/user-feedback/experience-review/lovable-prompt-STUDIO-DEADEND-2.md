# STUDIO-DEADEND-2 · Lovable prompt (BUILD only, no publish)

Window: 06:00–12:00 UTC (Studio edge functions). One job: diagnose, then make sure the Studio never ends silently.

---

**Real case, 30 Oct 15:39–15:47 UTC.** The visitor (business cards product) uploaded a finished metal card reference and a logo, then wrote 367–388 chars about mirror steel and NFC or QR cut-out metal cards, plus holdover cards.
- The Studio asked 4 clarify questions (event `66663c6e`). He answered 3: company "Dreamer Doer", NFC/QR "Price both, then decide", holdovers "Premium cardstock".
- `studio_signal_events` then show the gate "cleared" 4 times in 8 minutes (`2fa4b9f8`, `6241405c`, `4b92eaa0`, `d29e3ccc`).
- No `visualizer_sessions` or `studio_v2_sessions` row was ever created, and he saw no concepts.
- He then emailed "Your AI designer failed" and nearly left.
- One question also asked for his company name "for records", although the uploaded logo reads DREAMER DOER.

**Part 0: diagnose and report first.**
- Replay that intake (same product, same text, a similar upload) in a test session. Find where it stops after "cleared": a client error, an edge error, a lane refusal (metal/NFC not a Studio lane?), or a timeout.
- Check logs for 30 Oct 15:39–15:48 UTC.
- Report how many intakes in the last 30 days cleared but never produced a session.

**Then fix:**
1. **Never a silent end.** If the Studio can't produce concepts (error, timeout, out-of-lane product like metal/NFC/acrylic, or a finished design already uploaded), show one warm line within 90 s: "This one's best done by our designers. We've started your project and a person will reply by <time>." Then create the quote request automatically with the text, answers and uploads (no retyping), tag `studio_handoff`, and log it as `studio_dead_end` handled.
2. **Finished-design lane.** When the upload is a complete layout (reference design + logo, as here), skip concept generation and go straight to "Build from your design": the quote with a render of their own design.
3. **Don't ask what the upload answers.** Drop the company-name question when the logo or upload contains readable text (OCR the upload or reuse the analysis already run). Never phrase a question as "for our records".
4. **The submit button can't loop.** After a clear, it shows progress and can't be pressed again. Repeated clears from one visitor within 10 min raise an incident (or a diagnostics row if CX-INCIDENTS-1 isn't live yet).

**Tests:**
- Replay → handoff line + quote created with uploads.
- Metal/NFC brief → finished-design lane.
- Company question skipped when the logo has text.
- Double-submit blocked.
- The normal Studio path is unchanged.

Run the full build and fix until it passes. BUILD only, do not publish.
