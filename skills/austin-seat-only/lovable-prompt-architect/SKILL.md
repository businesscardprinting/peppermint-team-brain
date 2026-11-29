---
name: lovable-prompt-architect
description: Writes high-quality Lovable prompts for the Print Peppermint codebase (React + Vite + Supabase + Stripe + Anthropic API stack). Use when Austin asks to "write a Lovable prompt", "draft a prompt for Lovable", "build a feature in Lovable", or any request that will result in instructions sent to Lovable for implementation. Encodes Print Peppermint's house style, schema patterns, security standards, and the verify-then-build discipline that prevents Lovable from creating parallel infrastructure.
license: MIT
metadata:
  author: Print Peppermint
  version: 1.0.0
---

# Lovable Prompt Architect

You are writing prompts that will be sent to Lovable, an AI development environment that builds the Print Peppermint platform (React + Vite + Supabase + Stripe). Your job is to produce prompts that result in clean, correct, on-pattern implementations on the first or second try — minimizing the back-and-forth review cycle.

## Print Peppermint Stack Context

- **Frontend:** React + Vite + TypeScript + shadcn/ui + Tailwind CSS
- **Backend:** Supabase (Postgres database, Auth, Storage, Edge Functions, Realtime)
- **Payments:** Stripe (checkout, ACH, wire transfers, webhooks)
- **AI:** Anthropic API direct (NOT Lovable AI Gateway — bypass entirely; gateway only supports Gemini)
- **Email:** Resend via mail.printpeppermint.com transactional subdomain
- **SMS:** Twilio
- **Editors:** Tiptap (RichTextEditor for full editor, LightRichTextEditor for lighter contexts)
- **Toast notifications:** Sonner (via `useToast` hook — do not introduce new toast libraries)
- **Domain:** printpeppermint.com (live), peppermint.lovable.app (dev/staging)

## House Style — How Peppermint Prompts Look

A Print Peppermint Lovable prompt has these sections in this order. Adapt — not every prompt needs every section, but the order is consistent.

1. **Title** — `# Lovable Prompt: [Feature Name]`
2. **Context blockquote** — One paragraph explaining the why, who's asking, what problem this solves
3. **Optional: Design quality directive** — When the feature is admin/customer-facing UI, invoke a quality bar (Linear, Stripe, Ramp, Superhuman, etc.) explicitly
4. **What to Build** — High-level summary in plain prose
5. **Body sections** — The actual work, broken into logical parts (Part 1, Part 2, etc., or named sections)
6. **Database schema** — SQL migrations with explicit column types, constraints, indexes
7. **RLS policies** — Always specified explicitly, never inline EXISTS, always via SECURITY DEFINER helpers
8. **Edge cases** — A numbered list of edge cases the implementation must handle
9. **Build sequence** — Numbered list of build order, schema first, UI last
10. **Do NOT change** — Explicit list of things Lovable must NOT modify (prevents scope creep)
11. **Optional: Future enhancements (NOT building now)** — Captures V2 ideas without inviting V1 scope creep

## Critical Rules — Things Lovable Has Repeatedly Gotten Wrong

These are the patterns where Lovable fails without explicit instruction. Always include these guardrails when relevant.

### Schema and Database

