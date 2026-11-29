# Standing override, 6 Oct 2026: least privilege and light portals (Austin)

**Source:** Austin, in the Handy portal incident chat, after the /vendor page broke under ~750 orders.

## Rules
1. **People see what's appropriate for their role, not everything.**
   - External partners see the orders and jobs routed to them.
   - Customers see only their own.
2. **Staff keep team-wide access, within reason.** Admins, designers, Francis and Bailey are *not* limited to orders assigned to them. Austin: work hops between people, and Francis needs to be able to send a designer to another job.

   For staff, apply "relevant by default": screens load the person's active and relevant slice first (mine, needs me, active, recent), and the rest is one filter or search away.
3. **Design for slow connections and slow computers.** Several team members have unstable internet and less powerful machines. Every portal should be snappy:
   - server-side pagination;
   - no "load everything then filter";
   - no unbounded ID lists in requests;
   - no silent 1000-row truncation.

   Treat this as a standing development rule for every Lovable job.
4. **Never block Handy from what they need.** Austin, 6 Oct:
   - **Routing:** Handy Bindery receives almost every order. Everything produced overseas (Hank, CLF, Vigor and the rest) lands at Handy, which unboxes it, reboxes it, relabels it and ships it to the end client. The only exceptions are **blind-shipped jobs**, produced and shipped directly by US trade printers (4over, and others later; in practice the Quick Ship items).
   - **Default and exceptions:** Handy is the default destination; blind-ship is the exception.
   - **Why we limit Handy at all:** for tidiness, speed and bandwidth, not distrust. "I trust Handy pretty well … we don't have to be super anal about locking them out." Over-locking is the bigger risk.
   - **What Handy needs:** ship-to details, specs, NDA / shipping-method flags and deadlines.
   - **What Handy doesn't need:** prices, totals, costs or margins.
   - **Customer contact:** occasionally Handy must contact a customer by email or phone, so keep name + email (+ ship-to phone).
5. **Production vendors** (Hank, CLF, Vigor, 4over): move them to "see what's routed to them" only after a dry-run report shows nothing they need disappears.

## How it's being applied
- **IN-SWEEP-1** (`umsg_01m48v9wmpe089p3whad8772j8`): app-wide audit and fix of unbounded `.in()` lists, silent truncation and unpaginated lists.
- **SCOPE-1** (`umsg_01m48va5nqew39knazs575sfy9`): an assigned-only + safety-net model. **Superseded** by SCOPE-1b.
- **SCOPE-1b** (`umsg_01m48vrbwqee5atk63nyragc20`):
  - Handy is the default: active orders plus shipped in the last 60 days, excluding quick-ship-only and `ships_direct` (blind-ship) vendors.
  - Auto-assign to Handy when an order enters production, plus a backfill.
  - Exceptions view in admin.
  - No price fields for fulfillment.
  - NDA / shipping-method flag shown clearly.
  - Gate: zero active or recent orders disappear.

## Parked idea (Austin, 6 Oct)
"Message the customer" from the Handy portal, relayed to the customer's email from a Peppermint shipping address, so Handy never needs the customer's raw contact details. Not started.
