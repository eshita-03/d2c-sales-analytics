-- name: monthly_sales
SELECT month, COUNT(DISTINCT order_id) AS orders,
       ROUND(SUM(price), 2) AS revenue,
       ROUND(SUM(price) / COUNT(DISTINCT order_id), 2) AS avg_order_value
FROM sales GROUP BY month ORDER BY month;

-- name: category_sales
SELECT category, COUNT(DISTINCT order_id) AS orders, ROUND(SUM(price), 2) AS revenue
FROM sales GROUP BY category ORDER BY revenue DESC;

-- name: state_sales
SELECT state, COUNT(DISTINCT order_id) AS orders, ROUND(SUM(price), 2) AS revenue
FROM sales GROUP BY state ORDER BY revenue DESC;

-- name: repeat_customers
SELECT CASE WHEN n = 1 THEN 'One-time' ELSE 'Repeat' END AS customer_type,
       COUNT(*) AS customers
FROM (SELECT customer_unique_id, COUNT(DISTINCT order_id) AS n
      FROM sales GROUP BY customer_unique_id)
GROUP BY customer_type;

-- name: delivery_vs_reviews
SELECT CASE WHEN o.late = 1 THEN 'Late' ELSE 'On time' END AS delivery,
       COUNT(*) AS orders, ROUND(AVG(r.score), 2) AS avg_review
FROM (SELECT DISTINCT order_id, late FROM sales WHERE late IS NOT NULL) o
JOIN (SELECT order_id, AVG(review_score) AS score FROM reviews GROUP BY order_id) r
  ON o.order_id = r.order_id
GROUP BY delivery;
