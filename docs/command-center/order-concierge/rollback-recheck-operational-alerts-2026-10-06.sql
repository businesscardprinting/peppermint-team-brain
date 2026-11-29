-- ROLLBACK for the 2026-10-06 recheck_operational_alerts() patch (Cowork, Order Concierge v2).
-- Restores the pre-patch definition captured from production at ~14:50 UTC.
CREATE OR REPLACE FUNCTION public.recheck_operational_alerts()
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
DECLARE v_resolved int := 0; v_expired int := 0; n int;
BEGIN
  UPDATE operational_alerts a SET resolved_at = now(),
    details = coalesce(a.details, '{}') || jsonb_build_object('resolution', jsonb_build_object('by', 'system', 'at', now(),
      'reason', CASE WHEN o.id IS NULL OR o.deleted_at IS NOT NULL THEN 'order deleted'
                     WHEN o.archived_at IS NOT NULL THEN 'order archived'
                     WHEN o.status IN ('cancelled','canceled','refunded') THEN 'order ' || o.status
                     ELSE 'order shipped' END))
  FROM operational_alerts a2 LEFT JOIN orders o ON o.id = a2.subject_id
  WHERE a.id = a2.id AND a.resolved_at IS NULL AND a.dismissed_at IS NULL AND a.subject_type = 'order'
    AND (o.id IS NULL OR o.deleted_at IS NOT NULL OR o.archived_at IS NOT NULL
         OR o.status IN ('cancelled','canceled','refunded','shipped','partially_shipped','delivered','partially_delivered')
         OR public.dash_order_shipped(o.id));
  GET DIAGNOSTICS n = ROW_COUNT; v_resolved := v_resolved + n;

  UPDATE operational_alerts a SET resolved_at = now(),
    details = coalesce(a.details, '{}') || jsonb_build_object('resolution', jsonb_build_object('by', 'system', 'at', now(), 'reason',
      CASE a.alert_type
        WHEN 'concierge_ack_gate' THEN 'vendor acknowledged'
        WHEN 'concierge_pre_ship_qc' THEN 'vendor assigned'
        WHEN 'concierge_vendor_handoff' THEN 'production package published'
        WHEN 'concierge_guardrails' THEN 'proof posted and vendor assigned'
        WHEN 'concierge_deadline_intake' THEN 'in-hand date captured'
        WHEN 'concierge_reply_clock' THEN 'staff replied' END))
  WHERE a.resolved_at IS NULL AND a.dismissed_at IS NULL AND a.subject_type = 'order' AND (
       (a.alert_type = 'concierge_ack_gate'
          AND EXISTS (SELECT 1 FROM order_item_vendor_assignments v WHERE v.order_id = a.subject_id)
          AND NOT EXISTS (SELECT 1 FROM order_item_vendor_assignments v WHERE v.order_id = a.subject_id AND v.acknowledged_at IS NULL))
    OR (a.alert_type = 'concierge_pre_ship_qc'
          AND EXISTS (SELECT 1 FROM order_item_vendor_assignments v WHERE v.order_id = a.subject_id))
    OR (a.alert_type = 'concierge_vendor_handoff'
          AND EXISTS (SELECT 1 FROM production_packages pp WHERE pp.order_id = a.subject_id AND pp.status = 'published'))
    OR (a.alert_type = 'concierge_guardrails'
          AND EXISTS (SELECT 1 FROM proofs pr WHERE pr.order_id = a.subject_id)
          AND EXISTS (SELECT 1 FROM order_item_vendor_assignments v WHERE v.order_id = a.subject_id))
    OR (a.alert_type = 'concierge_deadline_intake'
          AND EXISTS (SELECT 1 FROM orders o WHERE o.id = a.subject_id
                        AND (o.in_hand_date IS NOT NULL OR coalesce(o.no_hard_date, false) OR o.ship_window_start IS NOT NULL)))
    OR (a.alert_type = 'concierge_reply_clock'
          AND EXISTS (SELECT 1 FROM order_messages m JOIN user_roles ur ON ur.user_id = m.sender_id
                        AND ur.role IN ('owner','admin','designer','order_processor')
                      WHERE m.order_id = a.subject_id AND NOT coalesce(m.is_internal, false) AND m.created_at > a.fired_at))
  );
  GET DIAGNOSTICS n = ROW_COUNT; v_resolved := v_resolved + n;

  UPDATE operational_alerts a SET resolved_at = now(),
    details = coalesce(a.details, '{}') || jsonb_build_object('resolution', jsonb_build_object('by', 'system', 'at', now(), 'reason', 'consultation booked'))
  WHERE a.resolved_at IS NULL AND a.dismissed_at IS NULL AND a.alert_type = 'consultation_booking_failed'
    AND EXISTS (SELECT 1 FROM consultations c WHERE lower(c.customer_email) = lower(a.details->'attempt'->>'customerEmail') AND c.created_at > a.fired_at);
  GET DIAGNOSTICS n = ROW_COUNT; v_resolved := v_resolved + n;

  UPDATE operational_alerts a SET resolved_at = now(),
    details = coalesce(a.details, '{}') || jsonb_build_object('resolution', jsonb_build_object('by', 'system', 'at', now(), 'reason', 'superseded by a newer alert'))
  WHERE a.resolved_at IS NULL AND a.dismissed_at IS NULL AND a.alert_type = 'pricing_coverage_stalled'
    AND EXISTS (SELECT 1 FROM operational_alerts b WHERE b.alert_type = a.alert_type AND b.fired_at > a.fired_at);
  GET DIAGNOSTICS n = ROW_COUNT; v_resolved := v_resolved + n;

  UPDATE operational_alerts a SET dismissed_at = now(),
    details = coalesce(a.details, '{}') || jsonb_build_object('resolution', jsonb_build_object('by', 'system', 'at', now(), 'reason', 'expired'))
  WHERE a.resolved_at IS NULL AND a.dismissed_at IS NULL AND a.fired_at < now() - interval '7 days'
    AND a.alert_type NOT IN ('concierge_ack_gate','concierge_pre_ship_qc','concierge_vendor_handoff',
                             'concierge_guardrails','concierge_deadline_intake','concierge_reply_clock');
  GET DIAGNOSTICS n = ROW_COUNT; v_expired := n;

  RETURN jsonb_build_object('resolved', v_resolved, 'expired', v_expired, 'at', now());
END $function$;
