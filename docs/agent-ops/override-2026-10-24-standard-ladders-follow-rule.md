# Override 2026-10-24 (Austin, Cowork 4over API chat): Standard ladders follow the 2.5× rule at residential worst-case ground

Austin, Sat 24 Oct: "You can please raise the pricing on those to the rule. That's fine."

1. Public Standard / Quick Ship ladders sit at or above `price_rules.quick_ship` computed from `quick_ship_price_book`. Worst-case ground now includes a residential reference address (245 W 17th St, NY 10011), since most buyers ship to homes.
2. When the weekly price check shows a public tier below target, the owning chat writes a ladder update (QS-PRICE-RULE-n) for the next build window. It goes live on Austin's publish. Prices are never lowered automatically; a drop below the rule is raised, and anything else is flagged to Austin.
3. If two adjacent tiers come out at the same price, keep only the larger quantity.
4. First applied: QS-PRICE-RULE-2 (24 Oct) raised 14 Majestic SKUs by $5–30.
