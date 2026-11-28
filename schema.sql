CREATE TABLE IF NOT EXISTS users (
        id  SERIAL PRIMARY KEY, 
        name VARCHAR(100) NOT NULL,
        email VARCHAR(225) NOT NULL UNIQUE,
        created_at TIMESTAMPTZ DEFAULT now()
) 