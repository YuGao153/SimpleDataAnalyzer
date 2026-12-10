from flask import Flask, render_template, request, Response
from validator import validate_search
from data_manager import load_records, search_records, filter_records, sort_records, get_summary
import matplotlib.pyplot as plt
import os
import csv
import io

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/data", methods=["GET", "POST"])
def data():
    message = ""
    search_term = ""
    program = ""
    academic_year = ""
    grade = ""
    sort_option = ""

    records = load_records()

    if request.method == "POST":
        search_term = request.form.get("search", "").strip()
        program = request.form.get("program", "")
        academic_year = request.form.get("academic_year", "")
        grade = request.form.get("grade", "")
        sort_option = request.form.get("sort_option", "")
        action = request.form.get("action", "search")

        if search_term:
            message = validate_search(search_term)

            if message == "":
                records = search_records(records, search_term)

        records = filter_records(
            records,
            program,
            academic_year,
            grade
        )

        records = sort_records(records, sort_option)

        if message == "":
            if len(records) == 0:
                message = "No matching records found."
            elif search_term:
                message = f"{len(records)} matching record(s) found."
        if request.method == "POST" and action == "export":
            output = io.StringIO()
            writer = csv.writer(output)

            writer.writerow([
                "Student_ID",
                "Program",
                "Academic_Year",
                "Study_Hours_Per_Week",
                "Attendance_Percent",
                "Assignment_Score",
                "Midterm_Score",
                "Final_Exam_Score",
                "Overall_Score",
                "Grade"
            ])

            for record in records:
                writer.writerow([
                    record["student_id"],
                    record["program"],
                    record["academic_year"],
                    record["study_hours"],
                    record["attendance"],
                    record["assignment_score"],
                    record["midterm_score"],
                    record["final_exam_score"],
                    record["overall_score"],
                    record["grade"]
                ])

            return Response(
                output.getvalue(),
                mimetype="text/csv",
                headers={
                    "Content-Disposition":
                    "attachment; filename=filtered_student_records.csv"
                }
            )

    return render_template(
        "data.html",
        records=records,
        message=message,
        search_term=search_term,
        program=program,
        academic_year=academic_year,
        grade=grade,
        sort_option=sort_option
    )


@app.route("/analysis")
def analysis():
    records = load_records()
    summary = get_summary(records)

    programs = [
        "Computer Science",
        "Information Technology",
        "Cybersecurity",
        "Data Science"
    ]

    program_scores = []

    for program in programs:
        scores = []

        for record in records:
            if record["program"] == program:
                scores.append(record["overall_score"])

        if len(scores) > 0:
            average = round(sum(scores) / len(scores), 1)
        else:
            average = 0

        program_scores.append(average)

    plt.figure(figsize=(8, 5))
    plt.bar(programs, program_scores)
    plt.title("Average Performance by Program")
    plt.xlabel("Program")
    plt.ylabel("Average Overall Score")
    plt.xticks(rotation=20)
    plt.tight_layout()

    chart_path = os.path.join("static", "program_scores.png")
    plt.savefig(chart_path)
    plt.close()

    grade_counts = {
    "A": 0,
    "B": 0,
    "C": 0,
    "D": 0,
    "F": 0
    }

    for record in records:
        grade = record["grade"]

        if grade in grade_counts:
            grade_counts[grade] += 1

    plt.figure(figsize=(6, 6))
    plt.pie(
        grade_counts.values(),
        labels=grade_counts.keys(),
        autopct="%1.1f%%"
    )
    plt.title("Grade Distribution")
    plt.tight_layout()

    grade_chart_path = os.path.join("static", "grade_distribution.png")
    plt.savefig(grade_chart_path)
    plt.close()

    study_hours = []
    overall_scores = []

    for record in records:
        study_hours.append(record["study_hours"])
        overall_scores.append(record["overall_score"])

    plt.figure(figsize=(8, 5))
    plt.scatter(study_hours, overall_scores)
    plt.title("Study Hours vs. Overall Score")
    plt.xlabel("Study Hours Per Week")
    plt.ylabel("Overall Score")
    plt.tight_layout()

    study_chart_path = os.path.join("static", "study_hours_vs_score.png")
    plt.savefig(study_chart_path)
    plt.close()

    return render_template(
        "analysis.html",
        summary=summary,
        chart_file="program_scores.png",
        grade_chart_file="grade_distribution.png",
        study_chart_file="study_hours_vs_score.png"
    )


if __name__ == "__main__":
    app.run(debug=True)