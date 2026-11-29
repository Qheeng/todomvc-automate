# TodoMVC – UI Automation with Playwright + Pytest

Automated UI tests for **https://demo.playwright.dev/todomvc/#/** written in **Python + Pytest + Playwright**, using the **Page Object Model**.

- 32 test cases / 36 test runs – see [TEST_CASES.md](TEST_CASES.md)
- Runs on **Chromium, Firefox and WebKit (Safari engine)**
- **Headless** (no window) by default, or **headed** (show the browser) with one flag
- HTML report with a **screenshot attached for every failed test**
- GitHub Actions CI runs all 3 browsers on every push

---

## 1. Project structure

```
todomvc-playwright-pytest/
├── .github/workflows/tests.yml   # CI: run tests on chromium / firefox / webkit
├── config/
│   └── settings.py               # URL, browser, timeout... (overridable by env vars)
├── pages/
│   ├── base_page.py              # common page actions
│   └── todo_page.py              # TodoMVC page object: locators + actions + assertions
├── tests/
│   ├── test_add_todo.py
│   ├── test_complete_todo.py
│   ├── test_edit_todo.py
│   ├── test_delete_todo.py
│   ├── test_filters.py
│   ├── test_persistence.py
│   └── test_counter_and_clear.py
├── utils/
│   └── test_data.py              # test data in one place
├── conftest.py                   # fixtures (browser, page, todo_page) + screenshot on failure
├── pytest.ini                    # pytest settings and markers
├── requirements.txt
└── TEST_CASES.md                 # test case design
```

### Why this structure?

| Layer | Responsibility | Benefit |
|---|---|---|
| `tests/` | *What* to test (scenario + assertion) | Short, readable tests |
| `pages/` | *How* to interact with the page (locators, actions) | If the UI changes, fix it in **one place** |
| `conftest.py` | Browser setup / teardown, screenshots | No duplicated setup code in tests |
| `config/`, `utils/` | Settings and test data | Change URL / browser / data without touching tests |

Other design decisions:
- **Fresh browser context per test** → every test starts with an empty list, so tests are independent and can run in any order.
- **Browser is launched once per session** → fast.
- **Playwright auto-waiting + `expect()`** → no `sleep()`, which reduces flaky tests.
- **Standard TodoMVC class names** as locators → stable, and the same page object works with other TodoMVC examples.

---

## 2. Setup (from a new machine until runnable)

### Prerequisites
- **Python 3.10+** – https://www.python.org/downloads/ (Windows: tick *"Add python.exe to PATH"* during install)
- **Git** – https://git-scm.com/downloads

Check:
```bash
python --version
git --version
```

### Steps

**1) Clone the repository**
```bash
git clone <this-repo-url>
cd todomvc-playwright-pytest
```

**2) Create and activate a virtual environment**

Windows (PowerShell):
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```
> If PowerShell blocks the script, run once: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**3) Install Python libraries**
```bash
pip install -r requirements.txt
```

| Library | Used for |
|---|---|
| `playwright` | Browser automation |
| `pytest` | Test runner, fixtures, markers, parametrize |
| `pytest-html` | HTML test report |

**4) Install browsers for Playwright**
```bash
python -m playwright install
```
> Linux only: if browsers fail to start, run `python -m playwright install --with-deps`

**5) Run the tests**
```bash
pytest
```
You should see `36 passed`.

> ⚠️ Please do **not** install the `pytest-playwright` plugin in the same environment. This project has its own browser fixtures, and that plugin uses the same option names (`--headed`, `--slowmo`), so pytest will report an option conflict.

---

## 3. How to run

| Goal | Command |
|---|---|
| Run all tests (headless, Chromium) | `pytest` |
| **Show the browser window** (headed) | `pytest --headed` |
| Show the browser + slow down each step (500 ms) | `pytest --headed --slowmo 500` |
| Run on Firefox / WebKit | `pytest --browser-name firefox` / `pytest --browser-name webkit` |
| Smoke tests only | `pytest -m smoke` |
| One file | `pytest tests/test_filters.py` |
| One test | `pytest -k test_tc15` |
| Generate HTML report | `pytest --html=reports/report.html --self-contained-html` |

Options can also be set with **environment variables** (useful in CI):

| Variable | Default | Example |
|---|---|---|
| `BASE_URL` | `https://demo.playwright.dev/todomvc/#/` | `https://todomvc.com/examples/react/dist/` |
| `BROWSER` | `chromium` | `firefox`, `webkit` |
| `HEADED` | `false` | `true` |
| `SLOW_MO` | `0` | `300` |
| `DEFAULT_TIMEOUT_MS` | `10000` | `15000` |

Windows PowerShell example:
```powershell
$env:HEADED="true"; pytest
```
macOS / Linux example:
```bash
HEADED=true pytest
```

### Run all 3 browsers one by one
```bash
pytest --browser-name chromium
pytest --browser-name firefox
pytest --browser-name webkit
```

---

## 4. Reports

- HTML report: `reports/report.html` (open in any browser)
- Failed test screenshots: `reports/screenshots/<test-name>.png` – also embedded in the HTML report

---

## 5. CI (GitHub Actions)

`.github/workflows/tests.yml` runs on every push / pull request (and manually via *Run workflow*):
- runs the suite on **chromium, firefox and webkit** in parallel (matrix)
- uploads the HTML report + screenshots as **artifacts** (Actions tab → workflow run → *Artifacts*)

---

## 6. Adding a new test

1. If you need a new UI action, add a method to `pages/todo_page.py`.
2. Put any new test data in `utils/test_data.py`.
3. Create `tests/test_<feature>.py`, use the `todo_page` fixture, and add the test to `TEST_CASES.md`.

```python
def test_tc28_example(todo_page):
    todo_page.add_todo("New task")
    todo_page.expect_todos(["New task"])
```
