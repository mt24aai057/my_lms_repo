from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import LeaveRequest, Manager, LeaveStatus
from schemas import LeaveApproveRequest, LeaveOut, ManagerCreate, ManagerOut
from typing import List
import datetime

router = APIRouter(prefix="/manager", tags=["Manager"])

# Register a manager
@router.post("/register", response_model=ManagerOut)
def register_manager(mgr: ManagerCreate, db: Session = Depends(get_db)):
    existing = db.query(Manager).filter(Manager.email == mgr.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    new_mgr = Manager(**mgr.dict())
    db.add(new_mgr)
    db.commit()
    db.refresh(new_mgr)
    return new_mgr

# Get all PENDING leave requests for manager's team
@router.get("/{manager_id}/pending-leaves", response_model=List[LeaveOut])
def get_pending_leaves(manager_id: int, db: Session = Depends(get_db)):
    manager = db.query(Manager).filter(Manager.id == manager_id).first()
    if not manager:
        raise HTTPException(status_code=404, detail="Manager not found")

    # Get all pending leaves from employees under this manager
    pending = (
        db.query(LeaveRequest)
        .join(LeaveRequest.employee)
        .filter(
            LeaveRequest.employee.has(manager_id=manager_id),
            LeaveRequest.status == LeaveStatus.PENDING
        )
        .all()
    )
    return pending

# Approve or Reject a leave
@router.put("/leave/{leave_id}/action", response_model=LeaveOut)
def approve_leave(leave_id: int, action: LeaveApproveRequest, manager_id: int, db: Session = Depends(get_db)):
    leave = db.query(LeaveRequest).filter(LeaveRequest.id == leave_id).first()
    if not leave:
        raise HTTPException(status_code=404, detail="Leave request not found")

    if leave.status != LeaveStatus.PENDING:
        raise HTTPException(status_code=400, detail=f"Leave is already {leave.status}")

    manager = db.query(Manager).filter(Manager.id == manager_id).first()
    if not manager:
        raise HTTPException(status_code=404, detail="Manager not found")

    leave.status = action.status
    leave.reviewed_at = datetime.datetime.utcnow()
    leave.reviewed_by = manager_id
    db.commit()
    db.refresh(leave)
    return leave

# Get all leaves (all statuses) for manager's team
@router.get("/{manager_id}/all-leaves", response_model=List[LeaveOut])
def get_all_team_leaves(manager_id: int, db: Session = Depends(get_db)):
    manager = db.query(Manager).filter(Manager.id == manager_id).first()
    if not manager:
        raise HTTPException(status_code=404, detail="Manager not found")

    all_leaves = (
        db.query(LeaveRequest)
        .join(LeaveRequest.employee)
        .filter(LeaveRequest.employee.has(manager_id=manager_id))
        .all()
    )
    return all_leaves