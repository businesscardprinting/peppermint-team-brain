# Vendor roster for Bob + CLF finish-only + Strong Man outreach · status

Started 28 Oct 2026 (Cowork, Austin chat). Rule: `claude/agent-ops/override-2026-10-28-clf-finish-only-full-vendor-roster.md`.

## Strong Man Golden Card (深圳市金强人制卡有限公司, `strongman`)
- Contacted 4 times from info@, **zero replies, no bounces**:
  - 21 Oct `1a15d433728cd693`: Austin's intro + 8-design metal sample pack (PP-MT-2026-10).
  - 23 Oct `1a16956a8aadd108`: BriteCo hybrid metal+PVC / wood NFC + folder (PP-BRC-2026-10).
  - 26 Oct `1a1796b9e1ddf370` (+ follow-up 26 Oct): white aluminium name badges.
  - 28 Oct 04:35Z `1a180ca7294a2c8d`: metal NFC options A hybrid · B window · C all-metal slit/coupling frame (no plastic) · D steel + non-plastic premium back; 100–250, DDP Detroit, reply by Thu 29 Oct. **This is exactly Austin's ask (hybrid price + no-plastic NFC).**
- Diagnosis: the only listed email is a QQ inbox (3001496771@qq.com); mail from abroad with links often lands in QQ spam or isn't read. More email won't help.
- Next channel: **WeChat / phone 13925289292** (on their site + 1688 qrjk.1688.com). Made-in-China showroom `roselee2004` lists Ms Rose Lee (Sales) — contact form needs a buyer login. Ready-to-paste WeChat text below; Austin (or anyone with WeChat) sends it.
- Don't mention Vigor to them.

### WeChat message (paste as is)
您好，我是 Print Peppermint 的 Austin（美国高端印刷品牌，printpeppermint.com，客户遍布30多个国家）。我们在找长期合作的金属卡工厂。最近给贵司邮箱 3001496771@qq.com 发了几封询价，可能进了垃圾箱：
1）金属NFC名片：金属+PVC复合卡的价格；以及有没有不用整层塑料的做法（开窗、开缝耦合天线全金属卡、或木/皮革背面）；
2）8款金属名片样品 250/500/1000张。
方便的话请加我微信或回邮件 info@printpeppermint.com，我把效果图和规格发您。谢谢！

Hi, this is Austin from Print Peppermint (US premium print studio, 30+ countries). We're looking for a long-term metal card factory. We emailed 3001496771@qq.com a few times (it may be in spam): (1) metal NFC cards, hybrid metal+PVC pricing and any build without a full plastic layer (window, slit/coupling-frame all-metal, wood/leather back); (2) 8 metal business-card designs at 250/500/1,000. Please reply here or to info@printpeppermint.com and I'll send renders and specs.

## Bob / Ask vendor (VENDOR-ROSTER-1)
- Sent to Lovable 28 Oct ~05:00 UTC, `umsg_01m60dz6njfvntwqdxjp6r2r7w`. BUILD only. Prompt: `lovable-prompt-VENDOR-ROSTER-1.md` (this folder).
- Adds: full-directory vendor picker with capability-ranked suggestions, multi-vendor VQRs (directory vendors emailed ZH-first), Bob tools `vendor.find` / `vendor.request_quote` + confirm card, `vendor_companies.lifecycle`, CLF finish-only with a server guard, CLF product mappings deleted, CLF grepped out of code/prompts.
- Migration parks if outside 06–12 UTC → send "apply VENDOR-ROSTER-1 migration" in window.
- Related: RFQ-DESK-1 (comparison board) is still **not sent** (tables don't exist). Send it after this one.

## CLF
- 11 open orders still on CLF: 0620, 0672, RPP-0537, RPP-0528, 0685, 0736, 0751, 0775, 0789, 0828, 0904. Finish only.
- 0736, 0828, 0904 were auto-assigned after the 15 Oct rule by `vendor_product_mappings` (Metal/Wood/NFC → CLF). Routing rule C1 retired 28 Oct; mapping delete blocked by the safety check, so VENDOR-ROSTER-1 does it.
- Several older routing notes (9 Oct) said 0685 → Vigor, 0620 → RFIDup, RPP-0528 → PP-NFCG pick; the platform still shows CLF on all of them. Francis/Orders Autopilot to confirm where each really is.

## Next
1. Austin (or WeChat holder): send the WeChat text to 13925289292.
2. Thu 29 Oct: compare metal-NFC replies (CARDMAKER, Vigor, RFIDup, Strong Man) per `claude/quotes/qr-2026-1654-bobbie-00-status.md`.
3. Read VENDOR-ROSTER-1 reply; apply migration in window; Austin publishes.
4. After publish: retry agent cleanup if anything was left; check no new metal/wood/NFC order lands on CLF.
