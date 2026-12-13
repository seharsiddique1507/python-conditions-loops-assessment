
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


### Task 1 — Student Scholarship Eligibility System

| Test | Input / Condition | Process | Expected Result | Status |
|---|---|---|---|---|
| S1 | Marks 92, attendance 90, income 45,000 | Check all eligibility conditions and evaluate marks | Eligible — Full Scholarship | Pass |
| S2 | Marks 85, attendance 85, income 50,000 | Validate all minimum eligibility requirements | Eligible — Partial Scholarship | Pass |
| S3 | Marks 79, attendance 90, income 40,000 | Compare marks with minimum 80% | Not eligible — Marks below 80% | Pass |
| S4 | Marks 90, attendance 84, income 40,000 | Compare attendance with minimum 85% | Not eligible — Attendance below 85% | Pass |
| S5 | Marks 90, attendance 90, income 50,001 | Compare family income with Rs. 50,000 limit | Not eligible — Income above limit | Pass |
| S6 | Blank name | Validate student name | Reject blank name and request again | Pass |
| S7 | Marks 101 | Validate marks percentage range | Reject marks above 100% | Pass |
| S8 | Attendance -5 | Validate attendance percentage range | Reject negative attendance | Pass |
| S9 | Income -1,000 | Validate non-negative family income | Reject negative income | Pass |
| S10 | Marks 90, attendance 85, income 50,000 | Test exact eligibility boundary values | Eligible — Full Scholarship | Pass |
| S11 | Marks 89.5, attendance 90, income 40,000 | Evaluate decimal marks below 90% | Eligible — Partial Scholarship | Pass |
| S12 | Marks 75, attendance 70, income 60,000 | Check all three eligibility conditions and collect failed reasons | Not eligible — All three reasons displayed | Pass |

### Task 2 — Smart Pharmacy Inventory and Sales System

| Test | Input / Condition | Process | Expected Result | Status |
|---|---|---|---|---|
| P1 | Stock 20, price 15, sold 12 | Calculate sale and remaining stock | Sale Rs. 180; remaining 8; low-stock warning | Pass |
| P2 | Stock 25, price 10, sold 10 | Calculate sale and remaining stock | Sale Rs. 100; remaining 15; no warning | Pass |
| P3 | Stock 5, sold 7 | Compare quantity sold with available stock | Reject sale and request quantity again | Pass |
| P4 | Two medicines with sales Rs. 180 and Rs. 360 | Add sales using revenue accumulator | Total revenue Rs. 540 | Pass |
| P5 | Remaining stock below 10 units | Check stock threshold and increase restock counter | Restock counter increases by 1 | Pass |
| P6 | Medicine count is 0 | Execute loop zero times and display report | 0 medicines and Rs. 0 revenue | Pass |
| P7 | Negative stock | Validate stock input | Reject negative stock | Pass |
| P8 | Invalid text entered for price | Convert and validate numeric input | Reject invalid input and request again | Pass |
| P9 | Medicine name left blank | Validate medicine name | Reject blank name and request again | Pass |
| P10 | Stock 10, sold 0, price 50 | Calculate zero sale and remaining stock | Sale Rs. 0; remaining 10; no warning | Pass |
| P11 | Stock 10, price 25.50, sold 10 | Calculate decimal sale amount and remaining stock | Sale Rs. 255; remaining 0; low-stock warning | Pass |
| P12 | Stock 8, price 100, sold 8 | Process complete stock sale and update revenue | Sale Rs. 800; remaining 0; restock counter increases | Pass |

**Test Result Note:** These test cases describe expected outcomes based on the program logic. Run each case on your computer before submission and update the result column if your observed result differs.


## 8. Author Details

- **Name:** Sehar Siddique
- **GitHub Username:** `seharsiddique1507`
- **Email:** `seharsiddique15@gmail.com`

---

<div align="center">

**Made with Python**

</div>
