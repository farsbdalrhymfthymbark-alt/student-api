"""
SQLAlchemy Models for Student Portal
"""
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Text, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(String(50), unique=True, index=True, nullable=False)
    full_name_ar = Column(String(200), nullable=False)
    password = Column(String(100), nullable=False)
    prog = Column(String(100))
    level = Column(String(50))
    academic_year = Column(String(50))
    phone = Column(String(20))
    gpa = Column(Float, default=0.0)
    fees_total = Column(Float, default=15000.0)
    fees_paid = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)

class Announcement(Base):
    __tablename__ = "announcements"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200))
    body = Column(Text)
    important = Column(Boolean, default=False)
    date_posted = Column(DateTime, default=datetime.utcnow)

class TuitionPayment(Base):
    __tablename__ = "tuition_payments"
    id = Column(Integer, primary_key=True, index=True)
    student_internal_id = Column(Integer, ForeignKey("students.id"))
    amount = Column(Float)
    date = Column(DateTime, default=datetime.utcnow)

class DocumentRequest(Base):
    __tablename__ = "document_requests"
    id = Column(Integer, primary_key=True, index=True)
    student_internal_id = Column(Integer, ForeignKey("students.id"))
    type = Column(String(100)) # e.g. "Transcript"
    status = Column(String(50), default="Pending") # Pending, Approved, Rejected
    date = Column(DateTime, default=datetime.utcnow)

class ChatMessage(Base):
    __tablename__ = "chat_messages"
    id = Column(Integer, primary_key=True, index=True)
    student_internal_id = Column(Integer, ForeignKey("students.id"))
    sender = Column(String(50)) # "student" or "admin"
    text = Column(Text)
    time = Column(DateTime, default=datetime.utcnow)

class Attendance(Base):
    __tablename__ = "attendance"
    id = Column(Integer, primary_key=True, index=True)
    student_internal_id = Column(Integer, ForeignKey("students.id"))
    subject = Column(String(100))
    status = Column(String(50)) # "present" or "absent"
    date = Column(DateTime, default=datetime.utcnow)

class Exam(Base):
    __tablename__ = "exams"
    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String(100))
    date = Column(String(50))
    time = Column(String(50))
    hall = Column(String(50))

class Material(Base):
    __tablename__ = "materials"
    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String(100))
    title = Column(String(200))
    url = Column(String(500))

class Book(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200))
    author = Column(String(200))
    url = Column(String(500))

class Activity(Base):
    __tablename__ = "activities"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200))
    date_location = Column(String(200))

class Evaluation(Base):
    __tablename__ = "evaluations"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200))
    status = Column(String(50), default="active")

class Voting(Base):
    __tablename__ = "voting"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200))
    options = Column(Text) # JSON string of options
    status = Column(String(50), default="active")

class Notification(Base):
    __tablename__ = "notifications"
    id = Column(Integer, primary_key=True, index=True)
    text = Column(Text)
    time = Column(DateTime, default=datetime.utcnow)
class Grade(Base):
    __tablename__ = "grades"
    id = Column(Integer, primary_key=True, index=True)
    student_internal_id = Column(Integer, ForeignKey("students.id"))
    sub = Column(String(100)) # Subject
    s = Column(Integer) # Score

class Schedule(Base):
    __tablename__ = "schedules"
    id = Column(Integer, primary_key=True, index=True)
    day = Column(String(50))
    time = Column(String(50))
    title = Column(String(200))
    meta = Column(String(200))
