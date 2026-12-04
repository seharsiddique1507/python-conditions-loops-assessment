"""
Student Scholarship Eligibility System
Checks scholarship eligibility using marks, attendance, and family income.
"""

def get_percentage(prompt):
    """Read and validate a percentage from 0 to 100."""
    while True:
        raw_value = input(prompt).strip()
        try:
            value = float(raw_value)
            if 0 <= value <= 100:
                return value
            print("Invalid input: enter a value from 0 to 100.")
        except ValueError:
            print("Invalid input: enter a valid number.")


def get_income():
    """Read and validate a non-negative monthly family income."""
    while True:
        raw_value = input("Enter monthly family income (Rs.): ").strip()
        try:
            income = float(raw_value)
            if income >= 0:
                return income
            print("Invalid input: income cannot be negative.")
        except ValueError:
            print("Invalid input: enter a valid amount.")


def get_student_name():
    """Read a non-empty student name."""
    while True:
        name = input("Enter student name: ").strip()
        if name:
            return name
        print("Invalid input: name cannot be empty.")


def main():
    print("=" * 55)
    print("       STUDENT SCHOLARSHIP ELIGIBILITY SYSTEM")
    print("=" * 55)

    student_name = get_student_name()
    marks = get_percentage("Enter marks percentage: ")
    attendance = get_percentage("Enter attendance percentage: ")
    monthly_income = get_income()

    # Check each eligibility condition and collect every failed requirement.
    reasons = []
    if marks < 80:
        reasons.append("Marks are below the required 80%.")
    if attendance < 85:
        reasons.append("Attendance is below the required 85%.")
    if monthly_income > 50000:
        reasons.append("Monthly family income is above Rs. 50,000.")

    print("\n" + "=" * 55)
    print("             SCHOLARSHIP EVALUATION REPORT")
    print("=" * 55)
    print(f"Student Name          : {student_name}")
    print(f"Marks                 : {marks:.2f}%")
    print(f"Attendance            : {attendance:.2f}%")
    print(f"Monthly Family Income : Rs. {monthly_income:,.2f}")

    if not reasons:
        print("Eligibility Status    : ELIGIBLE")
        if marks >= 90:
            scholarship_type = "Full Scholarship"
        elif marks >= 80:
            scholarship_type = "Partial Scholarship"
        else:
            scholarship_type = "No Scholarship"  # Defensive fallback.
        print(f"Scholarship Award     : {scholarship_type}")
    else:
        print("Eligibility Status    : NOT ELIGIBLE")
        print("Scholarship Award     : No Scholarship")
        print("Reason(s):")
        for reason in reasons:
            print(f"  - {reason}")

    print("=" * 55)


if __name__ == "__main__":
    main()
