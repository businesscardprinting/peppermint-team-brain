-- ADMIN-SPEED live RLS changes (6 Oct 2026) — ROLLBACK to the originals
ALTER POLICY "zz_staff_view_all_orders" ON public.orders RENAME TO "Staff can view all orders";
ALTER POLICY "Staff can view all orders" ON public.orders USING (is_staff());
ALTER POLICY "zz_staff_view_all_order_items" ON public.order_items RENAME TO "Staff can view all order items";
ALTER POLICY "Staff can view all order items" ON public.order_items USING (is_staff());
ALTER POLICY "zz_staff_view_all_addresses" ON public.addresses RENAME TO "Staff can view all addresses";
ALTER POLICY "Staff can view all addresses" ON public.addresses USING (is_staff());
ALTER POLICY "Users can view own order items" ON public.order_items USING (order_id IN (SELECT orders.id FROM orders WHERE orders.user_id = auth.uid()));
ALTER POLICY "Admins can manage roles" ON public.user_roles USING (is_admin());
ALTER POLICY "Users can read own roles" ON public.user_roles USING (user_id = auth.uid());
ALTER POLICY "Staff can view own notifications" ON public.admin_notifications USING ((recipient_id = auth.uid()) AND is_staff() AND (hidden_reason IS NULL));
ALTER POLICY "Staff can update own notifications" ON public.admin_notifications USING ((recipient_id = auth.uid()) AND is_staff() AND (hidden_reason IS NULL));
-- DROP INDEX CONCURRENTLY public.admin_notifications_bell_idx;  (harmless to keep)