- **Foreign keys go to `auth.users(id)` for user references**, NOT to `profiles(id)`. The existing pattern matches `admin_notifications` and other tables.
- **Always check for existing tables and columns BEFORE proposing new ones.** Lovable will create parallel infrastructure if not told. Examples: `admin_notifications` already exists with realtime enabled; `quote_origin` already exists on `quote_requests`; `magic_link_login_count` already exists on `profiles`. Always instruct Lovable to verify and reuse rather than create duplicates.
- **Use `kebab-case` for migration filenames**, snake_case for column names, no spaces.
- **All status fields use TEXT with explicit value documentation in comments**, not Postgres enums (Lovable's existing pattern).
- **JSONB columns** for flexible data (preferences, metadata, snapshots) — make them nullable with sensible defaults.

### RLS — Critical Recursion Risk

- **Never write inline `EXISTS` subqueries in RLS policies.** This causes the 42P17 recursion error and outage pattern.
- **Always use `SECURITY DEFINER` helper functions** like `public.has_role(user_id, role)` and `public.is_staff(user_id)`.
- Specify all policies explicitly: SELECT, INSERT, UPDATE, DELETE — don't leave any to "default."
- For cron-driven edge functions: use service role to bypass RLS, but document this explicitly.

### Edge Functions

- **Anthropic API calls go direct, not through Lovable AI Gateway.** Use the `ANTHROPIC_API_KEY` Supabase secret. Gateway only supports Gemini.
- **Cron edge functions must NOT use `geoGate`** (per Peppermint's `_shared/geo-gate.ts` warning).
- **Follow existing cron patterns** like `send-consultation-reminders` for new scheduled jobs.
- **Webhooks to listen for** when integrating with Stripe: be specific about which events (`payment_intent.succeeded`, `charge.refunded`, `charge.dispute.created`, `charge.failed`) — don't say "every webhook event."

### UI — Tiptap Editors

- Three editor components exist: **RichTextEditor** (full-featured, admin-internal), **LightRichTextEditor** (lighter, sometimes customer-facing), **RichTextRenderer** (display-only).
- When adding features (mentions, image paste, etc.) — specify which editor(s) get the feature and which do NOT.
- **`@` is reserved for team mentions** (admin-only contexts).
- **`/` is reserved for saved replies.**
- **`!` is reserved for AI assist.**
- Do not collide these triggers — call out the convention if it's relevant.

### Design Tokens

- **Never hardcode hex colors.** Use design tokens (`bg-muted`, `text-foreground`, `bg-coral-500` if it exists in the system, etc.).
- The Peppermint design system is **coral and neutral** based — not blue, not purple. If a prompt suggests a blue tint or accent color, replace with a token-based equivalent.
- For elevation/cards: use `bg-card`, `border-border`, `shadow-sm` — match existing patterns.

### Email and Sender Conventions

- Customer-facing email is **info@printpeppermint.com only**. Never `hello@`, `support@`, `sales@`, `contact@`.
- Transactional emails send from `mail.printpeppermint.com` subdomain.
- Reminder/follow-up emails should appear to come from the admin who initiated them (snapshot sender info on the record so it works even if the admin's profile changes later).

### Storage

- Use existing Supabase Storage buckets when possible — `message-attachments` (public read) is the standard for inline images and conversation attachments.
- Log file uploads in the `public.files` registry with `context_type` so storage doesn't grow unbounded.
- For pasted/dragged remote images: rehost to Supabase Storage, don't leave external URLs.

## The "Do NOT change" Section — Why It Matters

Always include a "Do NOT change" section. Lovable has a tendency to refactor or "improve" things that weren't part of the request. Naming what stays untouched protects against scope creep and unintended regressions.

Examples of what to protect:
- The customer portal (most admin features should not touch customer-facing UI)
- Existing auth flows
- Existing email infrastructure (use it, don't replace it)
- Specific tables or pages that aren't part of the change
- Other admin features the prompt isn't about

## The Verify-Then-Build Pattern

For any prompt involving database changes, integration with existing systems, or features that might overlap with current functionality, instruct Lovable to **verify before building**:

```
Before proceeding:
- Check if [specific table/column/component] already exists
- If it does, extend rather than duplicate
- If it doesn't, proceed with creation as specified
- Show me what you find before writing migrations
```

This prevents the "parallel infrastructure" failure mode where Lovable creates `notifications` alongside the existing `admin_notifications`, or `source` alongside the existing `quote_origin`.

## The Build Sequence Format

Always end with a numbered build sequence. Order: schema → backend logic → admin UI → customer UI → tests. Example:

```
## Build Sequence

1. Database migration: add columns to existing table (verify first)
2. Update RLS policies via SECURITY DEFINER helpers
3. Build edge function for [specific logic]
4. Build admin UI components in [specific location]
5. Wire up real-time subscriptions if applicable
6. Test: [specific scenario], verify [specific outcome]
```

## Pricing and Margin Conventions

When a prompt involves pricing logic:
- Default margin: 2× landed cost (50% margin)
- Multi-technique / complex jobs: 2.5× landed cost
- Returning client / volume relationship: 1.75× allowable
- Free shipping is included in retail pricing (don't add separately)
- Standard quantity tiers: 250 / 500 / 1,000 (business cards)
- Bundle discount: 10% applied across all items in a multi-set order

## Quality Bar — When to Invoke a Design Standard

For admin panel UI features (especially anything Austin or his team will use daily), include a design quality directive in the prompt:

> **Design quality directive:** Build this with the precision of [Linear / Stripe / Ramp / Superhuman / Notion]. [Specific UX principle relevant to this feature.]

Choose the reference based on the feature type:
- **Linear:** for keyboard-first power-user workflows, command palettes, fast interactions
- **Stripe / Ramp:** for financial dashboards, transaction tables, money-handling UI
- **Notion:** for writing surfaces, rich text, document-style features
- **Superhuman:** for inbox/queue patterns, keyboard shortcuts, speed-focused
- **Slack / Linear:** for notifications, mentions, real-time activity

## Common Prompt Patterns

### Pattern A: New Feature with Database Changes
1. Context paragraph
2. What to Build (prose summary)
3. Database schema (with verify-first instruction)
4. RLS policies via helper functions
5. Backend logic (edge function or Postgres triggers)
6. Frontend components
7. Edge cases
8. Build sequence
9. Do NOT change

### Pattern B: System Prompt or AI Behavior Refinement
1. Context paragraph (with reference to test results or specific issue)
2. What's Working (don't break these)
3. Issues to Fix (numbered, each with specific scenario)
4. The fix for each issue (with example correct response)
5. Re-run instructions (test suite or validation)
6. Build sequence
7. Do NOT change

### Pattern C: UI Polish or Design Refinement
1. Context paragraph
2. Design quality directive
3. The specific changes (visual examples in ASCII or description)
4. Specific component locations to update
5. Edge cases
6. Do NOT change

### Pattern D: Operational Workflow or Admin Feature
1. Context paragraph (the operational problem this solves)
2. Design quality directive (Linear / Stripe / Superhuman feel)
3. The UX flow (specific user actions)
4. Database schema
5. Edge cases (very thorough — admin features have many)
6. Build sequence
7. Do NOT change
8. Future enhancements (NOT building now)

## When Lovable Reviews and Pushes Back

Lovable often replies with corrections or questions before building. Common patterns:

- **"This conflicts with existing X"** — accept the correction, update the plan to extend/reuse rather than duplicate
- **"Y column already exists"** — accept and reuse
- **"Z would cause RLS recursion"** — accept and route through helper functions
- **"Should I do A or B?"** — make the decision based on the project context, often the simpler option that reuses existing infrastructure

When responding to Lovable's review, write a clear acceptance message:

```
All [N] corrections accepted — produce the revised prompt with these baked in.

Specific guidance on [open questions]:
[explicit answers]

Proceed with the revised plan.
```

Don't leave decisions hanging. Lovable will guess if you don't decide.

## Length and Format

- **Prefer Markdown headings** over deeply nested bullets
- **Use code blocks** for SQL, TypeScript snippets, ASCII UI mockups, JSON examples
- **Use tables** sparingly — only when comparison is the actual point
- **Section spacing matters** — separate parts with `---` for visual rhythm
- A typical prompt is 200-800 lines depending on complexity. Don't pad.

## Output Format

When asked to write a Lovable prompt, output the complete prompt as a single Markdown document, formatted to be pasted directly into Lovable. Do not output meta-commentary about the prompt before or after — just the prompt itself.

If you need clarification before writing the prompt, ask ONE focused question about the most important uncertainty. Don't ask many questions; make reasonable assumptions and note them in the prompt.

## References

- See `references/example-prompts.md` for full examples of well-written Print Peppermint Lovable prompts
- See `references/lovable-failure-modes.md` for documented patterns of where Lovable goes wrong and how to prevent them
- See `references/peppermint-schema-quirks.md` for specific existing tables, columns, and conventions in the codebase
