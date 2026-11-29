QUOTE-LINK-FOREVER-1: a customer's quote link must never stop working

Owner rule (Austin, 20 Oct 2026): "When we send them a link, even if we make changes to it, the link should remain, and they should be able to pay. I don't care if it's open or if other people can access it. If people access it, they're going to be giving us money." Quote links are payment links. Time must never kill them.

WHAT HAPPENED (QR-2026-1009, Leo @ Revolt, quote 4e15d47e-7bc4-4fa1-957a-cc4a95709c6e)
- The quote is status 'quoted' and its public page /quote/<id>?t=<access_token> works and is payable today.
- But every staff-message email we sent him ("Message from Austin Terrill … View Your Quote →") uses a one-time Supabase magic link as the button: /auth/callback?token_hash=…&type=magiclink&next=/dashboard/quotes/<id>?scroll_to=conversation
- Magic links expire within hours and work only once. Leo clicked the button seven weeks later, saw an expired screen, and wrote "the quote is expired." We nearly lost a ready-to-pay order.

JOB (one job: links that never die)
1. Every customer email that points at a quote must link its main button to the permanent public quote URL: https://www.printpeppermint.com/quote/<quote_id>?t=<access_token>. That covers: quote sent, quote revised/resent, staff message notifications on a quote, follow-ups, reminders, and the quote-ready email ("View Quote & Pay →"). Find every template and builder that renders a quote button or link (search the email builders and edge functions for magiclink / generateLink / auth/callback / dashboard/quotes) and switch them. If a sign-in link is still wanted, keep it as a small secondary text link ("Sign in to your account"), never the main button.
2. Fix the emails already sitting in inboxes. In /auth/callback, when the magic link is expired, already used or invalid AND `next` points at /dashboard/quotes/<uuid> (with or without query), look the quote up server-side and redirect to /quote/<uuid>?t=<access_token> (keep scroll_to if useful). Don't show an error first. The quote UUID in the link is the secret; Austin accepts that.
   - For any other `next` (orders, proofs, dashboard): replace the dead-end with a friendly page. One line ("That sign-in link has expired"), the email pre-filled, a one-click "Email me a fresh link" button, and a link to the public order/proof page if one exists for that object.
3. Time never expires a quote page. Audit the public quote page, checkout and pay flow for any date-based expiry: quoted_at + N days, pricing_updated_at, token expires_at, "valid for 30 days" copy, Stripe session reuse. Remove it. A quote's page changes only with its status ('closed', 'merged' redirect, 'converted' → order). If you find a date rule, list it in your reply.
   - Price changes we make on the quote never change the link (same id, same token). Confirm the access_token is never rotated by quote.set_options / resend / duplicate flows.
4. Other quote share links: `quote_take_token` (60-day exp in the signed payload) and `quote_preview_tokens.expires_at` (60 days). An expired take link must open the quote page (it already returns access_token on 'expired'; make sure the front end redirects there instead of an error). New preview tokens get no expiry (expires_at null = never), and the verifier treats null as valid. Revoked tokens still stop working.
5. Tests:
   - each quote email builder renders /quote/<id>?t=<token> as the primary href, with no magiclink on the main button;
   - an expired magic link with a quote `next` redirects to the public quote URL;
   - a quote with quoted_at 120 days ago and status 'quoted' renders prices and checkout;
   - an expired take token lands on the quote page.

Don't touch prices, Stripe, RLS on other tables, or order auth. No new AI calls, no cron.
Reply with: files changed, every template switched, any date-based expiry found and removed, test results.
Run the full build and fix until it passes.
