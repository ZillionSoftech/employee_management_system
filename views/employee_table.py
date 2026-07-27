"""
employee_table.py
------------------
A reusable Treeview-based table widget for listing employees,
with search + department/status filters and row selection
callbacks used by the dashboard.
"""

import sys
import os
import tkinter as tk
from tkinter import ttk

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from controllers.employee_controller import EmployeeController
from utils.constants import (
    TABLE_COLUMNS, TABLE_HEADINGS, DEPARTMENTS, STATUSES,
    COLOR_ACCENT, COLOR_WHITE, FONT_NORMAL, FONT_HEADER
)
from utils.helper import format_currency, show_error


class EmployeeTable(ttk.Frame):
    """
    Emits selection info via `on_select_callback(emp_id)` whenever
    a row is double-clicked, so the parent (dashboard) can open the
    edit form.
    """

    def __init__(self, parent, on_select_callback=None, on_delete_callback=None):
        super().__init__(parent)
        self.on_select_callback = on_select_callback
        self.on_delete_callback = on_delete_callback
        self._build_ui()
        self.refresh()

    # ------------------------------------------------------------------
    def _build_ui(self):
        # ---- Filter bar -------------------------------------------------
        filter_frame = ttk.Frame(self)
        filter_frame.pack(fill="x", padx=10, pady=(10, 5))

        ttk.Label(filter_frame, text="Search:", font=FONT_NORMAL).pack(side="left")
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(filter_frame, textvariable=self.search_var, width=28)
        search_entry.pack(side="left", padx=(5, 15))
        search_entry.bind("<Return>", lambda e: self.refresh())

        ttk.Label(filter_frame, text="Department:", font=FONT_NORMAL).pack(side="left")
        self.dept_var = tk.StringVar(value="All")
        dept_combo = ttk.Combobox(
            filter_frame, textvariable=self.dept_var, state="readonly",
            values=["All"] + DEPARTMENTS, width=15
        )
        dept_combo.pack(side="left", padx=(5, 15))
        dept_combo.bind("<<ComboboxSelected>>", lambda e: self.refresh())

        ttk.Label(filter_frame, text="Status:", font=FONT_NORMAL).pack(side="left")
        self.status_var = tk.StringVar(value="All")
        status_combo = ttk.Combobox(
            filter_frame, textvariable=self.status_var, state="readonly",
            values=["All"] + STATUSES, width=12
        )
        status_combo.pack(side="left", padx=(5, 15))
        status_combo.bind("<<ComboboxSelected>>", lambda e: self.refresh())

        ttk.Button(filter_frame, text="Search", command=self.refresh).pack(side="left")
        ttk.Button(filter_frame, text="Reset", command=self._reset_filters).pack(
            side="left", padx=(5, 0)
        )

        # ---- Table --------------------------------------------------------
        table_frame = ttk.Frame(self)
        table_frame.pack(fill="both", expand=True, padx=10, pady=5)

        columns = [c for c in TABLE_COLUMNS if c != "emp_id"]
        columns = ["emp_id"] + columns  # keep emp_id first but hidden-ish (shown as ID)

        self.tree = ttk.Treeview(
            table_frame, columns=columns, show="headings", selectmode="browse"
        )
        for col in columns:
            self.tree.heading(col, text=TABLE_HEADINGS[col],
                               command=lambda c=col: self._sort_by(c))
            width = 60 if col == "emp_id" else 110
            if col == "email":
                width = 170
            self.tree.column(col, width=width, anchor="center")

        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(table_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        self.tree.bind("<Double-1>", self._on_double_click)

        # ---- Row count label ------------------------------------------------
        self.count_label = ttk.Label(self, text="0 employees", font=FONT_NORMAL)
        self.count_label.pack(anchor="w", padx=12, pady=(0, 8))

    # ------------------------------------------------------------------
    def _reset_filters(self):
        self.search_var.set("")
        self.dept_var.set("All")
        self.status_var.set("All")
        self.refresh()

    # ------------------------------------------------------------------
    def refresh(self):
        """Reload rows from the database using current filter values."""
        for row in self.tree.get_children():
            self.tree.delete(row)

        success, result = EmployeeController.list_employees(
            search=self.search_var.get().strip() or None,
            department=self.dept_var.get(),
            status=self.status_var.get(),
        )

        if not success:
            show_error("Database Error", result)
            return

        for emp in result:
            self.tree.insert("", "end", iid=str(emp["emp_id"]), values=(
                emp["emp_id"], emp["first_name"], emp["last_name"], emp["email"],
                emp["phone"], emp["department"], emp["designation"], emp["gender"],
                str(emp["date_of_joining"]), format_currency(emp["salary"]),
                emp["status"],
            ))

        self.count_label.config(text=f"{len(result)} employee(s) found")

    # ------------------------------------------------------------------
    def _sort_by(self, col):
        items = [(self.tree.set(k, col), k) for k in self.tree.get_children("")]
        try:
            items.sort(key=lambda t: float(str(t[0]).replace("₹", "").replace(",", "")))
        except ValueError:
            items.sort(key=lambda t: t[0])
        for index, (_, k) in enumerate(items):
            self.tree.move(k, "", index)

    # ------------------------------------------------------------------
    def _on_double_click(self, event):
        selected = self.tree.selection()
        if selected and self.on_select_callback:
            emp_id = int(selected[0])
            self.on_select_callback(emp_id)

    # ------------------------------------------------------------------
    def get_selected_emp_id(self):
        selected = self.tree.selection()
        if selected:
            return int(selected[0])
        return None
