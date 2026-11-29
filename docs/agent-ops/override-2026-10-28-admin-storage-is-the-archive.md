# Override 2026-10-28: the admin is the archive of every file sent to production

Source: Austin, Cowork, 28 Oct 2026 ~07:35 UTC, on the Hank file fixes (0766 / 0853 / 0906):
> "We should always have a record by uploading to storage the final files that were used and that were sent to production. This should be our cleanest archive long term, not having all of our files spread out across our different apps and channels … The back side of the website is our final moment of truth."

Fold into `standing-overrides.md` on the next board run.

## Rule (all agents, Cowork chats and staff)
1. Every file that goes to a vendor is uploaded to that order's storage first. Then it is published in a print-files package and registered as the current version. This applies whether the file travels by email, WhatsApp, the vendor portal, 4over's upload page or anything else.
2. If it was emailed, the email carries the same files that sit in the published package. Never send a file the admin doesn't hold.
3. Hand-keyed vendors (4over): publish the package as an archive (`notify_vendor: false`) so the record exists even though the vendor never logs in.
4. When a file is replaced, the new version gets a new version number and a new package. Old packages stay as history; nothing is overwritten.
5. A Cowork chat that can't register a version (staff-only) uploads and publishes, then posts an internal note listing the exact storage paths. That leaves a staff member one click.
