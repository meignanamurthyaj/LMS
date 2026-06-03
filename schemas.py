from pydantic import BaseModel, EmailStr
from datetime import date


class Create_Employee(BaseModel):
    Employee_ID: int
    Employee_Name: str
    Email: EmailStr
    Department: str
    Joining_Date: date


class Create_Leave(BaseModel):
    Employee_ID: int
    Leave_Type: str
    Start_Date: date
    End_Date: date
    Reason: str


class Employee_Response(Create_Employee):
    class Config:
        from_attributes = True


class Leave_Response(Create_Leave):
    Leave_ID: int
    Status: str

    class Config:
        from_attributes = True