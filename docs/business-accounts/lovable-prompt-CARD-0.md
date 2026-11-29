# Lovable Prompt: CARD-0 · NFC card pages + permanent tap links (Brain Co. beta)

> **Why.** Brain Co. (PP-2026-0639) bought 26 hybrid metal NFC cards whose chips hold vCard records. iPhones ignore vCard records without an app, so a tap does nothing. From now on every Peppermint NFC chip will hold a **URL record** pointing at a permanent Peppermint link. That link opens a fast, hosted contact page with a **Save contact** button. This job builds the first version: the permanent link, the public page, the `.vcf` download, tap counting and a small staff admin. Brain Co. is the first beta customer (free). The same system becomes the free card page we include with every NFC order, and later a paid "Teams Plus" tier. Owner lane: Business Accounts / Peppermint Teams. Asked by Austin, 23 Nov 2026.

**BUILD ONLY. Do not publish.** Additive migrations only (new tables, new routes). No AI calls anywhere in this feature: zero tokens per tap.

---

## The one thing that can never change

Austin approved this permanent pattern. It gets written onto physical chips and printed in QR codes, so treat it as frozen forever:

```
https://printpeppermint.com/t/{code}
```

- `{code}` = 6 characters, lowercase, from the alphabet `23456789abcdefghjkmnpqrstuvwxyz` (no 0/o/1/l/i). Random, unique, never reused, never derived from the person's name.
- `/t/{code}` is **only** a redirect. It answers **302** (never 301: browsers cache 301s and destinations must stay editable) to the profile's current destination:
  - if `card_profiles.redirect_url` is set → there (lets us repoint a card to anything later);
  - otherwise → the public card page `/c/{slug}`.
- `/c/{slug}` is the page itself. Slug = `first-last-xxxx` (4 random chars from the same alphabet), e.g. `dan-ashton-7k2f`. Slugs may change if a name changes. Codes never change.
- Put the base URL and the code alphabet in one shared constant file (e.g. `src/lib/cardPages/constants.ts`) with a comment: **"FROZEN: printed on physical NFC chips and QR codes. Never change the /t/ path or the code format."** Add a unit test that fails if `/t/` or the code regex changes.

### Source tagging (for tap counts)
`/t/{code}` with no query = `nfc`. `?s=q` = `qr`. `?s=s` = `share`. A visit straight to `/c/{slug}` = `direct`. Strip `s` before redirecting. Unknown values count as `direct`.

---

## Verify first (report what you find before writing migrations)

