# ASSIGNMENT REVOU

## 1. Clone Repository

```bash
git clone https://github.com/stevenriyadi42/ASSIGMENT-REVOU.git
cd ASSIGMENT-REVOU
```

## 2. Setup Database (pgAdmin 4)

1. Buka pgAdmin 4.
2. Connect ke PostgreSQL Server.
3. Klik kanan **Databases** → **Create** → **Database**.
4. Masukkan nama database: `revoshop_db`.
5. Klik **Save**.

## 3. Setup Tables

1. Pilih database `revoshop_db`.
2. Buka **Tools** → **Query Tool**.
3. Jalankan query dari `schema.sql` untuk membuat tabel:
   - `users`
   - `categories`
   - `products`
   - `orders`
   - `order_items`

## 4. Setup lanjutan

1. Jalankan query dari `seed.sql` menambahkan data ke dalam table
   - `users`
   - `categories`
   - `products`
   - `orders`
   - `order_items`

2. Jalankan query dari `queries.sql` untuk fungsi `join` dan `filter`


# ERD table for Revoshop_db
<img width="1706" height="1168" alt="ERD ASSIGNMENT REVOU" src="https://github.com/user-attachments/assets/9a51b465-091d-4993-bc3b-387e31f0e5fb" />
