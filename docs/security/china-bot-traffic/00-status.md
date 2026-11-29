# China / bot traffic: 00-status

Opened Fri 16 Oct 2026 ~05:10 UTC from Austin's chat ("why is China so high, can we block China + Russia?"). Owner: Security Team lane (Speed Team for load).

## Findings (measured 16 Oct)
- Lovable analytics, 16 Sep to 16 Oct: CN 7,543 visitors vs US 7,384 (38% of all).
- A Cloudflare block on RU + CN already exists: rule `5b279b72`, enabled, added 7 Oct with AmazonSelectionExplorerBot. Over 7 days Cloudflare saw only 11,420 CN requests (0.4% of 2.71M) and flagged 9,420 as threats. So real China-geolocated traffic is mostly blocked already.
- The "China" visitors in Lovable come through Singapore and Hong Kong data centres. Cloudflare geolocates them SG/HK, so the CN rule misses them; Lovable's geo labels them CN. Most likely these are Chinese-cloud IP ranges (Alibaba/Tencent/Huawei). The free plan can't show ASN, so the network owner is unconfirmed.
  - Last 24 h: SG 34,451 + HK 8,004 requests to www, about 11% of all traffic.
  - User agents: Lightpanda/1.0 (headless browser for AI agents and scrapers), PetalBot (Huawei), many scripted desktop Chrome.
  - Paths: `/__l5e/trackevents` and `/~api/analytics` (Lovable's analytics beacons, which is why they count as visitors), `/version.json`, `/api/public/visitor-country`, `/`.
  - Cloudflare real-browser analytics, 7 days: SG 2,850 pageloads but only 510 visits.
- Not checked / unknown: who runs them or why. No sign of vendors or anything targeted. It looks like generic scraping or AI-agent crawling.
- Bypass doors are closed: `peppermint.lovable.app`, the bare apex and `staging.` all 302 to www, so everything passes our Cloudflare.
- Side effect of the existing CN block: Chinese vendors (Hank, Vigor, CLF etc.) cannot open the `/vendor` portal from China.
- The `page_views` table never stores country (all null), so the site's own analytics can't help here.
- Cloudflare settings: Bot Fight Mode off, AI-bot block off (keep off: AEO/LLM citation), security level medium.

## Proposed change (blocked by the permission check 16 Oct ~05:15 UTC; waiting on Austin's yes)
1. Widen rule `5b279b72` (block):
   - keep RU, CN and AmazonSelectionExplorerBot;
   - add Chinese cloud networks: ASNs 45102 and 37963 (Alibaba), 132203 and 45090 (Tencent), 136907 and 55990 (Huawei Cloud);
   - add the user agents Lightpanda, PetalBot and Bytespider.
2. New rule (managed challenge, invisible to most humans) for SG/HK GET page loads.
   - Exempt: verified bots, `/api/`, `/assets/`, `/__l5e/`, `/~`, `/cdn-cgi/`.
   - It takes the slot of disabled duplicate rule `eb4e3cb9` "Create IP-based rule [Template]" (same IPs as disabled `a77532dc`). Free plan = 5 rules, all used.
- Cost $0. Backup of the full ruleset (version 22): Composio workbench `/mnt/files/cf/custom_rules_backup_2026-10-16.json`.
- Rollback:
  - rule 1: PATCH the expression back to `(ip.geoip.country eq "RU") or (ip.geoip.country eq "CN") or (http.user_agent contains "AmazonSelectionExplorerBot")`;
  - rule 2: disable it.
- Optional 3 (Austin's call): let Chinese vendors into the vendor portal by skipping the CN block for `/vendor` paths.

## Next
- On Austin's yes: apply, then verify that the www homepage returns 200 from the US and a Lightpanda UA gets 403.
- Re-read the Lovable country list 7 days later: CN should fall sharply.
