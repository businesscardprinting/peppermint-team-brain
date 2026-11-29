# Print Peppermint Schema Quirks & Existing Conventions

This document captures the existing tables, columns, edge functions, and conventions in the Peppermint Lovable codebase. Reference this when writing new prompts to extend rather than duplicate existing infrastructure.

> **Important:** This document represents a snapshot of the codebase at a specific point in time. Always instruct Lovable to verify the current state before making schema changes — the codebase evolves, and what was true last month may have changed.

## Existing Tables (Confirmed)

### `admin_notifications`
- Has realtime enabled
- Has RLS policies via `is_staff()`
- Working bell pattern in `src/components/admin/`
- **Use this** for any new admin notification needs — extend, don't duplicate
- Reference: When building the @mention system, this table was extended with new columns rather than creating a parallel `notifications` table

### `quote_requests`
- Has `quote_origin` column (use this for source tagging, e.g., `'ai_consultant'`, `'form'`, `'manual'`)
- Has standard customer fields: `customer_name`, `customer_email`, `customer_company`
- Has status field (TEXT with documented values)
- Reference for AI-sourced quotes: `quote_origin = 'ai_consultant'`, `status = 'pending_review'`

### `orders`
- Linked to quotes via conversion flow
- Has `payment_pending` status that can be flagged with `hold_for_clearance` for offline payments
- Has `stripe_payment_intent_id` for Stripe integration

### `profiles`
- Already has `magic_link_login_count` column (don't add a second login counter)
- Foreign key from other tables: use `auth.users(id)`, not `profiles(id)`
- May have `notification_preferences` JSONB column (verify before adding)
- Has `last_admin_activity_at` for presence tracking (or use Supabase Realtime presence channel)

### `quote_messages` / conversation tables
- Has Tiptap-based rich text content
- Has internal vs customer-facing visibility
- Used by both quote and order conversation threads

### `payment_audit_log`
- Existing source for historical Stripe payment data
- Reference when backfilling `financial_transactions` table

### `refunds`
- Existing table for refund records
- Reference when backfilling financial transaction history

### `files` (public.files)
- File registry for upload tracking
- Use `context_type` to categorize (e.g., `'message_attachment'`)
- Audit trail and cleanup utility

## Existing Edge Functions (Confirmed Patterns)

### `send-consultation-reminders`
- Reference cron pattern for scheduled jobs
- Use this as template for new cron functions
- Sends from `mail.printpeppermint.com`

### `stripe-webhook`
- Handles Stripe webhook events
- When extending, only listen for: `payment_intent.succeeded`, `charge.refunded`, `charge.dispute.created`, `charge.failed`
- Don't subscribe to all events

### `ai-print-consultant`
- Anthropic direct API (not Lovable Gateway)
- Has TOOLS array — check what tools exist before referencing them
- System prompt now refactored into composable section files

### `ai-consultant-quote`
- Frontend-triggered (called after concepts are displayed in current architecture)
- Being upgraded to a real Anthropic tool that AI consultant can call

### `ai-auto-quote-response`
- Auto-quote pipeline edge function
- Creates AI-generated quote responses tagged `source: ai_consultant`, `status: pending_review`

## Existing Conventions

### Migration Filenames
- Kebab-case: `add-reminders-table.sql`
- Not: `add_reminders_table.sql` or `AddRemindersTable.sql`

### RLS Helpers
- `public.has_role(user_id, role)` — security definer, returns boolean
- `public.is_staff(user_id)` — security definer, checks for admin/order_processor/etc.
- Use these in all RLS policies. Never inline EXISTS.

### Status Fields
- TEXT, not Postgres enum
- Values documented in column comments
- Examples:
  - `quote_requests.status`: `'pending'`, `'pending_review'`, `'quoted'`, `'converted'`, `'declined'`, `'expired'`, `'in_proofing'`, `'negotiating'`
  - `orders.status`: `'pending_payment'`, `'received'`, `'in_production'`, `'shipped'`, `'delivered'`, `'payment_failed'`
  - `quote_origin`: `'form'`, `'manual'`, `'ai_consultant'`

### Roles (in user_roles table)
- `'admin'`
- `'order_processor'`
- `'designer'`
- `'vendor'`
- Customers have NO role entry (just an auth.users row with profile)

### Tiptap Editor Components
| Component | Location | Use Case |
|---|---|---|
| `RichTextEditor` | `src/components/editors/` | Full editor, admin-internal contexts |
| `LightRichTextEditor` | `src/components/editors/` | Lighter version, sometimes customer-facing |
| `RichTextRenderer` | `src/components/editors/` | Display-only, with DOMPurify allowlist |

### Trigger Characters in Editors
- `@` — team mentions (admin-only contexts)
- `/` — saved replies
- `!` — AI assist

### Email Conventions
- Customer-facing sender: `info@printpeppermint.com`
- Transactional subdomain: `mail.printpeppermint.com`
- Reply-to: matches the sender or admin who initiated the message
- For automated reminders: snapshot sender info on the record (so it works even if profile changes)

### Storage Buckets
- `message-attachments` — public read, used for inline images in conversations
- Other buckets exist for proofs, designs, vendor files — verify before assuming names

### Design System
- Color palette: coral and neutral (NOT blue or purple)
- Tokens: `bg-card`, `bg-muted`, `text-foreground`, `border-border`, `bg-coral-500` (verify token name)
- Use shadcn/ui components — don't introduce parallel UI libraries
- Toast: Sonner via `useToast` hook
- Icons: Lucide React

### Pricing Conventions
- Default markup: 2× landed cost (50% margin)
- Multi-technique / complex: 2.5× landed cost
- Returning client / volume: 1.75× allowable
- Standard quantity tiers: 250 / 500 / 1,000 (business cards)
- Bundle discount: 10% across all items
- Pricing stored in cents (integer), displayed in dollars in UI

### Quote JSON Schema (QuoteOption[])
```json
{
  "title": "Customer — Project Name",
  "customer_name": "...",
  "customer_company": "...",
  "mode": "bundle" | "alternative",
  "options": [
    {
      "label": "Option A",
      "specs": { "stock": "...", "finishes": "..." },
      "tiers": [
        { "qty": "250", "total_price": 745, "per_card": 2.98 }
      ]
    }
  ],
  "includes": ["Free shipping", "Digital proof"]
}
```

## What's NOT in the Codebase (Don't Assume It Exists)

- No `notifications` table — only `admin_notifications`
- No `role` column on `profiles` — roles live in `user_roles`
- No Lovable AI Gateway integration — Anthropic is called directly
- No native SSR — currently using prerender.io for SEO
- No designer-comments dedicated table (verify if this surface exists before referencing it)
- No `device_type` tracking on logins (was discussed but not built)

## When in Doubt

Tell Lovable to verify before building:

```
Before proceeding, verify the current state:
1. Does [table] exist? Show me its columns.
2. Does [edge function] exist? Show me its current handlers.
3. Does [component] exist? Show me where.

Then propose changes that extend rather than duplicate.
```

This prevents the parallel-infrastructure failure mode that has cost cleanup time in the past.
