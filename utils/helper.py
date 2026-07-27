"""
helper.py
---------
Miscellaneous helper functions used across views: icon loading,
currency formatting, message boxes, centering windows, etc.
"""

import os
import tkinter as tk
from tkinter import messagebox

try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

from config import ICONS_DIR, IMAGES_DIR


_icon_cache = {}


def load_icon(name: str, size: tuple = (20, 20)):
    """
    Load an icon (e.g. 'add.png') from the assets/icons directory
    and return a PhotoImage usable in tkinter widgets.

    Returns None (and fails silently) if the file / Pillow isn't
    available, so the UI can still run without icon assets.
    """
    cache_key = (name, size)
    if cache_key in _icon_cache:
        return _icon_cache[cache_key]

    path = os.path.join(ICONS_DIR, name)
    if not os.path.exists(path):
        return None

    try:
        if PIL_AVAILABLE:
            img = Image.open(path).resize(size, Image.LANCZOS)
            photo = ImageTk.PhotoImage(img)
        else:
            photo = tk.PhotoImage(file=path)
        _icon_cache[cache_key] = photo
        return photo
    except Exception:
        return None


def load_logo(size: tuple = (48, 48)):
    """Load the application logo from assets/images/logo.png."""
    path = os.path.join(IMAGES_DIR, "logo.png")
    if not os.path.exists(path):
        return None
    try:
        if PIL_AVAILABLE:
            img = Image.open(path).resize(size, Image.LANCZOS)
            return ImageTk.PhotoImage(img)
        return tk.PhotoImage(file=path)
    except Exception:
        return None


def format_currency(value) -> str:
    """Format a number as a currency string, e.g. 55000 -> '₹55,000.00'."""
    try:
        return f"₹{float(value):,.2f}"
    except (TypeError, ValueError):
        return str(value)


def center_window(window: tk.Tk, width: int, height: int):
    """Center a Tk window/toplevel on the screen."""
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    window.geometry(f"{width}x{height}+{x}+{y}")


def show_error(title: str, message: str):
    messagebox.showerror(title, message)


def show_success(title: str, message: str):
    messagebox.showinfo(title, message)


def show_warning(title: str, message: str):
    messagebox.showwarning(title, message)


def ask_confirmation(title: str, message: str) -> bool:
    return messagebox.askyesno(title, message)
