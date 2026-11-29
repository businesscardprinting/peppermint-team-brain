# PP-2026-0781 Curtiss Construction: photo-sim renders (17 Oct 2026)

Method: our exact card face (cards/<option>_card.png) perspective-warped onto a procedural slate scene with a
contact shadow and a 1.2 mm card edge (gen/scene.py), then Nano Banana Pro (Higgsfield `nano_banana_pro`) as a
material-only pass. QA in gen/qa_marks.py: the render is aligned to the composite, then three checks.
(1) Kept marks: share of our knockout marks still dark in the render.
(2) Invented dark: render dark area inside the window that is not near one of our marks.
(3) Outline: distance between our window outline and the render's gold silhouette.
Calibration on the composites: self = 100% kept / 0% invented; a *different* pattern = 70-80% kept / 17-19% invented.
Every kept render was also checked at 100% crop. Overlays are in qa/ (cyan = our marks, magenta = invented dark,
green = our window outline).

## Kept (2)

| File | Option | View | Higgsfield job | QA verdict |
|---|---|---|---|---|
| H2b_sculpted-ai-leaf-lite_r1.jpg | H2b (lead) | macro, raking light from left | 78c1185b-717f-4a90-93bd-b22bf6955cf0 | PASS: 86% of marks / 97% of mark area kept, 8% invented (mostly cut-wall shadow), outline 2.7 px mean on a 1206 px CC. At 100% crop every major mark and the spurs match; a few of the tiniest specks in the right C's lower spur are softened. |
| N5_ai-leaf_r1.jpg | N5 | macro, raking light from left | f61f3a4d-f811-4a68-ad67-8521839cbf8f | PASS: 98% of marks / 99.5% of mark area kept, 6% invented (cut-wall shadow along the top edges), outline 4.2 px mean (cut-wall shading). At 100% crop the marks sit where ours do; they read slightly thinner than the flat art. |

No three-quarter view passed for any option, and nothing passed for N8.

## Dropped

| Option / view | Job | Why |
|---|---|---|
| N5 three-quarter (2k) | 1366bd74-e0fe-448d-82c6-1d782fb318b6 | Pattern redrawn: only 55% of marks kept, 16% invented (worse than a different pattern), outline drift 3 px on a 434 px CC. Paper also went grey-brown. |
| H2b tight three-quarter (4k, CC 800 px) | 978a629f-8e5d-46f6-b7fd-8d19a70e29d4 | Knockouts thinned to hairlines and big marks shrunk (81% kept / 11% invented); the crinkled leaf was flattened to smooth gold; the black card turned taupe. See qa/DROP_H2b_threequarter_compare.jpg. |
| N8 v2 macro | 414e9db7-ee6f-42c0-b207-380d4b48725a | Made from the 07:34 N8 file, which was replaced at 07:38, so it is SUPERSEDED. It fails against both versions anyway: NBP repainted the window as its own crinkled leaf (29% invented dark against the current card, outline 7.7 mean / 19 px p95). |

## Superseded (made from the pre-fix H2 / N8 card files, before the coordinator's hold)

| Old option / view | Job | Note |
|---|---|---|
| H2 three-quarter | b194eb36-a3e2-48c9-982a-b74fd56f56a1 | Would have failed anyway (53% kept, 25% invented). |
| H2 macro | c9f8aaa2-63ef-4825-8da2-e6430ff54725 | Would have passed (94% kept), but it shows the old H2 art. H2b replaces H2 as lead. |
| N8 three-quarter | 5afb2a44-71a7-401c-9b8a-53a8dbcb4500 | Would have failed (53% kept). |
| N8 macro | c6f2f226-3e9e-472a-aeb1-f3f460b2a607 | Would have failed (outline drift 11 px mean). |

Raw downloads are in raw/ and composites, masks and homographies are in work/.

## Budget
9 of 9 generations used: 8 at 2k (2 credits each) + 1 at 4k (4 credits) = 20 credits.

## Lesson for next time
At 2k-4k, Nano Banana Pro holds our marks in a macro, where the CC is about 1200 px wide. In a full-card three-quarter
shot it reinterprets the marks every time (4/4 failures, even with the CC at 800 px on a 4k pass). For a three-quarter
view, either do the lighting ourselves in cv2 with no AI pass, or render the AI scene and then put our exact CC window back.
That second route was not tried here, because it goes beyond a "material-only" pass.
