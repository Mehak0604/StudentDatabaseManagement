DB_URL = "sqlite:///STUDENTDATABASEMANAGEMENT.db"
from sqlalchemy import select, func
from sqlalchemy.orm import Session
from model import Student

def aggregate_metrics(db: Session) -> dict:
    avg_grade, avg_attendance, count = db.execute(
        select(func.avg(Student.grade), func.avg(Student.attendance), func.count())
    ).one()
    if count == 0:
        return {"records": 0, "avg_grade": None, "avg_attendance": None}
    return {
        "records": int(count),
        "avg_grade": round(avg_grade or 0, 2),
        "avg_attendance": round(avg_attendance or 0, 2),
    }
