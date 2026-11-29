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
                    help="chromium | firefox | webkit")
    group.addoption("--headed", action="store_true", default=settings.HEADED,
                    help="show the browser window")
    group.addoption("--slowmo", type=int, default=settings.SLOW_MO,
                    help="delay between actions (ms)")
    group.addoption("--video", default=settings.VIDEO,
                    choices=["on", "retain-on-failure", "off"],
                    help="record video with page.screencast: on | retain-on-failure | off")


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


def _safe_name(nodeid: str) -> str:
    return re.sub(r"[^\w\-]+", "_", nodeid)


@pytest.fixture
def page(context, request, pytestconfig) -> Page:
    page = context.new_page()
    video_mode = pytestconfig.getoption("--video")
    video_path = None

    if video_mode != "off":
        video_dir = Path(settings.REPORTS_DIR) / "videos"
        video_dir.mkdir(parents=True, exist_ok=True)
        video_path = video_dir / f"{_safe_name(request.node.nodeid)}.webm"
        page.screencast.start(path=str(video_path), size=settings.VIEWPORT)
        # highlight each click / fill in the video
        page.screencast.show_actions(position="top-right")
        page.screencast.show_chapter(request.node.name, duration=1000)

    yield page

    if video_path is not None:
        page.screencast.stop()
        failed = any(
            getattr(request.node, f"rep_{phase}", None) is not None
            and getattr(request.node, f"rep_{phase}").failed
            for phase in ("setup", "call")
        )
        if video_mode == "retain-on-failure" and not failed:
            video_path.unlink(missing_ok=True)
        else:
            request.node.video_path = video_path
    page.close()


@pytest.fixture
def todo_page(page) -> TodoPage:
    return TodoPage(page).open()


# screenshot on failure + video link in the HTML report
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)

    if report.when == "teardown":
        _attach_video(item, report)
        return
    if report.when != "call" or not report.failed:
        return
    page = item.funcargs.get("page")
    if page is None or page.is_closed():
        return

    screenshot_dir = Path(settings.REPORTS_DIR) / "screenshots"
    screenshot_dir.mkdir(parents=True, exist_ok=True)
    file_name = _safe_name(item.nodeid) + ".png"
    png = page.screenshot(path=str(screenshot_dir / file_name), full_page=True)

    pytest_html = item.config.pluginmanager.getplugin("html")
    if pytest_html:
        extras = getattr(report, "extras", [])
        extras.append(pytest_html.extras.image(base64.b64encode(png).decode(), "Screenshot"))
        report.extras = extras


def _attach_video(item, report):
    video_path = getattr(item, "video_path", None)
    pytest_html = item.config.pluginmanager.getplugin("html")
    if video_path is None or pytest_html is None or not video_path.exists():
        return
    # path relative to the HTML report so the link works when reports/ is moved
    html_file = item.config.getoption("htmlpath", None)
    base = Path(html_file).resolve().parent if html_file else Path.cwd()
    try:
        src = video_path.resolve().relative_to(base).as_posix()
    except ValueError:
        src = video_path.resolve().as_uri()
    extras = getattr(report, "extras", [])
    extras.append(pytest_html.extras.html(
        f'<video src="{src}" controls width="640"></video>'
        f'<div><a href="{src}">Video: {video_path.name}</a></div>'
    ))
    report.extras = extras


@pytest.hookimpl(optionalhook=True)
def pytest_html_report_title(report):
    report.title = "TodoMVC (demo.playwright.dev) – Automation Test Report"
