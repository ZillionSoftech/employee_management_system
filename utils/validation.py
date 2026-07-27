"""
validation.py
-------------
Standalone input-validation helpers used by the employee form
before data is sent to the controller/model layer.

Each function returns True/False (or raises nothing) so the form
can decide how to surface errors. `validate_employee_data` is the
main entry point and returns a list of human-readable error
strings (empty list == valid).
"""

import re
from datetime import datetime


EMAIL_REGEX = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
PHONE_REGEX = re.compile(r"^\+?[0-9]{7,15}$")


def is_valid_name(name: str) -> bool:
    return bool(name) and len(name.strip()) >= 2 and name.replace(" ", "").isalpha()


def is_valid_email(email: str) -> bool:
    return bool(EMAIL_REGEX.match(email or ""))


def is_valid_phone(phone: str) -> bool:
    return bool(PHONE_REGEX.match((phone or "").replace(" ", "").replace("-", "")))


def is_valid_salary(salary) -> bool:
    try:
        return float(salary) >= 0
    except (TypeError, ValueError):
        return False


def is_valid_date(date_str: str) -> bool:
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except (TypeError, ValueError):
        return False


def validate_employee_data(data: dict) -> list:
    """
    Validate a dictionary of employee form data.

    Expected keys: first_name, last_name, email, phone, department,
    designation, gender, date_of_joining, salary, address, status

    Returns a list of error messages. An empty list means the data
    is valid and safe to persist.
    """
    errors = []

    if not is_valid_name(data.get("first_name", "")):
        errors.append("First name must contain only letters (min 2 characters).")

    if not is_valid_name(data.get("last_name", "")):
        errors.append("Last name must contain only letters (min 2 characters).")

    if not is_valid_email(data.get("email", "")):
        errors.append("Please enter a valid email address.")

    if not is_valid_phone(data.get("phone", "")):
        errors.append("Phone number must be 7-15 digits (optionally starting with +).")

    if not data.get("department"):
        errors.append("Please select a department.")

    if not data.get("designation"):
        errors.append("Please select a designation.")

    if not data.get("gender"):
        errors.append("Please select a gender.")

    if not is_valid_date(data.get("date_of_joining", "")):
        errors.append("Date of joining must be in YYYY-MM-DD format.")

    if not is_valid_salary(data.get("salary", "")):
        errors.append("Salary must be a non-negative number.")

    if not data.get("status"):
        errors.append("Please select a status.")

    return errors
