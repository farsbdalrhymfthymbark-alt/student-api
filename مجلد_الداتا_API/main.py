"""
Main FastAPI Application for Student Portal
"""
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

from fastapi.staticfiles import StaticFiles

import models, schemas, crud
from database import engine, SessionLocal, Base
from seed_data import seed_db  # We will create this

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="TTU Student Portal API",
    description="Backend for Thebes Technological University Student Management System",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount the frontend directory to serve on /
import os
frontend_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'student_web'))
app.mount("/app", StaticFiles(directory=frontend_path, html=True), name="frontend")

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
def on_startup():
    # Seed the database if it's empty
    db = SessionLocal()
    seed_db(db)
    db.close()

# --- Auth Endpoint ---
@app.post("/auth/login")
def login(auth_data: schemas.StudentAuth, db: Session = Depends(get_db)):
    """Authenticate a student using student_id and password."""
    student = crud.authenticate_student(db, auth_data.student_id, auth_data.password)
    if not student:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect Student ID or Password",
        )
    return {"message": "Login successful", "student_id": student.student_id, "id": student.id}

# --- Student Profile ---
@app.get("/students/{student_id}", response_model=schemas.StudentOut)
def get_student_profile(student_id: str, db: Session = Depends(get_db)):
    """Fetch all details for a student including their academic record."""
    student = crud.get_student_by_id(db, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@app.get("/announcements", response_model=List[schemas.AnnouncementOut])
def get_announcements(db: Session = Depends(get_db)):
    return crud.get_announcements(db)

@app.get("/students/{student_id}/payments", response_model=List[schemas.TuitionPaymentOut])
def get_payments(student_id: int, db: Session = Depends(get_db)):
    return crud.get_student_payments(db, student_id)

@app.post("/students/{student_id}/payments", response_model=schemas.TuitionPaymentOut)
def pay_fees(student_id: int, payment: schemas.TuitionPaymentCreate, db: Session = Depends(get_db)):
    return crud.create_payment(db, student_id, payment.amount)

# Also support query-param based payment (for frontend compatibility)
@app.post("/students/{student_id}/pay")
def pay_fees_query(student_id: int, amount: float, db: Session = Depends(get_db)):
    payment = crud.create_payment(db, student_id, amount)
    return {"message": "Payment recorded", "amount": amount}

@app.get("/students/{student_id}/requests", response_model=List[schemas.DocumentRequestOut])
def get_requests(student_id: int, db: Session = Depends(get_db)):
    return crud.get_student_requests(db, student_id)

@app.post("/students/{student_id}/requests", response_model=schemas.DocumentRequestOut)
def create_request(student_id: int, req: schemas.DocumentRequestCreate, db: Session = Depends(get_db)):
    return crud.create_request(db, student_id, req.type)

@app.get("/students/{student_id}/chat", response_model=List[schemas.ChatMessageOut])
def get_chat(student_id: int, db: Session = Depends(get_db)):
    return crud.get_chat_messages(db, student_id)

@app.post("/students/{student_id}/chat", response_model=schemas.ChatMessageOut)
def send_chat(student_id: int, msg: schemas.ChatMessageCreate, db: Session = Depends(get_db)):
    return crud.create_chat_message(db, student_id, msg.text, msg.sender)

@app.get("/students/{student_id}/attendance", response_model=List[schemas.AttendanceOut])
def get_attendance(student_id: int, db: Session = Depends(get_db)):
    return crud.get_student_attendance(db, student_id)

@app.post("/students/{student_id}/attendance", response_model=schemas.AttendanceOut)
def add_attendance(student_id: int, att: schemas.AttendanceCreate, db: Session = Depends(get_db)):
    return crud.create_attendance(db, student_id, att)

@app.get("/exams", response_model=List[schemas.ExamOut])
def get_exams(db: Session = Depends(get_db)):
    return crud.get_exams(db)

@app.post("/exams", response_model=schemas.ExamOut)
def create_exam(exam: schemas.ExamCreate, db: Session = Depends(get_db)):
    return crud.create_exam(db, exam)

@app.delete("/exams/{exam_id}")
def delete_exam(exam_id: int, db: Session = Depends(get_db)):
    crud.delete_exam(db, exam_id)
    return {"message": "Exam deleted"}

@app.get("/materials", response_model=List[schemas.MaterialOut])
def get_materials(db: Session = Depends(get_db)):
    return crud.get_materials(db)

@app.post("/materials", response_model=schemas.MaterialOut)
def create_material(mat: schemas.MaterialCreate, db: Session = Depends(get_db)):
    return crud.create_material(db, mat)

@app.delete("/materials/{mat_id}")
def delete_material(mat_id: int, db: Session = Depends(get_db)):
    crud.delete_material(db, mat_id)
    return {"message": "Material deleted"}

@app.get("/books", response_model=List[schemas.BookOut])
def get_books(db: Session = Depends(get_db)):
    return crud.get_books(db)

@app.post("/books", response_model=schemas.BookOut)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    return crud.create_book(db, book)

@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    crud.delete_book(db, book_id)
    return {"message": "Book deleted"}

@app.get("/activities", response_model=List[schemas.ActivityOut])
def get_activities(db: Session = Depends(get_db)):
    return crud.get_activities(db)

@app.post("/activities", response_model=schemas.ActivityOut)
def create_activity(act: schemas.ActivityCreate, db: Session = Depends(get_db)):
    return crud.create_activity(db, act)

@app.delete("/activities/{act_id}")
def delete_activity(act_id: int, db: Session = Depends(get_db)):
    crud.delete_activity(db, act_id)
    return {"message": "Activity deleted"}

@app.get("/evaluations", response_model=List[schemas.EvaluationOut])
def get_evaluations(db: Session = Depends(get_db)):
    return crud.get_evaluations(db)

@app.post("/evaluations", response_model=schemas.EvaluationOut)
def create_evaluation(ev: schemas.EvaluationCreate, db: Session = Depends(get_db)):
    return crud.create_evaluation(db, ev)

@app.delete("/evaluations/{eval_id}")
def delete_evaluation(eval_id: int, db: Session = Depends(get_db)):
    crud.delete_evaluation(db, eval_id)
    return {"message": "Evaluation deleted"}

@app.get("/voting", response_model=List[schemas.VotingOut])
def get_voting(db: Session = Depends(get_db)):
    import json
    votes = crud.get_voting(db)
    for v in votes:
        if isinstance(v.options, str):
            v.options = json.loads(v.options)
    return votes

@app.post("/voting", response_model=schemas.VotingOut)
def create_voting(vote: schemas.VotingCreate, db: Session = Depends(get_db)):
    import json
    result = crud.create_voting(db, vote)
    result.options = json.loads(result.options)
    return result

@app.delete("/voting/{vote_id}")
def delete_voting(vote_id: int, db: Session = Depends(get_db)):
    crud.delete_voting(db, vote_id)
    return {"message": "Voting deleted"}

@app.get("/notifications", response_model=List[schemas.NotificationOut])
def get_notifications(db: Session = Depends(get_db)):
    return crud.get_notifications(db)

# --- Admin Management ---
@app.get("/students", response_model=List[schemas.StudentOut])
def list_students(db: Session = Depends(get_db)):
    return crud.get_all_students(db)

@app.post("/students", response_model=schemas.StudentOut)
def create_student(student_in: schemas.StudentCreate, db: Session = Depends(get_db)):
    # Check if student_id already exists
    existing_student = crud.get_student_by_id(db, student_id=student_in.student_id)
    if existing_student:
        raise HTTPException(
            status_code=400,
            detail=f"Student ID '{student_in.student_id}' already exists."
        )
    return crud.create_student(db, student_in)

@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    crud.delete_student(db, student_id)
    return {"message": "Student deleted"}

@app.post("/announcements", response_model=schemas.AnnouncementOut)
def create_announcement(ann: schemas.AnnouncementCreate, db: Session = Depends(get_db)):
    return crud.create_announcement(db, ann)

@app.delete("/announcements/{ann_id}")
def delete_announcement(ann_id: int, db: Session = Depends(get_db)):
    crud.delete_announcement(db, ann_id)
    return {"message": "Announcement deleted"}

@app.post("/students/{student_id}/grades", response_model=schemas.GradeOut)
def add_grade(student_id: int, grade: schemas.GradeCreate, db: Session = Depends(get_db)):
    return crud.create_grade(db, student_id, grade)

@app.delete("/grades/{grade_id}")
def delete_grade(grade_id: int, db: Session = Depends(get_db)):
    crud.delete_grade(db, grade_id)
    return {"message": "Grade deleted"}

@app.get("/schedule", response_model=List[schemas.ScheduleOut])
def get_schedule(db: Session = Depends(get_db)):
    return crud.get_schedule(db)

@app.post("/schedule", response_model=schemas.ScheduleOut)
def create_schedule(sch: schemas.ScheduleCreate, db: Session = Depends(get_db)):
    return crud.create_schedule(db, sch)

@app.delete("/schedule/{sch_id}")
def delete_schedule(sch_id: int, db: Session = Depends(get_db)):
    crud.delete_schedule(db, sch_id)
    return {"message": "Schedule deleted"}
@app.get("/requests/all", response_model=List[schemas.DocumentRequestOut])
def get_all_requests(db: Session = Depends(get_db)):
    return db.query(models.DocumentRequest).all()

@app.get("/chat/all", response_model=List[schemas.ChatMessageOut])
def get_all_chats(db: Session = Depends(get_db)):
    return db.query(models.ChatMessage).order_by(models.ChatMessage.time.desc()).all()

@app.post("/chat/admin-reply/{student_id}", response_model=schemas.ChatMessageOut)
def admin_reply(student_id: int, msg: schemas.ChatMessageCreate, db: Session = Depends(get_db)):
    return crud.create_chat_message(db, student_id, msg.text, "admin")

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "Student Portal API"}
