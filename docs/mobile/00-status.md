# Mobile-first site + admin · 00-status

Updated 17 Oct 2026 ~07:25 UTC by Cowork (Austin chat).

## Austin's direction (17 Oct)
- The whole site has to be extremely mobile-friendly: one thumb, on the go, conversion first. Desktop is still the majority of traffic, but serving phones better makes more money.
- Core pages are the quote page (its own phone-first version), cart, customer account, and the storefront.
- Admin pages for Austin and the team on the go:
  - orders list
  - quotes list
  - order detail
  - quote detail
  - Live Chat
- A PWA/app with phone notifications is worth the investment. It has its own kickoff doc (pwa-kickoff.md) for a new chat.

## Jobs
| Job | State | Covers |
|---|---|---|
| QUOTE-MOBILE-1 | Built 16 Oct, NOT published | Public quote page phone cards, qty pills, sticky Check out bar, jargon hint in the admin editor |
| MOBILE-CORE-1 | Sent 17 Oct `umsg_01m54bmz1wexjan27adv2jm76b`, queued | Global header, text-us, safe areas; quote extras (first-screen sell, per-person price for group quotes, included, trust); cart; portal; storefront hub, configurators, quote form |
| ADMIN-MOBILE-1 | Sent 17 Oct `umsg_01m54bnckgesdabw3hz80z11w4`, queued | Admin bottom tabs; orders/quotes cards; quote/order detail sticky header + call/text + composer; Live Chat two-screen |
| QD-LAYOUT-2, LIVECHAT-SCROLL-1 | Built, NOT published | Desktop quote thread width; chat desk scroll. ADMIN-MOBILE-1 builds on both |
| PWA-1 / PUSH-1 | Kickoff doc only | Installable staff app + Web Push. Decisions for Austin in pwa-kickoff.md |

## Next
1. Read the Lovable reports for MOBILE-CORE-1 and ADMIN-MOBILE-1 (audit lists + screenshots). Check them on a real phone at preview.
2. Austin publishes: QUOTE-MOBILE-1 + QD-LAYOUT-2 + LIVECHAT-SCROLL-1 + the two new jobs, ideally in one publish.
3. After publish: run QR-2026-1441 on a phone (per-person line), and Austin does Live Chat from his iPhone for a day. Collect "wonky" notes for a MOBILE-FIX-2.
4. Start the PWA chat from pwa-kickoff.md.
