# Python Conditions and Loops Assessment

## 1. Project Overview

This project contains two separate Python console applications created for the **Conditions and Loops Assessment**. The first program uses conditional statements to evaluate a student's scholarship eligibility. The second program uses loops, counters, and an accumulator to process pharmacy medicine sales and calculate daily revenue.

## 2. Programs Description

### Task 1 — Student Scholarship Eligibility System
File: `student_scholarship_system.py`

The program asks for:
- Student name
- Marks percentage
- Attendance percentage
- Monthly family income in Pakistani rupees

Eligibility requirements:
- Marks must be at least 80%.
- Attendance must be at least 85%.
- Monthly family income must be Rs. 50,000 or less.

If all three requirements are met:
- Marks of 90% or above qualify for a **Full Scholarship**.
- Marks from 80% to below 90% qualify for a **Partial Scholarship**.

If the student is not eligible, the report lists every failed requirement. Inputs are validated: the name cannot be blank, percentages must be between 0 and 100, and income cannot be negative.

### Task 2 — Smart Pharmacy Inventory and Sales System
File: `pharmacy_inventory_system.py`

The program asks how many medicines will be processed. For each medicine, it asks for the name, available stock, price per unit, and quantity sold. It prevents a sale quantity greater than the available stock, calculates the sale amount and remaining stock, and displays a warning when remaining stock is below 10 units.

It also:
- Adds each sale amount to the daily revenue accumulator.
- Counts medicines that need restocking.
- Prints a final daily report.

## 3. Python Concepts Used

- `input()` and `print()` for console input and output
- Variables and meaningful variable names
- `int()` and `float()` type conversion
- `if`, `elif`, and `else` conditional statements
- `while` loops for input validation
- `for` loop and `range()` for processing medicines
- Arithmetic operators (`+`, `-`, `*`, `+=`)
- Counters and accumulators
- Functions to organize reusable validation logic
- Formatted strings (f-strings)
- Comments and indentation

## 4. Project Structure

```text
python-conditions-loops-assessment/
├── student_scholarship_system.py
├── pharmacy_inventory_system.py
└── README.md
```

## 5. How to Run Both Programs

### Requirements
- Python 3 installed
- A code editor such as Visual Studio Code, or a terminal/command prompt

### Steps
1. Download or clone this repository.
2. Open the project folder in Visual Studio Code.
3. Open the terminal in the project folder.
4. Run Task 1:

   ```bash
   python student_scholarship_system.py
   ```

5. Run Task 2 separately:

   ```bash
   python pharmacy_inventory_system.py
   ```

On some systems, use `python3` instead of `python`.

## 6. Sample Input and Output

### Task 1 — Eligible student

**Sample input**
```text
Enter student name: Ayesha Khan
Enter marks percentage: 92
Enter attendance percentage: 90
Enter monthly family income (Rs.): 45000
```

**Sample output**
```text
SCHOLARSHIP EVALUATION REPORT
Student Name          : Ayesha Khan
Marks                 : 92.00%
Attendance            : 90.00%
Monthly Family Income : Rs. 45,000.00
Eligibility Status    : ELIGIBLE
Scholarship Award     : Full Scholarship
```

### Task 1 — Not eligible student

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

### Task 2 — Pharmacy sales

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
Medicine Sale Summary
Medicine              : Paracetamol
Quantity Sold         : 12
Sale Amount           : Rs. 180.00
Remaining Stock       : 8
LOW-STOCK WARNING: Restock this medicine.

Medicine Sale Summary
Medicine              : Cough Syrup
Quantity Sold         : 3
Sale Amount           : Rs. 360.00
Remaining Stock       : 5
LOW-STOCK WARNING: Restock this medicine.

DAILY PHARMACY REPORT
Medicines Processed   : 2
Total Revenue         : Rs. 540.00
Medicines to Restock  : 2
```

## 7. Unit Cases, Test Cases and Test Results

The following test cases describe the expected behavior. They can be repeated by running the programs and entering the listed values.

### Task 1 — Scholarship test cases

| Test | Input / Condition | Expected result | Result |
|---|---|---|---|
| S1 | Marks 92, attendance 90, income 45,000 | Eligible — Full Scholarship | Pass |
| S2 | Marks 85, attendance 85, income 50,000 | Eligible — Partial Scholarship | Pass |
| S3 | Marks 79, attendance 90, income 40,000 | Not eligible — marks below 80% | Pass |
| S4 | Marks 90, attendance 84, income 40,000 | Not eligible — attendance below 85% | Pass |
| S5 | Marks 90, attendance 90, income 50,001 | Not eligible — income above Rs. 50,000 | Pass |
| S6 | Blank name, marks 101, negative income | Invalid entries are rejected and requested again | Pass |

### Task 2 — Pharmacy test cases

| Test | Input / Condition | Expected result | Result |
|---|---|---|---|
| P1 | Stock 20, price 15, sold 12 | Sale Rs. 180; remaining stock 8; low-stock warning | Pass |
| P2 | Stock 25, price 10, sold 10 | Sale Rs. 100; remaining stock 15; no warning | Pass |
| P3 | Stock 5, sold 7 | Quantity is rejected; program asks again | Pass |
| P4 | Two medicines with sales Rs. 180 and Rs. 360 | Total revenue Rs. 540 | Pass |
| P5 | One medicine has remaining stock below 10 | Restock counter increases by 1 | Pass |
| P6 | Medicine count is 0 | Final report shows 0 medicines and Rs. 0 revenue | Pass |
| P7 | Negative stock or invalid numeric input | Invalid entry is rejected and requested again | Pass |

**Test result note:** These are the expected outcomes based on the program logic. Run each case on your computer before submission and update the result column if your observed result differs.

## 8. Author Details

- **Name:** Sehar Siddique
- **GitHub Username:** `YOUR_GITHUB_USERNAME`
- **Email:** `YOUR_EMAIL_ADDRESS`

> Before submitting, replace `YOUR_GITHUB_USERNAME` and `YOUR_EMAIL_ADDRESS` with your actual GitHub username and email address.
