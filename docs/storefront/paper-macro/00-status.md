# PAPER-MACRO-1: one matched macro series for every configurator paper picker

Status 13 Oct 2026, ~16:10 UTC. Owner: storefront lane. Started in Austin's Cowork chat.

## Austin's ask (13 Oct)
The paper picker on /business-cards/die-cut/custom-die-cut had three unrelated images: two Lovable placeholders (bright silk card; cotton card on beige linen with an orange edge) and his soft-touch + spot UV shot. He wants:
1. All option images in a picker to look like one shoot: same zoom, orientation, light.
2. Macro enough to show the real surface, so silk, soft touch and cotton don't look identical and flat.
3. No finish distractions on a paper tile (spot UV on a paper tile implies it goes everywhere; it reads wrong next to cotton).
4. Same check on every other configurator.

## Audit of every image-card picker (repo HEAD 283c2ee)
| Page / component | Images | Verdict |
|---|---|---|
| Custom die-cut (`CustomDieCutProduct.tsx`) paper | silk placeholder, soft touch + raised spot UV, cotton placeholder | **Fail**: mixed shoots, no texture, orange edge on cotton |
| Custom edge finishing (`CustomEdgeFinishing.tsx`) paper | same three | **Fail** |
| Embossed configurator paper | cotton placeholder, hot-pink fan placeholder (pink isn't a stock we sell) | **Fail** |
| Custom hot foil paper tiles (hotfoil-r50) | cotton / silk / black / coloured on slate | Consistent, but cotton and silk look identical: **fail on texture** |
| Embossed emboss vs deboss | matched pair | Pass |
| Metal finish (matte / brushed / mirror) | matched set | Pass |
| Plastic custom + essential | matched sets per page | Pass |
| Kraft (colour + white ink vs colour) | matched pair | Pass |
| Custom thick | paper picker has no images (card variant) | n/a |

## What shipped
- 5 renders, Higgsfield Nano Banana Pro 2K, one shoot: 100mm macro, ~25° camera, single grazing key from upper left, near-black honed stone (plinth set job `efa9d7fe…` as set reference), blank 32pt card corner at lower centre, works at 3:2 and 2:1 crops. Anchor job `8f4e3ef3-2eeb-4d65-961b-3d997b93170c` (silk); every other paper was rendered from it with "change only the paper".
  - silk `8f4e3ef3…` (satin sheen band) · soft touch `b7cf1bda-6710-4ce5-8082-61dd0f0d353c` (dead matte, no sheen) · cotton `d0505f3d-6471-4761-a536-8d9e1186179e` (tooth; clean guillotine edge retouch) · black `878868d8-e19f-4651-87b0-8156cbf97b36` (black edge) · coloured `7c7ada92-9363-4dc9-90ea-567cecffbbf4` (navy/forest/blush stepped, dyed-through edges).
  - Light per-channel neutral balance (renders came back slightly magenta); cotton nudged to natural white. 1200×800 WebP q80, 19–29 KB each.
- Files: `src/assets/paper-macro/{silk-laminate,soft-touch,cotton,black,coloured}-paper-macro.webp`.
- Wired into die-cut, edge finishing, embossed configurator (cotton + coloured; removed the odd 70%/85% crop) and custom hot foil (`PAPERS[].tile`, removed the unused `tile()` helper). Three `paper-*-placeholder.jpg` deleted (no other users).
- Pushed straight to GitHub main as commit `5600b55` (Lovable idle, no publish pending; front end only). tsc clean, vite build exit 0, theme/gutter/video/library-copy guards OK. Full `bun run build` prebuild couldn't run locally (`dotenv` missing in this sandbox only).
- **Live on Austin's next publish.**

## Pending / next
- Austin: publish (rides with the rest of the publish queue), then look at /business-cards/die-cut/custom-die-cut and the hot foil page.
- Open question for Austin: die-cut and edge-finishing still let a customer add spot UV on cotton (his 1 Oct ruling; production swaps in clear raised thermography). On 13 Oct he said "spot UV with cotton is definitely not". Default: unchanged until he says to block it.
- Reuse: any new paper picker uses these five files. New stocks get rendered from anchor job `8f4e3ef3…` with "change only the paper".
- Hot-foil `hotfoil-r50/hot-foil-paper-tile-*` assets are now unused; leave them (Lovable asset store) or tidy in a later job.
