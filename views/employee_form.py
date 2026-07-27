"""
employee_form.py
-----------------
A Toplevel form used for both adding a new employee and editing
an existing one. When `emp_id` is passed in, the form loads that
employee's data and switches to "edit" mode.
"""

import sys
import os
import tkinter as tk
from tkinter import ttk

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from controllers.employee_controller import EmployeeController
from utils.constants import (
    DEPARTMENTS, DESIGNATIONS, GENDERS, STATUSES,
    COLOR_ACCENT, COLOR_SUCCESS, COLOR_WHITE, FONT_HEADER, FONT_NORMAL, FONT_BUTTON
)
from utils.helper import show_error, show_success, show_warning, center_window


class EmployeeForm(tk.Toplevel):
    def __init__(self, parent, emp_id=None, on_success_callback=None):
        super().__init__(parent)
        self.emp_id = emp_id
        self.on_success_callback = on_success_callback
        self.is_edit_mode = emp_id is not None

        self.title("Edit Employee" if self.is_edit_mode else "Add New Employee")
        self.resizable(False, False)
        self.grab_set()  # modal

        center_window(self, 480, 620)
        self._build_ui()

        if self.is_edit_mode:
            self._load_employee_data()

    # ------------------------------------------------------------------
    def _build_ui(self):
        header = tk.Frame(self, bg=COLOR_ACCENT, height=60)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(
            header,
            text="Edit Employee" if self.is_edit_mode else "Add New Employee",
            font=FONT_HEADER, bg=COLOR_ACCENT, fg=COLOR_WHITE
        ).pack(pady=15)

        form_frame = ttk.Frame(self)
        form_frame.pack(fill="both", expand=True, padx=25, pady=15)

        self.vars = {}
        self.field_widgets = []  # ordered list, used for Enter-to-advance navigation

        def add_field(label_text, key, row, widget_type="entry", options=None):
            ttk.Label(form_frame, text=label_text, font=FONT_NORMAL).grid(
                row=row, column=0, sticky="w", pady=6
            )
            var = tk.StringVar()
            self.vars[key] = var

            if widget_type == "entry":
                widget = ttk.Entry(form_frame, textvariable=var, width=30)
            elif widget_type == "combobox":
                widget = ttk.Combobox(
                    form_frame, textvariable=var, values=options,
                    state="readonly", width=28
                )
            widget.grid(row=row, column=1, sticky="ew", pady=6, padx=(10, 0))
            self.field_widgets.append(widget)
            return widget

        add_field("First Name*", "first_name", 0)
        add_field("Last Name*", "last_name", 1)
        add_field("Email*", "email", 2)
        add_field("Phone*", "phone", 3)
        add_field("Department*", "department", 4, "combobox", DEPARTMENTS)
        add_field("Designation*", "designation", 5, "combobox", DESIGNATIONS)
        add_field("Gender*", "gender", 6, "combobox", GENDERS)
        add_field("Date of Joining* (YYYY-MM-DD)", "date_of_joining", 7)
        add_field("Salary*", "salary", 8)
        add_field("Address", "address", 9)
        add_field("Status*", "status", 10, "combobox", STATUSES)

        # sensible defaults
        self.vars["status"].set("Active")
        self.vars["gender"].set("Male")

        form_frame.grid_columnconfigure(1, weight=1)

        # ---- Enter key moves focus to the next field -----------------------
        # Pressing Enter in any field (except the last) jumps to the next
        # field instead of doing nothing. On the last field, Enter triggers
        # Save/Update, just like clicking the button.
        for index, widget in enumerate(self.field_widgets):
            if index < len(self.field_widgets) - 1:
                next_widget = self.field_widgets[index + 1]
                widget.bind("<Return>", lambda event, w=next_widget: self._focus_next(w))
            else:
                widget.bind("<Return>", lambda event: self._on_save())

        # Put the cursor in the first field as soon as the form opens
        self.after(50, lambda: self.field_widgets[0].focus_set())

        # ---- Buttons -----------------------------------------------------
        btn_frame = ttk.Frame(self)
        btn_frame.pack(fill="x", padx=25, pady=(0, 20))

        save_text = "Update" if self.is_edit_mode else "Save"
        save_btn = tk.Button(
            btn_frame, text=save_text, font=FONT_BUTTON, bg=COLOR_SUCCESS,
            fg=COLOR_WHITE, relief="flat", padx=20, pady=8,
            command=self._on_save
        )
        save_btn.pack(side="right", padx=(10, 0))

        cancel_btn = tk.Button(
            btn_frame, text="Cancel", font=FONT_BUTTON, bg="#95a5a6",
            fg=COLOR_WHITE, relief="flat", padx=20, pady=8,
            command=self.destroy
        )
        cancel_btn.pack(side="right")

    # ------------------------------------------------------------------
    def _load_employee_data(self):
        success, result = EmployeeController.get_employee(self.emp_id)
        if not success:
            show_error("Error", result)
            self.destroy()
            return
        if not result:
            show_error("Error", "Employee not found.")
            self.destroy()
            return

        emp = result
        self.vars["first_name"].set(emp["first_name"])
        self.vars["last_name"].set(emp["last_name"])
        self.vars["email"].set(emp["email"])
        self.vars["phone"].set(emp["phone"])
        self.vars["department"].set(emp["department"])
        self.vars["designation"].set(emp["designation"])
        self.vars["gender"].set(emp["gender"])
        self.vars["date_of_joining"].set(str(emp["date_of_joining"]))
        self.vars["salary"].set(str(emp["salary"]))
        self.vars["address"].set(emp.get("address") or "")
        self.vars["status"].set(emp["status"])

    # ------------------------------------------------------------------
    def _focus_next(self, widget):
        """Move keyboard focus to the given widget and select its text
        (for Entry widgets) so the user can immediately start typing over
        it, or just continue typing after a combobox selection."""
        widget.focus_set()
        if isinstance(widget, ttk.Entry):
            widget.selection_range(0, tk.END)

    # ------------------------------------------------------------------
    def _collect_form_data(self) -> dict:
        return {key: var.get().strip() for key, var in self.vars.items()}

    # ------------------------------------------------------------------
    def _on_save(self):
        data = self._collect_form_data()

        if self.is_edit_mode:
            success, message = EmployeeController.update_employee(self.emp_id, data)
        else:
            success, message, _ = EmployeeController.create_employee(data)

        if success:
            show_success("Success", message)
            if self.on_success_callback:
                self.on_success_callback()
            self.destroy()
        else:
            show_warning("Validation Error", message)