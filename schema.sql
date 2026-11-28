CREATE TABLE IF NOT EXISTS users (
        id  SERIAL PRIMARY KEY, 
        name VARCHAR(100) NOT NULL,
        email VARCHAR(225) NOT NULL UNIQUE,
        created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS orders (
        id SERIAL PRIMARY KEY,
        user_id  INTEGER REFERENCES users(id) ON DELETE CASCADE,
        total INTEGER NOT NULL,
        status VARCHAR(20) DEFAULT 'pending',
        ordered_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS categories (
        id SERIAL PRIMARY KEY,
        name varchar(100) NOT NULL,
      	created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS products (
        id SERIAL PRIMARY KEY,
        seller_id INTEGER NOT NULL REFERENCES users(id),
		categories_id INTEGER NOT NULL REFERENCES categories(id) ON UPDATE CASCADE,
        name VARCHAR(100) NOT NULL,
        price NUMERIC NOT NULL,
        stock INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS order_items (
        id SERIAL PRIMARY KEY,
        order_id INTEGER NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
	product_id INTEGER NOT NULL REFERENCES products(id) ON DELETE CASCADE,
        quantity INTEGER NOT NULL,
	unit_price NUMERIC NOT NULL
)
