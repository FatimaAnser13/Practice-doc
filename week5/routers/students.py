from fastapi import APIRouter, HTTPException
from models import Student

router = APIRouter(prefix="/students")

students = [
    {"id": 1, "name": "Ali", "age": 22, "department": "CS"},
    {"id": 2, "name": "Sara", "age": 21, "department": "IT"}
    {"id": 3, "name": "Sofia", "age": 22, "department": "SE"}
]

# GET - All students
@router.get("/")
def get_students():
    return students


# GET - Student by ID
@router.get("/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(status_code=404, detail="Student not found")


# POST - Add student
@router.post("/")
def add_student(student: Student):
    new_student = student.model_dump()
    new_student["id"] = max(
        [s["id"] for s in students], default=0
    ) + 1

    students.append(new_student)
    return new_student


# PUT - Update student
@router.put("/{student_id}")
def update_student(student_id: int, updated_student: Student):
    for student in students:
        if student["id"] == student_id:
            student.update(updated_student.model_dump())
            return student

    raise HTTPException(status_code=404, detail="Student not found")


# DELETE - Delete student
@router.delete("/{student_id}")
def delete_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return {"message": "Student deleted successfully"}

    raise HTTPException(status_code=404, detail="Student not found")