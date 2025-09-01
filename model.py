from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Integer, Float, CheckConstraint

class Base(DeclarativeBase):
    pass

class Student(Base):
    __tablename__ = "students"

    student_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    age: Mapped[int] = mapped_column(Integer, nullable=False)
    grade: Mapped[float] = mapped_column(Float, nullable=False)       # 0–100
    attendance: Mapped[float] = mapped_column(Float, nullable=False)  # 0–100

    __table_args__ = (
        CheckConstraint("grade >= 0 AND grade <= 100", name="grade_0_100"),
        CheckConstraint("attendance >= 0 AND attendance <= 100", name="attendance_0_100"),
    )
