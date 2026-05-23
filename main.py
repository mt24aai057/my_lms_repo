from fastapi import FastAPI
from database import engine, Base
from payroll_database import PayrollBase, payroll_engine
from routers import employee, manager, payroll

# Create all DB tables on startup
Base.metadata.create_all(bind=engine)
# MySQL payroll tables
PayrollBase.metadata.create_all(bind=payroll_engine)

app = FastAPI(
    title="Leave Management API",
    description="Employee Leave Application & Manager Approval System",
    version="1.0.0"
)

# Include routers
app.include_router(employee.router)
app.include_router(manager.router)
app.include_router(payroll.router)
@app.get("/")
def root():
    return {"message": "Leave Management & Payroll APIs are running!"}