from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime
from models import LeaveStatus

# Employee Schemas
class EmployeeCreate(BaseModel):
    name: str
    email: str
    department: str
    manager_id: Optional[int] = None

class EmployeeOut(BaseModel):
    id: int
    name: str
    email: str
    department: str
    manager_id: Optional[int]

    class Config:
        from_attributes = True

# Manager Schemas
class ManagerCreate(BaseModel):
    name: str
    email: str

class ManagerOut(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True

# Leave Request Schemas
class LeaveApplyRequest(BaseModel):
    employee_id: int
    leave_type: str        # Sick / Casual / Annual
    start_date: date
    end_date: date
    reason: Optional[str] = None

class LeaveApproveRequest(BaseModel):
    status: LeaveStatus    # APPROVED or REJECTED

class LeaveOut(BaseModel):
    id: int
    employee_id: int
    leave_type: str
    start_date: date
    end_date: date
    reason: Optional[str]
    status: LeaveStatus
    applied_at: datetime
    reviewed_at: Optional[datetime]
    reviewed_by: Optional[int]

    class Config:
        from_attributes = True


class PayrollOut(BaseModel):
    Emp_ID: int
    Employee_Name: str
    Fathers_Name: str | None = None
    Manager_id: int | None = None

    Department: str | None = None
    Designation: str | None = None

    Pay_Days: float | None = None
    Present_Days: float | None = None

    BASIC: str | None = None
    HRA: str | None = None
    CONVEYANCE: Optional[float] = None
    CCA: str | None = None
    OTHER_EARN: str | None = None
    PHLISAMT: str | None = None
    R_F_PHEC: Optional[float] = None
    NS_ALLOW: str | None = None
    SPL_ALLOW: str | None = None
    EXTRA_DUTY: str | None = None
    ARREARS: str | None = None

    Total_Earning: str | None = None

    PF: Optional[float] = None
    ESI: Optional[float] = None
    PT: Optional[float] = None
    TDS: str | None = None
    MOBILE_DED: str | None = None
    PEHC_DED: Optional[float] = None
    OTHER_DED: str | None = None

    Total_Dedn: str | None = None
    Net_Amount: str | None = None

    class Config:
        from_attributes = True