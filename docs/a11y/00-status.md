# Accessibility / contrast pass: status (3 Oct 2026, 20:45 Berlin)

**Standard:** WCAG 2.2 AA.
- 4.5:1 for normal text (placeholders included).
- 3:1 for large text, UI component edges and focus rings.

**Order:** admin first, then storefront (report only, brand look preserved).

## Sent / done

| When (UTC) | Job | Message ID | Result | Publish |
|---|---|---|---|---|
| 2026-10-03 ~17:50 | A11Y-1: global prose → theme tokens, composer, text-tertiary/ghost tokens, MessageAIInsight + detail-page sweep, contrast CI test, storefront report, SMS-ticket reply guard | umsg_01m41edms0f6pvd7hpsrnkmgvw | **Done, commit 457696d4**, 28 credits (the job also fixed UF-1 FeedbackBar typecheck errors) | **Not published. Ready for Austin to publish.** |

## Verified in the diff (Claude, 18:45 UTC)

**`styles.css`: global `.prose`.** Every `--tw-prose-*` and `--tw-prose-invert-*` variable maps to theme tokens:
- foreground for body text, headings and bold;
- primary for links;
- muted-foreground for quotes, bullets and captions;
- border for rules;
- muted for the pre background.

Lovable's computed prose body contrast went from 1.4–1.8:1 to 12.2–18.9:1. This fixes ticket email bodies and the composer on ticket, quote and order detail.

**Tokens:**

| Token | Light | Dark |
|---|---|---|
| `--text-tertiary` | 41 10% 38% | 40 8% 60% |
| `--text-ghost` | 40 8% 39% | 40 6% 57% |

Tertiary measures 5.06–6.78:1 and ghost 4.71–6.11:1. The unused `.tiptap` placeholder rule was deleted.

**Detail pages:** TicketDetail, OrderDetail and QuoteDetail use the `warning-tint` / `warning-border` / `warning-ink` tokens instead of amber literals. MessageAIInsight was moved to dark-mode-safe ink.

**Tests:** `theme-contrast.test.ts` (42 assertions) and `sms-relay-email.test.ts` were added; 46/46 pass. `check-theme-literals` was extended, and the new `theme-text-baseline.json` ratchet holds.

**SMS guard:**
- **Email helper:** `_shared/email-send.ts` has `isSmsRelayAddress()`. `sendResendEmail` and the queue path both refuse relay recipients, logging `email_send_log` status `suppressed` with error `sms_relay`.
- **Direct Resend calls now go through the guarded helper:** `accessGrants.ts` (per-recipient sends), `campaignAlerts.ts`, `request-order-balance` (single recipient, same as before), `grant/recover.ts`, `bulk-ticket-message` and `ai-auto-quote-response`.
- **`send-support-message`:** text tickets are refused unless the request names the linked profile email and it matches. The subject is "Re: your text about …". The greeting falls back to "Hi there," for machine-like local parts.
- **`TicketDetail`:**
  - a warning banner reads "Text thread · [phone removed]. Replies here can't reach their phone yet. Reply in Google Voice", with Open Google Voice and Copy number buttons;
  - when a profile is linked, Send Reply becomes "Email {first name} instead";
  - with no profile, public reply is disabled and internal notes still work;
  - the ticket is marked pending only after confirmed delivery, and the draft is kept if delivery fails.

## Gaps / follow-ups

- **Not visually verified on TicketDetail.** Lovable's preview stuck on "Loading your account", so Austin should eyeball it after publish.
- **Admin sweep is incomplete.** The ratchet still records 20 known literal instances in 13 admin files. Next pass: A11Y-2.
- **Storefront report (no changes made):**
  - The sampled product page has `span.text-border` separators at 1.16 / 1.34:1.
  - Homepage in light mode:
    - nav labels measured about 1.05:1 (possibly the nav over the hero was measured against the wrong background; verify);
    - gold "01–04" at 2.37:1;
    - coral "Start here" at 2.53:1;
    - "House stock" at 3.24:1, also failing in dark mode;
    - "Trusted by teams at" at 3.8:1, also failing in dark mode.
  - Proposed fixes, which need Austin's sign-off: foreground ink for nav and labels, and AA ink tokens for gold/coral **text** (fills can stay).

## Google Voice SMS tickets

- 706 tickets use a relay address, and no staff reply has ever been sent in-system.
- **Open decision for Austin:** Gmail API send from `info@printpeppermint.com` as a plain-text relay, so ticket and agent replies go out as real texts from the 214 number. This needs his Google OAuth consent (`gmail.send`). The alternative is a Twilio number, which texts from a different number.
