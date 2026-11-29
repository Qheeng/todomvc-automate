import os

BASE_URL = os.getenv("BASE_URL", "https://demo.playwright.dev/todomvc/#/")

BROWSER = os.getenv("BROWSER", "chromium")
HEADED = os.getenv("HEADED", "false").lower() == "true"
SLOW_MO = int(os.getenv("SLOW_MO", "0"))

DEFAULT_TIMEOUT_MS = int(os.getenv("DEFAULT_TIMEOUT_MS", "10000"))
VIEWPORT = {"width": 1280, "height": 800}

# on | retain-on-failure | off  (recorded with page.screencast)
VIDEO = os.getenv("VIDEO", "on")

REPORTS_DIR = os.getenv("REPORTS_DIR", "reports")
