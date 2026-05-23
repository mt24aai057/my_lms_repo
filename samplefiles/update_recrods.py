from sqlalchemy import create_engine, text

DATABASE_URL = "sqlite:///../leave_management.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Update the employee record
with engine.connect() as conn:
    # Option 1: Update manager_id (if you only want to update manager_id)
    # query = text("""
    #     UPDATE employees
    #     SET manager_id = 2
    #     WHERE id = 4
    # """)
    # result = conn.execute(query)
    # conn.commit()
    # print(f"Updated manager_id: {result.rowcount} row(s) affected")

    # Option 2: If you also need to change the ID from 4 to 116
    # Note: This requires updating foreign key references too
    query_update_id = text("""
        UPDATE employees 
        SET id = 116, manager_id = 2 
        WHERE id = 4
    """)
    result = conn.execute(query_update_id)
    conn.commit()
    print(f"Updated ID and manager_id: {result.rowcount} row(s) affected")

    # Verify the update
    verify = text("SELECT * FROM employees WHERE id = 116")
    result = conn.execute(verify)
    rows = result.fetchall()
    for row in rows:
        print(f"Updated record: {row}")