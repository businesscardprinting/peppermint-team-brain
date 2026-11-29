# Studio UI polish: Claude-familiar teardown (5 Oct 2026)

Austin: "send some agents to do UI/UX tear-downs of Anthropic, Cowork, Claude Design… make sure we're applying the same design practices to our AI interfaces. It should feel like a very familiar extension of Claude."

## What ran
Four parallel agents:
- `teardown-claude-ai.md` (attached in the chat; taken out of the project to make room for the send log): claude.ai measured read-only in Austin's browser pane, plus claude.com and anthropic.com CSS.
- `teardown-cowork.md` (attached in the chat, same reason): Cowork's agent UI. Note: since 16 Sep 2026 Cowork is folded into the main Claude chat.
- `teardown-claude-design.md` (**not in the project: it was refused because the project is at its size cap; the file is attached in the 5 Oct Cowork chat**): Claude Design. It started as a standalone app on 17 Apr; since 16 Sep it opens beside a chat.
- `audit-studio-live.md` (**same, refused at the size cap; attached in the chat**): live /studio at commit `cf0e2ff`, one real Vinha Baixa session, 125 screenshots kept locally in the session.

## Decisions taken (Claude, under Austin's "don't wait for me" rule)
- **Borrow patterns, not identity.** Keep the pinwheel, `--brand-coral`, Inter and the name "Peppermint Studio".
- **Assistant replies stay in Inter, not a serif.** A serif body plus coral on cream would read as a Claude clone, and Instrument Serif is a display face. Serif italic is used only for the greeting and the lockup.
- **Coral goes in exactly four places:** the mark, the send button, the one committing button, and the selected price rung.
- **The resume question becomes a Recents list.** Claude never asks "pick up or start new?".

## Lovable sends
| Time (UTC) | Job | Message id |
|---|---|---|
| ~02:35 | **STUDIO-REFINE-502**: revision returns 502 on live (no refine since 4 Oct 22:17 UTC); root-cause it, fail soft, count affected sessions | `umsg_01m44ykgt4e6zbkptbsthbwgx0` |
| ~02:38 | **STUDIO-POLISH-1**: 14-part UI polish (shape system, empty state, composer, header, recents, chips, question card, working states, concept card + desktop panel, price persistence, failures, research honesty, scrolling, copy), 5 reference images | `umsg_01m44yspm9f3v8zk0a6mn916tq` |

Both are BUILD with no publish; Austin publishes. Next step: review the diff and screenshots against the acceptance list in the prompt, then re-run the live Vinha Baixa brief after publish.

## REFINE-502 result
Commit `9d36b03`. Not a crash: PF-LIVE-2's first looks use about $1.50 of the $2 anonymous cap, so the revision step hit `session_cap`. Revisions now get their own headroom and return typed errors. REFINE-502b extends that headroom to the re-render, and its report tells Austin what first looks cost per session.

## Progress (04:10 UTC)
- REFINE-502b done (`e44e4b1`): revision re-renders now draw on the refine headroom (raised to $2.00); a session that is truly out of budget gets a 429 before any AI spend. First looks cost a median of $1.12 and a p90 of $1.95 against the $2 anonymous cap. The anonymous `refine_renders` quota is 1.
- POLISH-1 is half built (`63dfaf1`); part 2 was sent as `umsg_01m453wakrfv2rwcg6y5e33mz6`. It covers the empty state + Recents, the panel, the ladder wiring, scroll, Edit fill, the out-of-budget card, the style sweep and the screenshots.
- **Austin to decide:** (1) trim views or raise the $2 anonymous cap; (2) allow anonymous visitors a 2nd photo revision (`refine_renders` = 1 today).

## Progress (06:40 UTC)
- POLISH-1 part 2 is done (`3102377`, 8.7 credits): Recents empty state, ladder persistence, follow-scroll, Edit fill, the out-of-budget card, the panel/sheet (only the photo, name and a spec line so far) and the raw-style sweep. `polish.test` passes 12/12; 8 older engine/QC tests fail and are untouched.
- **Publish blocker:** Lovable's test browser says /studio "never becomes interactive" (the third time). The preview sits behind the Lovable login, so I couldn't check it myself. The current live build hydrates fine. POLISH-1c (`umsg_01m45c9rh4ehvsb2fj2wh80zem`) has to prove hydration on a production build before Austin publishes; it also fills in the panel and takes the screenshots. A HOLD is posted on MESSAGE-BOARD.

## Result (09:35 UTC): ready to publish
- POLISH-1c done (`6b08d80`, 16.6 credits). **No real stall:** the Lovable preview's dev server bundles and reloads on cold start. On a local production build /studio is interactive in 0.2–0.6 s with no console errors (24 runs). There's a mount/settle test; Lighthouse a11y is 100; nothing overflows at 320/390/768/1440. The panel and sheet now show the full concept view (gallery, specs, versions, ladder, Order). 26 screenshots are in Lovable `studio-polish-1c/`.
- HOLD lifted on MESSAGE-BOARD.
- **Next:** Austin publishes. Then re-run the live Vinha Baixa brief on www, including one revision, to confirm refine works and the polish shows. Open budget decisions: anonymous cap / views, and a 2nd photo revision.

## 11:17 UTC: /studio rolled back to V1 (Austin's call)
- Austin switched live /studio to V1 (`studio_brain` = v1; see `claude/studio-v3/rollback-2026-10-05-v1.md`). Customers see none of this polish until he switches back to V3.
- The built work stays in Lovable: refine fixes `9d36b03`/`e44e4b1`, polish `63dfaf1`/`3102377`/`6b08d80`. They go live with the next publish plus a switch back to V3.
- **When V3 returns:** re-run the live check (brief + one revision on www) and confirm the greeting, Recents and composer show. Budget decisions are still open.
- This chat is closed; pick up from this doc.

## Other open issues found (engine, outside the UI prompt)
- Research matched the wrong business (a hotel). The UI side is gated in POLISH-1 Part 12; the matching itself belongs to the Studio V3 engine chat.
- Two of the four views were dropped as near-duplicates or QA fails (PF-LIVE-2 distinct-views logic). The UI now hides dropped views instead of promising four dots.
- After the photo landed, the price flipped from firm to estimate. The UI keeps the ladder; why it flips is a question for the engine.

## Housekeeping flag
The project hit its ~2M-token cap during this save. The daily Drive offload that Austin asked for is overdue: archive Lovable prompts that have already been built.
