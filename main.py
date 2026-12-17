from fastapi import FastAPI

# Create FastAPI application
app = FastAPI()

# Home API - GET Method
@app.get('/')
def home():
    return {
        "message": "Welcome to FastAPI",
        "developer": "Sivaponnuvel"
    }

# Student Details API - Path Parameter
@app.get('/student/{student_id}')
def get_student(student_id: int):
    return {
        "student_id": student_id,
        "message": "Student details"
    }