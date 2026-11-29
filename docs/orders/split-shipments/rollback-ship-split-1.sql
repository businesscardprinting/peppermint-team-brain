-- Rollback for SHIP-SPLIT-1 migration (applied by Cowork 3 Nov 2026 ~17:35 UTC on Austin's go).
-- Function definitions captured live just before the apply. Run the whole file in one go.
DROP TRIGGER IF EXISTS trg_order_item_shipment_legacy ON public.order_items;
DROP TRIGGER IF EXISTS trg_shipment_items_after ON public.shipment_items;
DROP FUNCTION IF EXISTS public.order_add_shipment(uuid, text, text, text, text, date, date, uuid, jsonb, text);
DROP FUNCTION IF EXISTS public.order_update_shipment(uuid, jsonb, jsonb);
DROP FUNCTION IF EXISTS public.order_parcel_counts(uuid[]);
DROP FUNCTION IF EXISTS public._ship_split_set_items(uuid, uuid, jsonb);
DROP FUNCTION IF EXISTS public._ship_split_caller_ok();
DROP FUNCTION IF EXISTS public._order_item_shipment_legacy();
DROP FUNCTION IF EXISTS public._shipment_items_after();
DROP FUNCTION IF EXISTS public._shipment_items_sync_item(uuid);
DROP TABLE IF EXISTS public.shipment_items CASCADE;
DROP FUNCTION IF EXISTS public.order_item_coverage(uuid);
DROP FUNCTION IF EXISTS public._shipment_is_mine(uuid);
UPDATE public.order_items SET item_role = 'main' WHERE item_role = 'fee';
ALTER TABLE public.order_items DROP CONSTRAINT IF EXISTS order_items_item_role_check;
ALTER TABLE public.order_items ADD CONSTRAINT order_items_item_role_check CHECK (item_role = ANY (ARRAY['main','holdover','extra','sample']));

CREATE OR REPLACE FUNCTION public.order_shipment_state(p_order_id uuid)
 RETURNS text LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path TO 'public'
AS $function$
DECLARE
  v_shipped_at timestamptz; v_trk text;
  n_main int := 0; n_linked int := 0; n_covered int := 0;
  tracked_n int := 0; side_n int := 0; last_ship timestamptz; has_ev boolean := false;
BEGIN
  SELECT shipped_at, nullif(btrim(coalesce(tracking_number,'')),'') INTO v_shipped_at, v_trk
    FROM orders WHERE id = p_order_id;
  IF NOT FOUND THEN RETURN 'none'; END IF;
  SELECT count(*) FILTER (WHERE coalesce(item_role,'main') = 'main'),
         count(*) FILTER (WHERE coalesce(item_role,'main') = 'main' AND shipment_id IS NOT NULL)
    INTO n_main, n_linked FROM order_items WHERE order_id = p_order_id;
  SELECT count(*) INTO n_covered
    FROM order_items i JOIN shipments s ON s.id = i.shipment_id
   WHERE i.order_id = p_order_id AND coalesce(i.item_role,'main') = 'main'
     AND coalesce(s.label,'') !~* '(holdover|temp|sample)'
     AND (nullif(btrim(coalesce(s.tracking_number,'')),'') IS NOT NULL OR s.status IN ('shipped','in_transit','delivered'));
  SELECT count(*), max(coalesce(s.ship_date::timestamptz, s.created_at)) INTO tracked_n, last_ship
    FROM shipments s
   WHERE s.order_id = p_order_id AND coalesce(s.label,'') !~* '(holdover|temp|sample)'
     AND (nullif(btrim(coalesce(s.tracking_number,'')),'') IS NOT NULL OR s.status IN ('shipped','in_transit','delivered'))
     AND NOT (EXISTS (SELECT 1 FROM order_items i WHERE i.shipment_id = s.id)
              AND NOT EXISTS (SELECT 1 FROM order_items i WHERE i.shipment_id = s.id AND coalesce(i.item_role,'main') = 'main'));
  SELECT count(*) INTO side_n FROM shipments s
   WHERE s.order_id = p_order_id AND coalesce(s.label,'') ~* '(holdover|temp|sample)';
  has_ev := tracked_n > 0;
  IF v_trk IS NOT NULL OR (v_shipped_at IS NOT NULL AND NOT (tracked_n = 0 AND side_n > 0)) THEN
    has_ev := true;
    last_ship := greatest(last_ship, v_shipped_at);
  END IF;
  IF NOT has_ev THEN RETURN 'none'; END IF;
  IF last_ship IS NOT NULL AND (
       EXISTS (SELECT 1 FROM proofs p WHERE p.order_id = p_order_id AND p.created_at > last_ship)
    OR EXISTS (SELECT 1 FROM order_events e WHERE e.order_id = p_order_id AND e.created_at > last_ship
                 AND (e.event_type IN ('proof_uploaded','revision_requested')
                      OR (e.event_type = 'status_changed' AND coalesce(e.new_value, e.metadata->>'to', e.metadata->>'new_status') = 'revision_requested')))
  ) THEN
    RETURN 'partial_design';
  END IF;
  IF n_linked > 0 THEN
    RETURN CASE WHEN n_covered >= n_main THEN 'full' ELSE 'partial' END;
  END IF;
  RETURN CASE WHEN n_main <= 1 THEN 'full' ELSE 'partial' END;
END $function$;

CREATE OR REPLACE FUNCTION public.orders_tracking_ships_order()
 RETURNS trigger LANGUAGE plpgsql SECURITY DEFINER SET search_path TO 'public'
AS $function$
BEGIN
  IF nullif(btrim(coalesce(NEW.tracking_number,'')),'') IS NOT NULL
     AND nullif(btrim(coalesce(OLD.tracking_number,'')),'') IS NULL
     AND NEW.status = OLD.status THEN
    PERFORM public.auto_ship_order(NEW.id);
  END IF;
  RETURN NULL;
EXCEPTION WHEN OTHERS THEN
  RAISE WARNING 'orders_tracking_ships_order failed: %', SQLERRM;
  RETURN NULL;
END $function$;

CREATE OR REPLACE FUNCTION public.recompute_order_shipment_status(p_order_id uuid)
 RETURNS text LANGUAGE plpgsql SECURITY DEFINER SET search_path TO 'public'
AS $function$
DECLARE
  cur text; linked int; total_count int := 0; shipped_count int := 0; delivered_count int := 0;
  side_shipped int := 0; new_status text := NULL;
BEGIN
  IF p_order_id IS NULL THEN RETURN NULL; END IF;
  SELECT status INTO cur FROM orders WHERE id = p_order_id;
  IF cur IS NULL OR cur NOT IN ('production','shipped','partially_shipped','delivered','partially_delivered') THEN
    RETURN cur;
  END IF;
  SELECT COUNT(*) FILTER (WHERE shipment_id IS NOT NULL) INTO linked FROM order_items WHERE order_id = p_order_id;
  IF linked > 0 THEN
    SELECT COUNT(*),
           COUNT(*) FILTER (WHERE s.status IN ('shipped','in_transit','delivered')),
           COUNT(*) FILTER (WHERE s.status = 'delivered')
      INTO total_count, shipped_count, delivered_count
      FROM order_items i LEFT JOIN shipments s ON s.id = i.shipment_id
     WHERE i.order_id = p_order_id AND i.item_role = 'main';
    SELECT COUNT(*) INTO side_shipped
      FROM order_items i JOIN shipments s ON s.id = i.shipment_id
     WHERE i.order_id = p_order_id AND i.item_role <> 'main' AND s.status IN ('shipped','in_transit','delivered');
  ELSE
    SELECT COUNT(*),
           COUNT(*) FILTER (WHERE status IN ('shipped','in_transit','delivered')),
           COUNT(*) FILTER (WHERE status = 'delivered')
      INTO total_count, shipped_count, delivered_count
      FROM shipments WHERE order_id = p_order_id AND COALESCE(label,'') !~* '(holdover|temp|sample)';
    SELECT COUNT(*) INTO side_shipped
      FROM shipments WHERE order_id = p_order_id AND COALESCE(label,'') ~* '(holdover|temp|sample)'
       AND status IN ('shipped','in_transit','delivered');
  END IF;
  IF total_count > 0 AND delivered_count = total_count THEN new_status := 'delivered';
  ELSIF total_count > 0 AND shipped_count = total_count THEN new_status := 'shipped';
  ELSIF delivered_count > 0 THEN new_status := 'partially_delivered';
  ELSIF shipped_count > 0 THEN new_status := 'partially_shipped';
  ELSIF side_shipped > 0 THEN new_status := 'production';
  END IF;
  IF new_status IN ('shipped','delivered') AND NOT public.order_fully_shipped(p_order_id) THEN
    new_status := CASE WHEN new_status = 'delivered' THEN 'partially_delivered' ELSE 'partially_shipped' END;
  END IF;
  IF new_status IS NOT NULL AND new_status <> cur THEN
    PERFORM set_config('app.internal_order_write', 'on', true);
    UPDATE orders SET
      status = new_status,
      shipped_at = CASE WHEN new_status IN ('shipped','delivered') THEN COALESCE(shipped_at, now())
                        WHEN new_status = 'production' THEN NULL ELSE shipped_at END,
      delivered_at = CASE WHEN new_status = 'delivered' THEN now()
                          WHEN new_status = 'production' THEN NULL ELSE delivered_at END,
      updated_at = now()
    WHERE id = p_order_id;
    PERFORM set_config('app.internal_order_write', 'off', true);
    RETURN new_status;
  END IF;
  RETURN cur;
END;
$function$;

CREATE OR REPLACE FUNCTION public.shipments_tracking_ships_order()
 RETURNS trigger LANGUAGE plpgsql SECURITY DEFINER SET search_path TO 'public'
AS $function$
BEGIN
  IF nullif(btrim(coalesce(NEW.tracking_number,'')),'') IS NULL THEN RETURN NULL; END IF;
  IF TG_OP = 'UPDATE' AND nullif(btrim(coalesce(OLD.tracking_number,'')),'') IS NOT NULL THEN RETURN NULL; END IF;
  IF coalesce(NEW.label,'') ~* '(holdover|temp|sample)' THEN RETURN NULL; END IF;
  IF EXISTS (SELECT 1 FROM order_items i WHERE i.shipment_id = NEW.id)
     AND NOT EXISTS (SELECT 1 FROM order_items i WHERE i.shipment_id = NEW.id AND coalesce(i.item_role,'main') = 'main') THEN
    RETURN NULL;
  END IF;
  PERFORM public.auto_ship_order(NEW.order_id);
  RETURN NULL;
EXCEPTION WHEN OTHERS THEN
  RAISE WARNING 'shipments_tracking_ships_order failed: %', SQLERRM;
  RETURN NULL;
END $function$;
NOTIFY pgrst, 'reload schema';
