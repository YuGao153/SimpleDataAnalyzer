import csv
import os


class StudentRecord:
    def __init__(
        self,
        student_id,
        program,
        academic_year,
        study_hours,
        attendance,
        assignment_score,
        midterm_score,
        final_exam_score,
        overall_score,
        grade
    ):
        self.student_id = student_id
        self.program = program
        self.academic_year = academic_year
        self.study_hours = study_hours
        self.attendance = attendance
        self.assignment_score = assignment_score
        self.midterm_score = midterm_score
        self.final_exam_score = final_exam_score
        self.overall_score = overall_score
        self.grade = grade

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "program": self.program,
            "academic_year": self.academic_year,
            "study_hours": self.study_hours,
            "attendance": self.attendance,
            "assignment_score": self.assignment_score,
            "midterm_score": self.midterm_score,
            "final_exam_score": self.final_exam_score,
            "overall_score": self.overall_score,
            "grade": self.grade
        }


def load_records():
    file_path = os.path.join("data", "Student_Performance_Dataset.csv")
    records = []

    with open(file_path, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            student = StudentRecord(
                row["Student_ID"],
                row["Program"],
                int(row["Academic_Year"]),
                int(row["Study_Hours_Per_Week"]),
                int(row["Attendance_Percent"]),
                int(row["Assignment_Score"]),
                int(row["Midterm_Score"]),
                int(row["Final_Exam_Score"]),
                float(row["Overall_Score"]),
                row["Grade"]
            )

            records.append(student.to_dict())

    return records


def search_records(records, search_term):
    results = []

    for record in records:
        if search_term.lower() in record["student_id"].lower():
            results.append(record)

    return results


def filter_records(records, program="", academic_year="", grade=""):
    results = []

    for record in records:
        if program and record["program"] != program:
            continue

        if academic_year and record["academic_year"] != int(academic_year):
            continue

        if grade and record["grade"] != grade:
            continue

        results.append(record)

    return results


def sort_records(records, sort_option):
    if sort_option == "score_asc":
        return sorted(
            records,
            key=lambda record: record["overall_score"]
        )

    elif sort_option == "score_desc":
        return sorted(
            records,
            key=lambda record: record["overall_score"],
            reverse=True
        )

    elif sort_option == "attendance_asc":
        return sorted(
            records,
            key=lambda record: record["attendance"]
        )

    elif sort_option == "attendance_desc":
        return sorted(
            records,
            key=lambda record: record["attendance"],
            reverse=True
        )

    elif sort_option == "hours_asc":
        return sorted(
            records,
            key=lambda record: record["study_hours"]
        )

    elif sort_option == "hours_desc":
        return sorted(
            records,
            key=lambda record: record["study_hours"],
            reverse=True
        )

    return records


def get_summary(records):
    overall_scores = []
    attendance_values = []

    for record in records:
        overall_scores.append(record["overall_score"])
        attendance_values.append(record["attendance"])

    return {
        "total_students": len(records),
        "average_score": round(
            sum(overall_scores) / len(overall_scores),
            1
        ),
        "average_attendance": round(
            sum(attendance_values) / len(attendance_values),
            1
        ),
        "highest_score": max(overall_scores),
        "lowest_score": min(overall_scores)
    }