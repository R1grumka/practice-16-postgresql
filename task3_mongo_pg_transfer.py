import psycopg
from pymongo import MongoClient
from datetime import datetime

pg_conn = psycopg.connect(
    host="localhost", port=5432, dbname="mydb",
    user="myuser", password="mypassword"
)

mongo_client = MongoClient("mongodb://myuser:mypassword@localhost:27017/")
mongo_db = mongo_client["mydb"]
mongo_col = mongo_db["users_mongo"]

def mongo_to_pg():
    docs = list(mongo_col.find())
    if not docs:
        print("MongoDB collection is empty, skip.")
        return

    with pg_conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users_from_mongo (
                id SERIAL PRIMARY KEY,
                name TEXT,
                email TEXT,
                created_at TIMESTAMP
            )
        """)
        for doc in docs:
            cur.execute(
                "INSERT INTO users_from_mongo (name, email, created_at) VALUES (%s, %s, %s)",
                (doc.get("name"), doc.get("email"), doc.get("created_at"))
            )
        pg_conn.commit()
    print(f"MongoDB -> PostgreSQL: inserted {len(docs)} rows")

def pg_to_mongo():
    with pg_conn.cursor() as cur:
        cur.execute("SELECT id, name, email, created_at FROM users")
        rows = cur.fetchall()

    if not rows:
        print("PostgreSQL users table is empty, skip.")
        return

    docs = []
    for row in rows:
        docs.append({
            "pg_id": row[0],
            "name": row[1],
            "email": row[2],
            "created_at": row[3]
        })
    mongo_col.insert_many(docs)
    print(f"PostgreSQL -> MongoDB: inserted {len(docs)} documents")

if __name__ == "__main__":
    if mongo_col.count_documents({}) == 0:
        mongo_col.insert_many([
            {"name": "MongoUser1", "email": "m1@example.com", "created_at": datetime.now()},
            {"name": "MongoUser2", "email": "m2@example.com", "created_at": datetime.now()},
        ])
        print("Seeded MongoDB with test data.")

    mongo_to_pg()
    pg_to_mongo()

    mongo_client.close()
    pg_conn.close()
