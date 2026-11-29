# Override 2026-10-20 · Customer quote links never expire

**Source:** Austin, Cowork chat, 20 Oct 2026 ~19:00 UTC, on Leo @ Revolt (QR-2026-1009): "When we send them a link, even if we make changes to it, the link should remain, and they should be able to pay. I don't care if it's open, and I don't care if other people can access it. We share those links around, and ultimately, if people access it, they're going to be giving us money, not taking money away."

1. **A quote link is a payment link, and time never kills it.** The public URL `/quote/<id>?t=<access_token>` stays valid and payable for as long as the quote is open. No date-based expiry, ever. Only status changes the page (closed, merged → redirect, converted → order).
2. **Repricing keeps the link.** Same id, same token. Never rotate `access_token` on set_options, resend or edits.
3. **Every customer message that points at a quote uses that direct link.** Until QUOTE-LINK-FOREVER-1 is live, the email's "View Your Quote →" button is a one-time magic link that dies within hours. Agents and staff paste the direct `/quote/<id>?t=<token>` link in the message body of every customer message on a quote.
4. **"My quote expired" from a customer** almost always means an old magic-link button, not a dead quote. Check `status`. If it's `quoted`, resend the direct link the same day. If `closed`/`expired`, reopen (status `quoted`, clear closed/lost fields) unless Austin closed it on purpose.
5. **`status='expired'` stays a manual, Austin-only bulk decision** (playbook 11.8). It is never set by a timer.
6. **Build:** QUOTE-LINK-FOREVER-1, Lovable `umsg_01m5dbe8q3ea6bycypyyntfaa4`, 20 Oct ~19:12 UTC, build only, needs Austin's publish. It switches email buttons to the direct link, redirects expired magic links with a quote `next` to the public quote, removes any date-based expiry, and makes take/preview tokens non-expiring. Prompt: `claude/quotes/lovable-prompt-QUOTE-LINK-FOREVER-1.md`.

Fold into `standing-overrides.md` at the next board run.
