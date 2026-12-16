# backend.py
# Only logic is here. No window, print or input.

import json
import os

BASE_FOLDER = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_FOLDER, "employees.json")

# Dictionary: key = Employee ID, value = [name, (birthdate, joining_date), [skills]]
employees = {}


# ---------------- JSON Save / Load ----------------
def save_data():
    """Write the employees dictionary to the JSON file."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(employees, file, indent=4, ensure_ascii=False)


def load_data():
    """Read the JSON file and fill the employees dictionary."""
    if not os.path.exists(FILE_NAME):
        return
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        data = json.load(file)
    employees.clear()
    for emp_id in data:
        name, dates, skills = data[emp_id]
        employees[emp_id] = [name, tuple(dates), skills]   # list -> tuple


# ---------------- CRUD ----------------
def add_employee(emp_id, name, birthdate, joining_date, skills):
    """Create: returns (True, message) on success, (False, message) on failure."""
    if emp_id == "" or name == "":
        return False, "Employee ID and Name are required."
    if emp_id in employees:
        return False, "This Employee ID already exists!"

    dates = (birthdate, joining_date)   # tuple
    employees[emp_id] = [name, dates, skills]
    save_data()
    return True, "Employee added!"


def get_employee(emp_id):
    """Read: returns one employee, or None if not found."""
    return employees.get(emp_id)


def get_all_employees():
    """Read: returns the whole employees dictionary."""
    return employees


def update_employee(emp_id, name, birthdate, joining_date, skills):
    """Update: a tuple cannot be changed, so a new tuple is created."""
    if emp_id not in employees:
        return False, "Employee not found!"

    new_dates = (birthdate, joining_date)   # NEW tuple
    employees[emp_id] = [name, new_dates, skills]
    save_data()
    return True, "Employee updated!"


def delete_employee(emp_id):
    """Delete: removes an employee."""
    if emp_id not in employees:
        return False, "Employee not found!"

    del employees[emp_id]
    save_data()
    return True, "Employee deleted!"