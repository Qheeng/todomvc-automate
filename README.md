# TodoMVC – UI Automation (Playwright + Pytest)

UI tests for https://demo.playwright.dev/todomvc/#/ using Python, Pytest, Playwright and Page Object Model.

- 42 test cases / 48 test runs – see [TEST_CASES.md](TEST_CASES.md)
  - The extra 6 runs come from parametrized tests: TC-03 runs 2 times (+1), TC-05 runs 5 times (+4), TC-34 runs 2 times (+1)
- Chromium, Firefox, WebKit
- Headless by default, `--headed` to see the browser
- HTML report + screenshot when a test fails
- Video of every test, recorded with Playwright `page.screencast`
- GitHub Actions runs all 3 browsers

---

## 1. Project structure

```
todomvc-automate/
├── .github/workflows/tests.yml   # CI
├── config/settings.py            # URL, browser, timeout (env vars)
├── pages/
│   ├── base_page.py
│   └── todo_page.py              # locators, actions, assertions
├── tests/
│   ├── test_add_todo.py
│   ├── test_complete_todo.py
│   ├── test_edit_todo.py
│   ├── test_delete_todo.py
│   ├── test_filters.py
│   ├── test_counter_and_clear.py
│   ├── test_persistence.py
│   └── test_negative.py
├── utils/test_data.py            # test data
├── conftest.py                   # fixtures + screenshot on failure + video
├── pytest.ini                    # markers
├── requirements.txt
└── TEST_CASES.md
```

| Folder | What it does |
|---|---|
| `tests/` | test steps and checks |
| `pages/` | locators and actions – UI changes are fixed here only |
| `conftest.py` | open / close browser, screenshot, video (`page.screencast`) |
| `config/`, `utils/` | settings and test data |

Notes:
- New browser context per test, so every test starts with an empty list and can run alone.
- Browser is opened once per session.
- Uses `expect()` auto-wait, no `sleep()`.

---

## 2. Setup

Need **Python 3.10+** and **Git**.

```bash
python --version
git --version
```

**1) Clone**
```bash
git clone <https://github.com/Qheeng/todomvc-automate>
cd todomvc-automate
```

**2) Create virtual environment**

Windows PowerShell:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```
> If PowerShell blocks the script: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

Windows CMD:
```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

Windows Git Bash:
```bash
python -m venv .venv
source .venv/Scripts/activate
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**3) Install libraries**
```bash
pip install -r requirements.txt
```

**4) Install browser**
```bash
python -m playwright install chromium
```
> Linux: if the browser does not start, use `python -m playwright install --with-deps chromium`

**5) Run**
```bash
pytest
```
Expected: `48 passed` (42 test cases, 6 extra runs from parametrized TC-03 / TC-05 / TC-34)

> Don't install `pytest-playwright` in the same venv. It uses the same options (`--headed`, `--slowmo`) and pytest will error.

---

## 3. Commands

| Goal | Command |
|---|---|
| All tests | `pytest` |
| Show browser | `pytest --headed` |
| Show browser + slow (500 ms) | `pytest --headed --slowmo 500` |
| Firefox / WebKit | `pytest --browser-name firefox` / `pytest --browser-name webkit` |
| Smoke only | `pytest -m smoke` |
| Negative only | `pytest -m negative` |
| One file | `pytest tests/test_filters.py` |
| One test | `pytest -k test_tc15` |
| HTML report | `pytest --html=reports/report.html --self-contained-html` |
| Video only for failed tests | `pytest --video retain-on-failure` |
| Video | `pytest --video on` |
| No video | `pytest --video off` |
| Show browser Save HTML report and Video | `pytest --headed --html=reports/report.html --self-contained-html --video on` |

Env vars:

| Variable | Default |
|---|---|
| `BASE_URL` | `https://demo.playwright.dev/todomvc/#/` |
| `BROWSER` | `chromium` |
| `HEADED` | `false` |
| `SLOW_MO` | `0` |
| `DEFAULT_TIMEOUT_MS` | `10000` |
| `VIDEO` | `on` (`on` / `retain-on-failure` / `off`) |

```powershell
$env:HEADED="true"; pytest      # PowerShell
```
```bash
HEADED=true pytest              # macOS / Linux / Git Bash
```

---

## 4. Reports

- `reports/report.html`
- `reports/screenshots/<test-name>.png` (also inside the HTML report)
- `reports/videos/<test-name>.webm` – recorded with `page.screencast`, with clicks and typing highlighted (also playable inside the HTML report)

---

## 5. CI

`.github/workflows/tests.yml` runs on push / pull request / manual run, on chromium, firefox and webkit. Report, screenshots and videos are uploaded as artifacts.

---

## 6. Add a new test

1. New action → `pages/todo_page.py`
2. New data → `utils/test_data.py`
3. New test → `tests/test_<feature>.py` and add a row in `TEST_CASES.md`

```python
def test_tcXX_example(todo_page):
    todo_page.add_todo("ซื้อXXX")
    todo_page.expect_todos(["ซื้อXXX"])
```
