# Bilingual Job Ticket v1 + Read-back (QC step 2)

Written 2026-10-05 by the Quality Control Team (Spec Guardian). Status: **draft for Austin**. Test on the next 3 Hank jobs. Reviewed once against PREPRESS-LAW and for Chinese print-trade wording.

## Why this isn't a new spec source
Discovery found the spec already lives in several places: `final_specs` (filled on 5 of 350 Hank rows), the production-package README (12 of 112), PREPRESS-LAW page 2, and PREPRESS-1's **Production Key** (sent to Lovable in plan mode, 10-05). Hank currently gets only a Drive folder link. Nothing is in Chinese and there is no read-back.

So this ticket is **a bilingual view of the Production Key**, not a fourth template. Every field maps to an existing column. Until PREPRESS-1 is live, the Spec Guardian fills it in by hand and adds it to the Drive folder as `PP-YYYY-NNNN_JOB-TICKET.pdf`, with the read-back sent over WhatsApp.

- Bleed: PREPRESS-LAW (1/16 in) overrides house-spec (3 mm). Logged for the housekeeper.
- RF-SCX (raised Scodix) codes don't belong on Hank jobs (PREPRESS-LAW §2), so they're left off.

## Review tier (the criteria are internal; only the number goes on the ticket)
- **1:** flat CMYK/PMS on standard stock, no finishes. Ticket only.
- **2:** any foil, emboss/deboss, letterpress, edge colour, duplex/triplex, soft-touch, or 3+ names. Ticket + **read-back** + **first-piece photos**.
- **3:** new stock or new construction, NFC, rush, or any reprint. Level 2 + a live video call on the first piece.

## The ticket (one page, English / 简体中文)

```
PRINT PEPPERMINT — JOB TICKET / 生产工单            Ticket v__  Date/日期 ______
Order/订单号: PP-____-____   Reprint of/重印原单: ______   Review level/复核等级: 1 2 3
Approved proof/已确认稿: v__ (attached/附件)    Files/文件: Drive folder link

1  PRODUCT 产品        __________________   Qty/数量: ____ per name/每个名字
   Names / sets 名字/款数: __ (see file names / 见文件名)
2  SIZE 成品尺寸       __ × __ in (__ × __ mm)   Bleed/出血 1/16 in (1.6 mm)
   Corners 圆角:  square 直角 / round __ mm 圆角
3  STOCK 纸张          House name/纸名: ________  Mill/品牌: ________
   Weight/克重 ___ g   Caliper/厚度 ___ pt (___ mm)   Colour/颜色 ______
   Construction 结构:  single 单层 / duplex 双层对裱 / triplex 三层对裱
   Ply colours 各层颜色: front 正面 ____ core 中间 ____ back 背面 ____
   No change of paper, foil, size or finish without written OK
   未经书面确认, 不得更换纸张、烫金、尺寸或工艺
4  PRINT 印刷 (per side 每面)
   Front 正面: CMYK 四色 / PMS ____ U/C 专色 / letterpress 活版印刷 LP-PMS-____ / none 无
   Back 背面:  CMYK 四色 / PMS ____ U/C 专色 / letterpress 活版印刷 LP-PMS-____ / none 无
   Rich black for floods and large type C60 M40 Y40 K100; small text K100
   大面积黑及大字用四色黑 C60 M40 Y40 K100, 小字用单黑 K100
   QR codes in dark ink only, never foil, must scan / 二维码只用深色油墨, 不烫金, 须可扫描
5  FINISHES 工艺 (file code → side)
   HF-CH-____  hot foil 烫金, Chenhui foil no. 色号 ____      side 面 ____
   EMBOSS 击凸 / DEBOSS 压凹 / blind 无色击凸·无色压凹         side 面 ____
   SPOTUV 局部UV / RAISEDUV 立体UV                            side 面 ____
   Soft-touch laminate 触感膜 / other 其他 ____
   EDGE 侧边: paint 侧边上色 EDGE-PMS-____ / foil 侧边烫金 EDGE-HF-CH-____
   Black in mask = where the finish goes; white = nothing / 黑色=工艺位置, 白色=无
   Foil lines ≥ 0.6 mm; no knockout under foil / 烫金线条≥0.6mm; 烫金下方印刷不挖空
6  WATCH OUT 特别注意
   • ______________________________________________
   • ______________________________________________
7  QUALITY STANDARD 质量标准 (fail from production error = free vendor reprint
                              因生产差错不合格 = 供应商免费重印)
   Text identical to proof 文字与确认稿完全一致
   Colour: no visible difference to Pantone guide / approved sample under D50 light
   颜色: D50标准光源下与潘通色卡/确认样目测无明显色差
   Foil fully filled, no specks, pinholes or gaps 烫金饱满, 无飞金、砂眼、漏烫
   Foil-to-print registration ≤ 0.5 mm 烫金与印刷套位误差 ≤0.5 mm
   Trim ±0.8 mm, square 裁切误差 ±0.8 mm, 不歪斜
   Edge colour doesn't reach the faces 侧边上色不渗到正反面
   Duplex: no delamination, no glue squeeze-out 对裱无开胶、无溢胶
   Count ≥ ordered qty per name 每款数量不少于订单数量
8  PACKING 包装   Sets labelled by name 按名字分装并标注 · interleave 隔纸 · corner guards 护角
   Blind ship: no factory name/logo/price inside 中性包装: 不放工厂名称、标志或价格
   Keep 5 per design for 90 days 每款留样5张, 保存90天
9  DATES 日期     Ship from China by 中国出货日期: ______   Ship to 寄往: Handy Bindery, Detroit
10 PHOTOS 照片 (vendor portal; WhatsApp until the portal takes photos
                上传供应商门户; 门户开通照片功能前用WhatsApp)
   Level 2-3, FIRST PIECE: after each step (print, then foil/finish), photo the first sheet
   next to the proof on screen BEFORE running the rest of that step
   首件: 每道工序(印刷、烫金/工艺)的第一张, 与屏幕上的确认稿对照拍照, 确认后再继续生产
   All levels, BEFORE SHIPPING: 6 photos + 20 s video + scale reading
   出货前: 6张照片 + 20秒快速翻动整叠卡片视频 + 称重读数
   (front 正面 · back 背面 · edge stack 侧边叠放 · foil under angled light 斜光下的烫金 ·
    close-up of worst flaw 最差处特写 · packed carton 装箱)
```

