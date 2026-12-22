import csv
import psycopg

conn = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="mydb",
    user="myuser",
    password="mypassword"
)

with conn.cursor() as cur:
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            name VARCHAR(50) NOT NULL,
            email VARCHAR(100) UNIQUE,
            created_at TIMESTAMP DEFAULT now()
        )
    """)
    cur.execute("""
        INSERT INTO users (name, email) VALUES
        ('Иван', 'ivan@example.com'),
        ('Алексей', 'alex@example.com')
        ON CONFLICT (email) DO NOTHING
    """)
    conn.commit()

    cur.execute("SELECT id, name, email, created_at FROM users ORDER BY id")
    rows = cur.fetchall()

with open("users_export.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "name", "email", "created_at"])
    writer.writerows(rows)

conn.close()
print("CSV exported: users_export.csv")
