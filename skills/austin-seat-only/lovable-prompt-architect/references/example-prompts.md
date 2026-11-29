# Example Print Peppermint Lovable Prompts

These are real, validated examples of well-structured Lovable prompts for the Peppermint codebase. Reference these when writing new prompts to match the established style.

## Example 1: Operational Feature with Database Schema

This pattern is for adding a new admin feature that requires schema changes, edge functions, and UI work.

### Structure

```markdown
# Lovable Prompt: [Feature Name]

> **Context:** [One paragraph: what problem this solves, who needs it, why now]

> **Design quality directive:** Build this with the precision of [Linear/Stripe/etc]. [Specific UX principle]

---

## What to Build

[2-3 paragraphs of prose explaining the feature]

---

## PART 1: [First Major Component]

### [Sub-section like "The Trigger" or "The UX Pattern"]

[Description with ASCII mockup if relevant]

### Implementation

[Code snippets showing the approach]

---

## PART 2: Database Schema

```sql
CREATE TABLE example_table (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES auth.users(id),
  -- explicit comments for status fields
  status TEXT NOT NULL DEFAULT 'pending',
  -- 'pending' | 'completed' | 'failed'
  created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_example_user ON example_table(user_id);
```

### RLS Policies

```sql
-- All policies via SECURITY DEFINER helpers — no inline EXISTS
CREATE POLICY "Users see own rows" ON example_table
  FOR SELECT USING (user_id = auth.uid());

CREATE POLICY "Admins see all" ON example_table
  FOR SELECT USING (public.is_staff(auth.uid()));
```

---

## Edge Cases to Handle

1. **Specific scenario** — what should happen
2. **Another scenario** — what should happen
3. ...

---

## Build Sequence

1. Database migration (verify columns don't already exist)
2. RLS policies via helper functions
3. Edge function for [logic]
4. Admin UI in [specific location]
5. Test: [scenario]

---

## Do NOT Change

- The existing X
- The Y system
- Customer-facing Z

---

## Future Enhancements (NOT building now)

- V2 idea 1
- V2 idea 2
```

---

## Example 2: AI System Prompt Refinement

For when the AI consultant or visualizer needs behavioral updates based on test results.

### Structure

```markdown
# Lovable Prompt: AI [Component] — Round [N] Refinements

> **Context:** [Reference to test export, specific findings, what triggered this]

---

## What's Working (Don't Break These)

- Pattern 1 — keep as is
- Pattern 2 — keep as is

**Do not modify these behaviors.** The issues below are additive fixes.

---

## Issue 1: [Specific Problem] — [PRIORITY]

[Description of the issue with concrete example from tests]

### Fix

Add to the system prompt under **[SECTION NAME]**:

```
[Exact text to add]
```

---

## Issue 2: [Next Problem]

[Same structure]

---

## Re-Run Instructions

After applying these fixes:
1. Deploy
2. Re-run the [test name] suite
3. Verify [specific checklist]:
   - Zero [bad behavior]
   - All [correct behavior]

---

## Build Sequence

1. Update system prompt with all fixes
2. Update [specific edge function or component]
3. Deploy to test
4. Re-run automated test suite

---

## Do NOT Change

- The test runner infrastructure
- The voice/tone
- The 3-concept structure
```

---

## Example 3: Decision-Heavy Response to Lovable's Review

When Lovable replies with a list of corrections or questions, the response prompt looks like this:

```markdown
# Decisions + Build Sequence — [Feature Name]

> Thanks for the codebase review. Here are the answers to your questions and the final build sequence.

---

## Decision 1: [Topic]

**[Clear decision statement.]** [Brief reasoning if helpful.]

[Specific implementation guidance]

---

## Decision 2: [Next Topic]

**[Decision]**

---

## Final Build Sequence

1. [Schema changes]
2. [Add catalog/products entries]
3. [Refactor system prompt]
4. [Apply fixes]
5. [Tool wiring]
6. [UI updates]
7. [Tests]

---

## Important Notes

### On [specific concern]
[Clarification]

---

## Proceed When Ready
```

---

## Example 4: Admin UI Polish

For visual or interaction refinements without major schema work.

```markdown
# Lovable Prompt: [Component] — Polish & Refinement

> **Context:** [What exists, what's wrong with it, what the polish target is]

> **Design quality directive:** Approach with the precision of [reference brand]. [Specific principle]

---

## The Issues

1. [Specific issue with screenshot description or example]
2. [Another issue]
3. [Another issue]

---

## The Fixes

### Fix 1: [Specific change]

[Exact specification of the fix — colors via tokens, spacing, behavior]

### Fix 2: [Next fix]

[Same structure]

---

## Files to Update

- `src/components/admin/[specific file]`
- `src/components/admin/[other file]`

---

## Do NOT Change

- The component's data fetching logic
- The schema
- The customer portal
```

---

## Key Principles Visible in All Examples

1. **Context first** — every prompt opens with a blockquote explaining the why
2. **Design quality directive** for any UI work — invokes a quality bar explicitly
3. **Verify-then-build** for schema changes
4. **RLS policies via helpers** — never inline EXISTS
5. **Edge cases as a numbered list** — forces thinking about failure modes
6. **Build sequence at the end** — schema first, UI last, test last
7. **Do NOT change section** — protects against scope creep
8. **Future enhancements section** — captures V2 without inviting V1 scope creep