## Read-back (levels 2 and 3)
Sent with the ticket. Hank (or the shop) answers **in his own words, before printing. Chinese is fine.** A bare "OK" or a thumbs-up doesn't count.

```
READ-BACK 回复确认 (请用自己的话复述) — please answer before printing / 开印前请回复
1 Paper you will use (name, weight, caliper)? 你将用什么纸(名称、克重、厚度)?
2 Finished size and corners? Is 1.6 mm bleed enough? 成品尺寸和圆角? 1.6mm出血够吗?
3 Front: what prints and which finishes? 正面印什么、什么工艺?
4 Back: what prints and which finishes? 背面印什么、什么工艺?
5 Foil numbers? 烫金色号?
6 Qty per name, how many names? 每个名字多少张, 共几个名字?
7 Ship date from China? 中国出货日期?
8 Anything you would change or that worries you?
  (paper out of stock, lines too thin, emboss on soft-touch…)
  有什么需要改或担心的地方吗? (缺纸、线条太细、触感膜上击凸/压凹等)
```

**How the agent checks it:** each answer is compared with the ticket. A mismatch, or anything raised in answer 8, becomes a `spec_change_orders` row (origin `vendor`, severity `needs_approval`). The job is held until Francis or Austin decides. If there's no answer after 24 h, the agent chases once and then escalates to Francis.

## First piece (levels 2 and 3)
- Hank sends one photo per step: the first printed sheet, then the first foiled or finished sheet, each next to the approved proof on screen, before running the rest of that step.
- The agent runs a vision check against the proof (text, foil placement, colour family, registration) and answers **OK to run** or **hold**.
- Target answer time: 4 Berlin working hours. The addendum promises 1 working day, Berlin time, as the outer limit.
- Time zone: Shenzhen is 6 h ahead of Berlin until 25 Oct 2026 and 7 h ahead in winter. A photo sent at 09:00 Shenzhen waits about 10 h. One sent at 16:00 Shenzhen gets an answer that same Shenzhen evening.
- PREPRESS-1's "first-article photo" is taken **at ship**, so it is really a pre-shipment photo. This step is the true first piece. QCT-1 (step 4) has to merge the two into one gate.

## Test plan (next 3 Hank jobs)
- Pick 3 level-2 jobs. Send the ticket and the read-back along with the usual Drive link.
- Log for each job:
  - time to read-back
  - mismatches caught
  - Hank's reaction
  - first-piece turnaround
  - any defect found at Handy
- After the 3 jobs:
  - fix the wording;
  - give the field map to the PREPRESS-1 build so the portal generates the ticket itself, with the Chinese labels as static text.

## Chinese to confirm with Hank on job 1
- Ask: "Are these the words your shops use?" Check 活版印刷, 无色击凸/无色压凹, 侧边上色/侧边烫金, 对裱, 触感膜 and 中性包装.
- Confirm the Chinese brand name for Chenhui foil (晨辉 vs 辰辉). The ticket uses "Chenhui" plus the foil number for that reason.
