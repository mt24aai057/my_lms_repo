from sqlalchemy import create_engine, inspect, text

DATABASE_URL = "sqlite:///../leave_management.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

inspector = inspect(engine)

# Get all table names
tables = inspector.get_table_names()

print("Tables:", tables)

with engine.connect() as conn:

    for table in tables:
        print(f"\n===== TABLE: {table} =====")

        result = conn.execute(text(f"SELECT * FROM {table}"))

        rows = result.fetchall()

        for row in rows:
            print(row)