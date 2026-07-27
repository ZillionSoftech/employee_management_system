"""
employee_model.py
------------------
Data-access layer. All raw SQL / MySQL-connector code lives here.
The controller layer calls into this module; nothing above the
model layer should ever write SQL directly.
"""

import sys
import os
from mysql.connector import Error

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.connection import DatabaseConnection


class EmployeeModel:

    # ------------------------------------------------------------------
    # CREATE
    # ------------------------------------------------------------------
    @staticmethod
    def add_employee(data: dict) -> int:
        """
        Insert a new employee record.
        `data` keys: first_name, last_name, email, phone, department,
        designation, gender, date_of_joining, salary, address, status
        Returns the new emp_id.
        """
        query = """
            INSERT INTO employees
                (first_name, last_name, email, phone, department,
                 designation, gender, date_of_joining, salary, address, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        params = (
            data["first_name"], data["last_name"], data["email"], data["phone"],
            data["department"], data["designation"], data["gender"],
            data["date_of_joining"], data["salary"], data.get("address", ""),
            data.get("status", "Active"),
        )

        conn = DatabaseConnection.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(query, params)
            conn.commit()
            new_id = cursor.lastrowid
            cursor.close()
            return new_id
        except Error as e:
            conn.rollback()
            raise RuntimeError(f"Failed to add employee: {e}")
        finally:
            conn.close()

    # ------------------------------------------------------------------
    # READ
    # ------------------------------------------------------------------
    @staticmethod
    def get_all_employees(search: str = None, department: str = None,
                           status: str = None) -> list:
        """
        Return all employees, optionally filtered by a search term
        (matches first/last name or email) and/or department/status.
        """
        query = "SELECT * FROM employees WHERE 1=1"
        params = []

        if search:
            query += """ AND (first_name LIKE %s OR last_name LIKE %s
                         OR email LIKE %s OR phone LIKE %s)"""
            like = f"%{search}%"
            params.extend([like, like, like, like])

        if department and department != "All":
            query += " AND department = %s"
            params.append(department)

        if status and status != "All":
            query += " AND status = %s"
            params.append(status)

        query += " ORDER BY emp_id DESC"

        conn = DatabaseConnection.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(query, tuple(params))
            rows = cursor.fetchall()
            cursor.close()
            return rows
        except Error as e:
            raise RuntimeError(f"Failed to fetch employees: {e}")
        finally:
            conn.close()

    @staticmethod
    def get_employee_by_id(emp_id: int) -> dict:
        query = "SELECT * FROM employees WHERE emp_id = %s"
        conn = DatabaseConnection.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(query, (emp_id,))
            row = cursor.fetchone()
            cursor.close()
            return row
        except Error as e:
            raise RuntimeError(f"Failed to fetch employee {emp_id}: {e}")
        finally:
            conn.close()

    @staticmethod
    def email_exists(email: str, exclude_emp_id: int = None) -> bool:
        query = "SELECT emp_id FROM employees WHERE email = %s"
        params = [email]
        if exclude_emp_id:
            query += " AND emp_id != %s"
            params.append(exclude_emp_id)

        conn = DatabaseConnection.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(query, tuple(params))
            result = cursor.fetchone()
            cursor.close()
            return result is not None
        except Error as e:
            raise RuntimeError(f"Failed to check email: {e}")
        finally:
            conn.close()

    # ------------------------------------------------------------------
    # UPDATE
    # ------------------------------------------------------------------
    @staticmethod
    def update_employee(emp_id: int, data: dict) -> bool:
        query = """
            UPDATE employees
            SET first_name = %s, last_name = %s, email = %s, phone = %s,
                department = %s, designation = %s, gender = %s,
                date_of_joining = %s, salary = %s, address = %s, status = %s
            WHERE emp_id = %s
        """
        params = (
            data["first_name"], data["last_name"], data["email"], data["phone"],
            data["department"], data["designation"], data["gender"],
            data["date_of_joining"], data["salary"], data.get("address", ""),
            data.get("status", "Active"), emp_id,
        )

        conn = DatabaseConnection.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(query, params)
            conn.commit()
            success = cursor.rowcount > 0
            cursor.close()
            return success
        except Error as e:
            conn.rollback()
            raise RuntimeError(f"Failed to update employee {emp_id}: {e}")
        finally:
            conn.close()

    # ------------------------------------------------------------------
    # DELETE
    # ------------------------------------------------------------------
    @staticmethod
    def delete_employee(emp_id: int) -> bool:
        query = "DELETE FROM employees WHERE emp_id = %s"
        conn = DatabaseConnection.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(query, (emp_id,))
            conn.commit()
            success = cursor.rowcount > 0
            cursor.close()
            return success
        except Error as e:
            conn.rollback()
            raise RuntimeError(f"Failed to delete employee {emp_id}: {e}")
        finally:
            conn.close()

    # ------------------------------------------------------------------
    # STATS (used by the dashboard)
    # ------------------------------------------------------------------
    @staticmethod
    def get_stats() -> dict:
        conn = DatabaseConnection.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)

            cursor.execute("SELECT COUNT(*) AS total FROM employees")
            total = cursor.fetchone()["total"]

            cursor.execute(
                "SELECT COUNT(*) AS active FROM employees WHERE status='Active'"
            )
            active = cursor.fetchone()["active"]

            cursor.execute(
                "SELECT COUNT(DISTINCT department) AS depts FROM employees"
            )
            depts = cursor.fetchone()["depts"]

            cursor.execute(
                "SELECT COALESCE(SUM(salary),0) AS payroll FROM employees WHERE status='Active'"
            )
            payroll = cursor.fetchone()["payroll"]

            cursor.close()
            return {
                "total_employees": total,
                "active_employees": active,
                "departments": depts,
                "monthly_payroll": float(payroll),
            }
        except Error as e:
            raise RuntimeError(f"Failed to fetch stats: {e}")
        finally:
            conn.close()
