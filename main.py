from fastapi import FastAPI, Path, HTTPException # type: ignore
import json
from pydantic import BaseModel # type: ignore


app = FastAPI()



def dataload():
    with open('students.json', 'r') as f:
        data = json.load(f)
        
    return data

def datasave(data):

    with open("students.json", "w") as file:
        json.dump(data, file, indent=4)


@app.get("/")
def home():
    return{'message':'Students Dashboard'}


@app.get('/about')
def about():
    return{'message':'Students can see what they lookig for---'}



@app.get('/view')
def view():
    data = dataload()
    return data

@app.get("/students/{student_id}")
def view_student(student_id: int):

    data = dataload()

    for student in data["students"]:
        if student["id"] == student_id:
            return student

    raise HTTPException(
            status_code=404,
            detail="Student not found")


@app.get("/students")
def get_students(course: str):
    return {
        "course": course
    }





@app.get("/students/{student_id}/attendance")
def view_student(student_id: int = Path(..., description='Student_ID no. ', example='1')):

    data = dataload()

    for student in data["students"]:
        if student["id"] == student_id:
            return student['attendance']

    raise HTTPException(
            status_code=404,
            detail="Student not found")
    
    
@app.get("/students/{student_id}/marks")
def view_student(student_id: int):

    data = dataload()

    for student in data["students"]:
        if student["id"] == student_id:
            return student['marks']

    raise HTTPException(
            status_code=404,
            detail="Student not found")

    
@app.get("/students/{student_id}/assignments")
def view_student(student_id: int):

    data = dataload()

    for student in data["students"]:
        if student["id"] == student_id:
            return student['assignments']

    raise HTTPException(
            status_code=404,
            detail="Student not found")

@app.get("/students/{student_id}/upcoming_exams")
def view_student(student_id: int):

    data = dataload()

    for student in data["students"]:
        if student["id"] == student_id:
            return student['upcoming_exams']
        
    raise HTTPException(
        status_code=404,
        detail="Student not found")



class Student(BaseModel):
    name: str
    email: str
    age: int
    course: str
    branch: str

@app.post("/students")
def create_student(student: Student):

    data = dataload()

    new_student = {
        "id": len(data["students"]) + 1,
        "name": student.name,
        "email": student.email,
        "age": student.age,
        "course": student.course,
        "branch": student.branch
    }

    data["students"].append(new_student)

    datasave(data)

    return {
        "message": "Student created successfully",
        "student": new_student
    }