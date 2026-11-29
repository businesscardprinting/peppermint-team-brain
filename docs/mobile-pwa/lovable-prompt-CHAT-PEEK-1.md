# CHAT-PEEK-1 · Attachment hover preview only opens on the attachment, never covers the message (admin + portal threads)

BUILD only, no publish. Front end only. No AI, no migration, $0 run cost.

## Why (team feedback, Bailey, 21 Oct, dark mode, quote thread)
"When you hover over a chat message with attachments, the preview pops up even if you're hovering over the text and not the attachments. There's no way to make it go away and it covers the rest of the message." Her screenshot shows two image peeks stacked on top of a message's text at once.

## Root cause (checked in the code)
`src/components/dashboard/MessageAttachment.tsx` (FILEPREV-1) renders the big peek as
`absolute bottom-full left-0 … hidden [@media(hover:hover)]:group-hover:block`, and the chip carries `group`.
But every message row in the threads is ALSO a `group` (`<div className="group flex …">` in `QuoteDetail.tsx` ~L1197 and ~L1229, and the rows in `OrderDetail.tsx` and `TicketDetail.tsx`). Tailwind's unnamed `group-hover` matches ANY hovered ancestor with `.group`, so hovering anywhere on the message opens every image peek in that message at once, stacked above the chip, over the message text. It stays open as long as the pointer is anywhere on the message, which is why it "won't go away".

## Build
1. **Scope the hover to the chip.** Use a named group (`group/att` on the chip, `group-hover/att:` on the peek), or better, replace the CSS peek with the existing Radix `HoverCard` (`src/components/ui/hover-card.tsx`) wrapped around the image chip only:
   - `openDelay` ≈ 450 ms (hover intent: passing the pointer over a chip on the way somewhere must not flash a preview), `closeDelay` 0.
   - Rendered in a portal, `side="top"` with collision handling so it flips/shifts instead of being clipped by the conversation viewport; `pointer-events: none` on the content so it can never trap the cursor.
   - Size: max 240 × 240 px, `object-contain`, the file name under it in small muted text (one line, truncated).
   - Closes on pointer leave, Escape, scroll of the conversation pane, window blur, and when the lightbox opens. Never more than one peek open on the page.
   - Hover-capable pointers only (`(hover: hover) and (pointer: fine)`). On phones/touch there is no peek; a tap opens the lightbox as today.
2. **Keyboard:** focusing the chip with Tab may show the same peek after the delay; Escape closes it. The chip keeps its `aria-label="Preview …"`; the peek stays `aria-hidden`.
3. **Leak sweep (same bug class).** Any other component rendered inside a thread message row that uses an unnamed `group-hover:` must switch to a named group so the row's `group` can't trigger it. Check at least: everything rendered inside the message rows of `QuoteDetail.tsx`, `OrderDetail.tsx`, `TicketDetail.tsx`, `src/pages/admin/LiveChat.tsx` (2 unnamed `group-hover:` there), `OrderTeamThread.tsx`, `PortalConversation.tsx` (customer portal), `AgentPill`, `AgentTagChips`. Report each one you changed.
4. Keep everything else in MessageAttachment the same (32 px thumbnail in the chip, click → `FilePreviewLightbox`, missing-file chip, voice notes, signed URLs).

## Tests
- Render a message row (`group` wrapper) containing two image attachments; assert no peek is visible when the row text is hovered, and only the hovered chip's peek appears after the delay.
- A guard test: no `group-hover:` without a `/name` inside `src/components/dashboard/MessageAttachment.tsx`.
- Check the `/desk-preview` fixture (or add one) with a dark-mode thread message holding two images + a PDF.

Run the full build and fix until it passes. Report what changed, which files, and test results.
