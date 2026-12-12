SELECT u.name AS username, u.email AS email, p.name AS product_name, c.name AS categories, oi.quantity, p.price
FROM users u
JOIN products p 
ON u.id = p.seller_id

JOIN categories c
ON p.categories_id = c.id

JOIN order_items oi
ON p.id = oi.product_id
WHERE p.price > 200000 ORDER BY p.price DESC
LIMIT 3;

SELECT * FROM products WHERE stock > 20 ORDER BY price DESC 
LIMIT 3;
