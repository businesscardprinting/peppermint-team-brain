# Order detail polish (Austin, 18 Nov 2026) · 00-status

Goal (Austin): the panels people live in, starting with the single order page, should be clean, simple and focused. Three fixes from his screenshots 18 Nov. **Dev window: Thu 19 Nov morning** (site has traffic now). Not sent to Lovable yet.

## 1. Edit Line Item: Options / Description field (priority)
- Now: the whole spec paragraph sits in a one-line input, half-width next to Reference Name; you scroll sideways for ever.
- Want: full-width, multi-line, auto-growing field, one spec per line (split the existing " • " separators into lines on open, join back on save so stored format and customer emails don't change). Wider modal (~720 px) or a side sheet. Product Name also multi-line if long. Reference Name moves below. Keyboard: Ctrl/Cmd+Enter saves.
- Better v2 (decide tomorrow): structured spec rows (Label: value, add/remove/reorder), same stored string.
- Check: what else reads `options/description` (vendor assignment card, production job title, customer emails) so nothing breaks.

## 2. Internal note switch (composer)
- Now: a small checkbox "Internal note: goes to the Team tab…" above the composer. Austin: too quiet, wants a big toggle.
- Recommendation (Claude, mild pushback): a two-option segmented switch at the top of the composer, **Customer | Internal**, both labelled so there's no "on means what?" question. Internal = amber composer (already there), Customer = neutral. Send button text follows: "Send to customer" vs "Add internal note". Default to Internal on order pages? (Austin decides.)
- Check overlap with the Customer / Team tabs under the thread ("Bailey speaks for us here"); one control, not two.

## 3. "More" accordion on the order page
- No bottom margin: it butts into the PP-number card and Agent activity below. Give it the same gap as the other cards.
- Review what's inside; Austin unsure the pin directive belongs there. Audit contents tomorrow and propose: frequently used items out, rare ones stay.

## Next step
Thu 19 Nov morning: read the order page code, write one Lovable prompt (or 1 + 1b), send, log in the day's send log. Austin publishes.
