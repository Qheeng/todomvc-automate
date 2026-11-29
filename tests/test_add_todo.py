import pytest
from playwright.sync_api import expect

from utils.test_data import DEFAULT_TODOS, LONG_TEXT, SPECIAL_TEXTS, XSS_PAYLOAD

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_tc01_add_single_todo(todo_page):
    """TC-01: Add one todo."""
    todo_page.add_todo("ทำการ test")

    todo_page.expect_todos(["ทำการ test"])
    expect(todo_page.new_todo_input).to_have_value("")
    todo_page.expect_items_left(1)


@pytest.mark.smoke
def test_tc02_add_multiple_todos_keeps_order(todo_page):
    """TC-02: Add several todos, order is kept."""
    todo_page.add_todos(DEFAULT_TODOS)

    todo_page.expect_todos(DEFAULT_TODOS)
    todo_page.expect_items_left(len(DEFAULT_TODOS))


@pytest.mark.parametrize("blank", ["", "   "], ids=["empty", "spaces_only"])
def test_tc03_blank_todo_is_not_added(todo_page, blank):
    """TC-03: Blank text is ignored."""
    todo_page.add_todo(blank)

    todo_page.expect_todos([])


def test_tc04_text_is_trimmed(todo_page):
    """TC-04: Text is trimmed."""
    todo_page.add_todo("   จ่ายค่าเน็ต   ")

    todo_page.expect_todos(["จ่ายค่าเน็ต"])


@pytest.mark.parametrize("text", SPECIAL_TEXTS)
def test_tc05_special_characters(todo_page, text):
    """TC-05: Special characters are shown as typed."""
    todo_page.add_todo(text)

    todo_page.expect_todos([text])


def test_tc06_long_text(todo_page):
    """TC-06: 255 chars saved in full."""
    todo_page.add_todo(LONG_TEXT)

    todo_page.expect_todos([LONG_TEXT])


def test_tc07_html_is_not_executed(todo_page, page):
    """TC-07: HTML/script input is not executed."""
    dialogs = []
    page.on("dialog", lambda dialog: (dialogs.append(dialog.message), dialog.dismiss()))

    todo_page.add_todo(XSS_PAYLOAD)

    expect(todo_page.todo_items).to_have_count(1)
    expect(page.locator(".todo-list img")).to_have_count(0)
    assert dialogs == [], f"Script was executed, dialog shown: {dialogs}"


def test_tc08_main_and_footer_hidden_when_no_todos(todo_page):
    """TC-08: Footer hidden when list is empty."""
    expect(todo_page.footer).to_be_hidden()

    todo_page.add_todo("test 1")
    expect(todo_page.footer).to_be_visible()
