from db import init_db, get_session
from crud import add_student, list_students, update_student, delete_student
from analytics import aggregate_metrics
import pandas as pd

def seed_demo_data():
    with get_session() as db:
        if len(list_students(db)) == 0:
            add_student(db, "Alice", 20, 85.5, 90.0)
            add_student(db, "Bob", 22, 78.0, 80.0)
            add_student(db, "Charlie", 21, 92.0, 95.0)

def run_demo():
    init_db()
    seed_demo_data()

    # ✅ keep all DB work inside here
    with get_session() as db:
        print("\nAll Students:")
        df = pd.DataFrame([{
            "ID": s.student_id,
            "Name": s.name,
            "Age": s.age,
            "Grade": s.grade,
            "Attendance": s.attendance
        } for s in list_students(db)])
        print(df)

        print("\nUpdate Bob’s grade to 82:")
        update_student(db, 2, grade=82.0)

        print("\nDelete Alice (id=1):")
        delete_student(db, 1)

        print("\nStudents after updates:")
        df = pd.DataFrame([{
            "ID": s.student_id,
            "Name": s.name,
            "Age": s.age,
            "Grade": s.grade,
            "Attendance": s.attendance
        } for s in list_students(db)])
        print(df)

        print("\nAnalytics:")
        print(aggregate_metrics(db))

if __name__ == "__main__":
    run_demo()
