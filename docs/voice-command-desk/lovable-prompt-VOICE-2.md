This message is one job: finish it in this turn and don't pick up other queued work.

# Lovable Prompt: VOICE-2 · Bob listens (mic, dictation flag, read-back before acting)

> **Context.** Austin runs Peppermint by voice: he dictates orders with Wispr Flow and agents act. His spoken orders run 100–300 words; the team types ~20-word one-liners into Bob, and the gap in context is the gap in results (Command log baseline, 23 Oct). VOICE-LEDGER-1 is built: `command_ledger` stores every Bob request with who, channel, record, goal and outcome. This job lets everyone *talk* to Bob, records whether an order was spoken or typed, and makes Bob read back what it understood before it acts when the number and the name don't match (Austin wasn't sure "1575" was right on 23 Oct). It also exposes a reusable mic hook + read-back card that BRIDGE-DECK-1 (queued next) will reuse.

**Design quality directive:** Claude/ChatGPT voice-input calm. One mic icon in Bob's composer, a live waveform/timer while listening, the transcript appears in the text box for editing, nothing sends by itself. Tokens only, no hex. 44 px targets. Works in Bob's docked panel at every width from 360 px (BOB-RESIZE-1) and in the Desk phone app.

BUILD only, do NOT publish. Front end + one small additive column if it doesn't already exist. **$0 run cost:** browser speech recognition is free; no new AI calls (goal tagging rides inside Bob's existing model call).

---

## Part 0 — Verify first, report, then build
1. Find Bob's composer component and the Bob request path (edge/server fn that writes `staff_ai_runs` and `command_ledger`). Reuse them.
2. Confirm `command_ledger` columns. VOICE-LEDGER-1 described a typed/spoken field: tell me its name. If an `input_mode` (or equivalent) column already exists, use it. If not, add `input_mode text` (values: `typed` | `spoken` | `dictated` | `pasted`, documented in a column comment, nullable, no enum, no FK).
3. Confirm BOB-RESIZE-1 (`6c79378`) and BOB-400-FIX-1 (`b4345ce9`) are in the code. If not, say so and build against what's there.
4. **The 22 Oct staff training guide says Bob's text box already has a mic button and a "Clean up" button for dictated text (STAFF-ASSIST).** Find them. If they exist, **extend that mic** (hold-to-talk on phones, waveform/timer, unsupported-browser hiding, `input_mode`) and keep Clean up as is. Do not add a second mic. Tell me what you found.

## Part 1 — Mic in Bob (desktop + phone)
- One mic button in Bob's composer (the existing one if present). Uses the browser Web Speech API (`SpeechRecognition` / `webkitSpeechRecognition`). If unsupported (e.g. Firefox), hide the button; never show a broken control.
- Click = start; click again or 2.5 s silence = stop. On phones (Desk app / narrow viewport): **hold to talk**, release to stop.
- While listening: pulsing mic, elapsed time, "Listening… tap to stop". Interim text streams into the composer; final text replaces it. The person edits, then presses Send as usual. **Never auto-send.**
- Language: the browser's language, default `en-US`.
- Errors in one plain line ("Mic blocked. Allow the microphone for printpeppermint.com in your browser settings.") with no retry loop.

## Part 2 — Record how the order came in
On every Bob request, set `input_mode`:
- `spoken`: the mic produced the text (even if edited afterwards).
- `dictated`: one large single text insert of ≥ 60 characters in under 400 ms into an empty composer (Wispr Flow / macOS / iOS dictation). Heuristic, no permissions needed.
- `pasted`: a paste event produced most of the text.
- `typed`: everything else.
Show it as a tiny muted chip on the person's own message in Bob ("spoken"), and as a column + filter on `/admin/commands` (founder-only page; keep its visibility).

## Part 3 — Read back before acting when it's ambiguous
Inside Bob's existing model call (no extra call), before any action tool runs:
- Resolve record references (quote/order numbers, customer names, companies) with the existing `command_resolve_record` logic.
- If a number and a name were both given and they don't match the same record, or a bare number matches nothing, or two records fit: Bob replies with a **read-back card** instead of acting: "1575 → QR-2026-1575 · Bryan @ Lipton Coins · foil labels. Is that the one?" with buttons **Yes, that one** · **Pick another** (search box) · **Cancel**. Only after Yes does it act.
- When everything matches, act as today (no extra friction).
- Also tag the goal (reassure / close / fix / requote / prepress / vendor / other) in the same call and store it where VOICE-LEDGER-1 keeps `goal`.

## Part 4 — Reusable pieces for BRIDGE-DECK-1 (next job)
Export, don't inline:
- `useVoiceInput()` hook: `{supported, listening, interim, final, start, stop, holdProps}`.
- `<ReadbackCard plan steps gates onConfirm onUndo undoSeconds />`: shows a numbered plan, chips (e.g. "Firewall passed", "One-voice OK", "Moves money"), a countdown undo (default 10 s) and, when `gates` is non-empty, **no countdown**: an explicit "Confirm" button is required.
- `speak(text)`: thin wrapper over `window.speechSynthesis` (free browser voice), with `stop()`. Not used in Bob by default; BRIDGE-DECK-1 adds a read-aloud toggle.

## Edge cases
1. Mic permission denied → hide the waveform, show the one-line fix, keep typing working.
2. Person switches records mid-dictation → the transcript stays in the composer; context follows the page at send time, as today.
3. Dictation heuristic false positive on a pasted quote → paste events win (`pasted`).
4. Very long dictation (> 4,000 chars) → keep it; Bob's existing input limit applies with a clear message.
5. Read-back on a record the person can't see (RLS) → "I can't find that one" (never leak names).
6. Desk phone app background/lock mid-recording → stop and keep what was captured.
7. "See it as…" preview → mic disabled (HUMAN-FIRST-2d read-only rule).
8. Two Bob panels open in two tabs → each tab owns its own mic session.

## Build sequence
1. Part 0 report.
2. `input_mode` column if missing (additive, 06:00–12:00 UTC window; if later than 11:30 UTC, park in `.lovable/pending/voice-2.sql` and build against a fallback).
3. `useVoiceInput`, `speak`, `ReadbackCard` in a shared folder (e.g. `src/lib/voice/`, `src/components/admin/voice/`).
4. Mic in Bob's composer (desktop click, phone hold).
5. `input_mode` capture + chip + `/admin/commands` filter.
6. Read-back gate inside Bob's request path.
7. Tests: dictation heuristic, paste wins, read-back fires on mismatch and not on match, gated ReadbackCard has no countdown, mic hidden when unsupported. Run `bun run build` until it exits 0.
8. Reply with: commit, files, tests, what's live on save vs needs publish, one-line rollback.

## Do NOT change
- Bob's model, budgets ($300/mo team cap, per-person daily caps), tool permissions, draft-only rule for staff customer output, Go cards, firewall check, one-voice holds.
- Message signing (SIGN-AS-TEAM-1) and the desk names.
- Customer portal, storefront, live chat widget, checkout, Stripe.
- No ElevenLabs or paid speech APIs. No new cron, no new AI calls.
- No new foreign keys.

## Future (NOT building now)
- Natural paid voice for read-aloud (money gate, Austin).
- Weekly per-person coaching from the ledger (VOICE-3).
