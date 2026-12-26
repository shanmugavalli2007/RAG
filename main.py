from fastapi import FastAPI 

app = FastAPI(
    title="Student Management API",
    description="A simple API Project for  begginers",
    version=1.0
)

students = [
    {"id":1,"name":"Dhivya","department":"CSE"},
    {"id":2,"name":"Kalai","department":"CSE"},
    {"id":3,"name":"Gowri","department":"CSE"},
    {"id":4,"name":"Anitha","department":"CSE"},
    {"id":5,"name":"Hari","department":"CSE"},
]

colleges = []

@app.get("/")
def home():
    return {
        "message":"Welcome to Student Management API"
    }

@app.get("/students")
def get_all_students():
    return students

@app.get("/students/department/cse")
def get_cse_students():
    result = []
    for student in students:
        if student["department"] == "CSE":
            result.append(student)
    return result 

@app.get("/students/id/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == id:
            return student
    return {"message": "Student not found"}

def search_student(name:str):
    result = []
    for student in students:
        if student["name"].lower()==name.lower:
            result.append(student)
    if len(result)==0:
        return {"message": "Students Not found"}
    return result

@app.post("/students")
def add_student(student:dict):
    students.append(student)
    return{
        "message":"Student added Successfully",
        "student":student
    }

@app.post("/colleges")
def add_college(college:dict):
    colleges.append(college)
    return {
        "message":"College added successfully",
        "college":college
    }

@app.get("/colleges")
def get_all_colleges():
    return colleges

def update_student(student_id:int,department:str):
    for student in students:
        if student["id"] == student_id:
            student["department"] = department
        return {
            "message": "Student updated Successfully",
            "student" :student
        }
def delete_student(student_id:int):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return {"message": "Student deleted successfully" }
    return {"message": "Student not found"}


