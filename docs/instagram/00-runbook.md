# Instagram channel manager: runbook (@printpeppermint)

Owner: the Instagram channel-manager chat (started 4 Oct 2026). Strategy lives in the "Peppermint Instagram Playbook" doc; this file is the operating manual for the scheduled runs. Queue: `claude/instagram/queue.json`. Weekly reports: `claude/instagram/reports/`.

## Account
- IG Business account @printpeppermint, IG user id `17841401259808818`, Composio account `instagram_clavis-waka`.
- Publishing quota: 100 posts per rolling 24 h (check `INSTAGRAM_GET_IG_USER_CONTENT_PUBLISHING_LIMIT`). Carousels count once; API carousels max 10 slides.
- Baseline (4 Oct 2026): 4,958 followers, ~97 accounts reached per month, ~15 likes per post historically. Followers: US 2,066, India 1,274, Indonesia 200, Turkey 76, Canada 75; largest age band 18–24. Treat the follower base as mostly dormant; growth comes from non-follower reach (Reels, sends, saves).

## Brand rules (non-negotiable)
- The brand is "Peppermint". Never "Print Peppermint" in captions or slides. Handle stays @printpeppermint.
- Voice: direct, dry, a bit cocky, craft-literate. No exclamation marks, no hype words ("elevate", "stunning", "luxurious"), at most one emoji. Light profanity is allowed on social but use it rarely.
- The brand speaks as Peppermint, not as Austin. Do not make the founder the face.
- Firewall: never mention vendors or factories, production country/city, freight routes, fulfilment partners, margins, costs, or that agents run the account. Paper mills, foil brands and Pantone are material brands and may be named and tagged.
- Never claim in-hand dates or rush turnaround. Peppermint is not a rush shop.
- Renders policy (Austin, 4 Oct 2026): AI restyles of real Peppermint jobs or real products (an iPhone shot re-lit and re-staged, a render faithful to a spec we produced) can be presented as our work with no label. Invented businesses are "design explorations" and say "not a client": never invent a client name, review or testimonial presented as real.
- AI disclosure: photoreal AI video and realistic AI people need Meta's AI label plus a caption line. Composio has no AI flag, so for AI video/people either post through Buffer with `isAiGenerated`, or post via Composio and log `ai_label_check_needed` in the report for a human to toggle in-app. Stills of our own specs: no label required by Austin; Meta may auto-label from metadata, which is fine.
- Logo: the real coral pinwheel (six curved arms, square-cut ends) from https://www.printpeppermint.com/favicon.svg, colour #FF4F5E. Never a generic asterisk.

## Captions
- First line is the hook (it is all most people see). Then the spec in plain language, then one reason to send/save, then CTA.
- Write keyword-rich, Google-indexable sentences (posts are indexed): "letterpress business cards on cotton", "painted edge business cards".
- Max 5 hashtags (Instagram hard cap, caption + comments). Specific, never #design #art #cute.
- Mention material brands in the caption and photo-tag them on slide 1 when the post genuinely uses their material: @colorplan_papers, @gfsmithpapers, @gmundpaper, @fedrigoni.paper, @mohawkpaper, @neenahpaper, @crane.stationery, @pantone, @favinipapers, @st.cuthberts.mill, @hahnemuehle_global, @heidelbergerdruck, @leonhardkurzcorporate / @kurzusa. Foil brands Crown Roll Leaf, Great Western and CHENHUI have no verified IG handle: name them in text, don't tag.
- Links in captions aren't clickable: say "link in bio". Put the deep link with UTM in the queue item for the bio-link rotation.

