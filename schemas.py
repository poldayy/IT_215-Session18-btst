from pydantic import BaseModel

class StudentCreate(BaseModel):
    student_code: str
    full_name: str
    email: str


class WorkshopCreate(BaseModel):
    title: str
    description: str
    maximum_participants: int


class RegistrationCreate(BaseModel):
    student_id: int
    workshop_id: int