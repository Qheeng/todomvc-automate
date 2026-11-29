"""Central configuration. Every value can be overridden with an environment variable."""
import os

BASE_URL = os.getenv("BASE_URL", "https://todomvc.com/examples/react/dist/")

# Browser settings (can also be set with command-line options, see conftest.py)
BROWSER = os.getenv("BROWSER", "chromium")  # chromium | firefox | webkit
HEADED = os.getenv("HEADED", "false").lower() == "true"  # true = show the browser window
SLOW_MO = int(os.getenv("SLOW_MO", "0"))  # delay (ms) between actions, useful for demos/debugging

DEFAULT_TIMEOUT_MS = int(os.getenv("DEFAULT_TIMEOUT_MS", "10000"))
VIEWPORT = {"width": 1280, "height": 800}

REPORTS_DIR = os.getenv("REPORTS_DIR", "reports")
