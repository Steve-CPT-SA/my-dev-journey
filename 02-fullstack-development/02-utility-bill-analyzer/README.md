# Utility Bill Analyzer

## Overview

Utility Bill Analyzer is a Python command-line application for recording, managing, and analyzing household utility bills.

The application allows users to add, view, edit, and delete utility bill records while storing data in a CSV file. It also generates reports showing totals, averages, yearly summaries, and the highest and lowest utility expense months.

This project was built as part of a project-based learning journey to strengthen Python programming skills, file handling, data validation, refactoring, and CRUD (Create, Read, Update, Delete) operations.

---

## Features

### Bill Management

- Add utility bills
- Prevent duplicate bill entries for the same month and year
- Edit existing bills
- Delete existing bills
- Persistent CSV storage

### Validation

- Validates year input
- Validates month input
- Validates utility costs
- Rejects negative values
- Rejects invalid floating-point values such as:
  - `nan`
  - `inf`
  - `-inf`

### Reporting

- Record count
- Total electricity costs
- Total water costs
- Total utility costs
- Average electricity costs
- Average water costs
- Average utility costs
- Highest expense month
- Lowest expense month
- Yearly utility cost totals

### Code Quality Improvements

- Reusable validation functions
- Reusable CSV loading and saving functions
- Reusable bill search helper function
- Shared field name constant
- Reduced code duplication through refactoring

---

## Technologies Used

- Python 3
- csv module
- os module
- math module

No external libraries are required.

---

## File Structure

```text
02-utility-bill-analyzer
│
├── main.py
├── bills.csv
├── README.md
└── TEST_CHECKLIST.md
```

---

## How to Run

1. Ensure Python 3 is installed.
2. Open a terminal in the project directory.
3. Run:

```bash
python main.py
```

4. Use the menu to manage utility bills.

---

## Sample Menu

```text
Utility Bill Analyzer

1. Add Bill
2. View Report
3. Edit Bill
4. Delete Bill
5. Exit
```

---

## Data Storage

Records are stored in a CSV file using the following structure:

```csv
Year,Month,ElectricityCost,WaterCost
2026,January,860.50,310.90
2026,February,900.00,310.00
```

---

## Lessons Learned

This project provided practical experience with:

- Functions and return values
- Function parameters
- Input validation
- Exception handling (`try` / `except`)
- CSV file reading and writing
- Dictionaries
- Data aggregation
- CRUD operations
- Refactoring repeated code into reusable helper functions
- Testing and debugging
- Git version control and incremental commits

One interesting lesson was discovering that Python's `float()` function accepts values such as `nan` and `inf`, which required additional validation to prevent invalid utility bill data from being stored.

---

## Definition of Done

- [x] Add utility bills
- [x] View bill reports
- [x] Edit existing bills
- [x] Delete existing bills
- [x] Validate user input
- [x] Prevent duplicate records
- [x] Store data in CSV format
- [x] Generate yearly summaries
- [x] Refactor repeated code using helper functions
- [x] Handle common edge cases and errors

---

## Future Improvements

Potential future enhancements include:

- Case-insensitive month input
- Additional utility categories (e.g. gas, internet)
- Export reports to text or PDF files
- Search and filter functionality
- Migration from CSV storage to a database
- Automated unit tests

---

## Notes

The included `bills.csv` file contains sample data used during development and testing.

If using this project with real utility data, consider excluding personal data files from version control using `.gitignore`.