# Override · 25 Nov 2026 · No stale tasks; every person's list includes their deals to close

Source: Austin, Cowork chat 25 Nov. Wins over older Today-board, Taskmaster and dashboard playbooks.

## Rules
1. **No stale tasks.** Before any item goes on anyone's list (admin Today board, Taskmaster email, Claude dashboard), check the live order/quote:
   - Shipped, delivered, cancelled or refunded orders: no proof/design/nudge tasks.
   - Converted, lost or archived quotes: no "close" tasks.
   - Decisions made on calls or in chat (cancel, refund, "it shipped") count as facts. Whoever hears one records it on the order the same day: an internal note starting CANCELLED / REFUNDED / SHIPPED / CLOSED, plus the shipment or refund record.
2. **Examples that triggered this:**
   - Peter @ IRIS PP-1097 shipped 24 Nov, but the order still said "proofing", so Aurora got "post proof v1".
   - Jeremy @ UNKANIVALI PP-0872: remake cancelled + refunded on a call, but Aurora still got "did v4 go up?".
3. **Deals on every list.** Each person's daily list carries a "Your open quotes: follow up and close into orders" item, not just design and ops tasks.
   - Owner = `quote_requests.assigned_to`, else the last staff member who wrote to the customer.
   - Customers who wrote last come first.
   - Bailey (and Austin) also get their recent calls that have no quote or order yet.
4. **One source of truth.** The admin Today board is the master. The Claude Today page is a view of it. Ticks belong on the admin board.

## Build
- Lovable TODAY-FRESH-2 (umsg_01m88syphqfsgsedb9r5bz7e90, 25 Nov, build only):
  - ref normalisation;
  - auto-close rules;
  - `order.record_shipment` / `order.record_cancellation` agent actions;
  - daily deals item + `assigned_to` backfill;
  - investigate why cowork-austin portal posts showed emailed:false.
- Until it ships: Cowork adds the deals items by SQL (source 'taskmaster', item_key `deals:YYYYMMDD:<person>`) and closes stale rows with a done_note.
