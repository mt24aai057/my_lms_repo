from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Employee, LeaveRequest, Manager
from schemas import LeaveApplyRequest, LeaveOut, EmployeeCreate, EmployeeOut
from typing import List

router = APIRouter(prefix="/employee", tags=["Employee"])

# Register a new employee
@router.post("/register", response_model=EmployeeOut)
def register_employee(emp: EmployeeCreate, db: Session = Depends(get_db)):
    existing = db.query(Employee).filter(Employee.email == emp.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    new_emp = Employee(**emp.dict())
    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)
    return new_emp

# Apply for leave
@router.post("/apply-leave", response_model=LeaveOut)
def apply_leave(request: LeaveApplyRequest, db: Session = Depends(get_db)):
    employee = db.query(Employee).filter(Employee.id == request.employee_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    if request.end_date < request.start_date:
        raise HTTPException(status_code=400, detail="End date must be after start date")

    leave = LeaveRequest(**request.dict())
    db.add(leave)
    db.commit()
    db.refresh(leave)
    return leave

# Get all leaves for an employee
@router.get("/{employee_id}/leaves", response_model=List[LeaveOut])
def get_employee_leaves(employee_id: int, db: Session = Depends(get_db)):
    employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee.leaves

# Get all employees
@router.get("/all", response_model=List[EmployeeOut])
def get_all_employees(db: Session = Depends(get_db)):
    return db.query(Employee).all()