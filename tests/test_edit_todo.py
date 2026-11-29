import pytest

from utils.test_data import DEFAULT_TODOS

pytestmark = pytest.mark.regression


@pytest.fixture
def todos(todo_page):
    todo_page.add_todos(DEFAULT_TODOS)
    return todo_page


def test_tc14_double_click_opens_edit_mode(todos):
    """TC-14: Double-click a todo -> edit box shown with focus."""
    todos.start_editing(1)  # asserts visible + focused inside


@pytest.mark.smoke
def test_tc15_edit_and_save_with_enter(todos):
    """TC-15: Change text and press Enter -> new text saved, others unchanged."""
    todos.edit(1, "Pay water bill")

    todos.expect_todos([DEFAULT_TODOS[0], "Pay water bill", DEFAULT_TODOS[2]])


def test_tc16_edit_text_is_trimmed(todos):
    """TC-16: Edited text is trimmed."""
    todos.edit(0, "   Buy fruits   ")

    todos.expect_todos(["Buy fruits", *DEFAULT_TODOS[1:]])


def test_tc17_edit_to_empty_deletes_todo(todos):
    """TC-17: Saving an empty text removes the todo."""
    todos.edit(1, "")

    todos.expect_todos([DEFAULT_TODOS[0], DEFAULT_TODOS[2]])
    todos.expect_items_left(2)
