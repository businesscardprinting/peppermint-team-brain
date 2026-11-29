# Override · 2 Nov 2026 · One version, all messages on the quote, pay before final art

**Austin, Mon 2 Nov ~22:00 UTC (Cowork, QR-2026-1749 Taylor @ Laurent Ranch):**

1. **Every customer message goes through the quote's messages module** (`quote.resend` / `thread.post`), never as a separate Gmail email, so the whole back-and-forth stays on the quote as a reference. Use Gmail only when the thread lives there (for example the Closer's #3), and log it on the quote.
2. **Once a customer picks a direction, send ONE version:**
   - a quote with only the chosen build and quantity;
   - a 2D preview proof (front + back + the specs);
   - a photo render (Nano Banana / `render.nbp`) of that build only, with no specs in the render.
   Don't resend the other concepts. Taylor wrote "too many versions… it's confusing".
3. **Tell the customer the art doesn't need to be final before paying.** Payment books the press calendar. After checkout they work with a human designer by email as many times as they need. Nothing prints until they approve the official 2D prepress PDF proof in their customer portal.
4. **First-order 10% to close today is OK** if the price stays at or above 2.5× landed (QR-1749: $3,100 → $2,790, 2.97×).
   - Bake it into the tier price, because checkout ignores quote-level discounts.
   - In the message, say "first-order price (normally $X)". The Ops Bus blocks "% off" as `money_promise_without_approval`.
