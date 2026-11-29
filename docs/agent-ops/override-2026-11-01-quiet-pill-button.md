# Override 2026-11-01 (Austin, Cowork): buttons are fixed once, by surface; no ghost pills

Source: Austin's screen recording of "Get a custom quote" (FamilyHub quote band, cream surface), 1 Nov 2026. Extends `override-2026-10-24-cta-system.md`.

Austin: "ok i agree with all three please make this fix for light and dark modes" / "make sure it is consistent across all instances of that button on the site... it is a reusable object no? we have a few button styling types" / "I hope it was fixed once because lovable seemed to think before that it was only going to modify that one type of button location".

Rules:
1. Exactly three storefront action types: buy, go, ai. Never add a page-only variant or class to fix one spot; fix the shared component/CSS so every instance changes together.
2. Actions take their look from the surface they sit on, not the page theme: on paper/light surfaces go = ink pill; on dark surfaces go = paper pill (CTA-DARK-1). Bands that invert with theme (e.g. `bg-foreground`) must resolve correctly in both themes.
3. No ghost or invisible states: an action's fill must always clearly differ from the surface behind it (no paper on paper, no ink on ink).
4. `cursor: pointer` on every clickable action.
5. The go coral chip stays flush to the pill's right edge in every state; the hover pill never grows past it.

History: CTA-QUIET-1 (commit `79fdde37`) wrongly added a FamilyHub-only `primary-action-quiet` class (transparent at rest). Cowork's first read assumed a separate quiet button type; the diff showed it was the ordinary go button rendering wrong on an inverted band. CTA-QUIET-2 reverts that and fixes go by surface in the shared CSS.
