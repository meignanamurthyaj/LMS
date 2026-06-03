from sqlalchemy import Column, Integer, String, Date, ForeignKey
from database import Base


class Employee(Base):
    __tablename__ = "Employee_Details"

    Employee_ID = Column(Integer, primary_key=True)
    Employee_Name = Column(String(100))
    Email = Column(String(100), unique=True)
    Department = Column(String(100))
    Joining_Date = Column(Date)


class LeaveRequest(Base):
    __tablename__ = "Leave_Request_Table"

    Leave_ID = Column(Integer, primary_key=True, index=True)
    Employee_ID = Column(Integer, ForeignKey("Employee_Details.Employee_ID"))

    Leave_Type = Column(String(50))
    Start_Date = Column(Date)
    End_Date = Column(Date)
    Reason = Column(String(500))
    Status = Column(String(20), default="Pending")


class Admin(Base):
    __tablename__ = "Admin"

    Admin_ID = Column(Integer, primary_key=True)
    Admin_Name = Column(String(100))
    Email = Column(String(100))