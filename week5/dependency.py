from fastapi import FastAPI, Depends

app = FastAPI(title="Student Management API")

# Student data
students = [
    {"id": 1, "name": "Ali", "age": 22},
    {"id": 2, "name": "Sara", "age": 21},
    {"id": 3, "name": "Ahmed", "age": 23}
]


# Dependency function
def get_department():
    return {
        "department": "Computer Science",
        "university": "ABC University"
    }


# GET all students
@app.get("/students")
def get_students(dept: dict = Depends(get_department)):

    return {
        "students": students,
        "department_info": dept
    }


# GET a specific student
@app.get("/students/{student_id}")
def get_student(
    student_id: int,
    dept: dict = Depends(get_department)
):

    for student in students:
        if student["id"] == student_id:

            return {
                "student": student,
                "department_info": dept
            }

    return {"message": "Student not found"}


# GET department information
@app.get("/department")
def get_department_info(
    dept: dict = Depends(get_department)
):

    return dept