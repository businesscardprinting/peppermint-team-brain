# Zendesk Archive — plan & status (2026-10-03) · ARCHIVED TO DRIVE

This doc was moved to Google Drive by the project housekeeper on 7 Oct 2026 (plan older than 3 days, red-band capacity rule). Nothing was lost.

- **Drive file:** `zendesk-archive__00-plan.md` · id `1eKkWMeyml4YDSzIs46YoyQJDGXC7koer` · folder "06 research, plans and status (closed)" (1Boo9rQYrEC-P6CISirqBri-AFtP-LS17) in "Peppermint Project Archive".
- **What it holds:** goal (get ~200k Zendesk tickets out, attach to customers/orders, then cancel Zendesk); API export route (~$0 software, attachments must be downloaded); cancel-vs-keep notes (don't downgrade, 30 days' notice, 90-day deletion window); join keys to the 15,736 legacy `SP-` orders (6-digit ticket refs in Shopify-era order items, Woo order IDs inside Zapier tickets, Drive CUSTOMER FILES job folders `{ticket} - {order #} - {customer}`); recommended ZD-1 tables + ingest worker and ZD-2 history tab + legacy reorder.
- **Open at archive time:** blocked on Austin: Zendesk subdomain + admin API token (or Composio connect), plan name + renewal date, which export/backup app was paid for and where it wrote, OK for a "Zendesk Archive" Shared Drive. Fix first: mail still reaches Zendesk (32 suspended-ticket alerts since 30 Sep). The legacy reorder pilot (`claude/reorders/legacy-reorder-pilot-00-status.md`) uses ZD-1/ZD-2 as its join keys.
- **Restore:** Google Drive `download_file_content` with the id above (base64), decode, and `project_write` it back to this path.
