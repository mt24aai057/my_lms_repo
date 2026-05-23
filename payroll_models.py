from sqlalchemy import Column, Integer, String
from payroll_database import PayrollBase

class EmployeePayroll(PayrollBase):
    __tablename__ = "employee_payroll_data"

    SNO = Column(Integer, primary_key=True, index=True)
    Emp_ID = Column(Integer, index=True)
    Employee_Name = Column(String)
    Fathers_Name = Column(String)
    Manager_id = Column(Integer, index=True)

    Department = Column(String)
    Designation = Column(String)

    Pay_Days = Column(Integer)
    Present_Days = Column(Integer)

    BASIC = Column(String)
    HRA = Column(String)
    CONVEYANCE = Column(String)
    CCA = Column(String)
    OTHER_EARN = Column(String)
    PHLISAMT = Column(String)
    R_F_PHEC = Column(String)
    NS_ALLOW = Column(String)
    SPL_ALLOW = Column(String)
    EXTRA_DUTY = Column(String)
    ARREARS = Column(String)

    Total_Earning = Column(String)

    PF = Column(String)
    ESI = Column(String)
    PT = Column(String)
    TDS = Column(String)
    MOBILE_DED = Column(String)
    PEHC_DED = Column(String)
    OTHER_DED = Column(String)

    Total_Dedn = Column(String)
    Net_Amount = Column(String)