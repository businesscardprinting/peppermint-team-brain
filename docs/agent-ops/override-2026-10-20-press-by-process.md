# Override 20 Oct 2026: show the press that matches the process, from real references

Austin's verdict on the Leader film (20 Oct): "when it comes time to show a machine, you are hallucinating the letterpress machine."

## Rule
1. **Never let an image model invent a press.** Every press shot is generated from real reference photos passed as `image_references`, and the prompt says "exactly the machine in the reference photos".
   - Use the stored references first.
   - If they don't cover the machine or angle, send an agent (Firecrawl image search, or the browser) to collect several real angles, and remove dealer watermarks before upload.
2. **Match the machine to the process.**

   | Process | Machine | References |
   |---|---|---|
   | Hot foil, letterpress, deboss, emboss | Heidelberg Windmill (Tiegel platen press) | Higgsfield 2fb90a7f (front-left), e181c766 (Sherwood). Austin's Mac folder "windmill press heidelberg" has real Windmill footage (a 35-minute video, foil stamping, envelopes, more angles, plus an `_analysis` subfolder); pull frames from it for new angles |
   | Spot colour or Pantone metallic flat offset, one colour | Old-school single-colour small offset press, e.g. an A.B. Dick 9810 or 360 duplicator | Higgsfield 3494e5f4 (9810, 3/4 view), 70eb249e (9810 XCS with feeder), 889585c2 (roller train), d8f481e4 (360 side). Sources: Boggs Equipment listings, cleaned |

3. QA every press keyframe against the references before animating it: right silhouette, roller layout and feed/delivery side, and no invented flywheels or platens.

This supersedes the older shorthand "a Windmill whenever production is shown": the Windmill is for foil and letterpress only.
