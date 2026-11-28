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
