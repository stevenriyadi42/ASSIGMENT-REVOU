INSERT INTO users (name, email) VALUES
('Budi', 'budi@gmail.com'),
('Andi', 'andi@gmail.com'),
('Citra', 'citra@gmail.com'),
('Dewi Anggraini', 'dewi@gmail.com'),
('Eko Prasetyo', 'eko@gmail.com'),
('Fajar Ramadhan', 'fajar@gmail.com'),
('Gita', 'gita@gmail.com'),
('Hendra Saputra', 'hendra@gmail.com'),
('Indah', 'indah@gmail.com'),
('Sakti', 'sakti@gmail.com');

INSERT INTO orders (user_id, total, status) VALUES
(1, 450000, 'paid'),
(2, 150000, DEFAULT),
(3, 250000, 'paid'),
(1, 635000, DEFAULT),
(10, 70000, DEFAULT),
(6, 240000, 'paid'),
(1, 1200000, 'paid'),
(8, 85000, DEFAULT),
(2, 175000, 'paid'),
(3, 650000, 'paid');

INSERT INTO categories (name) VALUES
('Electronics'),
('Fashion'),
('Food'),
('Sports'),
('Home & Living'),
('Beauty'),
('Books'),
('Toys'),
('Automotive');

INSERT INTO products (seller_id, categories_id, name, price, stock) VALUES
(1, 1, 'Mechanical Keyboard', 450000, 25),
(2, 1, 'Wireless Mouse', 150000, 40),
(3, 2, 'Casual T-Shirt', 120000, 50),
(1, 9, 'Wheels', 550000, 15),
(5, 3, 'Chocolate Cookies', 35000, 100),
(6, 9, 'Oil', 250000, 20),
(1, 5, 'Office Chair', 1200000, 10),
(4, 6, 'Facial Cleanser', 85000, 35),
(9, 7, 'Game of Thrones', 175000, 30);

INSERT INTO order_items(order_id, product_id, quantity, unit_price) VALUES
(1, 1, 1, 450000),
(2, 2, 1, 150000),
(6, 3, 2, 120000),
(4, 4, 1, 550000),
(5, 5, 2, 35000),
(3, 1, 1, 250000),
(7, 7, 1, 1200000),
(4, 8, 1, 85000),
(9, 9, 1, 175000)
