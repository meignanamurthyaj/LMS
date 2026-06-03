from sqlalchemy.orm import Session
import models
import schemas


def create_employee(db: Session, employee: schemas.Create_Employee):
    db_employee = models.Employee(**employee.model_dump())

    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)

    return db_employee


def get_employees(db: Session):
    return db.query(models.Employee).all()


def get_employee(db: Session, emp_id: int):
    return db.query(models.Employee).filter(
        models.Employee.Employee_ID == emp_id
    ).first()


def delete_employee(db: Session, emp_id: int):

    employee = get_employee(db, emp_id)

    if employee:
        db.delete(employee)
        db.commit()

    return employee


def apply_leave(db: Session, leave: schemas.Create_Leave):

    leave_request = models.LeaveRequest(
        **leave.model_dump()
    )

    db.add(leave_request)
    db.commit()
    db.refresh(leave_request)

    return leave_request


def get_leave_requests(db: Session):
    return db.query(models.LeaveRequest).all()


def approve_leave(db: Session, leave_id: int):

    leave = db.query(models.LeaveRequest).filter(
        models.LeaveRequest.Leave_ID == leave_id
    ).first()

    if leave:
        leave.Status = "Approved"
        db.commit()

    return leave


def reject_leave(db: Session, leave_id: int):

    leave = db.query(models.LeaveRequest).filter(
        models.LeaveRequest.Leave_ID == leave_id
    ).first()

    if leave:
        leave.Status = "Rejected"
        db.commit()

    return leave