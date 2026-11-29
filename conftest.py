"""Shared pytest fixtures and hooks.

Fixture lifecycle:
  playwright (session) -> browser (session) -> context (per test) -> page (per test)
A new browser context for every test = clean cookies/storage = independent tests.
"""
import base64
import re
from pathlib import Path

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, sync_playwright

from config import settings
from pages.todo_page import TodoPage


def pytest_addoption(parser):
    group = parser.getgroup("browser")
    group.addoption("--browser-name", default=settings.BROWSER,
                    choices=["chromium", "firefox", "webkit"],
                    help="Browser engine to run tests on (default: chromium)")
    group.addoption("--headed", action="store_true", default=settings.HEADED,
                    help="Show the browser window while running (default: headless)")
    group.addoption("--slowmo", type=int, default=settings.SLOW_MO,
                    help="Slow down each action by N milliseconds")


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright_instance, pytestconfig) -> Browser:
    browser_type = getattr(playwright_instance, pytestconfig.getoption("--browser-name"))
    browser = browser_type.launch(
        headless=not pytestconfig.getoption("--headed"),
        slow_mo=pytestconfig.getoption("--slowmo"),
    )
    yield browser
    browser.close()


@pytest.fixture
def context(browser) -> BrowserContext:
    context = browser.new_context(viewport=settings.VIEWPORT)
    context.set_default_timeout(settings.DEFAULT_TIMEOUT_MS)
    yield context
    context.close()


@pytest.fixture
def page(context) -> Page:
    page = context.new_page()
    yield page
    page.close()


@pytest.fixture
def todo_page(page) -> TodoPage:
    """TodoMVC page already opened and ready to use."""
    return TodoPage(page).open()


# ---------- screenshot on failure (+ attach to pytest-html report if installed) ----------
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return
    page = item.funcargs.get("page")
    if page is None or page.is_closed():
        return

    screenshot_dir = Path(settings.REPORTS_DIR) / "screenshots"
    screenshot_dir.mkdir(parents=True, exist_ok=True)
    file_name = re.sub(r"[^\w\-]+", "_", item.nodeid) + ".png"
    png = page.screenshot(path=str(screenshot_dir / file_name), full_page=True)

    pytest_html = item.config.pluginmanager.getplugin("html")
    if pytest_html:
        extras = getattr(report, "extras", [])
        extras.append(pytest_html.extras.image(base64.b64encode(png).decode(), "Screenshot"))
        report.extras = extras


@pytest.hookimpl(optionalhook=True)
def pytest_html_report_title(report):
    report.title = "TodoMVC (demo.playwright.dev) – Automation Test Report"
