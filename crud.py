from typing import List, Optional
from sqlalchemy import select, update, delete
from sqlalchemy.orm import Session
from model import Student

def add_student(db: Session, name: str, age: int, grade: float, attendance: float) -> Student:
    s = Student(name=name, age=age, grade=grade, attendance=attendance)
    db.add(s)
    db.commit()
    db.refresh(s)
    return s

def list_students(db: Session) -> List[Student]:
    return list(db.scalars(select(Student)).all())

def get_student(db: Session, student_id: int) -> Optional[Student]:
    return db.get(Student, student_id)

def update_student(db: Session, student_id: int, *, name=None, age=None, grade=None, attendance=None) -> bool:
    values = {k: v for k, v in {"name": name, "age": age, "grade": grade, "attendance": attendance}.items() if v is not None}
    if not values:
        return False
    res = db.execute(update(Student).where(Student.student_id == student_id).values(**values))
    db.commit()
    return res.rowcount > 0

def delete_student(db: Session, student_id: int) -> bool:
    res = db.execute(delete(Student).where(Student.student_id == student_id))
    db.commit()
    return res.rowcount > 0
