import pytest
from playwright.sync_api import expect

from utils.test_data import DEFAULT_TODOS

pytestmark = pytest.mark.regression


@pytest.fixture
def todos(todo_page):
    todo_page.add_todos(DEFAULT_TODOS)
    return todo_page


def test_tc14_double_click_opens_edit_mode(todos):
    """TC-14: Double-click opens edit mode."""
    todos.start_editing(1)


@pytest.mark.smoke
def test_tc15_edit_and_save_with_enter(todos):
    """TC-15: Edit and save with Enter."""
    todos.edit(1, "pay ค่าน้ำ")

    todos.expect_todos([DEFAULT_TODOS[0], "pay ค่าน้ำ", DEFAULT_TODOS[2]])


def test_tc16_edit_text_is_trimmed(todos):
    """TC-16: Edited text is trimmed."""
    todos.edit(0, "   ซื้อผลไม้   ")

    todos.expect_todos(["ซื้อผลไม้", *DEFAULT_TODOS[1:]])


def test_tc17_edit_to_empty_deletes_todo(todos):
    """TC-17: Edit to empty removes the todo."""
    todos.edit(1, "")

    todos.expect_todos([DEFAULT_TODOS[0], DEFAULT_TODOS[2]])
    todos.expect_items_left(2)


def test_tc28_escape_cancels_edit(todos):
    """TC-28: Escape cancels edit."""
    todos.cancel_edit(1, "ไม่ควรถูก save")

    todos.expect_todos(DEFAULT_TODOS)


def test_tc29_blur_saves_edit(todos):
    """TC-29: Blur saves edit."""
    todos.edit_and_blur(0, "ซื้อผัก")

    todos.expect_todos(["ซื้อผัก", *DEFAULT_TODOS[1:]])


def test_tc30_other_controls_hidden_while_editing(todos):
    """TC-30: Checkbox and label hidden while editing."""
    todos.start_editing(1)

    expect(todos.item(1).locator(".toggle")).to_be_hidden()
    expect(todos.item(1).locator("label")).to_be_hidden()