- No existing routes at `/c/*` or `/t/*`. I checked and found none; confirm. Also confirm no Cloudflare Snippet or app redirect catches `/c/` or `/t/` (there is a zone Snippet `bulk_redirects_mapping_template` that runs on every request; check whether the app-level legacy redirect map has any `/c/` or `/t/` source paths).
- No existing table for card profiles, short links or vCards (I found only `inspiration_slug_redirects`, unrelated). Reuse, don't duplicate, if you find one.
- Use `public.is_staff()` / `public.has_role()` for RLS. Both exist.
- Find an existing **public** storage bucket used for site or brand images. If one fits, store photos and logos under a `card-pages/` folder. Only create a new public bucket `card-assets` if none fits. Register uploads in `public.files` with `context_type = 'card_page'`.
- Check whether the repo already has a QR-code library. If yes, use it for the QR download in admin. If not, skip the QR download (don't add a dependency for v0).

---

## Part 1 · Database (additive)

```sql
-- Companies (one theme + logo per company)
create table public.card_companies (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  slug text not null unique,                 -- e.g. 'brain-co'
  logo_path text,                            -- storage path, SVG or PNG
  theme jsonb not null default '{"background":"#0B0B0B","foreground":"#FFFFFF","muted":"#A3A3A3","accent":"#FFFFFF","button_text":"#0B0B0B"}'::jsonb,
  show_peppermint_credit boolean not null default true,
  website text,
  notes text,                                -- internal only
  created_by uuid references auth.users(id),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

-- People / profiles
create table public.card_profiles (
  id uuid primary key default gen_random_uuid(),
  company_id uuid references public.card_companies(id) on delete restrict,
  slug text not null unique,
  short_code text not null unique check (short_code ~ '^[23456789abcdefghjkmnpqrstuvwxyz]{6}$'),
  order_id uuid,                              -- optional link to orders.id (verify the orders PK type/column name; nullable, no cascade)
  person jsonb not null default '{}'::jsonb,
  -- person keys: first_name, last_name, title, company_display, phone, phone_2, email,
  -- website, address (single line, optional), photo_path, bio (<= 200 chars, optional),
  -- links: [{label, url}] max 4
  redirect_url text,                          -- null = show card page
  status text not null default 'active',      -- 'active' | 'inactive'
  external_key text,                          -- import dedupe key (usually email lower-case)
  created_by uuid references auth.users(id),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (company_id, external_key)
);
create index on public.card_profiles (company_id);

-- Taps (no raw IP, ever)
create table public.card_taps (
  id bigint generated always as identity primary key,
  profile_id uuid not null references public.card_profiles(id) on delete cascade,
  ts timestamptz not null default now(),
  source text not null,       -- 'nfc' | 'qr' | 'share' | 'direct' | 'vcf'
  ua_class text not null,     -- 'ios' | 'android' | 'desktop' | 'bot' | 'other'
  visitor_hash text           -- sha256(ip + ua + daily salt), truncated to 16 chars; optional, for de-duping only
);
create index on public.card_taps (profile_id, ts desc);
```

- `updated_at` triggers on both tables, using the existing project pattern.
- `source = 'vcf'` is logged when **Save contact** is downloaded, so we can see saves as well as opens.
- Daily salt: derive it server-side from an existing server secret + the UTC date. Never store the IP itself.

### RLS
- Enable RLS on all three tables.
- `card_companies`, `card_profiles`: SELECT / INSERT / UPDATE / DELETE for `public.is_staff()` only. **No anon or authenticated-customer policies.**
- `card_taps`: SELECT for `public.is_staff()`; no INSERT/UPDATE/DELETE policies (inserts happen server-side with the service role).
- No inline `EXISTS` in any policy.
- The public page and the redirect read through **server-side code with the service role**, select only display fields, and only `status = 'active'`. The browser never queries these tables directly.

---

## Part 2 · `/t/{code}`: the permanent redirect (server route)

Follow the existing file-route pattern with `server: { handlers: { GET } }` (see `src/routes/api/admin/*.ts`).

- Look up the profile by `short_code` (lower-case the input first).
- Found and active → **302** to `redirect_url` or `/c/{slug}`. Log a tap **without blocking the redirect** (fire and forget; a failed insert must never break the tap).
- Found but inactive → 200 with a minimal neutral page: the company logo if any, plus "This card isn't active right now." No personal data. No 404, because the link must never "die".
- Not found → the same neutral page, no company. Status 404 is fine here.
- Headers on every response: `Cache-Control: private, no-store, max-age=0`, `X-Robots-Tag: noindex, nofollow`, `Referrer-Policy: no-referrer`.
- Bot or link-preview user agents (iMessage/Slack/WhatsApp/Twitter/Facebook/Googlebot/curl etc.) still get the redirect but are logged as `ua_class = 'bot'` and excluded from counts.
- **No geoGate, no bot challenge, no auth, no cookie banner logic** in this path.

## Part 3 · `/c/{slug}`: the public card page

Mobile-first. Must render fast on a phone on 4G (aim for LCP under ~1 s): server-rendered, no layout chrome.

- **No site header, footer, announcement bar, live chat widget, cookie banner, analytics/marketing scripts or i18n switcher** on this route. It's a standalone page. Check how other bare routes do it (e.g. the error page or preview routes) and reuse that pattern.
- Theme from `card_companies.theme` via CSS variables scoped to this page (this is the one place company colours are allowed, because it's the customer's brand, not ours). Default to the black theme above.
- Layout, top to bottom:
  1. Company logo (small, top).
  2. Optional round photo.
  3. Name (large), title, company.
  4. **Save contact**: one dominant full-width button. It links to `/c/{slug}/contact.vcf`.
  5. A row of secondary buttons: Call (`tel:`), Email (`mailto:`), Share (Web Share API with the `/t/{code}?s=s` URL; fallback: copy link + toast via the existing toast hook).
  6. Website + up to 4 links as quiet list rows.
  7. Tiny footer "Card by Print Peppermint" linking to printpeppermint.com (only when `show_peppermint_credit`).
- Hide any row whose field is empty. Never show "undefined" or blank buttons.
- `<meta name="robots" content="noindex,nofollow">` + `X-Robots-Tag`. Exclude `/c/` and `/t/` from the sitemap, llms.txt and every prerender/meta script.
- `Cache-Control: private, no-store` so an admin edit shows on the next load.
- Log a `direct` tap only when the visit wasn't just redirected from `/t/` (e.g. the redirect adds a one-shot `?r=1` that the page strips with `history.replaceState`, or a referer check; pick the simplest reliable way).
- OG tags: title = "Name · Company", no description containing phone/email, no image. Keeps link previews clean.
- Inactive or unknown slug → the same neutral page as Part 2.

## Part 4 · `/c/{slug}/contact.vcf`: Save contact

- vCard **3.0** (best iOS compatibility). CRLF line endings, line folding at 75 octets, escape `, ; \` and newlines per RFC 2426.
- Fields: `N`, `FN`, `ORG`, `TITLE`, `TEL;TYPE=CELL` (and `phone_2` as `TEL;TYPE=WORK`), `EMAIL;TYPE=INTERNET,WORK`, `URL` (website), extra links as `URL;TYPE=...` or `item1.URL` + `item1.X-ABLabel`, `ADR` if present, `NOTE` with the `/t/{code}` link ("Tap card: …"), and `PHOTO;ENCODING=b;TYPE=JPEG` with the photo resized to max 400 px and ~60 KB when a photo exists.
- Headers: `Content-Type: text/vcard; charset=utf-8`, `Content-Disposition: inline; filename="First-Last.vcf"` (ASCII-safe filename), `Cache-Control: private, no-store`.
  - Make `inline` vs `attachment` **one constant**. We'll confirm on a real iPhone (Safari should show the contact card with "Create New Contact") and flip it if needed.
- Log a `vcf` tap (non-blocking).

## Part 5 · Staff admin: `/admin/card-pages`

Staff only (existing admin guard). Add it to the admin nav near Business Accounts / customers. If there's no obvious spot, put it under Tools.

> **Design quality directive:** Linear-precise. Dense, keyboard-friendly tables, one primary action per view, existing admin tokens and components only.

1. **Companies list**: name, # profiles, taps (30 days), Add company. The company form has name, slug, logo upload, theme colours (5 colour inputs with a live preview swatch), website, credit toggle, notes.
2. **Company detail → profiles table**: name, title, short code, status, taps 30d / all-time, saves (vcf) 30d, last tap. Row actions: Edit, Preview (opens `/c/{slug}` in a new tab), Copy chip URL, Deactivate/Activate.
3. **Profile editor**: all `person` fields, up to 4 links (label + URL, validate https), photo upload (crop to square, store a 400 px JPEG), `redirect_url` (advanced, with a warning line "Overrides the card page for every tap"). There's a **live phone-width preview** next to the form. The short code is shown read-only with a copy button and is never editable.
4. **CSV import** (on the company page):
   - Accept CSV paste or file. Headers (case-insensitive): `first_name, last_name, title, company_display, phone, phone_2, email, website, address, link1_label, link1_url … link4_label, link4_url, photo_url`.
   - Dedupe on `external_key = lower(email)`, or first+last if there's no email.
   - **Show a preview diff (new / updated / unchanged / errors) before committing.** Commit in one transaction.
   - `photo_url` is optional. If given, fetch and rehost into storage server-side; failures become a warning, not an abort.
   - New rows get a slug + short code (retry on collision).
5. **Export CSV** (the vendor encoding sheet): `first_name, last_name, title, chip_url (https://printpeppermint.com/t/{code}), qr_url (…?s=q), page_url`. Only active profiles. Filename `{company-slug}-chip-urls-{yyyy-mm-dd}.csv`.
6. If a QR library already exists: per-profile **QR SVG** download of `qr_url`. Otherwise skip.

## Part 6 · Seed (data only)
- Company **Brain Co.** (`brain-co`), black theme as default above, no logo yet, credit on.
- One test profile under it: first "Peppermint", last "Test Card", title "NFC test", email `info@printpeppermint.com`, website `https://printpeppermint.com`. We'll use its chip URL to tap-test with our own blank tag.
- Report the test profile's short code and both URLs in your reply.

---

## Edge cases
1. Mixed-case or trailing-slash code (`/t/K7F2QX/`) → normalise and redirect.
2. A code with characters outside the alphabet → neutral page, no DB error leaks.
3. `redirect_url` that isn't https → reject on save.
4. The tap insert fails or is slow → the redirect still returns immediately.
5. Link-preview bots hammering a code → logged as `bot`, never counted.
6. Names with accents or apostrophes (José, O'Neil) → correct in the page, vCard (UTF-8) and filename (ASCII transliteration only in the filename).
7. Missing phone/email/photo → those buttons and rows disappear cleanly.
8. A long title or company → wraps; no overflow at 320 px.
9. Two staff editing the same profile → last write wins; show `updated_at` in the editor.
10. A deactivated company profile → its card page and chip link show the neutral page; the tap is still logged.
11. CSV with a BOM, semicolons or quoted commas → parsed correctly.
12. Never show vendor names, costs, order prices or internal notes anywhere public.

## Build sequence
1. Verify-first report (bullets above).
2. Migration: three tables, triggers, RLS (inside today's 06:00–12:00 UTC window; additive only).
3. Shared constants + code/slug generator + frozen-pattern unit test.
4. `/t/{code}` server route + tap logging.
5. `/c/{slug}` page + `/c/{slug}/contact.vcf`.
6. Admin: companies, profiles, editor with preview, CSV import with diff, export.
7. Seed Brain Co. + test profile.
8. Tests: code generator (alphabet, length, uniqueness retry), vCard escaping/folding snapshot, redirect (302, headers, inactive, unknown, bot), page renders without site chrome, no `/c/` or `/t/` in the sitemap.
9. Browser check at 390 px and 320 px: page, Save contact, Share fallback. Report LCP from a local run.

## Do NOT change
- Any existing route, redirect map, sitemap logic (other than excluding `/c/` `/t/`), layout, header/footer or chat widget behaviour on other pages.
- Orders, quotes, checkout, Stripe, pricing, product pages, NFC product copy (a separate job will rewrite the vCard wording sitewide).
- Auth flows, existing RLS helpers, existing storage buckets' policies.
- Do not publish.

## Future (NOT building now)
- Customer self-edit by magic link; company admins (Peppermint Teams).
- Apple/Google Wallet pass, lead capture ("share your contact back"), CRM export, analytics dashboard, Teams Plus billing.
- Custom domains per company; Cloudflare Worker edge renderer if speed demands it.
- Bulk QR sheet PDF for print.
