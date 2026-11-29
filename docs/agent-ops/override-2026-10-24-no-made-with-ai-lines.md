# Override 2026-10-24 (Austin, Cowork): never say "made with AI". Anywhere.

Austin: "can we please remove the 'made with ai' and stop doing that altogether. I don't think it is needed or adding anything, people know it's AI."

Supersedes §1–§3 of `override-2026-10-22-quiet-ai-disclosure.md` wherever they allowed a written AI line. Wins over older playbooks, skills, distribution packs and runbooks. Fold into `standing-overrides.md` at the next fold.

## Rule
1. No written AI line in anything we make: no super, end card, footer, caption, description, first comment, alt text, page copy or credit line that says or implies "made with AI", "AI-generated", "scenes recreated with AI", "image made with AI" or similar. Not even small or quiet.
2. Platform toggles stay where the platform requires them (TikTok AI-generated toggle, YouTube altered-content box, Meta "AI info", Pinterest AI-modified). They are platform UI, not our copy, and posting without them risks takedowns or reach penalties.
3. Lines that are not about AI stay: "Design exploration · not a client" for invented businesses, "Unofficial homage · not affiliated with X" for real names, and the quote-render "concept render, nothing prints until you approve" line.
4. Never deny AI if someone asks in comments, DMs, email or chat.
5. Keep C2PA / content credentials intact; don't strip metadata.

## Applied 24 Oct
- publish_queue: AI lines stripped from all 21 future rows (backup table `publish_queue_ai_lines_backup_20261024`; flag `ai_line_removed` in payload).
- Buffer TikTok posts edited: jodo-1 6ad3be49…, jemm-1 6ad875f9…, gmund-1 6adbd283….
- Gmund films re-rendered without the line (16:9 v4, 9:16 v2), storage overwrite CS-GMUND-2; FB native replaced (new 3067820820228133, old 2573962086410735 deleted).
- "A Cut Above" end card: line removed for v2.
- Not changed: FB natively scheduled jodo-1 (969343725669153) and jemm-1 (2317889955611180) captions (Meta API refuses edits); already-published posts and live case-study pages (they keep their old lines unless Austin asks for a sweep).
