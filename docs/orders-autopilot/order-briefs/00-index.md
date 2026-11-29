# Order briefs index

Per-quote instructions that used to live in individual watcher tasks. Austin, 2026-10-05: one sweeping motion covers every open quote and paid order, with no individual scheduled watchers.

**How the autopilots use this:** on a FULL run, when an order (or quote) on this list needs work, read its brief before intake, proofing or replying. A brief beats generic playbook defaults for that customer. It never beats the charter, standing overrides or safety rules. Delete the line once the order ships, except **ACCOUNT** briefs, which stay until retired.

| Quote | Customer | Brief | Fires when |
|---|---|---|---|
| QR-2026-1204 | Shannon Hahn @ S&R Business Solutions | `claude/orders-autopilot/order-briefs/QR-2026-1204-shannon-hahn.md` | paid → proof v1 (original SR monogram, Plano back) |
| ACCOUNT (all PK orders, e.g. PP-2026-0772 Roy Larzo, 0721 Ernest Flores) | Kayla Dunnahoo @ PK Companies (`team f7a44ff4…`, `@pksti.com`) | `claude/orders-autopilot/order-briefs/ACCOUNT-pk-companies-kayla.md` | any PK order with files → proof within 60 min; Austin approved agent proofing 2026-10-06 |
