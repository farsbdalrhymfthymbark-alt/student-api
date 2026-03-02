from sqlalchemy.orm import Session
import models
import hashlib
import schemas


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return hashlib.sha256(plain_password.encode()).hexdigest() == hashed_password


# --- Students ---
def get_student_by_id(db: Session, student_id: str):
    return db.query(models.Student).filter(models.Student.student_id == student_id).first()

def authenticate_student(db: Session, student_id: str, password: str):
    student = get_student_by_id(db, student_id)
    if student and student.password == password: # Simple for mock
        return student
    return None

def get_all_students(db: Session):
    return db.query(models.Student).all()

def create_student(db: Session, student_in: schemas.StudentCreate):
    db_student = models.Student(
        student_id=student_in.student_id,
        password=student_in.password,
        full_name_ar=student_in.full_name_ar,
        prog=student_in.prog,
        level=student_in.level,
        academic_year=student_in.academic_year,
        phone=student_in.phone,
        gpa=0.0,
        fees_total=10000.0,
        fees_paid=0.0
    )
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def delete_student(db: Session, student_id: int):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if student:
        db.delete(student)
        db.commit()
    return student

# --- Announcements ---
def get_announcements(db: Session):
    return db.query(models.Announcement).order_by(models.Announcement.date_posted.desc()).all()

def create_announcement(db: Session, ann: schemas.AnnouncementCreate):
    db_ann = models.Announcement(title=ann.title, body=ann.body, important=ann.important)
    db.add(db_ann)
    db.commit()
    db.refresh(db_ann)
    return db_ann

def delete_announcement(db: Session, ann_id: int):
    ann = db.query(models.Announcement).filter(models.Announcement.id == ann_id).first()
    if ann:
        db.delete(ann)
        db.commit()
    return ann

# --- Grades ---
def create_grade(db: Session, student_id: int, grade: schemas.GradeCreate):
    db_grade = models.Grade(student_internal_id=student_id, sub=grade.sub, s=grade.s)
    db.add(db_grade)
    
    # Recalculate GPA
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    all_grades = db.query(models.Grade).filter(models.Grade.student_internal_id == student_id).all()
    if all_grades:
        avg = sum([g.s for g in all_grades]) / len(all_grades)
        student.gpa = round((avg / 100) * 4.0, 2)
    
    db.commit()
    db.refresh(db_grade)
    return db_grade

def delete_grade(db: Session, grade_id: int):
    grade = db.query(models.Grade).filter(models.Grade.id == grade_id).first()
    if grade:
        db.delete(grade)
        db.commit()
    return grade

# --- Other features (GET only for brevity in this step) ---
def get_student_payments(db: Session, student_id: int):
    return db.query(models.TuitionPayment).filter(models.TuitionPayment.student_internal_id == student_id).all()

def create_payment(db: Session, student_id: int, amount: float):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    student.fees_paid += amount
    payment = models.TuitionPayment(student_internal_id=student_id, amount=amount)
    db.add(payment)
    db.commit()
    db.refresh(payment)
    return payment

def get_student_requests(db: Session, student_id: int):
    return db.query(models.DocumentRequest).filter(models.DocumentRequest.student_internal_id == student_id).all()

def create_request(db: Session, student_id: int, type: str):
    req = models.DocumentRequest(student_internal_id=student_id, type=type)
    db.add(req)
    db.commit()
    return req

def get_chat_messages(db: Session, student_id: int):
    return db.query(models.ChatMessage).filter(models.ChatMessage.student_internal_id == student_id).all()

def create_chat_message(db: Session, student_id: int, text: str, sender: str):
    msg = models.ChatMessage(student_internal_id=student_id, text=text, sender=sender)
    db.add(msg)
    db.commit()
    return msg

def get_student_attendance(db: Session, student_id: int):
    return db.query(models.Attendance).filter(models.Attendance.student_internal_id == student_id).all()

def get_exams(db: Session):
    return db.query(models.Exam).all()

