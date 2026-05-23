import pymysql
from sqlalchemy import create_engine, text
try:
    connection = pymysql.connect(
        host="localhost",
        port=3306,
        user="root",
        password="admin",
        database="Dev"
    )

    print("✅ MySQL Connection Successful!")

    cursor = connection.cursor()

    cursor.execute("SELECT DATABASE();")

    db_name = cursor.fetchone()

    print("Connected Database:", db_name)

    connection.close()

except Exception as e:
    print("❌ Connection Failed")
    print("Error:", e)

DATABASE_URL = "mysql+pymysql://root:admin@localhost:3306/Dev"

engine = create_engine(DATABASE_URL)

with engine.connect() as conn:

    result = conn.execute(
        text("SHOW TABLES")
    )

    print("Tables:")

    for row in result:
        print(row)