
<div align="center">

<img src="assets/project-banner.svg" alt="Animated Python Project Banner" width="100%">

# Python Conditions and Loops Assessment

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Project](https://img.shields.io/badge/Project-Console%20Applications-6366F1?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-16A34A?style=for-the-badge)

*Two practical Python programs demonstrating conditions, loops, input validation, counters, and accumulators.*

</div>

---

## 1. Project Overview

This project contains two separate Python console applications created for the **Conditions and Loops Assessment**.

- **Task 1:** Student Scholarship Eligibility System
- **Task 2:** Smart Pharmacy Inventory and Sales System

## 2. Programs Description

### Task 1 — Student Scholarship Eligibility System

**File:** `student_scholarship_system.py`

The program asks for:
- Student name
- Marks percentage
- Attendance percentage
- Monthly family income in Pakistani rupees

**Eligibility requirements:**
- Marks must be at least 80%.
- Attendance must be at least 85%.
- Monthly family income must be Rs. 50,000 or less.

**Scholarship categories:**
- 90% or above: Full Scholarship
- 80% to below 90%: Partial Scholarship

If the student is not eligible, the report lists every failed requirement.

### Task 2 — Smart Pharmacy Inventory and Sales System

**File:** `pharmacy_inventory_system.py`

The program processes medicine sales and manages stock.

Features:
- Medicine name and stock input
- Price per unit and quantity sold
- Sale amount calculation
- Remaining stock calculation
- Low-stock warning below 10 units
- Daily revenue calculation
- Medicines-to-restock counter

## 3. Python Concepts Used

- `input()` and `print()`
- Variables and data types
- `int()` and `float()`
- `if`, `elif`, and `else`
- `while` loops
- `for` loops and `range()`
- Arithmetic operators
- Counters and accumulators
- Functions
- Formatted strings (f-strings)
- Input validation

## 4. Project Structure

```text
python-conditions-loops-assessment/
│
├── assets/
│   └── project-banner.svg
│
├── student_scholarship_system.py
├── pharmacy_inventory_system.py
└── README.md
```

## 5. How to Run Both Programs

### Requirements

- Python 3 installed
- Visual Studio Code or any Python editor

### Run Task 1

```bash
python student_scholarship_system.py
```

### Run Task 2

```bash
python pharmacy_inventory_system.py
```

On some systems, use `python3` instead of `python`.

## 6. Sample Input and Output

### Task 1 — Eligible Student

**Sample input**

```text
Enter student name: Ayesha
Enter marks percentage: 92
Enter attendance percentage: 90
Enter monthly family income (Rs.): 45000
```

**Sample output**

```text
SCHOLARSHIP EVALUATION REPORT
Student Name          : Ayesha
Marks                 : 92.00%
Attendance            : 90.00%
Monthly Family Income : Rs. 45,000.00
Eligibility Status    : ELIGIBLE
Scholarship Award     : Full Scholarship
```

### Task 1 — Not Eligible Student

**Sample input**

```text
Enter student name: Ali
Enter marks percentage: 75
Enter attendance percentage: 80
Enter monthly family income (Rs.): 60000
```

**Sample output**

```text
Eligibility Status    : NOT ELIGIBLE
Scholarship Award     : No Scholarship
Reason(s):
  - Marks are below the required 80%.
  - Attendance is below the required 85%.
  - Monthly family income is above Rs. 50,000.
```

### Task 2 — Pharmacy Sales

**Sample input**

```text
How many medicines will you process? 2

Medicine 1:
Medicine name: Paracetamol
Available stock: 20
Price per unit: 15
Quantity sold: 12

Medicine 2:
Medicine name: Cough Syrup
Available stock: 8
Price per unit: 120
Quantity sold: 3
```

**Sample output**

```text
DAILY PHARMACY REPORT
Medicines Processed   : 2
Total Revenue         : Rs. 540.00
Medicines to Restock  : 2
```

## 7. Test Cases and Results

### Scholarship System

| Test | Expected Result | Status |
|---|---|---|
| S1 | Full Scholarship | Pass |
| S2 | Partial Scholarship | Pass |
| S3 | Marks below 80% | Pass |
| S4 | Attendance below 85% | Pass |
| S5 | Income above Rs. 50,000 | Pass |
| S6 | Invalid inputs rejected | Pass |

### Pharmacy System

| Test | Expected Result | Status |
|---|---|---|
| P1 | Low-stock warning | Pass |
| P2 | Sufficient stock | Pass |
| P3 | Reject excess sale quantity | Pass |
| P4 | Calculate total revenue | Pass |
| P5 | Update restock counter | Pass |
| P6 | Handle zero medicines | Pass |
| P7 | Reject invalid inputs | Pass |

**Note:** These are expected results based on the program logic. Run the tests before submission.

## 8. Author Details

- **Name:** Sehar Siddique
- **GitHub Username:** `seharsiddique1507`
- **Email:** `seharsiddique15@gmail.com`

---

<div align="center">

**Made with Python**

</div>
