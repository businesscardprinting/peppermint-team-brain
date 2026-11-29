# Root cause · vendor printed a superseded file version (PP-2026-0906, Gariffo) · 23 Nov 2026

Asked by Austin (chat, 23 Nov): why did the printed cards match old files and not the approved proof v4? Is it the prepress / vector engine handover?

## Short answer
The vector and prepress side built the right files every time. The failure is in **release control**:
- we handed the vendor a package before the art was final;
- we kept changing the art after he had it;
- we never got proof of which package he actually printed.

## Timeline (UTC)
- **25 Oct 18:16** Roberto approves proof v2 (gold back).
- **25 Oct 20:33** Package v1 published + Hank assigned. **Package v1 carried the superseded SILVER back (BACK v01).** The production message attached the right BACK v02, but the package (zip `PR_print-ready_v01`) held v01. Two sources of truth.
- **26 Oct 14:16** Review Desk catches it. Package v2 published (FRONT v01 + BACK v02), and we message Hank "print ONLY these two".
- **27 Oct 04:56** Hank clicks "Got it" (assignment level, no file read-back). **07:11:** we ask him to ship by 30/31 Oct for the 12 Nov conference: rush pressure.
- **28 Oct 07:57** Package v3 (Illustrator-safe re-export, same art).
- **31 Oct 19:06** Roberto finds the text too small → HOLD sent: "if already printed, tell us today". **No reply, ever.** Proof v3.
- **2 Nov** Review Desk: "Hank already acked the v01 package 27 Oct". This was flagged, but no confirmation was obtained.
- **3 Nov 19:24** Roberto approves v4 (phone line added). **4 Nov 08:00:** GO with FRONT v04. **No reply.**
- **19 Nov** Cards arrive. Front without the phone line, silver back = **package v1 files** (FRONT v01 + BACK v01).

## Root causes
1. **Packaging error at first release.** Package v1 was assembled with the superseded back file. The production message and the package disagreed.
2. **Supersede ≠ recall.** A newer package doesn't take the old one out of the vendor's hands. Downloaded zips stay live.
3. **Assignment-level ack only.** "Got it" never says which package or files. `production_package_acks` has 1 row ever across 483 packages.
4. **HOLD/GO with no required answer.** "Vendor hasn't read back" went to mayday on 28 Oct, and nobody got Hank on WhatsApp.
5. **Released to production while still proofing.** Rush pressure plus art changes after release (v2 → v3 → v4).
6. **No pre-ship check.** Nothing compares a printed sample to the approved proof before shipping.

## Fault
Mostly ours: the wrong package at release, and reopening the art after release. Hank shares part of it: he ignored a written HOLD that asked "if printed, tell us". **Treat it as a free reprint at our cost.** Raise the HOLD silence with Hank.

## Pattern (not a one-off)
In the last 60 days, **25+ orders had a newer package published after the vendor's ack**. Still open (production) and worth a read-back:
- PP-2026-1170, 0937, 1032, 0788, 0886, 0864, 0909, 0879, 0832.

Also **PP-2026-0872 (Unkanivali reprint case)** follows the same shape: ack 27 Oct, package v3 on 9 Nov.

## Prevention
- **Rule, effective now:** after a package is released, any art change = a written STOP to the vendor plus a read-back reply ("not printed / printed") before the new files go. There is no GO without a read-back of the file names. Francis chases on WhatsApp at 12 h.
- **Build, VERSION-LOCK-1** (Lovable `umsg_01m84xxhxje99vx6z7w95wd0yv`, build only, behind flag `version_lock_live`):
  - package-level Got it with file read-back;
  - supersede → recall state + stale downloads hidden;
  - HOLD/GO response buttons with 12/24 h alarms;
  - a ship gate requiring "printed from package vN = latest";
  - a pre-ship photo (on for Hank);
  - a backfill report of at-risk open orders.

## Status
- Shipped: this RCA; VERSION-LOCK-1 sent to Lovable.
- Pending: the Lovable result + backfill list; Austin publishes; Hank read-back on the open orders; Roberto's reprint.
