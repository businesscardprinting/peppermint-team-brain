# Card vendor matrix (who makes what in-house)

Internal only. Living overview of smart-card / specialty-card vendors: maker or trader, what each makes in its own plant, what goes to partners, and which lane we use it for. Source of truth for ranks is `/admin/vendors` (`vendor_directory` + `vendor_capabilities`); this page is the readable summary. Update the row whenever a vendor states or proves its in-house range. Austin's rule (12 Oct 2026): one specialist per material, direct manufacturers only. A material a vendor sends to a partner is never routed to that vendor; we go to the specialist directly.

Updated 12 Oct 2026.

| Vendor | Maker? | In-house (own plant) | Via partners (don't route) | Our lane | Proof status |
|---|---|---|---|---|---|
| **Vigor** (Shenzhen Longgang; HK co. for payments) | Factory, ~75% | PVC all processes (offset, silkscreen, PMS, direct foil, spot UV, frosted, clear, black core), NFC encode + lock | Metal, wood/bamboo, hybrid, paper NFC | PVC primary (current) | Own account only; ISO copy asked |
| **Zhanfeng Smart Card** (Guangzhou Huangpu, zfcards) | Factory, ~80% | PVC, NFC PVC, laminated PVC, RFID inlay / prelam, polycarbonate, chip cards; Heidelberg 5-colour, inlay + lamination, IC packaging | Metal, wood (stated 12 Oct); paper possible, not core | PVC challenger (RFQ PP-SC-2026-10 proj. 2, 3) | Licence copy received (USCC 91440116675657940U, est. 2008, RMB 10M); Chinese scope + line video due |
| **RZX** (Shenzhen Longhua) | Factory, ~90% | PVC / PLA / PETG / paper RFID, hotel keys; IC-card production licence; NXP packaging plant | Metal (not in range) | PVC / volume backup; slow on small runs | Registry checked; licence photo + video due |
| **Union Smart** (Shenzhen Pingshan + Dongguan) | Factory, ~85% | PVC, PET, PLA, R-PVC, Teslin, paper NFC, wood/bamboo NFC; genuine NXP chips | Metal, hybrid; direct foil unproven | Eco-material + paper-NFC candidate; PVC challenger | 6 of 7 checks; licence + video due |
| **Vistarts / 元景** (Shenzhen) | Factory, ~75% (metal crafts) | Metal etch, plate, colour fill, laser (medals/pins core) | NFC inlay, metal+PVC lamination, PVD possibly partners (asked) | Metal candidate (proj. 1, 4, 6) | Two addresses to reconcile |
| **Hui Xin Intelligent** (Huizhou) | Unchecked | ? | ? | Metal / hybrid RFQ (proj. 1, 4) | Check pending |
| **Zd Technology** (Shenzhen) | Unchecked | ? | ? | Wood RFQ (proj. 5) + PVC | Which entity runs zdcard3? |
| **CARDMAKER** | Leaning trader, ~35% | ? | ? | Metal / wood ranked primary 9 Oct; re-check before more work | Doubtful |
| **RFIDup** (Shenzhen Yilin IoT) | Likely trader, ~25% | Claims hybrid in-house | ? | Hybrid ranked primary 9 Oct; re-check | Doubtful |
| **Foison / Tianjun / ZBTech** | Unchecked | ? | ? | Testing | — |
| **CLF** | Trader (confirmed) | — | Everything | Dropped; pending work only | — |

## Open gaps by material
- **PVC / NFC PVC:** three real factories (Vigor, Zhanfeng, RZX) + Union. Pick on the PP-SC comparison (Fri 16 Oct).
- **Metal / metal NFC / hybrid:** no proven in-house metal maker yet. Vistarts is the best lead; Hui Xin unchecked; CARDMAKER and RFIDup doubtful.
- **Wood NFC:** Union (claims in-house) and Zd Tech; everyone else outsources.
- **Paper NFC:** Union only candidate.
