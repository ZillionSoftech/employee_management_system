"""
main.py
-------
Application entry point.

Run with:
    python main.py

Before running, make sure:
1. MySQL server is running.
2. You've executed database/employee_db.sql to create the schema.
3. config.py has the correct DB credentials (or set the EMS_DB_*
   environment variables).
"""

import sys
import tkinter as tk
from tkinter import messagebox

from database.connection import DatabaseConnection
from views.dashboard import Dashboard


def main():
    # Verify DB connectivity before launching the UI so the user
    # gets a clear error instead of a wall of tracebacks.
    ok, message = DatabaseConnection.test_connection()

    if not ok:
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror(
            "Database Connection Failed",
            f"{message}\n\n"
            "Please verify:\n"
            "  1. MySQL server is running\n"
            "  2. Credentials in config.py are correct\n"
            "  3. The 'employee_management' database exists\n"
            "     (run database/employee_db.sql)"
        )
        sys.exit(1)

    app = Dashboard()
    app.mainloop()


if __name__ == "__main__":
    main()
