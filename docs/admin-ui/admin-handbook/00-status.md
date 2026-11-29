# Admin handbook + cleanup audit: status (10 Oct 2026, ~19:45 Berlin)

**Shipped:** Claude Doc "Peppermint Admin Handbook" https://claude.ai/code/artifact/b6f73637-5ded-4c64-ae5d-7353b81c85a7 — what every admin page does, who uses it (from `staff_events`, 6–10 Oct: order page = 63% of 1,547 staff minutes; 27 of 61 sidebar links opened), daily loop per role, badge meanings, cleanup audit, type/contrast review, proposed 45-link sidebar. Built from repo `businesscardprinting/peppermint` @ c00b851 + live DB freshness checks.

**Key findings:** 9 links to retire (Experiments, 2 Labs, AI Convos/Tests, Studio Grader, Recovery Campaign, Case Studies (live), Videos); 8 to merge (Email hub, Financials+Payments, Upload health, Studio Questions→Tuning, Inspiration review, Pinterest→Publish, Shipping Zones→Settings); Concierge, Curation brain, Archive have no sidebar link; 11 bugs (order Delete gated on admin@test.com; Bailey sees admin-only Reply Responder/Saved Replies/Team; Owner tab not role-locked; 599 uses of 9–11px text; card grey 4.3:1).

**Pending (Austin, defaults in the doc §Decisions):** retire list (default build Wed 14 Oct), regroup, access rule (owner+admin see money; order processor totals only; designers none), badge tiers, type pass + PP Air vs Neue Montreal test, Francis Owner-vs-Ops role.

**Next:** on Austin's yes (or Wed 14 Oct default), one Lovable build at a time: ADMIN-NAV-1 (retire + regroup + links), ADMIN-ACCESS-1 (bugs 1–7), ADMIN-TYPE-1. Then point the Training page at the handbook.
