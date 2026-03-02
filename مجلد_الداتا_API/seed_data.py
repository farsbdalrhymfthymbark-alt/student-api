"""
Seed script - fills the DB with realistic student data on startup
"""
from sqlalchemy.orm import Session
import models
import hashlib
from datetime import datetime


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def seed_db(db: Session):
    if db.query(models.Student).count() > 0:
        return

    # Seed Student
    student = models.Student(
        student_id="2024001",
        full_name_ar="مريم أحمد",
        password="1234",
        prog="تكنولوجيا الخدمات الصحية",
        level="1",
        academic_year="2023/2024",
        gpa=3.8,
        fees_total=15000.0,
        fees_paid=8000.0
    )
    db.add(student)
    db.flush()

    # Seed Announcements
    ann1 = models.Announcement(title="تعديل المواعيد 🚨", body="تأجيل امتحان الميدتيرم ليوم الخميس.", important=True)
    ann2 = models.Announcement(title="أنشطة طلابية", body="تم فتح التسجيل في الأنشطة الثقافية لرعاية الشباب.", important=False)
    db.add_all([ann1, ann2])

    # Seed Attendance
    att1 = models.Attendance(student_internal_id=student.id, subject="التشريح", status="present")
    att2 = models.Attendance(student_internal_id=student.id, subject="مكافحة العدوى", status="absent")
    db.add_all([att1, att2])

    # Seed Exams
    ex1 = models.Exam(subject="التشريح", date="2024/06/15", time="10:00 ص", hall="مدرج أ")
    ex2 = models.Exam(subject="مكافحة العدوى", date="2024/06/18", time="01:00 م", hall="قاعة 3")
    db.add_all([ex1, ex2])

    # Seed Materials
    mat1 = models.Material(subject="برمجة 1", title="كتاب البرمجة الأساسية (PDF)", url="#")
    mat2 = models.Material(subject="التشريح", title="فيديو توضيحي للعظام", url="https://youtube.com")
    db.add_all([mat1, mat2])

    # Seed Books
    b1 = models.Book(title="مرجع التشريح الطبي", author="د. أحمد كمال", url="#")
    b2 = models.Book(title="أساسيات البرمجة", author="د. هاني محمد", url="#")
    db.add_all([b1, b2])

    # Seed Activities
    act1 = models.Activity(title="مسابقة البرمجة الكبرى", date_location="القاعة الكبرى - 20 مايو")
    act2 = models.Activity(title="يوم النشاط الرياضي", date_location="ملاعب الجامعة - 25 مايو")
    db.add_all([act1, act2])

    # Seed Evaluations
    eval1 = models.Evaluation(title="تقييم مادة البرمجة 1", status="active")
    db.add(eval1)

    # Seed Voting
    import json
    vote1 = models.Voting(
        title="انتخابات اتحاد الطلاب 2024", 
        options=json.dumps(["أحمد محمد", "ياسمين علي", "علاء حسن"]), 
        status="active"
    )
    db.add(vote1)

    # Schedules
    if not db.query(models.Schedule).first():
        schedules = [
            models.Schedule(day="الأحد", time="09:00 - 11:00", title="التشريح (محاضرة)", meta="مدرج 1"),
            models.Schedule(day="الأحد", time="12:00 - 02:00", title="الفيزياء الطبية", meta="مدرج 3"),
            models.Schedule(day="الاثنين", time="10:00 - 12:00", title="الكيمياء الحيوية", meta="معمل 5")
        ]
        db.add_all(schedules)

    # Grades
    if not db.query(models.Grade).first():
        stu = db.query(models.Student).first()
        if stu:
            grades = [
                models.Grade(student_internal_id=stu.id, sub="التشريح", s=85),
                models.Grade(student_internal_id=stu.id, sub="الفيزياء", s=92)
            ]
            db.add_all(grades)
            # Update GPA
            stu.gpa = 3.54

    db.commit()
