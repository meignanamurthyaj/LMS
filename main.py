from fastapi import FastAPI, Depends, Request, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
import crud

from database import engine, SessionLocal

# Create Database Tables
models.Base.metadata.create_all(bind=engine)

# FastAPI App
app = FastAPI(title="Leave Management System")

# Templates
templates = Jinja2Templates(directory="templates")

# Static Files
app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# FRONTEND PAGES

@app.get("/")
def employee_registration_page(request: Request):
    return templates.TemplateResponse(
        request=request, 
        name="employee_registration.html"
    )

@app.get("/dashboard")
def employee_dashboard_page(request: Request):
    return templates.TemplateResponse(
        request=request, 
        name="employee_dashboard.html"
    )

@app.get("/leave_page")
def leave_application_page(request: Request):
    return templates.TemplateResponse(
        request=request, 
        name="leave_application.html"
    )

@app.get("/admin")
def admin_dashboard_page(request: Request):
    return templates.TemplateResponse(
        request=request, 
        name="admin_dashboard.html"
    )



# EMPLOYEE APIs


@app.post("/employee")
def add_employee(
    employee: schemas.Create_Employee,
    db: Session = Depends(get_db)
):
    return crud.create_employee(db, employee)


@app.get("/employees", response_model=List[schemas.Employee_Response])
def get_all_employees(
    db: Session = Depends(get_db)
):
    return crud.get_employees(db)


@app.get("/employee/{emp_id}")
def get_employee(
    emp_id: int,
    db: Session = Depends(get_db)
):
    employee = crud.get_employee(db, emp_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee Not Found"
        )

    return employee


@app.delete("/employee/{emp_id}")
def delete_employee(
    emp_id: int,
    db: Session = Depends(get_db)
):
    employee = crud.delete_employee(db, emp_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee Not Found"
        )

    return {
        "message": "Employee Deleted Successfully"
    }

# ==================================================
# LEAVE APIs
# ==================================================

@app.post("/leave")
def apply_leave(
    leave: schemas.Create_Leave,
    db: Session = Depends(get_db)
):
    return crud.apply_leave(db, leave)


@app.get("/leave_requests", response_model=List[schemas.Leave_Response])
def leave_requests(
    db: Session = Depends(get_db)
):
    return crud.get_leave_requests(db)


@app.put("/approve_leave/{leave_id}")
def approve_leave(
    leave_id: int,
    db: Session = Depends(get_db)
):
    leave = crud.approve_leave(db, leave_id)

    if leave is None:
        raise HTTPException(
            status_code=404,
            detail="Leave Request Not Found"
        )

    return {
        "message": "Leave Approved Successfully"
    }


@app.put("/reject_leave/{leave_id}")
def reject_leave(
    leave_id: int,
    db: Session = Depends(get_db)
):
    leave = crud.reject_leave(db, leave_id)

    if leave is None:
        raise HTTPException(
            status_code=404,
            detail="Leave Request Not Found"
        )

    return {
        "message": "Leave Rejected Successfully"
    }

# ==================================================
# DASHBOARD API
# ==================================================

@app.get("/dashboard_stats")
def dashboard_stats(
    db: Session = Depends(get_db)
):

    total_employees = len(
        crud.get_employees(db)
    )

    leave_requests = crud.get_leave_requests(db)

    total_leave_requests = len(
        leave_requests
    )

    approved = len(
        [x for x in leave_requests
         if x.Status == "Approved"]
    )

    rejected = len(
        [x for x in leave_requests
         if x.Status == "Rejected"]
    )

    pending = len(
        [x for x in leave_requests
         if x.Status == "Pending"]
    )

    return {
        "total_employees": total_employees,
        "total_leave_requests": total_leave_requests,
        "approved_leaves": approved,
        "rejected_leaves": rejected,
        "pending_leaves": pending
    }