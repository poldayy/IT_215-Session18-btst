from fastapi import HTTPException
from models import Student, Workshop, Registration


def register_workshop(db, data):

    student = db.query(Student).filter(
        Student.id == data.student_id
    ).first()

    if not student:
        raise HTTPException(404, "Student not found")

    if student.status != "ACTIVE":
        raise HTTPException(400, "Student is inactive")


    workshop = db.query(Workshop).filter(
        Workshop.id == data.workshop_id
    ).first()

    if not workshop:
        raise HTTPException(404, "Workshop not found")

    if workshop.status != "OPEN":
        raise HTTPException(400, "Workshop is closed")


    duplicate = db.query(Registration).filter(
        Registration.student_id == data.student_id,
        Registration.workshop_id == data.workshop_id,
        Registration.status == "ACTIVE"
    ).first()

    if duplicate:
        raise HTTPException(400, "Already registered")


    total = db.query(Registration).filter(
        Registration.workshop_id == data.workshop_id,
        Registration.status == "ACTIVE"
    ).count()

    if total >= workshop.maximum_participants:
        raise HTTPException(400, "Workshop is full")


    registration = Registration(
        student_id=data.student_id,
        workshop_id=data.workshop_id
    )

    db.add(registration)
    db.commit()
    db.refresh(registration)

    return registration