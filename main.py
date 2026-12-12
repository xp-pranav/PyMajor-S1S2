"""LAMBDARANK — Employee Management & Ranking CLI.

An interactive command-line program that manages employee records stored in
`employees.json` and demonstrates Python's functional programming tools
(`lambda`, `sorted`, `filter`, `map`, and `functools.reduce`).
"""

import json
from functools import reduce

# Path to the JSON data file (resolved relative to the current working directory).
FILE_NAME = "employees.json"


# Load employee data
def load_data():
    """Load and parse the list of employee dictionaries from `FILE_NAME`.

    Returns:
        list[dict]: Parsed employee records, or an empty list `[]` if the file
        does not exist or contains invalid JSON.
    """
    try:
        # Open the JSON file in read mode and deserialize it into Python objects.
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        # Gracefully fall back to an empty list if the file is missing or malformed
        # (e.g., if invalid syntax like comments or trailing commas were added).
        return []


# Save employee data
def save_data(data):
    """Write the full in-memory employee list back to `FILE_NAME` as JSON.

    Args:
        data (list[dict]): List of employee dictionaries to persist.
    """
    # Open in write mode ("w"), which replaces the existing file contents.
    # `indent=4` formats the JSON with 4-space indentation for readability.
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)


# Display employees
def show_employees(data):
    """Print a formatted table of employee records to stdout.

    Args:
        data (list[dict]): Employee records to display.
    """
    # Guard against empty results (e.g., after a filter/search returns no matches).
    if len(data) == 0:
        print("No employees found!")
        return

    # Print fixed-width table headers and a visual divider line.
    print("\nNo.  Name         Department    Salary       Exp")
    print("-" * 55)

    # `enumerate(data, 1)` generates 1-based row numbers alongside each employee dict.
    for i, emp in enumerate(data, 1):
        # Left-align each column using f-string width specifiers (`<5`, `<13`, etc.).
        print(f"{i:<5}{emp['name']:<13}{emp['department']:<14}{emp['salary']:<13}{emp['experience']} years")


# Add employee
def add_employee(data):
    """Prompt the user for new employee details, validate them, and save to disk.

    Args:
        data (list[dict]): Current in-memory list of employees (mutated in place).
    """
    print("\n--- Add Employee ---")

    # Strip leading/trailing whitespace so accidental spaces don't pass validation.
    name = input("Enter name: ").strip()
    dept = input("Enter department: ").strip()

    # Reject blank name or department inputs.
    if name == "" or dept == "":
        print("Name and department cannot be empty!")
        return

    # Enforce unique employee names using a case-insensitive comparison.
    for emp in data:
        if emp["name"].lower() == name.lower():
            print("Employee already exists!")
            return

    # Parse numeric fields and guard against non-numeric or negative values.
    try:
        salary = float(input("Enter salary: "))
        exp = int(input("Enter experience: "))

        if salary < 0 or exp < 0:
            print("Values cannot be negative!")
            return

    except ValueError:
        # Triggered if `float()` or `int()` cannot parse the user's input.
        print("Enter valid numbers!")
        return

    # Construct the new employee record matching the `employees.json` schema.
    new_emp = {
        "name": name,
        "department": dept,
        "salary": salary,
        "experience": exp
    }

    # Append to the in-memory list and immediately persist the updated list to JSON.
    data.append(new_emp)
    save_data(data)

    print("Employee added successfully!")


# Normal function for salary
def get_salary(emp):
    """Return an employee's salary; used in Option 10 to compare `def` vs `lambda`.

    Args:
        emp (dict): A single employee dictionary.

    Returns:
        int | float: The employee's salary value.
    """
    return emp["salary"]


