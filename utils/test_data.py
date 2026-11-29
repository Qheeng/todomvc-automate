"""Reusable test data. Keep data here so tests stay readable and easy to change."""

DEFAULT_TODOS = ["Buy groceries", "Pay electricity bill", "Read a book"]

SPECIAL_TEXTS = [
    "ซื้อนมและไข่",          # Thai characters
    "Coffee ☕ at 10:00",      # emoji + numbers + symbols
    "Café & crème brûlée",   # accented characters + ampersand
    "100% done! (really?)",   # punctuation
]

LONG_TEXT = "A" * 255

XSS_PAYLOAD = "<img src=x onerror=alert('xss')>"
