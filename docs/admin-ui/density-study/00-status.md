# Density study: admin (compact) vs customer portal (comfortable)

Sat 3 Oct 2026. Started from Austin's Wise vs Stripe screenshots.

## Decision so far (Austin, agreed in principle, wants to see it on Peppermint UI before approving)
- Team admin = compact/dense (used all day, every day).
- Customer pro portal + storefront = comfortable/airy (short, occasional visits: check status, change address, approve proof, reorder, request a quote).
- One design system, two density settings. Same colors/type/components; only size, spacing and radius change.

## Mockup
Design canvas "Peppermint Density Study": https://claude.ai/artifact/W6QMgMQsBVYSkA6e36Fjw3
- Admin home · Compact (Today strip, Needs you now, Action items table, Workflow, Team). Follows the B2 dashboard spec.
- Customer portal · Comfortable (Needs your attention, In progress with ship window, Recent orders, "Compact view" toggle for repeat buyers).
- Density spec board (token table + 4 rules).
Sample data only.

## Open questions for Austin
- Comfortable mode proposes 24px card radius and 48px pill buttons. Current house tokens say 12px cards / 8px buttons. Approve the change for portal/storefront, or keep the tokens?
- Compact view toggle in the portal for repeat B2B accounts (agencies, brokerages): yes/no?

## Next step (not sent)
After approval: a Lovable prompt adding `data-density="comfortable|compact"` tokens to `src/lib/tokens.ts`, applied to admin shell + portal home first. Plan mode first.

## Reminder (Austin asked not to let him forget)
- Austin will send the older fixed design **with the illustration** from the buildout-project client so Claude can update that proof. Not received yet as of Oct 3.
