# Override 2026-10-06 ~20:20 Berlin (Austin, Cowork): **name the real product at checkout; never default to "business cards"**

"We have a lot of strings around that just say 'business cards' when it should be '1,000 pieces' or quantity, or whatever the product is that's being ordered."

Trigger: QR-2026-1203 (Isabella @ USNDA, 1,000 bookmarks, $2,150) showed "1,000 custom business cards" on Stripe Checkout.

1. **Every agent that quotes or creates a pay link sets `quote_requests.product_noun`** (plural, lowercase: "bookmarks", "wedding invitations", "hang tags") whenever `project_type` is `custom`, `generic-print`, `other`, `stationery`, null or anything that doesn't name the product. Once NOUN-1 is live this column drives the Stripe line name, cart, receipts and portal labels.
2. Fallback wording is "<qty> pieces". Never "business cards" unless the item really is business cards.
3. Any Lovable prompt that adds a checkout path, email or label must use the shared product-noun helper from NOUN-1, not a hardcoded noun. Code review fails a new hardcoded "business cards" outside business-card-only pages.
4. Build: NOUN-1, sent 2026-10-06 18:21 UTC (`lovable-send-log-2026-10-06-noun-1.md`). Front end live after Austin publishes; edge functions on save.
