from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# MySQL Payroll DB
PAYROLL_DATABASE_URL = (
    "mysql+pymysql://root:admin@localhost:3306/Dev"
)

# MySQL Engine
payroll_engine = create_engine(
    PAYROLL_DATABASE_URL,
    pool_pre_ping=True
)

# Payroll Session
PayrollSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=payroll_engine
)

# Payroll Base
PayrollBase = declarative_base()

# Payroll DB Dependency
def get_payroll_db():
    db = PayrollSessionLocal()
    try:
        yield db
    finally:
        db.close()