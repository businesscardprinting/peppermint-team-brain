# Grader council (Recipe Lab, Gen 1)

Every image is graded **blind**: the grader never knows the arm. It sees the brief, the chips and the required copy only.

## A. Two headline scores (Austin's metrics, 1–10)
- **FORM & FUNCTION:** is this precise to reality and producible?
  - Is the paper thickness realistic?
  - Do finishes behave physically?
  - Are the colours close to the chosen stock/PMS?
  - Is construction right (magnetic flap ≠ lift-off lid)?
  - Is every word spelled right, and is nothing invented?
  - Are the chips honoured?
  - Could Peppermint actually print this?
- **CREATIVE & INSPIRING:**
  - Is there an idea?
  - Typography with character, not default or boring?
  - Composition, light, desire: would someone pay us to make this?

## B. Rubric v2 axes (1–5)
idea, uniqueness, brief, text, hallucination, material, texture, lighting, real, consistency (n/a for one image = 3), wow, finish, type. See `rubric.md` v2. Also apply the construction pass/fail.

## C. The persona panel (impressed? yes/no + one line each)
1. **The grumpy pressman** (40 years on Heidelbergs): is the impression depth real, the foil registration believable, the stock right? Hates fake.
2. **The young letterpress stationer** (runs a Brooklyn/Berlin letterpress shop, millennial): would she post it? Is it charming, crafted, current?
3. **The snooty Pentagram art director (NYC):** typography, hierarchy, restraint, idea. Allergic to clichés and template looks.
4. **The Mad Men copywriter (Peggy):** do the words sing? Is the copy clean, witty where right, with no fragments?
5. **The SF AI nerd:** does it look AI (melted letters, impossible geometry, plastic sheen, nonsense)? The ruthless realism check.

## D. Scoring
```
robot = mean(FORM, CREATIVE)        # 1–10
panel = (# personas impressed) / 5 * 10
lab_score = 0.7 * robot + 0.3 * panel
```
- **Hard fails:** any misspelled required word, an invented person/phone/logo, an ignored chip or a wrong construction → `lab_score` capped at 4.
- **Later, combined with humans:** `final = average(lab_score, human)`, where human = Austin's (later Bailey's, Tom's or the designers') FORM and CREATIVE ratings. Where human and robot disagree by more than 2 points, the rubric gets fixed, not the human.

## E. Output per image (JSON)
```json
{"code":"<blind code>","form":0,"creative":0,"axes":{"idea":0,"uniqueness":0,"brief":0,"text":0,"hallucination":0,"material":0,"texture":0,"lighting":0,"real":0,"consistency":3,"wow":0,"finish":0,"type":0},
 "construction_ok":true,"hard_fail":"", "text_errors":[], "chip_misses":[],
 "panel":{"pressman":[true,"…"],"stationer":[false,"…"],"pentagram":[false,"…"],"copywriter":[true,"…"],"ai_nerd":[true,"…"]},
 "lab_score":0.0, "one_line":"…", "fix":"one concrete change to the recipe that would most improve it"}
```
