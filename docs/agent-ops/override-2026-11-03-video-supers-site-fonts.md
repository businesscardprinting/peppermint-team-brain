# Override 3 Nov 2026: video supers use the website's fonts (Austin)

**Rule.** Every Peppermint film, Reel, Short and end card sets its on-screen type in the fonts the live site uses, for consistency. No Google stand-ins (Fraunces, Instrument Serif and so on), even when a director lens suggests another look. Austin, 3 Nov (Decathlon film): "Please use our fonts from our website… For consistency's sake, please use them."

**Roles, matching printpeppermint.com:**
- Headlines and caption lines: PP Kyoto Light.
- Accent words or lines: PP Kyoto Light Italic, usually in gold (like "holding." on the homepage).
- Small labels and eyebrows (client name, chapter, attribution): PP Air Mono, caps, tracked about +0.16 em, coral or gold.
- Body or long info lines, if needed: PP Air Regular or Medium.
- The wordmark is always the SVG, never typed.

**If the site changes fonts** (for example, the custom Peppermint Press or Grotesk system goes live after Austin approves it), video follows the site. Check the live CSS first.

**How to get the files.** The site HTML is behind a Cloudflare challenge, so plain curl gets 403. Load `https://www.printpeppermint.com/` in headless Chromium (Playwright), list the `.woff2` requests, then curl those `/assets/*.woff2` URLs directly (they download fine). Convert them with fontTools (`TTFont(p); f.flavor=None; f.save(...)`; needs `brotli`). The hashed file names change when the site rebuilds. On 3 Nov they were kyoto-light-pey1BWq-, kyoto-light-italic-60ksCU6Y, kyoto-regular-CnWOmkEZ, air-regular-CKRA5pRG, air-medium-CkpJ3KbY and air-mono-regular-ClIo6c7t. Fonts are for our own renders only; never send them to customers or vendors.

Applies to: the peppermint-video-production skill, every film chat, the Content Desk queue.
