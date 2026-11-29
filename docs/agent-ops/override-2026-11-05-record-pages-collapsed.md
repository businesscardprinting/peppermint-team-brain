# Override · 5 Nov 2026 · Admin record pages open calm (Austin, Cowork)

Board run: fold a pointer into the top of `standing-overrides.md`.

Austin, on the PP-2026-0786 order page: "please, by default, have this agent journal and this … thing right under the build sheet collapsed, not expanded." / "busy and prone to human error or oversight … a lot of long scrolling" / "gentle, human, considerate … to our human team users."

1. **Agent log / Agent Journal is collapsed by default on every quote, order and ticket page, for everyone (owner included).** One summary line; open "things to check" show as a small chip on that line. Replaces HF-3's "open by default for the owner".
2. **Long histories open short.** The record timeline shows the latest meaningful entries (customer, our messages, human notes); older entries and system noise (stall ticks, file registrations, backfills) sit behind "Show earlier" / "N system events". Nothing is deleted.
3. **The order itself comes first:** header (number, customer @ company, status, money, need-by) and the next step, then one alert line, then everything else. Panels that aren't blocking the next step open as one line.
4. Any new panel, widget or agent feature added to a record page follows this: collapsed unless it blocks the next step. A Lovable prompt that adds an expanded-by-default panel to these pages fails review.
5. Build: ORDER-CALM-1 (`umsg_01m6nnynyxfk79cjat9n17kc64`, 5 Nov). Status: `claude/admin-ui/human-first/00-status.md`.