def create_exam(db: Session, exam: schemas.ExamCreate):
    db_exam = models.Exam(subject=exam.subject, date=exam.date, time=exam.time, hall=exam.hall)
    db.add(db_exam)
    db.commit()
    db.refresh(db_exam)
    return db_exam

def delete_exam(db: Session, exam_id: int):
    exam = db.query(models.Exam).filter(models.Exam.id == exam_id).first()
    if exam:
        db.delete(exam)
        db.commit()

def get_materials(db: Session):
    return db.query(models.Material).all()

def create_material(db: Session, mat: schemas.MaterialCreate):
    db_mat = models.Material(subject=mat.subject, title=mat.title, url=mat.url)
    db.add(db_mat)
    db.commit()
    db.refresh(db_mat)
    return db_mat

def delete_material(db: Session, mat_id: int):
    mat = db.query(models.Material).filter(models.Material.id == mat_id).first()
    if mat:
        db.delete(mat)
        db.commit()

def get_books(db: Session):
    return db.query(models.Book).all()

def create_book(db: Session, book: schemas.BookCreate):
    db_book = models.Book(title=book.title, author=book.author, url=book.url)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def delete_book(db: Session, book_id: int):
    book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if book:
        db.delete(book)
        db.commit()

def get_activities(db: Session):
    return db.query(models.Activity).all()

def create_activity(db: Session, act: schemas.ActivityCreate):
    db_act = models.Activity(title=act.title, date_location=act.date_location)
    db.add(db_act)
    db.commit()
    db.refresh(db_act)
    return db_act

def delete_activity(db: Session, act_id: int):
    act = db.query(models.Activity).filter(models.Activity.id == act_id).first()
    if act:
        db.delete(act)
        db.commit()

def get_evaluations(db: Session):
    return db.query(models.Evaluation).filter(models.Evaluation.status == 'active').all()

def create_evaluation(db: Session, ev: schemas.EvaluationCreate):
    db_ev = models.Evaluation(title=ev.title, status='active')
    db.add(db_ev)
    db.commit()
    db.refresh(db_ev)
    return db_ev

def delete_evaluation(db: Session, eval_id: int):
    ev = db.query(models.Evaluation).filter(models.Evaluation.id == eval_id).first()
    if ev:
        db.delete(ev)
        db.commit()

def get_voting(db: Session):
    return db.query(models.Voting).filter(models.Voting.status == 'active').all()

def create_voting(db: Session, vote: schemas.VotingCreate):
    import json
    db_vote = models.Voting(title=vote.title, options=json.dumps(vote.options, ensure_ascii=False), status='active')
    db.add(db_vote)
    db.commit()
    db.refresh(db_vote)
    return db_vote

def delete_voting(db: Session, vote_id: int):
    vote = db.query(models.Voting).filter(models.Voting.id == vote_id).first()
    if vote:
        db.delete(vote)
        db.commit()

def create_attendance(db: Session, student_id: int, att: schemas.AttendanceCreate):
    db_att = models.Attendance(student_internal_id=student_id, subject=att.subject, status=att.status)
    db.add(db_att)
    db.commit()
    db.refresh(db_att)
    return db_att

def get_notifications(db: Session):
    return db.query(models.Notification).order_by(models.Notification.time.desc()).all()


def get_schedule(db: Session):
    return db.query(models.Schedule).all()


def create_schedule(db: Session, schedule_in: schemas.ScheduleCreate):
    db_schedule = models.Schedule(
        day=schedule_in.day,
        time=schedule_in.time,
        title=schedule_in.title,
        meta=schedule_in.meta
    )
    db.add(db_schedule)
    db.commit()
    db.refresh(db_schedule)
    return db_schedule


def delete_schedule(db: Session, sch_id: int):
    sch = db.query(models.Schedule).filter(models.Schedule.id == sch_id).first()
    if sch:
        db.delete(sch)
        db.commit()
    return sch
