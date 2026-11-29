# Override 2026-10-14 ~15:10 UTC (Austin, Cowork): **the bat-signal lists go to Francis too**

> "I would like those lists to stop coming to me. They can come to me still, but they need to also go to Francis via WhatsApp as best you can, please, so that he's looped in on them (because he will probably handle most of them more than me)."

Read alongside `standing-overrides.md` (newer than everything in it as of today). Fold one dated line into its top block.

1. **Every list Austin gets on Telegram also goes to Francis** (bat-signal owner digests, single owner/MAYDAY signals, ladder re-pings). Austin keeps his copy; Francis is the main worker on them. Config: `agent_settings.bat_signal_config.team_mirror` (Francis seeded) and `owner_receives` (stays true unless Austin says to drop his copy).
2. **Channel ladder for Francis:** WhatsApp is not possible yet (no WhatsApp Business API sender; `escalate_whatsapp()` is a no-op; Composio has no WhatsApp connection). So: **email always** (francis.diman@gmail.com, from info@) + **Telegram** once Francis opens the bot and presses Start (his username @kabukibrothers is pre-registered; he's linked automatically). Telegram to him only 06:00–18:30 Berlin, weekdays. When a WhatsApp sender exists, add it as a channel on his `team_mirror` entry.
3. **Francis's replies are status for the agents.** Replies to a mirrored list are split per line into `agent_inbox_notes` (`source_kind='telegram_team'`, created_by Francis). Agents treat them as staff status, not as Austin's decisions: no card choices, no money approvals, no resolving signals.
4. **Austin-only items stay Austin's.** Francis seeing a money/vendor/publish card does not authorise anything; the gates are unchanged.
5. Built as BATSIGNAL-TEAM-1 (Lovable `umsg_01m4xfd8j2fx7bkd9k519b8yp3`, build only). **Live only after Austin publishes.** Until then, agents that act on a list item post a short note on the order/quote thread so Francis sees it in the admin.

Francis's 14 Oct status on the current list was filed as 16 inbox notes (12 → orders-autopilot, 4 → quote-closer).
