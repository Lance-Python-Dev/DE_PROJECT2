import sqlite3

#connect to DB(file-based)
conn = sqlite3.connect("store.db")
cur = conn.cursor()

#Create tables
cur.execute("""CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY,
        name TEXT,
        email TEXT UNIQUE
    )""")
cur.execute("""CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY,
        name TEXT,
        price REAL
    )""")
cur.execute("""CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        product_id INTEGER,
        quantity INTEGER,
        order_date TEXT,
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
        FOREIGN KEY (product_id) REFERENCES products(product_id)
    )""")

#insert sample data 
cur.executemany("INSERT OR IGNORE INTO customers (customer_id, name, email) VALUES (?, ?, ?)", [
    (1, 'Alice Smith', 'alicesmith@gmail.com'),
    (2, 'Bob Johnson', 'bobjohnson@gmail.com')
])
cur.executemany("INSERT OR IGNORE INTO products (product_id, name, price) VALUES (?, ?, ?)", [
    (1, 'Laptop', 999.99),
    (2, 'Smartphone', 499.99),
    (3, 'Tablet', 299.99)
])
cur.executemany("INSERT OR IGNORE INTO orders VALUES (?, ?, ?, ?, ?)", [
    (1, 1, 1, 1, '2023-10-01'),
    (2, 2, 2, 2, '2023-10-02')
])

#commit changes 
conn.commit()

#queries 
print("\nAll Customers:")
for row in cur.execute("SELECT * FROM customers"):
    print(row)

    print("\nJoin customers + orders + products:")
    for row in cur.execute("""SELECT c.name, p.name, o.quantity, (o.quantity * p.price) AS total
        FROM orders o
        JOIN customers c ON o.customer_id = c.customer_id
        JOIN products p ON o.product_id = p.product_id"""):
        print(row)

#close connection
conn.close()

print("Database operations completed.")
