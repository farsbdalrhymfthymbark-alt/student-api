"""
Pydantic Schemas for validation and serialization
"""
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

# --- Student ---
class StudentBase(BaseModel):
    student_id: str
    full_name_ar: str
    prog: str
    level: str
    academic_year: str
    phone: Optional[str] = None

class StudentCreate(StudentBase):
    password: str

class StudentOut(StudentBase):
    id: int
    gpa: float
    fees_total: float
    fees_paid: float
    created_at: datetime
    class Config:
        from_attributes = True

class StudentAuth(BaseModel):
    student_id: str
    password: str

# --- Features ---
class AnnouncementCreate(BaseModel):
    title: str
    body: str
    important: bool

class AnnouncementOut(AnnouncementCreate):
    id: int
    date_posted: datetime
    class Config:
        from_attributes = True

class GradeCreate(BaseModel):
    sub: str
    s: int

class GradeOut(GradeCreate):
    id: int
    class Config:
        from_attributes = True

class ScheduleCreate(BaseModel):
    day: str
    time: str
    title: str
    meta: str

class ScheduleOut(ScheduleCreate):
    id: int
    class Config:
        from_attributes = True

class TuitionPaymentCreate(BaseModel):
    amount: float

class TuitionPaymentOut(TuitionPaymentCreate):
    id: int
    date: datetime
    class Config:
        from_attributes = True

class DocumentRequestCreate(BaseModel):
    type: str

class DocumentRequestOut(DocumentRequestCreate):
    id: int
    status: str
    date: datetime
    class Config:
        from_attributes = True

class ChatMessageCreate(BaseModel):
    text: str
    sender: str

class ChatMessageOut(ChatMessageCreate):
    id: int
    time: datetime
    class Config:
        from_attributes = True

class AttendanceOut(BaseModel):
    id: int
    subject: str
    status: str
    date: datetime
    class Config:
        from_attributes = True

class ExamCreate(BaseModel):
    subject: str
    date: str
    time: str
    hall: str

class ExamOut(ExamCreate):
    id: int
    class Config:
        from_attributes = True

class MaterialCreate(BaseModel):
    subject: str
    title: str
    url: str

class MaterialOut(MaterialCreate):
    id: int
    class Config:
        from_attributes = True

class BookCreate(BaseModel):
    title: str
    author: str
    url: str

class BookOut(BookCreate):
    id: int
    class Config:
        from_attributes = True

class ActivityCreate(BaseModel):
    title: str
    date_location: str

class ActivityOut(ActivityCreate):
    id: int
    class Config:
        from_attributes = True

class EvaluationCreate(BaseModel):
    title: str

class EvaluationOut(BaseModel):
    id: int
    title: str
    status: str
    class Config:
        from_attributes = True

class VotingCreate(BaseModel):
    title: str
    options: List[str]

class VotingOut(BaseModel):
    id: int
    title: str
    options: List[str]
    status: str
    class Config:
        from_attributes = True

class AttendanceCreate(BaseModel):
    subject: str
    status: str  # 'present' or 'absent'

class AttendanceOut(BaseModel):
    id: int
    subject: str
    status: str
    date: datetime
    class Config:
        from_attributes = True

class NotificationOut(BaseModel):
    id: int
    text: str
    time: datetime
    class Config:
        from_attributes = True
