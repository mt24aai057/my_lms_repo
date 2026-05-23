from fastapi import APIRouter, Depends, Header, HTTPException, Query
from sqlalchemy.orm import Session
from payroll_database import get_payroll_db
from payroll_models import EmployeePayroll
from schemas import PayrollOut
from typing import List, Optional
from sqlalchemy import or_

router = APIRouter(
    prefix="/payroll",
    tags=["Payroll APIs"]
)

# =========================================================
# API 1
# Get employee payroll by Employee ID from Header
# OR by employee name
# =========================================================

@router.get("/employee", response_model=List[PayrollOut])
def get_employee_payroll(
    employee_id: Optional[int] = Header(default=None),
    employee_name: Optional[str] = Query(default=None),
    db: Session = Depends(get_payroll_db)
):

    query = db.query(EmployeePayroll)

    if employee_id:
        query = query.filter(EmployeePayroll.Emp_ID == employee_id)

    elif employee_name:
        query = query.filter(
            EmployeePayroll.Employee_Name.ilike(f"%{employee_name}%")
        )

    else:
        raise HTTPException(
            status_code=400,
            detail="Pass employee_id in header OR employee_name in query param"
        )

    result = query.all()

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Employee payroll data not found"
        )

    return result


# =========================================================
# API 2
# Get employees payroll under a manager
# Based on Manager ID or Manager Name
# =========================================================

@router.get("/manager/employees", response_model=List[PayrollOut])
def get_manager_employees_payroll(
    manager_id: Optional[int] = Query(default=None),
    manager_name: Optional[str] = Query(default=None),
    db: Session = Depends(get_payroll_db)
):

    query = db.query(EmployeePayroll)

    if manager_id:
        query = query.filter(
            EmployeePayroll.Manager_id == manager_id
        )

    elif manager_name:
        query = query.filter(
            EmployeePayroll.Employee_Name.ilike(f"%{manager_name}%")
        )

    else:
        raise HTTPException(
            status_code=400,
            detail="Pass manager_id OR manager_name"
        )

    result = query.all()

    if not result:
        raise HTTPException(
            status_code=404,
            detail="No employees found for this manager"
        )

    return result