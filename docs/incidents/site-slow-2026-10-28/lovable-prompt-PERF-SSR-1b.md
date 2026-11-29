# PERF-SSR-1b (URGENT, run right after PERF-SSR-1) · Get worker memory under the isolate limit: remove the 62 MB language detector, keep heavy modules out of shared paths, add a memory budget test

BUILD only, do NOT publish. Code only: no migration, no AI, no cron, $0. A NEW job. If PERF-SSR-1 hasn't run yet, do it first, in the same order.

## Evidence (Cowork, measured 28 Oct on a local production build of `b9f9d44`, Node 22, heap after `gc()`)
- `.output/server` is **52 MB across 1,718 modules**.
- **Customer pages already sit at ~70 MB of heap:**
  - 68 MB after rendering `/`;
  - 71 MB after `/`, `/business-cards` and `/foil`;
  - 92 MB after 20 different public pages.
- **`eld` (language detector) alone adds +62 MB of heap and 360–450 ms of load time.**
  - It comes in through `src/lib/messages/detect.server.ts` (`import { eld } from "eld/medium"`, added 23 Oct in `a394032`) via `translation.server`.
  - It is pulled in statically by the Ops Bus engine, Bob's engine, `replyEmail.server`, inbox `triage.server` and `actions.server`. Those run in cron hooks (inbox-triage every 5 min, chat-triage, agent-wake…) and in Bob, inside the same worker isolates that serve customer pages.
  - `eld/small` is still +46 MB and `eld/extrasmall` +29 MB, so a smaller variant isn't enough.
- **70 MB + 62 MB is over the 128 MB Workers isolate limit.** Any isolate that serves one hook or one Bob request is pushed over it and thrown away, so the next visitor gets a cold start. That fits the ~4 s per page and the near-zero isolate reuse in PERF-SSR-1.
- The Studio engine chunk (`engine-*.mjs`) also costs +46 MB when loaded on its own, mostly through the same translation import.

## 1. Remove `eld` from the worker
- Replace `detectCustomerLanguage()` in `src/lib/messages/detect.server.ts` with a tiny, dependency-free detector. Same signature, same `pt-BR` / `pt-PT` rules, same "keep `current` when unsure" behavior:
  - check the Unicode script first: CJK → zh; kana → ja; Hangul → ko; Cyrillic → ru; Greek → el; Arabic → ar; Hebrew → he;
  - for Latin text, count stopwords for the languages we support (en, es, fr, de, it, pt, nl, plus pl, sv, da if cheap). Pick the clear winner only when it leads by a margin, otherwise return `current`.
- Remove `eld` from `package.json`.
- Tests: 3 real-style customer messages per language, short-text fallback, mixed text with SKUs and URLs, and the pt-BR/pt-PT cases. The current cases in the existing tests must still pass.

## 2. Keep heavy modules out of shared, always-loaded paths
- Anything an Ops Bus engine, Bob, a cron hook or a page route imports at the top level must not pull in these:
  - `translation.server`;
  - `pdf-lib` / fontkit;
  - `heic2any`;
  - the Studio engine;
  - the 2.9 MB `words-en` dictionary (`textCheck.server`);
  - `svix`;
  - the tiptap editor.
- Move them behind `await import()` inside the function that needs them.
- Report every import you moved: from where, to where.

## 3. A memory budget test (keeps this from coming back)
- Add `scripts/check-worker-memory.ts`, run in `prebuild` or as a CI step after build. In one Node process with `--expose-gc` it:
  1. imports `.output/server/index.mjs`;
  2. renders the 10 key public pages from PERF-SSR-1;
  3. calls the handler of each `/api/public/hooks/*` route once with a dry-run flag or a missing secret, so it rejects early but still loads its modules;
  4. measures heap after `gc()`.
- Fail if heap > **90 MB**. Warn above 75 MB.
- Report the table: page-only heap, heap after hooks, and the top 10 modules by added heap, before → after.

## Don't touch
Translation behavior and output (only detection changes), prices, checkout, Stripe, customer emails, SEO tags, publish.

## Tests + reply
- Tests:
  - the detector tests above;
  - existing translation tests;
  - the memory budget check passes;
  - HTML snapshots of the 10 key pages are unchanged.
- Run the full `bun run build`; fix until it exits 0.
- Reply with: commit, files, the moved-imports list, the before → after memory table, and a one-line rollback.
