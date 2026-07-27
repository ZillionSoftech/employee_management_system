"""
dashboard.py
------------
Main application window: shows summary stat cards, action
buttons (Add / Edit / Delete / Refresh) and the employee table.
"""

import sys
import os
import tkinter as tk
from tkinter import ttk

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from controllers.employee_controller import EmployeeController
from views.employee_table import EmployeeTable
from views.employee_form import EmployeeForm
from utils.helper import (
    show_error, show_warning, ask_confirmation, show_success,
    load_logo, format_currency, center_window
)
from utils.constants import (
    COLOR_PRIMARY, COLOR_ACCENT, COLOR_SUCCESS, COLOR_DANGER,
    COLOR_WARNING, COLOR_LIGHT_BG, COLOR_WHITE, COLOR_TEXT,
    FONT_TITLE, FONT_HEADER, FONT_NORMAL, FONT_BUTTON
)
from config import APP_TITLE, APP_WIDTH, APP_HEIGHT


class Dashboard(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.configure(bg=COLOR_LIGHT_BG)
        center_window(self, APP_WIDTH, APP_HEIGHT)
        self.minsize(950, 550)

        self._build_header()
        self._build_stat_cards()
        self._build_action_bar()
        self._build_table()

        self.refresh_all()

    # ------------------------------------------------------------------
    def _build_header(self):
        header = tk.Frame(self, bg=COLOR_PRIMARY, height=70)
        header.pack(fill="x", side="top")
        header.pack_propagate(False)

        logo = load_logo((40, 40))
        if logo:
            logo_label = tk.Label(header, image=logo, bg=COLOR_PRIMARY)
            logo_label.image = logo  # keep reference
            logo_label.pack(side="left", padx=(20, 10), pady=15)

        tk.Label(
            header, text=APP_TITLE, font=FONT_TITLE,
            bg=COLOR_PRIMARY, fg=COLOR_WHITE
        ).pack(side="left", pady=15)

    # ------------------------------------------------------------------
    def _build_stat_cards(self):
        self.stats_frame = tk.Frame(self, bg=COLOR_LIGHT_BG)
        self.stats_frame.pack(fill="x", padx=20, pady=15)

        self.stat_labels = {}
        cards = [
            ("total_employees", "Total Employees", COLOR_ACCENT),
            ("active_employees", "Active Employees", COLOR_SUCCESS),
            ("departments", "Departments", COLOR_WARNING),
            ("monthly_payroll", "Monthly Payroll", COLOR_DANGER),
        ]

        for i, (key, label, color) in enumerate(cards):
            card = tk.Frame(self.stats_frame, bg=color, width=220, height=90)
            card.grid(row=0, column=i, padx=8, sticky="ew")
            card.grid_propagate(False)
            self.stats_frame.grid_columnconfigure(i, weight=1)

            value_lbl = tk.Label(
                card, text="—", font=("Segoe UI", 20, "bold"),
                bg=color, fg=COLOR_WHITE
            )
            value_lbl.pack(pady=(15, 0))
            tk.Label(
                card, text=label, font=FONT_NORMAL, bg=color, fg=COLOR_WHITE
            ).pack()

            self.stat_labels[key] = value_lbl

    # ------------------------------------------------------------------
    def _build_action_bar(self):
        action_frame = tk.Frame(self, bg=COLOR_LIGHT_BG)
        action_frame.pack(fill="x", padx=20, pady=(0, 5))

        def make_button(text, color, command):
            return tk.Button(
                action_frame, text=text, font=FONT_BUTTON, bg=color,
                fg=COLOR_WHITE, relief="flat", padx=16, pady=8,
                activebackground=color, cursor="hand2", command=command
            )

        make_button("+ Add Employee", COLOR_SUCCESS, self._open_add_form).pack(
            side="left", padx=(0, 8)
        )
        make_button("Edit Selected", COLOR_ACCENT, self._open_edit_form).pack(
            side="left", padx=8
        )
        make_button("Delete Selected", COLOR_DANGER, self._delete_selected).pack(
            side="left", padx=8
        )
        make_button("Refresh", "#7f8c8d", self.refresh_all).pack(
            side="left", padx=8
        )

    # ------------------------------------------------------------------
    def _build_table(self):
        table_container = ttk.Frame(self)
        table_container.pack(fill="both", expand=True, padx=15, pady=(5, 15))

        self.table = EmployeeTable(
            table_container,
            on_select_callback=self._open_edit_form_by_id,
        )
        self.table.pack(fill="both", expand=True)

    # ------------------------------------------------------------------
    def refresh_all(self):
        self._refresh_stats()
        self.table.refresh()

    def _refresh_stats(self):
        success, result = EmployeeController.dashboard_stats()
        if not success:
            show_error("Database Error", result)
            return

        self.stat_labels["total_employees"].config(text=str(result["total_employees"]))
        self.stat_labels["active_employees"].config(text=str(result["active_employees"]))
        self.stat_labels["departments"].config(text=str(result["departments"]))
        self.stat_labels["monthly_payroll"].config(
            text=format_currency(result["monthly_payroll"])
        )

    # ------------------------------------------------------------------
    def _open_add_form(self):
        EmployeeForm(self, on_success_callback=self.refresh_all)

    def _open_edit_form(self):
        emp_id = self.table.get_selected_emp_id()
        if not emp_id:
            show_warning("No Selection", "Please select an employee to edit.")
            return
        EmployeeForm(self, emp_id=emp_id, on_success_callback=self.refresh_all)

    def _open_edit_form_by_id(self, emp_id):
        EmployeeForm(self, emp_id=emp_id, on_success_callback=self.refresh_all)

    def _delete_selected(self):
        emp_id = self.table.get_selected_emp_id()
        if not emp_id:
            show_warning("No Selection", "Please select an employee to delete.")
            return

        if not ask_confirmation(
            "Confirm Delete",
            f"Are you sure you want to delete employee ID {emp_id}? "
            "This action cannot be undone."
        ):
            return

        success, message = EmployeeController.delete_employee(emp_id)
        if success:
            show_success("Deleted", message)
            self.refresh_all()
        else:
            show_error("Error", message)


if __name__ == "__main__":
    app = Dashboard()
    app.mainloop()
