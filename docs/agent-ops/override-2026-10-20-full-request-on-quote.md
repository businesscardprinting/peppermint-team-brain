# Override 2026-10-20: the quote page carries the customer's whole request

**Austin, 20 Oct 2026 (QR-2026-1512, Chris @ Construction Innovators NC):** "I need to be able to read it also… I still need to see the full request without having to go back to the original ticket. Don't make me do work that's not necessary." The person quoting should land on the quote page and have everything needed to price it in front of them. Copying data over is worth it because it's efficient.

## Rule
1. **Never truncate the stored customer request.** Any agent, SQL or code path that creates a quote (or order) from a ticket, chat, email or reorder copies the customer's words verbatim, every customer message before conversion, plus their files. Summaries go in their own field and never replace the customer's text. Truncation is display-only and only in list views.
2. **The quote page shows the full request open.** No clamp and no "…". Collapse only very long text (more than ~60 lines), inside the block.
3. **Nothing gets stranded on a converted ticket.** A customer message or file posted on a ticket after it became a quote or order belongs in that quote or order thread. Agents seeing one on a converted ticket copy it over (internal note, marker `<!-- sm:<support_message_id> -->`) before acting, and never answer on the ticket (one voice).
4. **Before pricing,** check the source ticket for later messages or files when a quote has `source_ticket_id`. Until QUOTE-FULL-REQUEST-1 is live, the quote thread may be missing them.

## State
- Data fixed by SQL 20 Oct: 112 truncated requests restored (backup `_bak_quote_desc_20261020`); 71 stranded ticket messages copied onto 30 quotes; QR-1512's EPS + 2 JPG copied (note `56e074a1`).
- Code fix: QUOTE-FULL-REQUEST-1 (`claude/quotes/lovable-prompt-QUOTE-FULL-REQUEST-1.md`), sent 19:33 UTC, needs Austin's publish.

Fold into `claude/agent-ops/standing-overrides.md` at the next fold.
