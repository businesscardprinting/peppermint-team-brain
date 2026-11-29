# QR-2026-1486 · Paula Middlebrooks @ Davis Glass (Albany, OR) · status

Updated 2026-10-20 ~19:50 UTC (Cowork, Austin chat: "collect the offers, explore real glass, hand off to Bailey"). **Human on point next week: Bailey** (Austin traveling). Agents: no ladder follow-ups until the sample kit is delivered (internal note `c6a0fe5e`).

**Customer:** Paula (sales@davisglass.net, [phone removed], works Mon/Wed/Thu 8–5:30 PT) and Trent Middlebrooks (Owner, Trent@davisglass.net). Family glass shop since 1975. Paula is "picky about the thickness and feel". Her design is a ChatGPT render of a thick glass slab card (green edges, shaded panes). Admin: https://www.printpeppermint.com/admin/quotes/ff83eedc-eec2-413d-8de0-4d1c4148e184

## Shipped
- 19 Oct: Austin's call with Paula. Comped sample kit **PP-2026-0866** to 230 2nd Ave SE, Albany OR 97321. Marked shipped 19 Oct 20:31 UTC, **USPS 9400150206217965972843** (no scans as of 20 Oct ~19:40 UTC, so label only so far; ETA about Fri 23 to Tue 27 Oct). Note: order row says `ups_ground`, but the tracking number is USPS.
- 20 Oct: deck "AI Render to Real Card: Davis Glass" (artifact `4tY3DiwSrkAGKWosBZD9kH`); flat 5-layer production art + 4 renders (Cowork scratchpad `dg/build_flat.py`).
- 20 Oct ~08:05 UTC: requote sent (msg `0d547191`):
  - 1.5 mm clear cast acrylic (pick): 2x100 $1,350 / 2x250 $1,795 / 2x500 $2,495
  - 0.76 mm frosted PVC, real gold foil: $1,050 / $1,195 / $1,375
  - Both include $395 production design, first-piece photos, US shipping.
- 20 Oct 14:21 UTC Paula: "We will see the samples and then decide the thickness. The renderings look beautiful." 18:54 UTC Austin: "reach out to me when it arrives." 18:57 Paula: thanks.
- 20 Oct ~19:30 UTC vendor clarifications: CARDMAKER (Will) msg `1a15ab029b80c2f4` (plain explanation: clear PVC, frosted left, clear window, blank back, no white blocker; PVC price first, acrylic later). Vigor (Barry) msg `1a15ab02c2b6687b` (quote from the PNG layers; vector comes with the order).
- 20 Oct ~19:35 UTC **real-glass RFQ PP-GL-2026-10** to Dongguan Saida Glass (sales@saideglass.com, thread `1a15ab291d383085`): 1 mm chemically strengthened cover glass, R3, polished edges, frosted + clear window, back print, best gold method, 2 designs, 100/250/500 each, samples + photo.
- 20 Oct ~19:45 UTC **Bailey handoff brief** emailed (thread `1a15ab37aed8b963`, cc austin@): prices, glass status, steer, call window, firewall.

## Vendor offers (PP-DG-2026-10, replies asked by Wed 21 Oct)
| Vendor | Status 20 Oct ~19:40 UTC |
|---|---|
| CARDMAKER (Will) | No price. Confused by the spec (answered). Acrylic is outsourced, so its price comes later. |
| Vigor (Barry) | No price. Asked for vector art for a sketch (told: quote from the PNGs). |
| Chongqing Colorful (Ivy) | Acknowledged 08:23 UTC, "reviewing". Wants WhatsApp [phone removed]. |
| Saida Glass (glass, new) | RFQ sent 19:35 UTC. |
| Benchmark (Katie's RFQ, Union Smart, Bella) | 1.5 mm clear acrylic 5x7 + one-colour foil: 250 = $240, 500 = $440 ex-freight, sample $235, 14–18 days. A CR80 card is about 1/5 of that area, so our acrylic landed estimate (~$525 at 2x250) is probably high. That leaves room for a closing discount. |

## Real glass (research 20 Oct, subagent, LOW confidence)
- Nobody sells real glass business cards (US, Etsy or Alibaba). Route = cover-glass makers (phone/display glass), custom part.
- Below 3 mm, glass can't be thermally tempered, only chemically strengthened. It breaks sharp, so ground and polished edges are a must. Weight: 11 g at 1 mm, 23 g at 2 mm (PVC ~5 g).
- Gold: fired bright gold (fired before strengthening; sequencing to confirm), PVD, or foil over a printed primer (hot-foil pressure is a breakage risk at 1 mm), or gold ink (reads bronze).
- Listed floors: Saida $3.50/pc at 200–999 (silkscreen, sample $10/pc, 7 days), Jiameite $0.80/pc at 100–499, Deson $1.00. US: Swift Glass (NY) and JNS Glass do chemical strengthening + print, quote-only, likely 2–4x China.
- Estimated landed cost $4.50–10/card at 250. **Indicative sell price (not quoted to Paula): 2x100 ~$3,900–5,000; 2x250 ~$6,000–7,500.** Lead time 3–4 weeks incl. a sample round. Middle path: acrylic for everyday + ~50/name glass "statement" cards.

## Steer (sent to Bailey)
1. Material: lead with 1.5 mm acrylic. PVC is the budget option; glass is the wow option with trade-offs.
2. Design: keep the clean-line build (foil, white, one aqua line, back frost, clear window). Full CMYK photographic UV of the AI shading is not recommended on clear material: the ink goes translucent and muddy, gradients band, and gold prints as flat mustard. Low-risk add if she misses the shading: one soft green gradient second-surface inside the window only, checked on the first-piece photo.

## Pending
- Factory prices (Wed 21 Oct) → update cost basis + POSTURE note.
- Ask `4d7dc97c` (3 mm green? $150 acrylic prototype? lower to 2.5x?), default Wed 21 Oct 15:00 UTC: no / no / prices stay.
- **Austin (money gate): paid glass samples** from Saida (~$10/pc + air, about $60–90 total) once they reply. Default: hold until Austin says go.
- Paula: her title + email for her card; 1.5 vs 0.76 (after samples).

## Next step
- Wed 21 Oct: read the 4 vendor threads, fill in the table, adjust the posture.
- On USPS "delivered": Bailey sends one call-offer note from the quote Conversation box, then runs the call (Mon/Wed/Thu, 16:00–18:00 Lisbon).
