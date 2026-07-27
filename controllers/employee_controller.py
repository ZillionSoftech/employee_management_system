"""
employee_controller.py
-----------------------
Business-logic layer that sits between the views (UI) and the
model (data access). Handles validation, duplicate-checks, and
translates model exceptions into friendly results the UI can
display.
"""

import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models.employee_model import EmployeeModel
from utils.validation import validate_employee_data


class EmployeeController:

    # ------------------------------------------------------------------
    @staticmethod
    def create_employee(form_data: dict) -> tuple:
        """
        Validate and create a new employee.
        Returns (success: bool, message: str, emp_id: int|None)
        """
        errors = validate_employee_data(form_data)
        if errors:
            return False, "\n".join(errors), None

        try:
            if EmployeeModel.email_exists(form_data["email"]):
                return False, "An employee with this email already exists.", None

            emp_id = EmployeeModel.add_employee(form_data)
            return True, f"Employee added successfully (ID: {emp_id}).", emp_id
        except RuntimeError as e:
            return False, str(e), None

    # ------------------------------------------------------------------
    @staticmethod
    def update_employee(emp_id: int, form_data: dict) -> tuple:
        """
        Validate and update an existing employee.
        Returns (success: bool, message: str)
        """
        errors = validate_employee_data(form_data)
        if errors:
            return False, "\n".join(errors)

        try:
            if EmployeeModel.email_exists(form_data["email"], exclude_emp_id=emp_id):
                return False, "Another employee already uses this email."

            success = EmployeeModel.update_employee(emp_id, form_data)
            if success:
                return True, "Employee updated successfully."
            return False, "No employee found with that ID."
        except RuntimeError as e:
            return False, str(e)

    # ------------------------------------------------------------------
    @staticmethod
    def delete_employee(emp_id: int) -> tuple:
        """Returns (success: bool, message: str)"""
        try:
            success = EmployeeModel.delete_employee(emp_id)
            if success:
                return True, "Employee deleted successfully."
            return False, "No employee found with that ID."
        except RuntimeError as e:
            return False, str(e)

    # ------------------------------------------------------------------
    @staticmethod
    def get_employee(emp_id: int):
        try:
            return True, EmployeeModel.get_employee_by_id(emp_id)
        except RuntimeError as e:
            return False, str(e)

    # ------------------------------------------------------------------
    @staticmethod
    def list_employees(search: str = None, department: str = None, status: str = None):
        """Returns (success: bool, rows_or_message)"""
        try:
            rows = EmployeeModel.get_all_employees(search, department, status)
            return True, rows
        except RuntimeError as e:
            return False, str(e)

    # ------------------------------------------------------------------
    @staticmethod
    def dashboard_stats():
        try:
            return True, EmployeeModel.get_stats()
        except RuntimeError as e:
            return False, str(e)
