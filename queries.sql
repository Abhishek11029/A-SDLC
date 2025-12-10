-- top 10 customers by lifetime revenue in last 365 days (completed orders)
WITH recent_orders AS (
    SELECT o.order_id,
           o.customer_id,
           o.order_date,
           o.total_amount
    FROM orders o
    WHERE o.status = 'completed'
      AND date(o.order_date) >= date('now','-365 days')
),
order_summaries AS (
    SELECT ro.customer_id,
           COUNT(DISTINCT ro.order_id) AS orders_count,
           SUM(oi.quantity) AS total_items,
           SUM(oi.total_price) AS items_revenue,
           SUM(ro.total_amount) AS total_revenue
    FROM recent_orders ro
    JOIN order_items oi ON oi.order_id = ro.order_id
    GROUP BY ro.customer_id
)
SELECT c.customer_id,
       c.first_name,
       c.last_name,
       c.email,
       os.orders_count,
       os.total_items,
       ROUND(os.total_revenue, 2) AS total_revenue,
       ROUND(CASE WHEN os.orders_count = 0 THEN 0 ELSE os.total_revenue * 1.0 / os.orders_count END, 2) AS avg_order_value
FROM order_summaries os
JOIN customers c ON c.customer_id = os.customer_id
ORDER BY os.total_revenue DESC
LIMIT 10;

