---
name: build-and-ai-workflow
description: Lovable build discipline, AI image tool hierarchy and prompting architecture, chargeback/legal posture
sources: [backfill, chat]
aliases: [Lovable workflow, image pipeline, clickwrap]
---

## Lovable build discipline

- [stated] Loop: plan with Claude → write detailed markdown prompt → Austin sends to Lovable → Lovable replies → Claude reviews and iterates
- [stated] Use `plan_mode: true` for discovery, audits, and anything touching orders RLS, indexes, or destructive migrations; wait for Austin's review before implementation
- [stated] Paid AI testing during development: $100 per job is fine, and even several hundred is fine, as long as the tests aren't wasteful and produce meaningful, actionable intelligence for decisions
- [stated] Weighing when (and whether) to move development from Lovable to Claude Code directly; concerned about taking on data infrastructure, servers and hosting; wants a design system so Cowork/Claude Design UI intent survives the handoff to Lovable
- [stated] (12 Oct 2026) also weighing moving to his own server with a Claude Code workflow and a human programmer helping
- [stated] (30 Oct 2026) Wants to know how to measure when leaving Lovable makes sense (performance, cost, effectiveness); open to a part-time/full-time server person, an outsourced firm or an automated service; hasn't really used Claude Code and doesn't want to work in a terminal: wants a GUI where he chats with Claude and Claude manages the GitHub repo and commits
- [stated] (29 Nov 2026) Says he can set up and manage a server himself
- [stated] Lovable Cloud database is hosted in Europe (Ireland) while most customers are in the United States; resized the instance to Medium on 12 Oct 2026 after staff-facing slowdowns
- [stated] (20 Oct 2026) No agent or chat should write code directly to the site's GitHub repo; all site code goes through Lovable, because direct pushes make him nervous about code conflicts crashing the frontend or backend (previously he was OK with direct pushes if stability held); as a non-coder he feels secure with Lovable handling hosting, servers and security
- [stated] (13 Oct 2026) Wants development to keep moving without disturbing live users, both customers and his employees; customers are spread across US time zones
- [stated] (16 Oct 2026) Database-changing Lovable work can also run early Saturday mornings while Americans are asleep; no need to wait until Monday
- [stated] (13 Oct 2026) Doesn't want the site using Lovable's AI credits (assumes they're marked up); wants direct provider API token accounts for every AI task, and is looking into an LLM router to send tasks to the right models
- [stated] Single-RPC architecture for admin detail pages (`get_X_detail_admin` pattern) — critical for Southeast Asia team load times

## AI image generation tool hierarchy

- [stated] Nano Banana Pro (image-to-image): preserves existing mark geometry — use when the client has an approved mark; best for targeted material/finish swaps
- [stated] GPT Image 2: concept exploration; tends to reinterpret geometry and will garble type
- [stated] Higgsfield Soul: photoreal beauty shots, styled product photography, material/lighting hero shots
- [stated] GPT Image 2 / Nano Banana Pro: flat design and layout exploration
- [stated] Recraft: accessible but not best-in-class for vectorization
- [stated] Vectorizer.AI: strongest dedicated PNG-to-SVG; auto-traced files still need manual node cleanup in Illustrator
- [stated] Workflow: AI render for material/lighting → composite real vector artwork + typeset text in Photoshop

## AI image prompting architecture

- [stated] Concept-led: one-sentence organizing idea first
- [stated] Explicit composition direction
- [stated] Tight palette constraints (three values max)
- [stated] Reference-role scoping: each seed image assigned one job
- [stated] Describe material physics, not aesthetic labels
- [stated] Explicit forbidden-effects list on every prompt (no gradients, glow, bevel, chrome shading, inner shadows)
- [stated] Composite real typeset text and QR codes in Photoshop post-generation — never rely on AI to render these
- [stated] Seed method that has worked well: real project images (scraped from Pinterest, or from Peppermint's own archive) imported into Higgsfield as reference images, with the prompt told not to copy but to be heavily influenced while changing the colour and brand
- [stated] House render style for customer sales renders: editorial, moody, dark, and production-accurate (used to push clients to pay/close)
- [stated] Standard for every image on the site: it must impress four people at once: a snooty Pentagram-style NY ad-agency art director, an SF tech nerd (Dario Amodei type), a young millennial Etsy/Pinterest stationery designer who grows into owning her own letterpress shop (Swell Press type), and a grumpy old offset pressman who cares about production accuracy and risk reduction (registration, foil/deboss fidelity, color, clean guillotine cuts). Images should be production-feasible, educational, emotional, restrained and sophisticated.

## Chargeback and legal posture

- [stated] Clickwrap (required checkbox plus a logged acceptance record: user, timestamp, IP, user agent, ToS version, cart snapshot) is significantly stronger than browsewrap for card network disputes
- [stated] An approved digital proof is the strongest evidence for "not as described" chargebacks — not ToS alone
- [stated] Reprint as sole and exclusive first remedy (UCC §2-719); language in ToS Sections 8 and 9
- [stated] Acceptance-row insertion failure must never block a paying customer — log loudly, checkout proceeds
- [stated] On refund/chargeback cases, salvaging the customer relationship (call, apologize, proof and schedule the reprint so they drop the chargeback) is a top priority unless the project has gone completely sour
- [stated] Wants an agent that, once a chargeback occurs, gathers evidence (comms, proofs, production, shipping/tracking, photos) for Stripe/bank defense; open to beefing up ToS and refund policy
- [stated] Policy: Print Peppermint does not guarantee in-hand dates — only estimates; a late arrival is not grounds for a full refund, and site copy promising that must be removed
- [stated] Card edge thickness in renders must be physically accurate: a 32pt card measures 0.76 mm; duplex = exactly two layers (e.g. one black + one white, or one gold) of about 0.4 mm each, never a fat multi-layer slab; stacks of cards are fine only if each card shows a visible gap/slit so it reads as a stack, not one block
- [stated] (26 Oct 2026) Renders must never show 3D objects protruding off a card; emboss/deboss (even multi-level) is subtle in real life, never dramatic and never looking like cast metal
- [stated] Images must never be lazily made: Higgsfield prompting should be thorough, accurate and on brand, with the goal that no expert photographer, designer or customer could tell an image is AI-generated; dislikes unexplained warm/yellow casts and generic stock-looking shots (e.g. hands with a loupe)
- [stated] (24 Oct 2026) Most of printpeppermint.com's traffic is Monday–Friday; he allowed a one-time weekend override of the 06:00–12:00 UTC Lovable code window ("temporarily, not permanently")
