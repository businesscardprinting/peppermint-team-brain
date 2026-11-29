# Lovable Failure Modes — Documented Patterns

These are patterns where Lovable consistently goes wrong without explicit guardrails in the prompt. Reference these when writing prompts that touch the affected areas.

## Failure 1: Creating Parallel Infrastructure

**Symptom:** Lovable creates a new `notifications` table when `admin_notifications` already exists. Or adds a `source` column when `quote_origin` already does the job. Or creates a second `login_count` when `magic_link_login_count` exists.

**Why it happens:** Without explicit instruction to verify, Lovable proposes new infrastructure based on the prompt's framing.

**Prevention:** Always include a verify-first instruction:

```
Before creating any new tables or columns, verify:
- Does [specific table] already exist?
- Does [specific column] already exist on [table]?
- If yes, extend rather than duplicate

Show me what you find before writing migrations.
```

## Failure 2: Inline EXISTS RLS Policies → 42P17 Recursion

**Symptom:** RLS policy with `EXISTS (SELECT 1 FROM profiles WHERE...)` triggers a recursion error and outage.

**Prevention:** Always specify SECURITY DEFINER helpers:

```
All RLS policies must route through the existing SECURITY DEFINER 
helpers: public.has_role(user_id, role) and public.is_staff(user_id).

NEVER write inline EXISTS subqueries in RLS policies — this causes 
the 42P17 recursion outage pattern.
```

## Failure 3: Wrong Foreign Key Target

**Symptom:** Lovable references `profiles(id)` for user FKs.

**Reality:** The Peppermint pattern (matching `admin_notifications` and other tables) is to reference `auth.users(id)` directly.

**Prevention:** State explicitly: "Foreign keys for user references go to `auth.users(id)`, not `profiles(id)`."

## Failure 4: Lovable AI Gateway for Anthropic Calls

**Symptom:** Lovable proposes routing Anthropic API calls through their AI Gateway.

**Reality:** Their Gateway only supports Gemini. Anthropic must be called directly using the `ANTHROPIC_API_KEY` Supabase secret.

**Prevention:** State explicitly: "Anthropic API calls go direct, not through Lovable AI Gateway. Use the `ANTHROPIC_API_KEY` Supabase secret in the edge function."

## Failure 5: Hardcoded Hex Colors

**Symptom:** Lovable suggests `#F0F4FF` or `#3B82F6` for accents.

**Reality:** Peppermint design system requires tokens — `bg-muted`, `text-foreground`, `bg-coral-500`, etc.

**Prevention:** State explicitly: "Use design tokens only — no hardcoded hex values. Match the existing coral/neutral design system."

## Failure 6: Wrong Editor Component

**Symptom:** Lovable adds a feature (mentions, image paste) to the wrong Tiptap editor — for example, putting `@mentions` on the customer-facing message composer.

**Reality:** Three editors exist:
- **RichTextEditor** — full-featured, used for admin-internal contexts (notes, internal threads)
- **LightRichTextEditor** — lighter version, sometimes customer-facing
- **RichTextRenderer** — display-only, no editing

**Prevention:** Be explicit about which editors get the feature:
```
Add this feature to RichTextEditor only (admin-internal contexts).
Do NOT add to LightRichTextEditor.
```

## Failure 7: Trigger Character Collisions

**Symptom:** Lovable adds `@AI` for AI assist when `@` is reserved for team mentions.

**Reality:** Peppermint conventions:
- `@` = team mentions (admin contexts only)
- `/` = saved replies
- `!` = AI assist

**Prevention:** State the conventions when relevant: "`@` is reserved for team mentions, `/` for saved replies, `!` for AI assist. Do not collide these."

## Failure 8: Wrong Email Sender

**Symptom:** Lovable uses `hello@printpeppermint.com` or `support@printpeppermint.com`.

**Reality:** The only customer-facing email is `info@printpeppermint.com`. Transactional sends from `mail.printpeppermint.com`.

**Prevention:** Always specify: "Customer-facing email is `info@printpeppermint.com` only. Do not use hello@, support@, sales@, contact@."

## Failure 9: Missing geo-gate Awareness

**Symptom:** Lovable adds `geoGate` to a cron edge function, breaking it because cron has no IP context.

**Reality:** Cron edge functions must NOT use `geoGate` (per `_shared/geo-gate.ts` warning).

**Prevention:** When prompting for a cron job: "This is a cron edge function — do NOT use geoGate. Follow the existing pattern in `send-consultation-reminders`."

## Failure 10: Vague Webhook Subscriptions

**Symptom:** Lovable subscribes to "all Stripe webhooks" or creates handlers for events that don't matter.

**Prevention:** Always list the specific events:
```
Listen for these Stripe webhook events specifically:
- payment_intent.succeeded
- charge.refunded
- charge.dispute.created
- charge.failed

Skip all other events.
```

## Failure 11: Hallucinating Existing Tools or Functions

**Symptom:** Lovable references a tool or function name that doesn't exist in the codebase.

**Prevention:** When integrating with existing AI tools or edge functions: "Verify that `[tool_name]` exists in the TOOLS array of `[file_path]` before referencing it. If it doesn't exist, the build sequence must include adding it first."

## Failure 12: Migration Not Following Naming Convention

**Symptom:** Migration filename uses snake_case or capitals.

**Reality:** Peppermint uses kebab-case for migration filenames.

**Prevention:** "Migration filename should be kebab-case: `add-reminders-table.sql` not `add_reminders_table.sql`."

## Failure 13: Toast Library Conflict

**Symptom:** Lovable suggests installing `react-toastify` or another library.

**Reality:** Peppermint uses Sonner via `useToast` — no other toast library should be introduced.

**Prevention:** "Use the existing `useToast` hook (Sonner-based). Do not install or import any other toast library."

## Failure 14: Missing the "Do NOT change" Section

**Symptom:** Without an explicit "do not change" section, Lovable refactors adjacent code or "improves" things outside the prompt's scope.

**Prevention:** Always include a "Do NOT Change" section listing:
- The customer portal (unless feature is customer-facing)
- The auth flow
- Existing Stripe webhooks
- Other admin features unrelated to this work
- The existing X table or component the feature shouldn't touch

## Failure 15: Status Field Inconsistency

**Symptom:** Lovable creates a Postgres enum for a new status field.

**Reality:** Peppermint pattern is TEXT with explicit values documented in comments — easier to extend later.

**Prevention:** "Status fields use TEXT with values documented in comments, not Postgres enums."

---

## Summary: The Pre-Flight Checklist for Every Prompt

Before sending a prompt to Lovable, verify it includes:

- [ ] Verify-first instruction for any schema or table mentioned
- [ ] Foreign keys to `auth.users(id)` if applicable
- [ ] RLS via SECURITY DEFINER helpers (`has_role`, `is_staff`)
- [ ] No hardcoded colors — design tokens only
- [ ] Explicit Tiptap editor scope if relevant
- [ ] Explicit trigger character (`@`, `/`, `!`) clarification if relevant
- [ ] Email sender specified (`info@printpeppermint.com`)
- [ ] No `geoGate` for cron functions
- [ ] Specific webhook events listed (not "all events")
- [ ] Anthropic API direct, not Lovable AI Gateway
- [ ] kebab-case migration filenames
- [ ] No toast library swaps
- [ ] "Do NOT change" section
- [ ] Build sequence (schema → backend → UI → test)
- [ ] Future enhancements section if scope creep risk exists
