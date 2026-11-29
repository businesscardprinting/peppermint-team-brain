# Override 19 Oct 2026 (Austin, Cowork): a customer message is not a change request

**Austin:** "He could just be making a comment… they kind of have to press a button, like 'Request Revisions,' so it's more clear… not this automatic assumption in the system that any time they write a message in there, it's a change request."

## Rule
1. A customer message on an order in proofing is just a message. It never changes the order status by itself.
2. Only the explicit **Request changes** action in the customer portal (or a staff/agent decision after reading the message) moves an order to `revision_requested`.
3. Agents reading a customer message during proofing classify it themselves:
   - **approval** ("approved", "go ahead with v3"): approve via `ops_approve_proof_on_behalf` with the customer's exact words as evidence
   - **change request**: start the next version
   - **question or comment**: answer it; the proof stays open for approval
4. Staff can always approve on the customer's behalf from:
   - the admin order page Proof card header
   - the Live Chat desk right rail
   Both use `StaffApproveProofDialog` and record the channel.

## Why
On PP-2026-0853 (Aaron Granoff), "Approved for v3 as I want it in foil with shine." flipped the order to `revision_requested` and locked him out of approving. Fixed in Lovable job PROOF-APPROVE-1 (send log 19 Oct). The order was approved the same day from his written words.
