# Override 2026-10-22 (Austin, Cowork): founder-only admin sections + work-first nav

Austin: "nobody on the team [should be] seeing … the marketing folder, the finance folder, the AI folder, the insights folder, the system folder. Basically, all that should be for me only as the founder." Also: "Orders should probably be at the top … same with quotes."

1. Marketing, Finance, AI, Insights and System in the admin are visible only to the `owner` role (Austin), both in the menu and by URL. Francis (`admin`), Bailey (`order_processor`) and the designers don't see them.
2. Pricing and vendor-cost pages (Inspiration Pricing, Smart-card costs) count as Finance, so they're founder-only too. Settings-type pages (stall routing, deadlines, shipping speeds and zones) count as System.
3. Always open to every staff role: `/admin/settings/notifications`, `/admin/desk-app`, `/admin/my-pay`, `/admin/team/me`.
4. The dashboard Money/revenue widgets are owner-only.
5. The admin menu leads with daily work: Dashboard, Orders, Quotes, Review Desk, Live Chat, Customers, Agents. Settings links never sit inside the work list.
6. The sidebar is a Chrome-style icon rail by default: it expands on hover over the content and collapses when the pointer leaves. Pinning it open is a per-person choice.
7. Data-level (RLS) tightening of finance tables is NOT done yet. It's a separate job, and needs care so agents and edge functions keep working.

Applied by ADMIN-NAV-2 (`claude/admin-ui/lovable-prompt-ADMIN-NAV-2.md`). Supersedes the 10 Oct handbook proposal ("owner+admin see money") for the menu and pages.
