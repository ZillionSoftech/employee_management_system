"""
config.py
---------
Central place for database configuration.

Edit the values below (or set the corresponding environment variables)
to match your local MySQL installation.
"""

import os

DB_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password":  "kamal",
    "database":  "employee_management"
}

# Application-level settings
APP_TITLE = "Employee Management System"
APP_WIDTH = 1100
APP_HEIGHT = 650

# Path helpers (used by views/helper for loading icons & images)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
ICONS_DIR = os.path.join(ASSETS_DIR, "icons")
IMAGES_DIR = os.path.join(ASSETS_DIR, "images")