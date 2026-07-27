"""
constants.py
------------
Shared constant values used across the application (dropdown
choices, colors, fonts, etc.) so they only need to be edited
in one place.
"""

# ---- Dropdown option lists -------------------------------------------------
DEPARTMENTS = ["IT", "HR", "Finance", "Sales", "Marketing", "Operations", "Admin"]

DESIGNATIONS = [
    "Software Engineer", "Senior Software Engineer", "Team Lead",
    "HR Manager", "HR Executive", "Accountant", "Finance Manager",
    "Sales Executive", "Marketing Manager", "Operations Manager", "Intern"
]

GENDERS = ["Male", "Female", "Other"]

STATUSES = ["Active", "Inactive"]

# ---- UI colors --------------------------------------------------------------
COLOR_PRIMARY = "#2c3e50"
COLOR_SECONDARY = "#34495e"
COLOR_ACCENT = "#2980b9"                                   #accent means highlight colors
COLOR_SUCCESS = "#27ae60"
COLOR_DANGER = "#c0392b"
COLOR_WARNING = "#f39c12"
COLOR_LIGHT_BG = "#ecf0f1"
COLOR_WHITE = "#ffffff"
COLOR_TEXT = "#2c3e50"

# ---- Fonts -------------------------------------------------------------------
FONT_TITLE = ("Segoe UI", 20, "bold")
FONT_HEADER = ("Segoe UI", 13, "bold")
FONT_NORMAL = ("Segoe UI", 10)
FONT_BUTTON = ("Segoe UI", 10, "bold")

# ---- Table columns ------------------------------------------------------------
TABLE_COLUMNS = (
    "emp_id", "first_name", "last_name", "email", "phone",
    "department", "designation", "gender", "date_of_joining",
    "salary", "status"
)

TABLE_HEADINGS = {
    "emp_id": "ID",
    "first_name": "First Name",
    "last_name": "Last Name",
    "email": "Email",
    "phone": "Phone",
    "department": "Department",
    "designation": "Designation",
    "gender": "Gender",
    "date_of_joining": "Date of Joining",
    "salary": "Salary",
    "status": "Status",
}
