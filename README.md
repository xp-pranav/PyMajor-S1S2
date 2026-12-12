# LAMBDARANK — Employee Management & Ranking CLI

A Python command-line application for managing, searching, filtering, sorting, and analyzing employee records stored in JSON. It is designed around Python's functional programming primitives—`lambda`, `sorted()`, `filter()`, `map()`, and `functools.reduce()`—paired with persistent JSON file storage.

---

## Table of Contents

1. [Project Structure](#project-structure)
2. [Requirements](#requirements)
3. [Getting Started](#getting-started)
4. [Architecture & Data Flow](#architecture--data-flow)
5. [Detailed Code Reference (`main.py`)](#detailed-code-reference-mainpy)
6. [Functional Programming Concepts Used](#functional-programming-concepts-used)
7. [Data File Documentation (`employees.json`)](#data-file-documentation-employeesjson)
8. [Program Output Under All Conditions & User Inputs](#program-output-under-all-conditions--user-inputs)
9. [Edge Cases, Limitations & Troubleshooting](#edge-cases-limitations--troubleshooting)

---

## Project Structure

```text
.
├── main.py           # Interactive CLI application, validation, and functional data operations
├── employees.json    # Persistent JSON array of employee records
└── README.md         # Comprehensive project and data schema documentation
```

---

## Requirements

- **Python 3.x** (tested with standard Python 3 features such as f-strings and `functools.reduce`).
- **Standard Library Only:** Uses `json` and `functools`—no third-party dependencies or virtual environment required.

---

## Getting Started

1. Open a terminal in the project directory (where both `main.py` and `employees.json` live).
2. Run the application:

   ```bash
   python3 main.py
   ```

3. On startup, the program reads `employees.json` from the current working directory, prints how many records were loaded (for example, `Loaded 47 employees`), and enters the interactive `LAMBDARANK` menu loop.

> **Important:** Because `FILE_NAME = "employees.json"` is a relative path, always run `python3 main.py` from inside the project directory so it finds the existing dataset instead of starting with an empty list.

---

## Architecture & Data Flow

```text
employees.json ──(load_data at startup)──▶ employees (list[dict] in memory)
                                                │
          ┌─────────────────────────────────────┼─────────────────────────────────────┐
          ▼                                     ▼                                     ▼
   Read-only queries                     Mutations (Option 1)                 Exit (Option 12)
   (Options 2–11: sorted,                add_employee(employees)              Breaks out of loop
    filter, map, reduce)                        │
                                                ▼
                                         save_data(employees) ──▶ overwrites employees.json
```

- **Startup:** `load_data()` reads `employees.json` once into an in-memory Python `list` of `dict` objects.
- **Queries (Options 2–11):** Operate on the in-memory `employees` list without modifying `employees.json`.
- **Mutations (Option 1):** `add_employee()` validates user input, appends the new dictionary to `employees`, and immediately calls `save_data(employees)` to persist the entire list back to `employees.json` with `indent=4` formatting.

---

## Detailed Code Reference (`main.py`)

### Module Constants & Imports

- `import json`: Serializes and deserializes employee data between Python objects and `employees.json`.
- `from functools import reduce`: Provides `reduce()` for aggregating total salary across all employees.
- `FILE_NAME = "employees.json"`: Target JSON file path relative to the current working directory.

### Helper Functions

#### `load_data()`
- Opens `FILE_NAME` in read mode (`"r"`) and parses it via `json.load(f)`.
- Wraps the file read in `try ... except (FileNotFoundError, json.JSONDecodeError)`.
- If the file does not exist or contains malformed JSON, it catches the error and returns `[]`.

#### `save_data(data)`
- Opens `FILE_NAME` in write mode (`"w"`), truncating any previous contents.
- Writes `data` using `json.dump(data, f, indent=4)` for human-readable 4-space indentation.

#### `show_employees(data)`
- Checks `len(data) == 0`; if empty, prints `"No employees found!"` and returns early.
- Otherwise prints a fixed-width table header (`No.`, `Name`, `Department`, `Salary`, `Exp`) followed by a 55-dash separator.
- Iterates with `enumerate(data, 1)` so row numbers start at `1`, and formats each row using f-string left alignment (`:<5`, `:<13`, `:<14`, `:<13`) with `years` appended to `experience`.

#### `add_employee(data)`
Validates and adds a new employee record:
1. Prompts for `name` and `department`, calling `.strip()` to remove leading/trailing whitespace.
2. Rejects empty strings (`name == "" or dept == ""`).
3. Performs a case-insensitive duplicate check against existing `emp["name"]` values (`emp["name"].lower() == name.lower()`).
4. Parses `salary` as `float` and `experience` as `int` inside a `try ... except ValueError` block.
5. Rejects negative numbers (`salary < 0 or exp < 0`).
6. Appends the validated dictionary to `data` and calls `save_data(data)`.

#### `get_salary(emp)`
- Named `def` function returning `emp["salary"]`.
- Exists specifically for **Option 10** to demonstrate that a named function and an inline `lambda` (`lambda e: e["salary"]`) behave identically as `sorted()` key functions.

### Interactive Menu Options (`main()`)

| Option | Label | Implementation & Behavior |
| :---: | :--- | :--- |
| **1** | `Add Employee` | Calls `add_employee(employees)` to validate, append, and persist a new record. |
| **2** | `View All Employees` | Calls `show_employees(employees)` to print the full table. |
| **3** | `Rank by Salary` | Uses `sorted(employees, key=lambda e: e["salary"], reverse=True)` and prints numbered `name - salary` lines. |
| **4** | `Filter by Experience` | Prompts for `yrs` (`int`), catches `ValueError`, filters with `filter(lambda e: e["experience"] >= yrs, employees)`, and displays the result via `show_employees()`. |
| **5** | `Show Name and Department` | Transforms each record with `map(lambda e: e["name"] + " - " + e["department"], employees)` and prints each string. |
| **6** | `Total Salary` | Computes cumulative salary with `reduce(lambda a, e: a + e["salary"], employees, 0)` (initial accumulator `0`) and prints total salary and total employee count. |
| **7** | `Department-wise Ranking` | Sorts by tuple key `lambda e: (e["department"], e["salary"])` (alphabetical by department, then ascending by salary within each department) and prints via `show_employees()`. |
| **8** | `Search Employee` | Prompts for a name (`.strip().lower()`) and uses `filter(lambda e: e["name"].lower() == name, employees)` for a case-insensitive exact match. |
| **9** | `Filter by Department` | Prompts for a department (`.strip().lower()`) and uses `filter(lambda e: e["department"].lower() == dept, employees)` for a case-insensitive exact match. |
| **10** | `Compare Lambda vs def` | Sorts descending by salary using `lambda e: e["salary"]` (`a`) and `get_salary` (`b`), then prints `Both give same result: True/False`. |
| **11** | `Employee Statistics` | Prints total count, counts of `5+ Years Experience` vs `Below 5 Years`, extracts unique sorted departments via `sorted(set(map(...)))`, and counts employees per department. |
| **12** | `Exit` | Prints `"Thank you for using LAMBDARANK!"` and breaks out of the `while True` loop. |

---

## Functional Programming Concepts Used

- **`lambda` (Anonymous Functions):** Inline single-expression functions passed directly to `sorted()`, `filter()`, `map()`, and `reduce()` without needing a separate `def` block.
- **`sorted(iterable, key=..., reverse=...)`:** Returns a new sorted list without mutating the original `employees` list. Tuple keys like `(e["department"], e["salary"])` enable multi-level sorting.
- **`filter(function, iterable)`:** Lazily yields items where the predicate returns `True`; wrapped in `list(...)` to materialize results for display or `len()`.
- **`map(function, iterable)`:** Lazily transforms each employee dictionary into a formatted string or extracted field (`e["department"]`); wrapped in `list(...)` or `set(...)`.
- **`functools.reduce(function, iterable, initializer)`:** Folds the list into a single scalar value (total salary) starting from `0` so an empty list safely returns `0` instead of raising `TypeError`.

---

## Data File Documentation (`employees.json`)

`employees.json` stores the employee dataset as a standard JSON array (`[...]`) of objects.

### Record Schema

| Field | JSON Type | Python Type on Load | Constraints / Notes | Example |
| :--- | :--- | :--- | :--- | :--- |
| `name` | `string` | `str` | Non-empty; checked case-insensitively for uniqueness when adding new records. | `"Rahul"` |
| `department` | `string` | `str` | Non-empty department name. | `"IT"` |
| `salary` | `number` | `int` or `float` | Must be `>= 0`. Initial records use `int`; records added via `add_employee()` are saved as `float`. | `75000` |
| `experience` | `number` | `int` | Non-negative integer representing years of experience. | `6` |

### Sample Structure

```json
[
    {
        "name": "Rahul",
        "department": "IT",
        "salary": 75000,
        "experience": 6
    },
    {
        "name": "Priya",
        "department": "HR",
        "salary": 55000,
        "experience": 4
    }
]
```

### Initial Dataset Breakdown

The included dataset contains **47 employee records** across **5 departments**:

| Department | Employee Count |
| :--- | :---: |
| `IT` | 13 |
| `Finance` | 13 |
| `HR` | 10 |
| `Marketing` | 10 |
| `Watchman` | 1 |
| **Total** | **47** |

- **Salary range:** `45000` (`Karan`, `Marketing`) to `10000000` (`Ayush Patil`, `Watchman`).
- **Experience range:** `1` year (`Ayush Patil`) to `13` years (`Rajat`, `IT`).

### JSON Formatting Rules

When editing `employees.json` manually:
1. **No comments:** Standard JSON (RFC 8259) does not support `//` or `/* ... */` comments. Any comment will cause `json.load()` to raise `json.JSONDecodeError`.
2. **No trailing commas:** The last property in an object and the last object in the array must not have a trailing comma.
3. **Double quotes only:** Both keys and string values must be wrapped in double quotes (`"`), not single quotes (`'`).

---

## Program Output Under All Conditions & User Inputs

Below is the exact console output produced by `main.py` for every startup state, menu choice, valid input, and error/edge condition.

### 1. Startup & Menu Loop

| Condition | Exact Output |
| :--- | :--- |
| Valid `employees.json` (47 initial records) | `Loaded 47 employees` |
| Missing `employees.json` (`FileNotFoundError`) or invalid JSON (`json.JSONDecodeError`) | `Loaded 0 employees` |

Immediately after startup (and after every completed menu action except Option 12), the program prints:

```text

===== LAMBDARANK =====
1. Add Employee
2. View All Employees
3. Rank by Salary
4. Filter by Experience
5. Show Name and Department
6. Total Salary
7. Department-wise Ranking
8. Search Employee
9. Filter by Department
10. Compare Lambda vs def
11. Employee Statistics
12. Exit

Enter your choice: 
```

---

### 2. Option `1` — Add Employee (`add_employee`)

Prints `\n--- Add Employee ---` and prompts for `Enter name: ` and `Enter department: `.

| Condition / User Input | Exact Output & Side Effect |
| :--- | :--- |
| Blank `name` or `department` (e.g., `""` or `"   "`) | `Name and department cannot be empty!` (no save) |
| Duplicate `name` (case-insensitive, e.g., `"rahul"` when `"Rahul"` exists) | `Employee already exists!` (no save) |
| Non-numeric `salary` or non-integer `experience` (e.g., `"abc"` or `"2.5"` for experience) | `Enter valid numbers!` (no save) |
| Negative `salary` or `experience` (e.g., `-5000` or `-1`) | `Values cannot be negative!` (no save) |
| Valid inputs (e.g., `"Sanya"`, `"IT"`, `80000`, `4`) | Appends record (`salary` stored as `80000.0`, `experience` as `4`), overwrites `employees.json`, prints `Employee added successfully!` |

---

### 3. Option `2` — View All Employees (`show_employees`)

| Condition | Exact Output |
| :--- | :--- |
| `employees` is empty (`[]`) | `No employees found!` |
| Initial 47-employee dataset | Prints table header and all 47 rows:<br>`No.  Name         Department    Salary       Exp`<br>`-------------------------------------------------------`<br>`1    Rahul        IT            75000        6 years`<br>`2    Priya        HR            55000        4 years`<br>...<br>`47   Siddharth    Finance       102000       11 years` |

---

### 4. Option `3` — Rank by Salary

| Condition | Exact Output |
| :--- | :--- |
| `employees` is empty (`[]`) | *(Prints nothing; immediately returns to the menu)* |
| Initial 47-employee dataset | Prints all 47 records sorted descending by `salary`:<br>`1 Ayush Patil - 10000000`<br>`2 Rajat - 125000`<br>`3 Yash - 115000`<br>...<br>`47 Karan - 45000` |

---

### 5. Option `4` — Filter by Experience

Prompts `Enter minimum experience: `.

| Condition / User Input | Exact Output |
| :--- | :--- |
| Non-integer input (e.g., `"abc"`, `""`, `"3.5"`) | `Enter a valid number!` (returns to menu) |
| Integer with no matches (e.g., `20`) or empty `employees` | `No employees found!` |
| Integer with matches (e.g., `12` on initial dataset) | Prints formatted table with matching rows (`Kabir`, `Yash`, `Rajat`):<br>`1    Kabir        Finance       110000       12 years`<br>`2    Yash         IT            115000       12 years`<br>`3    Rajat        IT            125000       13 years` |

---

### 6. Option `5` — Show Name and Department

| Condition | Exact Output |
| :--- | :--- |
| `employees` is empty (`[]`) | *(Prints nothing; immediately returns to the menu)* |
| Initial 47-employee dataset | Prints `<name> - <department>` on each line:<br>`Rahul - IT`<br>`Priya - HR`<br>...<br>`Siddharth - Finance` |

---

### 7. Option `6` — Total Salary

| Condition | Exact Output |
| :--- | :--- |
| `employees` is empty (`[]`) | `Total Salary: 0`<br>`Total Employees: 0` |
| Initial 47-employee dataset | `Total Salary: 13442000`<br>`Total Employees: 47` |

---

### 8. Option `7` — Department-wise Ranking

| Condition | Exact Output |
| :--- | :--- |
| `employees` is empty (`[]`) | `No employees found!` |
| Initial 47-employee dataset | Prints formatted table sorted alphabetically by `department`, then ascending by `salary` within each department (`Finance`: `Pratik 56000` … `Kabir 110000`; `HR`: `Isha 48000` … `Sakshi 85000`; `IT`: `Anjali 60000` … `Rajat 125000`; `Marketing`: `Karan 45000` … `Ritika 80000`; `Watchman`: `Ayush Patil 10000000`). |

---

### 9. Option `8` — Search Employee

Prompts `Enter employee name: `.

| Condition / User Input | Exact Output |
| :--- | :--- |
| Exact case-insensitive match (e.g., `"rahul"` or `"  RAHUL  "`) | Prints formatted table containing the matching row (`1    Rahul        IT            75000        6 years`). |
| Partial name (e.g., `"Ayush"`), unknown name, blank input, or empty `employees` | `No employees found!` |

---

### 10. Option `9` — Filter by Department

Prompts `Enter department: `.

| Condition / User Input | Exact Output |
| :--- | :--- |
| Exact case-insensitive match (e.g., `"watchman"`, `"IT"`, `"  hr  "`) | Prints formatted table of all employees in that department (e.g., 13 rows for `IT`, 1 row for `Watchman`). |
| Partial name, unknown department, blank input, or empty `employees` | `No employees found!` |

---

### 11. Option `10` — Compare Lambda vs `def`

| Condition | Exact Output |
| :--- | :--- |
| Both empty (`[]`) and non-empty `employees` | `Both give same result: True` |

---

### 12. Option `11` — Employee Statistics

| Condition | Exact Output |
| :--- | :--- |
| `employees` is empty (`[]`) | ```text<br>Total Employees: 0<br>5+ Years Experience: 0<br>Below 5 Years: 0<br><br>Department-wise Count:<br>``` |
| Initial 47-employee dataset | ```text<br>Total Employees: 47<br>5+ Years Experience: 33<br>Below 5 Years: 14<br><br>Department-wise Count:<br>Finance : 13<br>HR : 10<br>IT : 13<br>Marketing : 10<br>Watchman : 1<br>``` |

---

### 13. Option `12` & Invalid Menu Choices

| User Input | Exact Output & Behavior |
| :--- | :--- |
| `"12"` | Prints `Thank you for using LAMBDARANK!` and terminates the program. |
| Any other value (e.g., `"0"`, `"13"`, `"abc"`, `""`, `" 1 "`) | Prints `Invalid choice! Select 1-12.` and re-displays the menu. |

---

## Edge Cases, Limitations & Troubleshooting

- **Corrupt or Invalid `employees.json`:** If `employees.json` has a syntax error (such as a comment or trailing comma), `load_data()` silently catches `json.JSONDecodeError` and returns `[]`, printing `Loaded 0 employees`. If you then add an employee using Option 1, `save_data()` will overwrite `employees.json` with a 1-element array—wiping out the previous unreadable file.
- **Exact-Match Search (Options 8 & 9):** Searching by name or department checks equality (`==`), not substring matching (`in`). For example, searching `"Ayush"` will not match `"Ayush Patil"`.
- **Table Column Widths:** `show_employees()` uses fixed column widths (`13` chars for `Name`, `14` chars for `Department`). Longer names or department strings will still print in full, but will shift subsequent columns on that row.
- **Single-Record Persistence:** `save_data()` is only called inside `add_employee()`; there are no edit or delete menu options in the current version.
