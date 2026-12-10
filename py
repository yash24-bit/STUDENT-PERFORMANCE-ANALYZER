"""
Student Performance Analyzer
Bennett University | Computational Thinking and Programming
Course: 2026CSAE100

Current prototype:
- Collects one student's details
- Accepts marks in four subjects (0-100)
- Validates numerical input
- Calculates average percentage and grade
- Calculates attendance percentage
- Generates rule-based academic feedback
- Displays a formatted console report

No database, login, file storage, ranking, or machine learning is implemented.
"""

SUBJECTS = ["Mathematics", "Science", "English", "Computer"]
LOW_MARK_THRESHOLD = 50
LOW_OVERALL_THRESHOLD = 60
# The report does not specify a numerical attendance cut-off.
# This prototype uses 75% as an explicit, editable assumption.
LOW_ATTENDANCE_THRESHOLD = 75


def get_text(prompt):
    """Read non-empty text from the user."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def get_mark(subject):
    """Accept a subject mark only if it is a number from 0 to 100."""
    while True:
        try:
            mark = float(input(f"Enter marks for {subject} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Invalid range. Enter marks between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a numerical value.")


def get_attendance():
    """Return (classes_held, classes_attended, attendance_percentage)."""
    while True:
        try:
            held = int(input("Enter total classes held: "))
            if held <= 0:
                print("Total classes must be greater than zero.")
                continue

            attended = int(input("Enter classes attended: "))
            if 0 <= attended <= held:
                percentage = (attended / held) * 100
                return held, attended, percentage

            print("Classes attended must be between 0 and total classes held.")
        except ValueError:
            print("Invalid input. Please enter whole numbers.")


def get_grade(percentage):
    """Assign a grade using the thresholds stated in the project report."""
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "Needs improvement"


def get_advice(marks, attendance, percentage):
    """Generate feedback using simple predefined rules."""
    advice = []

    for subject, mark in marks.items():
        if mark < LOW_MARK_THRESHOLD:
            advice.append(
                f"{subject}: Your score is below {LOW_MARK_THRESHOLD}. "
                "Revise the basic concepts and practise more questions."
            )

    if attendance < LOW_ATTENDANCE_THRESHOLD:
        advice.append(
            f"Attendance is below {LOW_ATTENDANCE_THRESHOLD}%. "
            "Try to attend classes regularly."
        )

    if percentage < LOW_OVERALL_THRESHOLD:
        advice.append(
            "Overall performance needs improvement. Make a study timetable "
            "and seek help in difficult topics."
        )
    elif percentage >= 90:
        advice.append("Excellent overall performance. Keep up the good work.")
    else:
        advice.append("Good effort. Continue practising to improve further.")

    if not advice:
        advice.append("Keep maintaining your academic performance.")

    return advice


def show_report(student, marks, attendance_data):
    """Calculate results and display the consolidated student report."""
    held, attended, attendance_percentage = attendance_data
    total = sum(marks.values())
    percentage = total / len(marks)
    grade = get_grade(percentage)
    advice = get_advice(marks, attendance_percentage, percentage)

    print("\n" + "=" * 52)
    print("             STUDENT PERFORMANCE REPORT")
    print("=" * 52)
    print(f"Name              : {student['name']}")
    print(f"Roll number       : {student['roll_number']}")
    print(f"Class / Year      : {student['class_year']}")
    print(f"School / College  : {student['institution']}")
    print("-" * 52)
    print("SUBJECT MARKS")
    for subject, mark in marks.items():
        print(f"{subject:<20}: {mark:>6.2f}/100")
    print("-" * 52)
    print(f"Total marks       : {total:.2f}/{len(marks) * 100}")
    print(f"Average           : {percentage:.2f}%")
    print(f"Grade             : {grade}")
    print(f"Classes attended  : {attended}/{held}")
    print(f"Attendance        : {attendance_percentage:.2f}%")
    print("-" * 52)
    print("ACADEMIC FEEDBACK")
    for number, item in enumerate(advice, start=1):
        print(f"{number}. {item}")
    print("=" * 52)


def main():
    """Control the program flow."""
    print("=" * 52)
    print("           STUDENT PERFORMANCE ANALYZER")
    print("=" * 52)

    student = {
        "name": get_text("Enter student name: "),
        "roll_number": get_text("Enter roll number: "),
        "class_year": get_text("Enter class/year: "),
        "institution": get_text("Enter school/college name: "),
    }

    marks = {}
    for subject in SUBJECTS:
        marks[subject] = get_mark(subject)

    attendance_data = get_attendance()
    show_report(student, marks, attendance_data)


if __name__ == "__main__":
    main()