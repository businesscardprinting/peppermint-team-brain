# RFQ PP-KR-2026-10: Korean vendor partnership round (status)

Started 22 Oct 2026 (Austin chat, after the Fast Printing vendor hunt). Austin: "contact all those vendors… in Korean and English… high-volume print reseller… one vendor in our mix… spec quotes for the premium cards from our sample pack… quote shipping and transit." New-vendor gate: cleared by Austin for this outreach (no orders, payments or files yet; those stay his call).

## Pack
- Sheet 1 (cards, EN + KO): A HF-32 cotton matte gold foil (PP-11) · B LP-48 cotton letterpress 2/1 PMS + painted edge PMS 1785 C · C HF-32D dyed navy duplex foil + blind deboss + gold edge foil · D RF-16 soft-touch CMYK + raised foil + raised UV (PP-13). 250 / 500 / 1,000 / 2,000.
- Sheet 2 (labels and packaging, EN + KO): L1 Gmund textured label 50 mm, L2 damask woven label, R1 25 mm satin ribbon, T1 tissue, T2 kraft paper tape, P1 stand-up pouch, B1 tuck-top box ~185×135×25.
- PNG + PDF each, real Peppermint swirl, no customer data. EN + ZH versions also built for China rounds. Generator: `sheet.py` (Composio workbench `/home/user/rfq/`; copy in the brain repo).
- Email: Korean first, English below. Asks: tier prices, set-up separate, production days, DHL Express (or their courier) cost + weight per tier + normal transit (we said ~5 days door to door from Shenzhen), payment terms + English invoice, in-house vs outsourced, paper/foil brands + sample books, minimums and regular-volume pricing. Reply in 2–3 working days. Email/WhatsApp only (+49 172 294 2938), no calls. Never named Fast Printing, Hank or customers.

## Sent 22 Oct ~09:21–09:23 UTC from info@ (Composio gmail_havel-katik), one new thread each
| Vendor | Email | Items | Thread |
|---|---|---|---|
| L-BON Studio 엘본스튜디오 (Chungmuro) | lbon8871@naver.com | B, A | 1a162ea0a1116fa9 |
| Yeonhap Process 연합프로세스 (Scodix; now 창경궁로 2-1 세종빌딩 4층) | scodix@naver.com (privacy-officer address) | D, A, C | 1a162ea420de8030 |
| Hyunsung G&P 현성지앤피 (foil) | hsg8272@naver.com | A, C, B1 | 1a162ea5727a6ead |
| Factory B 팩토리비 | sra.choi@factoryb.co.kr | A, C, D, B1 | 1a162ea696d381af |
| Jungmoon / Redprint 정문 | jungmoon21@naver.com | A, C | 1a162ea7b413f6c4 |
| Interpro 인터프로 | interpro93@naver.com | D, C | 1a162ea8dfbef1ab |
| Waltz Design 왈츠디자인 (Paju letterpress) | waltz@print89.com **bounced**; cc waltzd@naver.com delivered | B, A | 1a162ea9e0a2dc8e |
| DPS Label 디피에스 | dongilps@naver.com | L1 | 1a162eaae65ebde6 |
| ROI Printing 로이프린팅 | roiprinting@roiprinting.co.kr | L1, T2 | 1a162eabf961cdc4 |
| Daiyoo Printing 대유프린팅 | daiyooprinting@naver.com | L1 | 1a162ead5a557c07 |
| Labelline 라벨라인 (woven) | labelline@naver.com | L2 | 1a162eaf3d6a24fd |
| TT Ribbon | jin2148@hanmail.net | R1 | 1a162eb0387aceb2 |
| Jool N Ribbon 줄앤리본 | narin0917@gmail.com | R1 | 1a162eb15eb5b8f9 |
| Woder Design 우더디자인 | wodercom@naver.com | R1 | 1a162eb248da994f |
| Samheung Munhwa 삼흥문화 (tissue, Pocheon plant) | bibab1@naver.com | T1 | 1a162eb39e976453 |
| Zio Tape 지오테이프 | ziopack@daum.net | T2 | 1a162eb492f68ac6 |
| Upackage 유패키지 | upackage@upackage.co.kr | B1 | 1a162eb59f3fb9ac |

Not emailed (no public email; Kakao / web form only): Pack Design 팩디자인 (pouch P1; pf.kakao.com/_PkelX, form packdesign.co.kr), Sungwon Adpia (platform), 금박비성 and 세라기획 (phone only). Kakao channels also exist for Factory B, Interpro, Jool N Ribbon, Upackage, Woder (faster than email per their sites).

## Landed-cost basics (research 22 Oct; broker to confirm)
- Duty on printed cards from Korea: MFN Free (HTS 4911.99.60/.80); current extra = Section 301 forced-labor tariff 12.5% (from 24 Jul 2026). China cards: 7.5% (List 4A) + 12.5% = 20%. IEEPA tariffs struck down Feb 2026. De minimis suspended. MPF informal ~$2.77; DHL duty processing max($17.50, 2%).
- DHL Express Korea → US: est. 2–4 business days (unverified). Korean Express Easy list ≈ $179 / $243 / $422 for 5 / 10 / 20 kg; US import list much higher. Get vendors' own DHL account rates. Origin = where printed.
- Notes: `docs/vendors/research/fastprinting-2026-10/kr-duty-dhl.md` (brain repo).

## Next
1. Replies land in info@ threads above. Reply in-thread, KO first + EN, as Austin. Log prices in `cost_observations` + a comparison table here; vendor rows in `/admin/vendors`.
2. Nudge silent vendors once ~Mon 26 Oct (same thread). Kakao follow-up only if Austin wants it (he'd send from his phone).
3. Paid test order on a real job = Austin's call (money + new-vendor gate).
4. No listener created (cost discipline). Austin to decide.