# Main program
def main():
    """Run the interactive LAMBDARANK CLI menu loop."""
    # Load existing records from `employees.json` once at startup.
    employees = load_data()

    print("Loaded", len(employees), "employees")

    # Keep showing the menu until the user selects Option 12 (Exit).
    while True:

        print("\n===== LAMBDARANK =====")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Rank by Salary")
        print("4. Filter by Experience")
        print("5. Show Name and Department")
        print("6. Total Salary")
        print("7. Department-wise Ranking")
        print("8. Search Employee")
        print("9. Filter by Department")
        print("10. Compare Lambda vs def")
        print("11. Employee Statistics")
        print("12. Exit")

        choice = input("\nEnter your choice: ")

        # 1. Add employee: validate input, append to `employees`, and write to JSON.
        if choice == "1":
            add_employee(employees)

        # 2. View employees: display every record currently in memory.
        elif choice == "2":
            show_employees(employees)

        # 3. Salary ranking: sort a copy of `employees` from highest to lowest salary.
        elif choice == "3":

            # `sorted()` returns a new list without mutating `employees`.
            ranked = sorted(employees, key=lambda e: e["salary"], reverse=True)

            # * - sorted() employees ko salary ke according sort karta hai.
            # * - lambda har employee ki salary check karta hai.
            # * - reverse=True descending order mein sort karta hai (highest salary first).

            for i, emp in enumerate(ranked, 1):
                print(i, emp["name"], "-", emp["salary"])

                # * - enumerate() employees ko numbering deta hai.
                # * - i = rank number.
                # * - emp = employee ki details.

        # 4. Filter by experience: keep only employees meeting the minimum years.
        elif choice == "4":

            try:
                yrs = int(input("Enter minimum experience: "))
            except ValueError:
                print("Enter a valid number!")
                continue

            # `filter()` returns an iterator; `list()` materializes it for `show_employees()`.
            result = list(filter(lambda e: e["experience"] >= yrs, employees))

            show_employees(result)
            # * - lambda check karta hai ki experience entered years se greater ya equal hai.
            # * - filter() employees ko filter karta hai.
            # * - Matching employees result mein store hote hain.

        # 5. Name and department: project each dict into a `"Name - Department"` string.
        elif choice == "5":

            # `map()` applies the string-formatting lambda to every employee record.
            result = list(map(lambda e: e["name"] + " - " + e["department"], employees))

            for item in result:
                print(item)

        # 6. Total salary: fold all employee salaries into a single cumulative sum.
        elif choice == "6":

            # Initializer `0` ensures `reduce()` returns `0` safely if `employees` is empty.
            total = reduce(lambda a, e: a + e["salary"], employees, 0)

            print("Total Salary:", total)
            print("Total Employees:", len(employees))

        # 7. Department-wise ranking: sort alphabetically by department, then by salary.
        elif choice == "7":

            # Returning a tuple `(department, salary)` lets Python sort by primary then secondary key.
            result = sorted(employees, key=lambda e: (e["department"], e["salary"]))

            show_employees(result)

        # 8. Search employee: case-insensitive exact match on the `name` field.
        elif choice == "8":

            name = input("Enter employee name: ").strip().lower()

            result = list(filter(lambda e: e["name"].lower() == name, employees))

            show_employees(result)

        # 9. Filter by department: case-insensitive exact match on the `department` field.
        elif choice == "9":

            dept = input("Enter department: ").strip().lower()

            result = list(filter(lambda e: e["department"].lower() == dept, employees))

            show_employees(result)

        # 10. Lambda vs normal function: verify identical sorting behavior for both key styles.
        elif choice == "10":

            # Sort using an inline `lambda` expression.
            a = sorted(employees, key=lambda e: e["salary"], reverse=True)
            # Sort using the named `get_salary` function.
            b = sorted(employees, key=get_salary, reverse=True)

            print("Both give same result:", a == b)

        # 11. Employee statistics: experience breakdown and per-department headcount.
        elif choice == "11":

            total = len(employees)

            # Count employees with 5 or more years of experience; the rest are below 5.
            senior = len(list(filter(lambda e: e["experience"] >= 5, employees)))

            print("Total Employees:", total)
            print("5+ Years Experience:", senior)
            print("Below 5 Years:", total - senior)

            # Extract unique department names with `map()` + `set()`, then sort alphabetically.
            depts = sorted(set(map(lambda e: e["department"], employees)))

            print("\nDepartment-wise Count:")

            # Count how many employees belong to each unique department.
            for d in depts:
                count = len(list(filter(lambda e: e["department"] == d, employees)))
                print(d, ":", count)

        # 12. Exit: terminate the interactive menu loop.
        elif choice == "12":

            print("Thank you for using LAMBDARANK!")
            break

        # Handle any menu input outside "1" through "12".
        else:
            print("Invalid choice! Select 1-12.")


# Standard Python entry-point guard so `main()` only runs when executed directly.
if __name__ == "__main__":
    main()
