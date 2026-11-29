import pytest
from playwright.sync_api import expect

from utils.test_data import DEFAULT_TODOS, LONG_TEXT, SPECIAL_TEXTS, XSS_PAYLOAD

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_tc01_add_single_todo(todo_page):
    """TC-01: Add one todo -> shown in list, input cleared, counter = 1."""
    todo_page.add_todo("Buy groceries")

    todo_page.expect_todos(["Buy groceries"])
    expect(todo_page.new_todo_input).to_have_value("")
    todo_page.expect_items_left(1)


@pytest.mark.smoke
def test_tc02_add_multiple_todos_keeps_order(todo_page):
    """TC-02: Add several todos -> shown in the same order they were added."""
    todo_page.add_todos(DEFAULT_TODOS)

    todo_page.expect_todos(DEFAULT_TODOS)
    todo_page.expect_items_left(len(DEFAULT_TODOS))


@pytest.mark.parametrize("blank", ["", "   "], ids=["empty", "spaces_only"])
def test_tc03_blank_todo_is_not_added(todo_page, blank):
    """TC-03: Empty / spaces-only text is ignored."""
    todo_page.add_todo(blank)

    todo_page.expect_todos([])


def test_tc04_text_is_trimmed(todo_page):
    """TC-04: Leading and trailing spaces are removed."""
    todo_page.add_todo("   Pay bill   ")

    todo_page.expect_todos(["Pay bill"])


@pytest.mark.parametrize("text", SPECIAL_TEXTS)
def test_tc05_special_characters(todo_page, text):
    """TC-05: Thai, emoji, accents and symbols are displayed exactly as typed."""
    todo_page.add_todo(text)

    todo_page.expect_todos([text])


def test_tc06_long_text(todo_page):
    """TC-06: A long todo (255 chars) is saved without being cut."""
    todo_page.add_todo(LONG_TEXT)

    todo_page.expect_todos([LONG_TEXT])


def test_tc07_html_is_not_executed(todo_page, page):
    """TC-07 (security): HTML/JS input is treated as text, never executed (XSS)."""
    dialogs = []
    page.on("dialog", lambda dialog: (dialogs.append(dialog.message), dialog.dismiss()))

    todo_page.add_todo(XSS_PAYLOAD)

    expect(todo_page.todo_items).to_have_count(1)
    expect(page.locator(".todo-list img")).to_have_count(0)
    assert dialogs == [], f"Script was executed, dialog shown: {dialogs}"


def test_tc08_main_and_footer_hidden_when_no_todos(todo_page):
    """TC-08: With no todos, the list and footer are not shown."""
    expect(todo_page.footer).to_be_hidden()

    todo_page.add_todo("First todo")
    expect(todo_page.footer).to_be_visible()