## Publishing procedure (scheduled publisher run)
1. Read `claude/instagram/queue.json` from the project.
2. Select items with `status: ready` and `publish_at_utc` between now−36h and now+10min. If none, skip to step 6.
   Statuses: `ready` publishes; `awaiting_go` (asset done, Austin hasn't approved), `awaiting_asset`, `to_produce`, `published`, `missed`, `error` never publish. Austin's "go" for a Viral Five video in any chat means flip it to `ready`.
   If an item has `images_from_ig_media` instead of `images`, call `INSTAGRAM_GET_IG_MEDIA` (fields `id,media_url`) on each id at publish time and use the fresh `media_url`s (Instagram CDN links expire).
3. Never more than 2 feed posts per calendar day (Berlin). If an item is >36 h late, set `status: missed` and move on; don't dump a backlog.
4. CAROUSEL: for each image create a child container with `INSTAGRAM_POST_IG_USER_MEDIA` (`ig_user_id`, `image_url`, `is_carousel_item: true`, `alt_text`, and `user_tags` with x/y on slide 1 if listed). Then create the parent with `INSTAGRAM_POST_IG_USER_MEDIA` (`media_type: CAROUSEL`, `children`, `caption`). Publish with `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH`. If a child fails, retry once, then fall back to `INSTAGRAM_CREATE_CAROUSEL_CONTAINER` with `child_image_urls`.
   REELS: `INSTAGRAM_POST_IG_USER_MEDIA` with `video_url`, `media_type: REELS`, `share_to_feed: true`, `thumb_offset` if given; publish with `max_wait_seconds: 180`.
   SINGLE IMAGE: `image_url` + `caption` + `alt_text`, then publish.
5. Immediately write back to the queue: `status: published`, `media_id`, `permalink`, `published_at`. Then post the `first_comment` (if any) with `INSTAGRAM_POST_IG_MEDIA_COMMENTS` (`ig_media_id`, `message`, ≤300 chars) and log it.
6. Comments: for every post published in the last 14 days, read new comments (`INSTAGRAM_GET_IG_MEDIA_COMMENTS`); reply with `INSTAGRAM_POST_IG_COMMENT_REPLIES` (`ig_comment_id`, `message`). Skip our own comments and anything we already replied to. Reply to genuine comments in brand voice within the run (short, specific, no emoji spam, no links unless asked). Ignore or hide spam. Never argue. Questions about price/orders: answer briefly and point to the Studio or "DM us". Log replies.
7. Write a one-line run log to `claude/instagram/run-log.md` (append): time, what published, comments replied, errors.

## Weekly production run (Thursdays)
1. Read the playbook, this runbook, the queue and last week's report. Pull insights for every post from the last 14 days (`INSTAGRAM_GET_IG_MEDIA_INSIGHTS`: views, reach, saved, shares, likes, comments; Reels add `ig_reels_avg_watch_time`) and account insights (reach, profile_views, website_clicks, follower_count).
2. Write `claude/instagram/reports/YYYY-MM-DD.md`: table per post with reach, saves/reach, shares/reach; what won and why; one change for next week.
3. Produce every `to_produce` slot for the coming Mon–Sun, plus fill the week to the cadence in the playbook. Load the skill `anthropic-skills:peppermint-art-director` first.
   - Format 1080×1440 JPEG (3:4), sRGB, under 8 MB. Dark, moody house style (black slate, single soft directional light, cool-neutral, no warm cast), production-accurate materials, macro detail. No stock tropes (loupes, random hands), no AI-garbled text.
   - What has worked: Higgsfield `gpt_image_2_5` (quality high, 2k, 3:4) with a reference board of the flat artwork renders lettering and simple marks faithfully. Nano Banana Pro does not reproduce the Peppermint mark: composite the real SVG and run a silhouette-locked retouch pass instead. Text slides are typeset with PIL (never AI text), off-black #111111, bone #F2EEE6, coral #FF4F5E, ≥96 px margins, no orphaned last words.
   - Host finals via Higgsfield `media_upload` (curl PUT) + `media_confirm`; use the CloudFront URL. Verify 200/image/jpeg.
   - Image tools: Higgsfield (Nano Banana Pro, GPT Image 2.5, Soul) and Kive (import a real product/card as a model and reference it with @ in prompts, good for keeping one product consistent across scenes).
   - Prefer real assets when they exist: real photos from case studies (printpeppermint.com/case-studies, 150 studies) and any real footage Austin or the team drops into the project.
4. Append new items to the queue with `status: ready`, full caption, alt text, first comment, link, tags. Look at every slide yourself before marking ready.
5. Notify Austin with a short summary of next week's posts and anything that needs him (asset day footage, profile changes). He doesn't approve each post; silence means go.

## Cadence
- Phase 1 (5 Oct – 1 Nov): 5 feed posts a week, Mon–Fri, 09:00 ET (15:00 Berlin until 25 Oct, then 14:00). Reels at 18:00 ET where the video plan says so.
- Phase 2 (from 2 Nov, if production keeps quality): 7 a week, adding Sat Design Exploration and Sun From the Archive, plus daily Stories once a Stories pipeline exists.
- Never more than 2 feed posts a day. No automated following, liking or commenting on other accounts, ever (that is what gets accounts action-blocked).

## Coordination
- Video assets for Reels come from the video chat (`claude/video/…`). The video chat owns the cut and captions; this channel is the only publisher to Instagram, so nothing posts twice. When a video is ready, the video chat (or the weekly run) fills `video_url` and flips the item to `ready`.
- Before sending anything to Lovable, follow `claude/command-center/ACTIVE-BOARD.md`.
