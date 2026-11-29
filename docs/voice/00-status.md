# Peppermint Brand Voice: status (updated 2026-10-18)

## 2026-10-18 · v3: renamed to `peppermint-brand-voice`, rebuilt, and desk sign-offs
> Austin: "It's a brand voice, not just Austin, even though it's kind of based on me."

**Shipped**
- **SIGN-AS-TEAM-1** sent to Lovable (BUILD only, `umsg_01m56v9jewfmjbyjs2aqg1sebn`). Agents sign as desks (Peppermint Estimators / Prepress / Accounts / The Peppermint Team); humans sign "-Name". Rule: `claude/agent-ops/override-2026-10-18-sign-as-team.md`.
- **Skill v3 proposed** (cards in the Austin chat, 18 Oct):
  - a new skill, `peppermint-brand-voice`;
  - `austin-brand-voice` as a redirect stub.

  The corpus:
  - about 2,500 typed thread messages, Feb–Oct;
  - Austin's side of about 45 Meet and Wispr consultations, Aug–Oct;
  - 76 Google Voice call summaries;
  - the v2 corpus.

  An independent review pass was run and its fixes were applied.
- **Voice Card v3:** `claude/voice/austin-voice-card.md`. **Role registers:** `claude/voice/voice-by-role.md` (sign-offs rewritten).
- **Archive:** brain repo `docs/voice/v3-2026-10-18/` (skill copy + six corpus findings files). Written to Austin's local clone; not git-committed.

**Findings worth knowing**
- **Gemini labels every speaker "Print Peppermint".** Several Sept calls (Joanna 29 Sep, Jared, Kory, Erik, Jorge) are Bailey, not Austin, and were excluded.
- **" ... " and ":)" faded** from Austin's own writing after about 29 Sep (from about 50% and 15% of messages to about 2% and 1%). v3 softens both.
- **On calls Austin says firewall items aloud:** the production location, the warehouse city, "Berlin office", vendor and staff first names, scale claims ("20 years", "250–300 projects a month"), "green printer". v3 bans all of them in writing.
- **Privacy:** one 16 Oct Meet recording kept running into a private home conversation at the end. That transcript sits in the info@ Drive. Austin was told.

**Pending**
1. Austin saves both skill cards.
2. Austin publishes SIGN-AS-TEAM-1 once it's built. Then read its result (`get_message`) and update this doc.
3. After the save: a Lovable job to sync `src/lib/voice/voice-card.ts` + `voiceFor()` prompts to Voice Card v3 (desk/"we", new moves, firewall list). Not sent yet; the skill must be saved first.
4. Point the scheduled-task prompts that name `austin-brand-voice` at `peppermint-brand-voice` (the stub covers them meanwhile).

**Next step:** after Austin saves, send the voice-card sync job to Lovable and update the task prompts.

---

## History
- **2026-10-05 (v2):** skill `austin-brand-voice` v2.0 saved; Voice Card, voice-by-role, One Voice §1b, playbook and scheduled-task voice lines; Lovable VOICE-1/1b/2/2b built; VOICE-3 and LC-6 sent. Kickoff: `claude/kickoff/austin-voice-model-kickoff.md`.
- **Flag carried over:** "small office in Berlin handles EU clients" (said on a call) contradicts "US business". Never repeat it. Quote Autopilot §13 "Ship from our Berlin office" still needs checking.
